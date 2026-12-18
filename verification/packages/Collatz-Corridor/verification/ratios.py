"""First-return ratios via the middle cut. Python standard library."""
from pathlib import Path
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
import sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
if not __debug__:raise RuntimeError("Turn assertions on")
root=Path(__file__).resolve().parent
def fmt(r):
    with localcontext() as c:
        c.prec=30
        return format(D(r.numerator)/D(r.denominator),'.13E')
def main():
    n={}; peaks={}
    for cap in [0,300,31]:
        for line in (root/f'loops{cap}.txt').read_text().splitlines():
            d,j,k,h,m=map(int,line.split())
            assert cap==d and m>0 and (d==0 or h<=d)
            n[d,j,k]=m
            peaks[d,j,k]=h
    # Two-letter words in the rotation have B counts 23+23, 23+24, 24+23.
    r=F(3**306,2**485);v=F(3**665,2**1054)
    assert r*v**23<1 and r*r*v**47>1
    for d in [300,31]:
        w={1:[],2:[]}
        for j,k in [(23,0),(24,0),(23,23),(23,24),(24,23)]:
            e=n[0,j,k]-n[d,j,k]
            if k:
                e-=n[0,j,0]*n[0,k,0]-n[d,j,0]*n[d,k,0]
            assert 0<e<n[0,j,k]
            t=F(e,n[d,j,k])
            w[1+int(k>0)].append(t)
            print('cap',d,'B counts',j,k,'maximum before cutoff',peaks[0,j,k],'first return over cap / all capped',fmt(t))
        for length in (1,2):
            print('w',d,length,fmt(max(w[length])))
    print('At the intermediate boundary of two runs the fraction returning to s is')
    for j,k in [(23,23),(23,24),(24,23)]:
        print(j,k,fmt(F(n[0,j,0]*n[0,k,0],n[0,j,k])))
if __name__=='__main__':main()
