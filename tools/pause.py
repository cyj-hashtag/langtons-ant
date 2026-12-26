# pause / resume one of my own background processes by exact exe name inside D:\LangtonsAnt\engine
import ctypes,subprocess,sys
name,act=sys.argv[1],sys.argv[2]
out=subprocess.run(['powershell','-NoProfile','-Command',f"Get-Process -Name '{name}' -ErrorAction SilentlyContinue | Where-Object {{$_.Path -like 'D:\\LangtonsAnt\\*'}} | ForEach-Object {{$_.Id}}"],capture_output=True,text=True).stdout.split()
k=ctypes.windll.kernel32; n=ctypes.windll.ntdll
for p in out:
    h=k.OpenProcess(0x0800,False,int(p)); r=(n.NtSuspendProcess if act=='pause' else n.NtResumeProcess)(h); print(act,p,r); k.CloseHandle(h)
