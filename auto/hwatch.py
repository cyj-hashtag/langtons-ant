"""hwatch.py [hours] : watches the 8-square hunt (hunt8.py) and the exact run behind 9d (settle5100.txt) on the rented machine. Ends on a start that is still alive after 300,000 steps, when the exact run ends,
when the hunt has stopped, or when the machine is silent for an hour. State: auto/HSTATUS.txt"""
import subprocess,sys,time,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); H=float(sys.argv[1]) if len(sys.argv)>1 else 14; T0=last=time.time(); BASH=r'C:\Program Files\Git\bin\bash.exe'; idle=0
CMD='cd /hy-tmp/ant; echo HERE; cat runs/hunt8_found.txt 2>/dev/null | head -5; echo "#1"; if [ ! -f ../ant2/postcheck/settle5100.seen ]; then cut -c1-600 ../ant2/postcheck/settle5100.txt 2>/dev/null | head -3; fi; echo "#2"; pgrep -fc "[h]unt8.py"; echo "#3"; tail -n 4 runs/hunt8.log; tail -n 1 ../ant2/postcheck/settle5100.err; tail -n 3 runs/hunt8.err'
while time.time()-T0<H*3600:
    try: o=subprocess.run([BASH,'tools/r.sh',CMD],capture_output=True,text=True,timeout=90).stdout
    except Exception: o=''
    if 'HERE' in o and '#3' in o:
        last=time.time(); open('auto/HSTATUS.txt','w').write(time.strftime('%F %T\n')+o); a=o.split('HERE',1)[1]; f,b=a.split('#1',1); st,b=b.split('#2',1); n,g=b.split('#3',1)
        if f.strip(): print('ALIVE AFTER 300,000 STEPS:\n'+f+g); break
        if 'FINISHED' in st: print('exact run behind 9d finished:\n'+st+g); break
        idle=idle+1 if n.strip()=='0' else 0
        if idle>1: print('the hunt is not running any more:\n'+g); break
    elif time.time()-last>3600: print('machine silent for an hour'); break
    time.sleep(240)
else: print('time is up; last state:\n'+open('auto/HSTATUS.txt').read())
