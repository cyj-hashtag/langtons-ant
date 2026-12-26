"""Unattended search for an 8-square start of Langton's ant without a highway.
   python auto/search.py HOURS      (safe to stop and start again: finished work is remembered in auto/state.json)
   auto/STATUS.txt  current state      auto/log.txt  history      auto/FOUND.txt  appears only if a start has been PROVED"""
import subprocess, threading, time, os, sys, json, glob, collections, shutil
ROOT = 'D:/LangtonsAnt'; os.chdir(ROOT); sys.path.insert(0, 'tools')
from certify import certify, Fail
END = time.time() + float(sys.argv[1]) * 3600; stop = threading.Event(); lock = threading.Lock(); procs = {}
ST = json.load(open('auto/state.json')) if os.path.exists('auto/state.json') else {'cpu': [], 'tri': [], 'quad': [], 'n': 0}
EXE = lambda f: os.path.abspath(f)
best = collections.Counter(); note = {'cpu': '-', 'gpu': '-'}; tested = 0; alive = 0
def log(s):
    with lock: open('auto/log.txt', 'a', encoding='utf-8').write(time.strftime('%m-%d %H:%M:%S ') + s + '\n')
def save():
    with lock: json.dump(ST, open('auto/state.tmp', 'w')); os.replace('auto/state.tmp', 'auto/state.json')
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
BIG = {'TMPL': 'runs/templates_big.txt'}
def cpu():
    waitfree('hunt10.exe'); H = EXE('engine/hunt11.exe'); tail = ['1000', '200', '100', '0', '9000', '16']
    jobs = [('mc', [H, '5', '1200', '8', *tail, '9000', 'runs/mc', '1', '18000', '1e9', '1e9'], BIG)]
    if os.path.exists('runs/r5.all'):                                   # nuclei of the old scan that never saw the big templates
        with open('runs/mr.in', 'w') as o:
            for i, l in enumerate(open('runs/r5.all')):
                if i >= 1937966: o.write(l)
        jobs.append(('mr', [H, '0', '0', '8', *tail, '7200', 'runs/mr', '1', '0', '1e9', '1e9'], dict(BIG, TSKIP='1')))
    jobs += [(f'm5_{r}', [H, '5', '1500', '8', *tail, '1500', f'runs/m5_{r}', '40', str(r), '1e9', '1e9'], dict(BIG, MINL='1201')) for r in range(40)]
    jobs += [(f'm6_{r}', [H, '6', '1200', '8', *tail, '1500', f'runs/m6_{r}', '1500', str(r), '1e9', '1e9'], BIG) for r in range(1500)]
    for name, cmd, env in jobs:
        if stop.is_set() or time.time() > END: return
        if name in ST['cpu']: continue
        if shutil.disk_usage('D:/').free < 25e9: log('disk nearly full, CPU search stopped'); return
        if run('cpu', cmd, f'runs/{name}.log', env, 10000): ST['cpu'].append(name); save()
def ranked(n):                                                          # prefixes of length n ranked by the good boards below them
    c = collections.Counter()
    for fn in glob.glob('runs/*.k8') + glob.glob('runs/g*.out') + glob.glob('runs/ho*.out') + glob.glob('runs/au*.out'):
        if fn.endswith('p5.k8') or 'nn9' in fn or 'gdc' in fn or 'c6k9' in fn: continue
        for l in open(fn, errors='replace'):
            f = l.split()
            if len(f) == 14 and f[5] == '8' and int(f[0]) >= 6: c[' '.join(f[6:6+n])] += (1, 15, 60, 150)[min(int(f[0]) - 6, 3)]
    return [k for k, v in sorted(c.items(), key=lambda z: -min(z[1], 2000))]
def gpu():
    waitfree('gdp2.exe')
    for l in open('runs/q6.txt'): ST['quad'].append(l.strip())
    for l in list(open('runs/hot4.txt')): ST['quad'].append(l.strip())
    ST['quad'] = sorted(set(ST['quad'])); base = [l.strip() for l in open('runs/tri6.txt')][68:]; more = None
    while not stop.is_set() and time.time() < END:
        q = [k for k in ranked(4) if k not in set(ST['quad'])][:60]; t = [k for k in ranked(3) + base if k not in set(ST['tri'])]; t = list(dict.fromkeys(t))[:40]
        if not q and not t:
            if more is None:
                c = collections.Counter()
                for fn in ('runs/r5.all', 'runs/mc.all'):
                    if os.path.exists(fn):
                        for l in open(fn, errors='replace'): c[' '.join(l.split()[6:9])] += 1
                more = [k for k, v in c.most_common(60000)]
            t = [k for k in more if k not in set(ST['tri'])][:40]
            if not t: log('GPU list finished'); return
        for kind, lst, k0, tm in (('quad', q, '7', '1700'), ('tri', t, '6', '1400')):
            if not lst or stop.is_set() or time.time() > END: continue
            ST['n'] += 1; nm = f'runs/au{ST["n"]}'; open(nm + '.pre', 'w').write('\n'.join(lst) + '\n')
            ok = run('gpu', [EXE('gpu/gdp2.exe'), nm + '.pre', k0, '8', tm, nm + '.out', '3000', '0', '64', '3072', '2000000', ROOT, '200'], nm + '.log', None, 4000)
            try: os.remove(nm + '.out.kept')
            except OSError: pass
            if not ok: time.sleep(20)
            ST[kind] += lst; save()
def status(t0):
    found = open('auto/FOUND.txt').read() if os.path.exists('auto/FOUND.txt') else 'nothing proved yet\n'
    open('auto/STATUS.txt', 'w').write(f"{time.strftime('%Y-%m-%d %H:%M:%S')}  running {(time.time()-t0)/3600:.2f} h\nRESULT: {found}CPU: {note['cpu']}\nGPU: {note['gpu']}\nCPU jobs finished: {len(ST['cpu'])}, GPU triples {len(ST['tri'])}, quads {len(ST['quad'])}\n8-square boards by consecutive corners: {dict(sorted(best.items()))}\ncandidates run for 200000 steps: {tested}, still alive: {alive}\n")
def watch():
    global tested, alive
    pos = {}; seen = set(); t0 = time.time(); lastst = 0; status(t0)
    while True:
        last = stop.is_set() or time.time() > END; new = []
        for fn in glob.glob('runs/*.k8') + glob.glob('runs/*.surv') + glob.glob('runs/*.good') + glob.glob('runs/*.out'):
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
