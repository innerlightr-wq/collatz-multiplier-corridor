"""Recompute the diagnostic comparisons. Use --rebuild to run all three C++ programs."""
import argparse, subprocess, sys, tempfile
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
if not __debug__:raise RuntimeError('Run Python with assertions enabled')
root=Path(__file__).resolve().parent
def read(name):
    return (root/(name+'.txt')).read_text().splitlines()
def dec(x):
    with localcontext() as c:
        c.prec=32
        return Decimal(x.numerator)/Decimal(x.denominator)
def fmt(x):
    return format(dec(x),'.16E')
def build():
    with tempfile.TemporaryDirectory() as td:
        for app in ('phase','clock','columns'):
            exe=Path(td)/app
            subprocess.run(['g++','-O3','-std=c++17',app+'.cpp','-lgmpxx','-lgmp','-o',str(exe)],check=True,cwd=root)
            result=subprocess.check_output([str(exe)],text=True,cwd=td)
            assert result.splitlines()==read(app),app
            print('Recomputed every integer from',app+'.cpp',flush=True)
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--rebuild',action='store_true')
    p.add_argument('--reference',type=Path,help='optional path to the verification directory of v0.2')
    args=p.parse_args()
    if args.rebuild:build()
    else:print('Checking enclosed raw integers. To regenerate them use --rebuild.')
    rows=read('phase')
    print(rows[0])
    assert rows[0]=='first_difference 480 303 305 303 304'
    raw={}
    for row in rows[1:]:
        rule,d,part,k,t,m,c=row.split()
        assert int(t)==1054*int(k)+(24727 if part=='n' else 0)
        assert int(m)==665*int(k)+(15601 if part=='n' else 0)
        raw[rule,int(d),part,int(k)]=int(c)
    assert len(raw)==32
    def excess(f):return F(f(500),f(300))-1
    def q(rule,d,k):return F(raw[rule,d,'n',k],raw[rule,d,'d',k])
    def change(rule,k):return excess(lambda d:q(rule,d,k))
    print('k   local block intervals     single A interval')
    for k,target in zip((0,1,6,23),('4.041823','4.233272','4.490546','4.490546')):
        a,b=change('local',k),change('single',k)
        print('%2d '%k,fmt(a),fmt(b))
        assert abs(b-F(target)*F('1e-15'))<F('5e-22')
    for rule in ['local','single']:
        n=raw[rule,300,'d',1]
        assert n==raw[rule,500,'d',1]
        print(rule,'1054-step denominator first and last 15 digits',str(n)[:15],str(n)[-15:])
    u=(142013899685663,59189945982823)
    v=(167052079085106,69625603967299)
    y=(1+change('single',1))/(1+change('single',0))-1
    print('Diagnostic linear substitution only, under the single interval')
    for k in (0,23):
        print('k',k,'U,V',*[format(dec((p-1)*change('single',k)+j*y),'.6f') for p,j in [u,v]])
    actual={}
    for row in read('clock'):
        m,d,n=map(int,row.split())
        actual[d,m]=n
    assert len(actual)==4
    t=excess(lambda d:F(actual[d,50542],actual[d,25815]))
    print('Direct full-meeting cross-ratio minus one',fmt(t))
    assert 0<abs(t-change('local',23))<F('1e-40')
    tables={}
    for line in read('columns'):
        d,k,name,n,h,*parts=line.split()
        d,k=int(d),int(k)
        assert (int(n),int(h))=={300:(417,317),500:(759,575)}[d]
        assert len(parts)==15 and parts[10:13]==['0','0','4']
        lo,hi,s=[F(int(parts[i+3]),int(parts[i+4])) for i in [0,5,10]]
        assert 0<lo<=s<=hi
        zs=int(parts[-1])
        if k in (6,23) and name=='C':
            assert zs==raw['local',d,'d',k] and s==q('local',d,k)
        tables[d,k,name]=lo,hi,s,zs
    assert len(tables)==18
    for k in (6,13,23):
        bounds={}
        for name in ('C','B','T'):
            half=tables[300,k,name]; full=tables[500,k,name]
            scale=F(full[3],half[3]) if name=='T' else 1
            bounds[name]=tuple(scale*full[i]/half[1-i]-1 for i in (0,1))
        print('k',k,'all-row x interval',*(fmt(x) for x in bounds['C']))
        if k==6:
            assert bounds['C'][0]<0<bounds['C'][1]
            continue
        for i in (0,1):
            x,y,w=[bounds[name][i] for name in ('C','B','T')]
            assert F('4.50e-15')<x<F('4.60e-15')
            assert 0<y<F('2e-16') and 0<w<F('5e-15')
        def log_bound(P,J,side):
            x,y,w=[bounds[name][side] for name in ('C','B','T')]
            bound=(lambda x:x) if side else (lambda x:x/(1+x))
            return (P-1)*bound(x)+J*bound(y)+bound(w)
        assert log_bound(*u,1)<F(2,3) and log_bound(*v,0)>F(3,4)
        for name,pair in [('U',u),('V',v)]:
            print('  G('+name+') endpoints rounded',*[format(dec(log_bound(*pair,i)),'.14f') for i in (0,1)])
    if args.reference:
        # Optional cross-check. The calculations above use only this kit.
        ref=args.reference
        for d in (300,500):
            data=(ref/f'hi{d}.txt').read_text().splitlines()
            for line in data[1:4]:
                name,*fields=line.split()
                p,q,r,s=map(int,fields)
                low,high,_,zs=tables[d,23,name]
                assert low==F(p,q) and high==F(r,s)
                assert zs==int(data[4].split()[1])
        lines=(ref/'terminal.log').read_text().splitlines()
        refcount={(int(a.split()[7]),int(a.split()[1])):int(b.split()[1]) for a,b in zip(lines[::2],lines[1::2])}
        assert all(refcount[k]==m for k,m in actual.items())
        print('Checked against v0.2. All four integer meeting counts, 12 extrema and both initial weights agree exactly.')
    print('Checks passed.')
if __name__=='__main__':main()
