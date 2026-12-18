"""Check the supplement to Earliest Collatz meetings (v0.2), Sections 4 and 5."""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
import subprocess
import sys
import tempfile

if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
if not __debug__:raise RuntimeError('Use Python with assertions enabled')
base=Path(__file__).resolve().parent/'verification'
depths=(6,10,11,12,13,23)

def fmt(x):
    with localcontext() as ctx:
        ctx.prec=20
        return str(Decimal(x.numerator)/Decimal(x.denominator))

def check_bands():
    r,v=F(3**306,2**485),F(3**665,2**1054)
    def make(l,u):
        j=0
        out=[]
        for t in range(1055):
            while l*3**j<2**t:j+=1
            h=j
            while u*3**(h+1)<=32*2**t:h+=1
            out.append(tuple(range(j,h)))
        return out
    delta=[(t,a,b) for t,(a,b) in enumerate(zip(make(1,1/r),make(1/r,v/r))) if a!=b]
    assert delta==[(480,(303,304,305),(303,304)),(485,(307,308),(306,307,308))]
    print('Different layers, local B then extended A',delta)
    assert F(3**305,2**480)/r==F(32,3)
    assert F(3**306,2**485)==r<1<v

def rebuild():
    with tempfile.TemporaryDirectory() as tmp:
        for name in ('phase','columns'):
            program=Path(tmp)/name
            subprocess.run(['g++','-O3','-std=c++17',name+'.cpp','-lgmpxx','-lgmp','-o',str(program)],cwd=base,check=True)
            if name=='phase':
                output=subprocess.check_output([str(program)],cwd=tmp,text=True)
                assert output.splitlines()==(base/'phase.txt').read_text().splitlines()
                print('Rebuilt phase counts',flush=True)
            else:
                for d in (300,500):
                    output=subprocess.check_output([str(program),str(d)],cwd=tmp,text=True)
                    assert output.splitlines()==(base/f'd{d}.txt').read_text().splitlines()
                    print('Rebuilt every column comparison, D =',d,flush=True)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--rebuild',action='store_true')
    options=p.parse_args()
    if options.rebuild:rebuild()
    else:print('Checking supplied raw integers. For a fresh computation use --rebuild.')
    check_bands()
    phases={}
    for row in (base/'phase.txt').read_text().splitlines()[1:]:
        rule,d,part,k,t,mu,n=row.split()
        phases[rule,int(d),part,int(k)]=int(n)
    a,b=[str(phases[case,300,'d',1]) for case in ('local','single')]
    assert len(a)==len(b)==114 and a[:7]==b[:7] and a[7]!=b[7]
    print('First differing digit of the 114-digit returns is 8',a[:15],b[:15])
    vals={}; ext={}
    for d in (300,500):
        lines=(base/f'd{d}.txt').read_text().splitlines()
        assert len(lines)==18
        for line in lines:
            D,k,letter,n,live,*x=line.split()
            k=int(k)
            assert int(D)==d and (int(n),int(live))=={300:(417,317),500:(759,575)}[d]
            assert len(x)==15 and x[10:13]==['0','0','4']
            small,big,s=[F(int(x[j+3]),int(x[j+4])) for j in (0,5,10)]
            z=int(x[14])
            assert 0<small<=s<=big
            vals[d,k,letter]=small,big,s,z
            ext[d,k,letter]=tuple(map(int,x[:3])),tuple(map(int,x[5:8]))
            if letter=='C' and k in (6,23):
                assert z==phases['local',d,'d',k] and s*z==phases['local',d,'n',k]
    def a(d,k):return vals[d,k,'C'][2]
    err={d:a(d,6)/a(d,23)-1 for d in (300,500)}
    for d in (300,500):
        print('a(6)/a(23)-1 at D =',d,fmt(err[d]))
        assert F('-3.131e-11')<err[d]<F('-3.130e-11')
    def ratio(k):return a(500,k)/a(300,k)
    difference=ratio(6)-ratio(23)
    assert difference==ratio(23)*(err[500]-err[300])/(1+err[300])
    assert F('2.1389e-26')<difference<F('2.1390e-26')
    print('Change in the ratio between cutoffs',fmt(difference))
    assert ext[500,6,'C']==((1,0,10),(1,0,200))
    assert F('9.9738e-7')<vals[500,6,'C'][1]/a(500,6)-1<F('9.974e-7')
    bounds={}
    for k in depths:
        for letter in 'CBT':
            low=vals[300,k,letter]; high=vals[500,k,letter]
            scale=F(high[3],low[3]) if letter=='T' else 1
            bounds[k,letter]=tuple(scale*high[i]/low[1-i]-1 for i in (0,1))
        a0,a1=bounds[k,'C'];b0,b1=bounds[k,'B'];c0,c1=bounds[k,'T']
        print('k',k,'x interval',fmt(a0),fmt(a1),'y upper',fmt(b1))
        if k>=11:
            assert F('4.50e-15')<a0<=a1<F('4.60e-15')
            assert 0<b0<=b1<F('2.1e-16') and 0<c0<=c1<F('5e-15')
            if k>=12:assert b1<F('2e-16')
    assert bounds[11,'B'][1]>F('2e-16')
    assert bounds[10,'B'][1]>F('1.70e-15')
    assert bounds[6,'C'][0]<0<bounds[6,'C'][1]
    def coord(M,m):
        n=M-34
        p=665*n-1054*m
        return p-1,485*m-306*n-23*p
    U=coord(3573963900593284477,2254920163074605758)
    V=coord(4204082146118949242,2652480512444992541)
    assert U==(142013899685662,59189945982823) and V==(167052079085105,69625603967299)
    def f(x):return x/(1+x)
    upper=U[0]*F('4.60e-15')+U[1]*F('2.1e-16')+F('5e-15')
    lower=V[0]*f(F('4.50e-15'))
    fail=U[0]*f(F('4.50e-15'))+U[1]*f(F('1.70e-15'))
    assert upper<F('0.665694')<F(2,3) and lower>F('0.751734')>F(3,4)
    assert fail>F('0.739685')>F(17,24)
    print('At k=11, log upper product at U below',fmt(upper),'log lower product at V above',fmt(lower))
    print('For admissible k<=10, log upper product at U above',fmt(fail))
    print('All arithmetic checks passed. See the support and order argument in the supplement.')
if __name__=='__main__':main()
