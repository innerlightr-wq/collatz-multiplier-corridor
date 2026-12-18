"""Half-count test with rational operations only. Uses hi300.txt and hi500.txt.
Run from any directory with Python 3.9 or later.
"""
import sys
from fractions import Fraction as F
from pathlib import Path
from decimal import Decimal, localcontext
if hasattr(sys,'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

def require(ok):
    if not ok:
        raise ArithmeticError("certificate failed")

def extrema(D):
    path=Path(__file__).with_name('hi%d.txt'%D)
    lines=path.read_text().splitlines()
    require(len(lines)==5 and lines[0].split()[:3]==[str(D),'23','23'])
    out={}
    for label,row in zip('BCT',lines[1:4]):
        k,*nums=row.split()
        require(k==label)
        a,b,c,d=map(int,nums)
        require(0<F(a,b)<=F(c,d))
        out[k]=(F(a,b),F(c,d))
    k,v=lines[4].split()
    require(k=='s' and int(v)>0)
    out['T']=tuple(x*int(v) for x in out['T'])
    return out

def log_bounds(n):
    # Exact atanh expansion for ln(n). Tail uses a geometric majorant.
    t=F(n-1,n+1)
    lo=2*sum(t**k/k for k in range(1,201,2))
    return lo,lo+2*t**201/(201*(1-t*t))

def decimal(x):
    with localcontext() as c:
        c.prec=16
        return str(Decimal(x.numerator)/Decimal(x.denominator))

def verify():
    low,high=extrema(300),extrema(500)
    for side in (0,1):
        x,y,z=[high[k][side]/low[k][1-side]-1 for k in 'CBT']
        require(F('4.50e-15')<x<F('4.60e-15'))
        require(0<y<F('2e-16') and 0<z<F('5e-15'))
        print(('lower','upper')[side],*(decimal(q) for q in (x,y,z)))
    U=(3573963900593284477-34,2254920163074605758)
    V=(4204082146118949242-34,2652480512444992541)
    l,L=log_bounds(2)
    g,G=log_bounds(3)
    require(F(2,3)<l<L<F(3,4))
    n,m=U
    a,b=V
    require(n<a and m<b and m*a-n*b==1)
    require(0<b*g-a*L<b*G-a*l<m*g-n*L)
    # These vectors also give a much smaller error than the record at 1054.
    require(m*G-n*l<665*g-1054*L)
    for (n,m),(P,J) in zip([U,V],[(142013899685663,59189945982823),
                                  (167052079085106,69625603967299)]):
        p=665*n-1054*m
        q=485*m-306*n
        require((p,q-23*p)==(P,J))
        print('M',n+34,'p',p,'q-23p',q-23*p)
    upper=142013899685662*F('4.60e-15')+59189945982823*F('2e-16')+F('5e-15')
    lower=167052079085105*F('4.50e-15')/(1+F('4.50e-15'))
    require(upper<F(2,3)<F(3,4)<lower)
    print('Natural log ratio at earlier records less than',decimal(upper))
    print('Natural log ratio at later records greater than 0.75173')
    require(lower>F('0.75173'))
    print('First half crossing at M =',V[0]+34)

if __name__=='__main__':
    verify()
