"""cwatch.py [hours] : watches the curtain searches on the rented machine; ends as soon as something endless is reported, when everything is finished, or when the machine is silent for an hour. Writes auto/CSTATUS.txt"""
import subprocess,sys,time,os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); H=float(sys.argv[1]) if len(sys.argv)>1 else 12; T0=time.time(); last=time.time()
BASH=r'C:\Program Files\Git\bin\bash.exe'
CMD='cd /hy-tmp/ant; echo HERE; date +%T; grep -hE "ENDLESS seen|ENDLESS: end|MARKS GROWS|period 0 laps" runs/n3/curt_*.log runs/n3/deep.log runs/n3/deep3.log runs/n3/free_*.log 2>/dev/null | cut -c1-300 | head -5; echo ---; grep -h "cycles:" runs/n3/curt_*.log | cut -c1-60 | tail -3; grep -h "^dx" runs/n3/deep.log 2>/dev/null | cut -c1-150 | tail -4; tail -1 runs/n3/deep3.log 2>/dev/null | grep finished; grep -h FOUND /hy-tmp/ant2/words2.txt | head -3; tail -1 /hy-tmp/ant2/words2.txt | cut -c1-140'
while time.time()-T0<H*3600:
    try: o=subprocess.run([BASH,'tools/r.sh',CMD],capture_output=True,text=True,timeout=90).stdout
    except Exception as e: o=''
    if 'HERE' in o:
        last=time.time(); open('auto/CSTATUS.txt','w').write(time.strftime('%F %T\n')+o); hit=o.split('---')[0].split('\n')[2:]; hit=[l for l in hit if l.strip()]
        if hit: print('FOUND:\n'+'\n'.join(hit)); break
        if o.count('finished')>1: print('all searches finished, nothing endless\n'+o.split('---')[1]); break
    elif time.time()-last>3600: print('machine silent for an hour'); break
    time.sleep(300)
else: print('time is up; last state:\n'+open('auto/CSTATUS.txt').read())
