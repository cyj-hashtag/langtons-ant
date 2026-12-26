"""Supervisor of the COMPLETE 6-square scan (clean nuclei + every pair). Based on search.py.
   Unattended search for an 8-square start of Langton's ant without a highway.
   python auto/scan6.py HOURS      (safe to stop and start again: finished work is remembered in auto/state6.json)
   auto/STATUS.txt  current state      auto/log.txt  history      auto/FOUND.txt  appears only if a start has been PROVED"""
import subprocess, threading, time, os, sys, json, glob, collections, shutil
ROOT = 'D:/LangtonsAnt'; os.chdir(ROOT); sys.path.insert(0, 'tools')
from certify import certify, Fail
END = time.time() + float(sys.argv[1]) * 3600; stop = threading.Event(); lock = threading.Lock(); procs = {}
ST = json.load(open('auto/state6.json')) if os.path.exists('auto/state6.json') else {'cpu': [], 'tri': [], 'quad': [], 'n': 0}
EXE = lambda f: os.path.abspath(f)
best = collections.Counter(); note = {'cpu': '-', 'gpu': '-'}; tested = 0; alive = 0
def log(s):
    with lock: open('auto/log.txt', 'a', encoding='utf-8').write(time.strftime('%m-%d %H:%M:%S ') + s + '\n')
def save():
    with lock: json.dump(ST, open('auto/state6.tmp', 'w')); os.replace('auto/state6.tmp', 'auto/state6.json')
def run(who, cmd, logf, env=None, maxs=7200):
    e = dict(os.environ, **(env or {})); note[who] = ' '.join(cmd)[:150]; log(f'{who} start: ' + ' '.join(cmd))
    with open(logf, 'w') as f: p = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT, env=e, creationflags=0x4000)
    procs[who] = p; t = time.time()
    while p.poll() is None:
        if stop.is_set() or time.time() > END or time.time() - t > maxs: p.kill(); p.wait(); break
        time.sleep(1)
    try: tail = open(logf, errors='replace').read().strip().split('\n')[-1][:260]
    except Exception: tail = ''
    log(f'{who} done in {time.time()-t:.0f}s, code {p.returncode}: {tail}'); return p.returncode == 0
def waitfree(name):
    while not stop.is_set() and time.time() < END and name.lower() in subprocess.run(['tasklist', '/FI', f'IMAGENAME eq {name}'], capture_output=True, text=True, errors='replace').stdout.lower(): time.sleep(5)
GN = 'runs/gn6.out'
def cpu():
    while not stop.is_set() and time.time() < END and not os.path.exists('runs/x4.log'): time.sleep(5)
    while not stop.is_set() and time.time() < END and 'corners at KT  ' not in open('runs/x4.log', errors='replace').read(): time.sleep(5)
    H = EXE('engine/hunt15.exe'); r = 0
    while not stop.is_set() and time.time() < END:
        todo = [i for i in range(ST.get('parts', 40)) if f's6_{i}' not in ST['cpu']]
        size = os.path.getsize(GN) if os.path.exists(GN) else 0; off = ST.get('gn', 0)
        gpu_done = os.path.exists('runs/gn6.log') and 'DONE' in open('runs/gn6.log', errors='replace').read()
        if size - off > 14_000_000 or (size > off and (gpu_done or not todo)):      # grow the nuclei found by the GPU
            with open(GN, 'rb') as f: f.seek(off); d = f.read(40_000_000)
            d = d[:d.rfind(b'\n') + 1]
            if d:
                ST['n'] += 1; nm = f"runs/gg{ST['n']}"; open(nm + '.in', 'wb').write(d)
                if run('cpu', [H, '0', '0', '8', '1100', '250', '0', '0', '9000', '16', '3000', nm, '1', '0', '0', '0'], nm + '.log', None, 4000): ST['gn'] = off + len(d); save(); os.remove(nm + '.in')
                continue
        if todo:
            i = todo[0]
            if run('cpu', [H, '6', '1000', '8', '1100', '250', '0', '0', '9000', '16', '3000', f'runs/s6_{i}', '64', str(i), '0', '0'], f'runs/s6_{i}.log', None, 4000):
                ST['cpu'].append(f's6_{i}'); save()
                for e in ('nuc', 'k7', 'good'):
                    try: os.remove(f'runs/s6_{i}.{e}')
                    except OSError: pass
            continue
        if gpu_done and size - ST.get('gn', 0) < 100: log('complete 6-square scan finished'); note['cpu'] = 'scan finished'; stop.set(); return
        time.sleep(20)
def gpu():
    while not stop.is_set() and time.time() < END:
        try: note['gpu'] = open('runs/gn6.log', errors='replace').read().strip().split('\n')[-1][:170]
        except OSError: pass
        time.sleep(20)
def status(t0):
    found = open('auto/FOUND.txt').read() if os.path.exists('auto/FOUND.txt') else 'nothing proved yet\n'
    open('auto/STATUS.txt', 'w').write(f"{time.strftime('%Y-%m-%d %H:%M:%S')}  running {(time.time()-t0)/3600:.2f} h\nRESULT: {found}CPU: {note['cpu']}\nGPU: {note['gpu']}\nCPU jobs finished: {len(ST['cpu'])}, GPU nuclei grown (bytes) {ST.get('gn', 0)}\n8-square boards by consecutive corners: {dict(sorted(best.items()))}\ncandidates run for 200000 steps: {tested}, still alive: {alive}\n")
def watch():
    global tested, alive
    pos = {}; seen = set(); t0 = time.time(); lastst = 0; status(t0)
    while True:
        last = stop.is_set() or time.time() > END; new = []
        for fn in [g for q in ('s6_*', 'gg*', 'x4', 'x5') for e in ('k8', 'surv', 'good') for g in glob.glob(f'runs/{q}.{e}')]:
            try:
                with open(fn, 'rb') as f:
                    f.seek(pos.get(fn, 0)); data = f.read(); cut = data.rfind(b'\n') + 1; pos[fn] = pos.get(fn, 0) + cut
            except OSError: continue
            for l in data[:cut].decode(errors='replace').split('\n'):
                f = l.split()
                if len(f) < 10 or not f[5].isdigit() or not (4 <= int(f[5]) <= 8) or len(f) != 6 + int(f[5]): continue
                try: cb, t, cells = int(f[0]), int(f[4]), frozenset(tuple(map(int, c.split(','))) for c in f[6:])
                except ValueError: continue
                if len(cells) != int(f[5]): continue
                if cb >= 6: best[cb] += 1
                if (cb >= 10 or (cb >= 4 and t > 9000)) and cells not in seen: seen.add(cells); new.append(f[6:])
        for i in range(0, len(new), 400):
          try:
              open('auto/cand.txt', 'w').write(''.join('0 0 0 0 0 %d %s\n' % (len(c), ' '.join(c)) for c in new[i:i+400]))
              out = subprocess.run([EXE('engine/verify.exe'), 'auto/cand.txt', '200000', '6'], capture_output=True, text=True, creationflags=0x4000).stdout; tested += len(new[i:i+400]); status(t0)
              for l in out.split('\n'):
                  if not l.startswith('ALIVE'): continue
                  w = int(l.split('longest wait ')[1].split()[0]); sq = l.split(':', 1)[1].split()[3:]; alive += 1; log('ALIVE after 200000 steps, longest wait %d: %s' % (w, ' '.join(sq)))
                  if w > 6000: continue
                  try:
                      facts = certify([tuple(map(int, c.split(','))) for c in sq], 640000)
                      msg = f'{len(sq)} squares PROVED: ' + ' '.join(sq); log(msg); open('auto/FOUND.txt', 'a').write(time.strftime('%Y-%m-%d %H:%M:%S ') + msg + '  ' + str(facts) + '\n')
                      if len(sq) <= 8: stop.set()
                  except Fail as e: log('  not proved: ' + str(e))
          except Exception as e: log('checker problem: %r' % (e,))
        if time.time() - lastst > 60 or last:
            lastst = time.time(); status(t0)
        if last: return
        time.sleep(15)
log('=== supervisor started'); T = [threading.Thread(target=f, daemon=True) for f in (cpu, gpu)]; [x.start() for x in T]
try: watch()
finally:
    stop.set(); time.sleep(3)
    for p in procs.values():
        if p.poll() is None: p.kill()
    save(); log('=== supervisor ended'); print(open('auto/STATUS.txt').read() if os.path.exists('auto/STATUS.txt') else 'ended early, see auto/log.txt')
