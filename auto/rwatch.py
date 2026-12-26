"""rwatch.py HOURS : fetch results from the rented machine, verify candidates locally, prove survivors (auto/FOUND.txt). Ends when a start is proved or all remote jobs are done."""
import subprocess, time, os, sys, glob, collections, json
ROOT = 'D:/LangtonsAnt'; os.chdir(ROOT); sys.path.insert(0, 'tools')
from certify import certify, Fail
SSH = r'C:\Windows\System32\OpenSSH\ssh.exe'; CFG = {k: v.strip().strip('"') for k, v in (l.split('=', 1) for l in open('tools/machine.sh', encoding='utf-8') if '=' in l and l[0] != '#')}; KEY, H, PORT = CFG['KEY'], CFG['HOST'], CFG['PORT']
END = time.time() + float(sys.argv[1]) * 3600; pos = {}; seen = set(); best = collections.Counter(); strict = collections.Counter(); tested = alive = 0; found = False
def log(s): open('auto/rlog.txt', 'a', encoding='utf-8').write(time.strftime('%m-%d %H:%M:%S ') + s + '\n')
def remote(c, t=60):
    try: return subprocess.run([SSH, '-n', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=15', '-i', KEY, '-p', PORT, H, c], capture_output=True, timeout=t).stdout
    except Exception as e: log('ssh problem %r' % (e,)); return None
def handle(lines):
    global tested, alive, found
    new = []
    for l in lines:
        f = l.split(); lk = 0
        if f and f[-1][0] == 'L': lk = int(f[-1][1:]); f = f[:-1]
        if f and f[-1][0] == 'F': f = f[:-1]
        if len(f) < 10 or not f[5].isdigit() or len(f) != 6 + int(f[5]): continue
        cb, st, t, cells = int(f[0]), int(f[1]), int(f[4]), frozenset(f[6:])
        best[cb] += 1; strict[st] += 1
        if (cb >= 10 or st >= 5 or lk >= 10 or ((cb >= 4 or lk >= 6) and t > 9000)) and cells not in seen: seen.add(cells); new.append(f[6:])
    for i in range(0, len(new), 300):
        open('auto/rcand.txt', 'w').write(''.join('0 0 0 0 0 %d %s\n' % (len(c), ' '.join(c)) for c in new[i:i+300])); tested += len(new[i:i+300])
        out = subprocess.run([os.path.abspath('engine/verify.exe'), 'auto/rcand.txt', '200000', '6'], capture_output=True, text=True).stdout
        for l in out.split('\n'):
            if not l.startswith('ALIVE'): continue
            w = int(l.split('longest wait ')[1].split()[0]); sq = l.split(':', 1)[1].split()[3:]; alive += 1; log('ALIVE after 200000 steps, longest wait %d: %s' % (w, ' '.join(sq)))
            if w > 6000: continue
            try:
                facts = certify([tuple(map(int, c.split(','))) for c in sq], 640000); msg = '%d squares PROVED: %s' % (len(sq), ' '.join(sq)); log(msg)
                open('auto/FOUND.txt', 'a').write(time.strftime('%Y-%m-%d %H:%M:%S ') + msg + '  ' + str(facts) + '\n'); found = found or len(sq) <= 8
            except Fail as e: log('  not proved: ' + str(e))
POS = 'auto/rpos.json'; SEEN = 'auto/rseen.txt'
if os.path.exists(POS): pos.update(json.load(open(POS)))
if os.path.exists(SEEN): seen.update(frozenset(l.split()) for l in open(SEEN))
n0 = len(seen); lost = 0; idle = 0
while time.time() < END and not found:
    names = remote("cd /hy-tmp/ant/runs && stat -c '%n %s' *.out *.k8 *.surv 2>/dev/null; :; echo ==; for f in *.log; do echo \"$f: $(tail -1 $f | cut -c1-330)\"; done; echo ==; pgrep -c 'gfull|gclose|hunt1'; tail -1 runs/evolve.log 2>/dev/null | cut -c1-300")
    if names is None:
        lost += 1
        if lost >= 30: print('the rented machine has not answered for 30 minutes'); break
        time.sleep(60); continue
    lost = 0
    a, b, c = (names.decode(errors='replace').split('==\n') + ['', '', ''])[:3]
    for l in a.split('\n'):
        p = l.split()
        if len(p) != 2 or int(p[1]) <= pos.get(p[0], 0): continue
        d = remote(f"tail -c +{pos.get(p[0], 0) + 1} /hy-tmp/ant/runs/{p[0]}", 120)
        if not d: continue
        cut = d.rfind(b'\n') + 1; pos[p[0]] = pos.get(p[0], 0) + cut; open('runs/remote_' + p[0], 'ab').write(d[:cut]); handle(d[:cut].decode(errors='replace').split('\n'))
    open('auto/RSTATUS.txt', 'w').write(time.strftime('%Y-%m-%d %H:%M:%S\n') + b + f"8-square boards by consecutive corners {dict(sorted(best.items()))}\n by strict chain {dict(sorted(strict.items()))}\ncandidates run for 200000 steps {tested}, alive {alive}, proved {found}\n{c}\n")
    idle = idle + 1 if c.split('\n')[0].strip() == '0' else 0
    json.dump(pos, open(POS + '.new', 'w')); os.replace(POS + '.new', POS)
    if len(seen) != n0: open(SEEN + '.new', 'w').write(''.join(' '.join(sorted(s)) + '\n' for s in seen)); os.replace(SEEN + '.new', SEEN); n0 = len(seen)
    if idle >= 4: print('no search program is running on the rented machine'); break
    time.sleep(60)
print(open('auto/RSTATUS.txt').read())
