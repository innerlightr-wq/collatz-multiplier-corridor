"""Reproduce the note from the extracted directory. See README.md."""
from pathlib import Path
from hashlib import sha256
import argparse,subprocess,sys,tempfile

def main():
    flags=argparse.ArgumentParser()
    flags.add_argument('--boundary',action='store_true',help='recompute all boundary examples and four full counts with C++17/GMP')
    flags.add_argument('--independent',action='store_true',help='second Python implementation of the 300/500 comparison')
    flags.add_argument('--build',action='store_true',help='recompute the transfer and finite-count tables in C++17/GMP')
    flags.add_argument('--extended',action='store_true',help='also recompute the long one- and two-run tables in C++17/GMP')
    args=flags.parse_args()
    if sys.flags.optimize:raise RuntimeError('Run Python with assertions enabled')
    root=Path(__file__).resolve().parent
    code=root/'verification'
    if not (root/'SHA256SUMS').is_file():
        raise RuntimeError('Run from a fresh extraction including SHA256SUMS')
    for line in (root/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ',1)
        path=(root/name).resolve()
        if root not in path.parents or sha256(path.read_bytes()).hexdigest()!=digest:
            raise RuntimeError('Checksum mismatch for '+name)
    print('Checked files in SHA256SUMS',flush=True)
    def check(out,name):
        if out.splitlines()!=(code/name).read_text().splitlines():
            raise RuntimeError('Output differs from '+name)
        print('Matched',name,flush=True)
    def py(script):
        return subprocess.check_output([sys.executable,'-B',script+'.py'],cwd=code,text=True)
    def boundary_check():
        generated=py('boundary')
        check(generated,'boundary.log')
        print(generated,end='',flush=True)
    if not args.boundary or args.independent or args.build or args.extended:
        tasks=['timing','early','replay','crossing','intervals','figure','profile_layers','reachable','ratios','long_loop']
        for task in tasks:
            check(py(task),task+'.log')
    if not (args.boundary or args.build or args.extended):
        boundary_check()
    if args.independent:
        transcript=py('compare_raw')
        check(transcript,'compare_raw.log')
        print(transcript,end='',flush=True)
        check(py('make_witnesses'),'pairs.tsv')
        check(py('encode'),'encode.log')
    if args.boundary or args.build or args.extended:
        with tempfile.TemporaryDirectory() as tmp:
            full=args.build or args.extended
            for app in ['boundary','terminal']+(['bounds'] if full else [])+(['loops'] if args.extended else []):
                subprocess.run(['g++','-std=c++17','-O3',app+'.cpp','-lgmpxx','-lgmp','-o',str(Path(tmp)/app)],cwd=code,check=True)
            def run(name,*args):
                return subprocess.check_output([str(Path(tmp)/name),*map(str,args)],cwd=code,text=True)
            check(run('boundary'),'boundary.txt')
            if full:
                for d in [300,500,700]:
                    check(run('bounds',d,23,23),f'hi{d}.txt')
            terminal=''.join(run('terminal',n,m,d) for d in ((300,500,700) if full else (300,500))
                             for n,m in ((25781,16266),(50508,31867)))
            if full:
                check(terminal,'terminal.log')
            elif terminal.splitlines()!=(code/'terminal.log').read_text().splitlines()[:8]:
                raise RuntimeError('One of the four raw meeting counts differs')
            else:
                print('Recomputed all four raw meeting counts',flush=True)
            boundary_check()
            if args.extended:
                for d in [31,300,0]:
                    check(run('loops',d),f'loops{d}.txt')
    if not (args.independent or args.build or args.extended):
        print('Transfer extrema were read from the supplied tables. To rebuild independently add --independent.')
    print('Requested checks passed.',flush=True)

if __name__=='__main__':main()
