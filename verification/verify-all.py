"""Verify the v0.3 release of 'Earliest Collatz meetings in a shared multiplier corridor'.

    python3 -B verify-all.py            quick check  (no compiler needed, ~2 minutes)
    python3 -B verify-all.py --full     full rebuild (needs g++, C++17 and GMP, ~15 minutes)

The quick check validates every checksum, replays the three supplied packages from their
enclosed integer data, and reruns the four independent checks in checks/.  The full rebuild
additionally recompiles every C++ program and regenerates all raw integers from scratch.
"""
import argparse, hashlib, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PKG = ROOT/'packages'
CHECKS = ROOT/'checks'
if not __debug__:
    raise SystemExit('Run Python with assertions enabled (no -O).')

def digest(path):
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()

def manifest(folder, name='SHA256SUMS'):
    bad = []
    for line in (folder/name).read_text().splitlines():
        want, rel = line.split('  ', 1)
        target = (folder/rel).resolve()
        if folder.resolve() not in target.parents or digest(target) != want:
            bad.append(rel)
    if bad:
        raise SystemExit('checksum mismatch: ' + ', '.join(bad))
    print('checksums ok:', folder.name, flush=True)

def run(cmd, cwd):
    print('$', ' '.join(str(c) for c in cmd), flush=True)
    out = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    if out.returncode:
        sys.stderr.write(out.stdout + out.stderr)
        raise SystemExit('failed: ' + ' '.join(str(c) for c in cmd))
    return out.stdout

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--full', action='store_true', help='recompile and regenerate every integer')
    args = ap.parse_args()

    manifest(ROOT)
    for name in ('Collatz-Corridor', 'Corridor-Depth-Verification', 'Corridor-Phase-Checks'):
        manifest(PKG/name)

    py = [sys.executable, '-B']
    extra = ['--rebuild'] if args.full else []
    run(py + ['verify.py'] + (['--independent', '--extended'] if args.full else []), PKG/'Collatz-Corridor')
    run(py + ['check.py'] + extra, PKG/'Corridor-Depth-Verification')
    if args.full:
        run(py + ['second.py'], PKG/'Corridor-Depth-Verification')
    run(py + ['check.py'] + extra + ['--reference', '../Collatz-Corridor/verification'],
        PKG/'Corridor-Phase-Checks')

    for name in ('records', 'figure_and_ratio', 'small_example', 'aux_checks'):
        got = run(py + [name + '.py'], CHECKS)
        want = (CHECKS/(name + '.log')).read_text()
        if got.splitlines() != want.splitlines():
            raise SystemExit('output of %s.py differs from %s.log' % (name, name))
        print('matched', name + '.log', flush=True)

    print('\nAll requested checks passed.' if args.full else
          '\nQuick check passed. For a full rebuild add --full.')

if __name__ == '__main__':
    main()
