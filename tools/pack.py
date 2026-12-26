"""pack.py OUT : full copy of the project folder as .tar.zst (sources, results, raw lists), without compiled programs, other people's files, the machine address and older archives"""
import sys, os, tarfile, hashlib, time, compression.zstd as z
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = sys.argv[1]; t0 = time.time(); n = size = 0
SKIPD = {'.git', '__pycache__', 'backup'}; SKIP = {'tools/machine.sh', 'tools/private.txt'}
opt = {z.CompressionParameter.compression_level: 10, z.CompressionParameter.nb_workers: 4, z.CompressionParameter.checksum_flag: 1}
with z.open(out + '.part', 'wb', options=opt) as f, tarfile.open(fileobj=f, mode='w|', format=tarfile.PAX_FORMAT) as t:
    for d, ds, fs in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT).replace('\\', '/'); ds[:] = sorted(x for x in ds if x not in SKIPD and not (rel == '.' and x == 'sources'))
        for a in sorted(fs):
            q = a if rel == '.' else rel + '/' + a
            if q in SKIP or a.lower().endswith(('.exe', '.obj', '.pyc')): continue
            t.add(os.path.join(d, a), 'LangtonsAnt/' + q, recursive=False); n += 1; size += os.path.getsize(os.path.join(d, a))
os.replace(out + '.part', out); h = hashlib.sha256()
with open(out, 'rb') as f:
    while b := f.read(1 << 22): h.update(b)
print('packed %d files, %.2f GB -> %.0f MB in %.0f s, sha256 %s' % (n, size / 1e9, os.path.getsize(out) / 1e6, time.time() - t0, h.hexdigest()))
