"""Check the 32-run excursion exactly. Standard library, Python 3.9+.
Run without -O. The larger initial parity stream is stored in long-loop.txt.
The proof interprets this as a formal return in the phase schedule.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F

def masks(n,l,u):
    i=0
    m=[]
    for t in range(n+1):
        while l*3**i<1<<t:i+=1
        j=i
        while u*3**(j+1)<=32<<t:j+=1
        assert i<j
        m.append(range(i,j))
    return m
r=F(3**306,2**485)
v=F(3**665,2**1054)
A=masks(485,1/r,v/r)
B=masks(1054,F(1),1/r)
def check(P,fn):
    seq=Path(fn).read_text().strip()
    assert set(seq)<={'0','1'}
    assert 3**(306+23*665) < 2**(485+23*1054)
    assert 3**(306+24*665) > 2**(485+24*1054)
    print('First word sha256 ASCII without newline',sha256(seq.encode()).hexdigest())
    q=0
    rho=[]
    # compare each r^p v^q with 1 exactly, using only integer powers
    for p in range(1,P+1):
        y=q
        q+=23
        if 3**(p*306+q*665)<1<<(p*485+q*1054):q+=1
        assert 3**(p*306+q*665)>1<<(p*485+q*1054)
        assert 3**(p*306+(q-1)*665)<1<<(p*485+(q-1)*1054)
        rho.append(q-y)
    assert len(seq)==485*P+1054*q
    assert (P,q,len(seq)) == (32,750,806020)
    z=(0,0,4); t=0; peak=0; when=0
    for n in rho:
        for block in [B]*n+[A]:
            i,j,h=z
            for band in block[1:]:
                a=int(seq[t]);b=(a+h)%2
                d=j-i
                i+=a;j+=b
                e=j-i
                assert i in band and j in band
                h,rem=divmod(3**(a+max(e,0)-max(d,0))*h+3**max(e,0)*a-3**max(-e,0)*b,2)
                assert not rem and h>0 and (not e or h%3)
                t+=1
                if peak<h:peak=h;when=t
            z=i-block[-1][0],j-block[-1][0],h
        if len(seq)>t:assert z!=(0,0,4)
    assert z==(0,0,4)
    assert (peak,when)==(107084,403406)
    print(P,q,len(seq),rho)
    print('First-return at run boundaries. Peak',peak,'at',when)
    return peak
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run Python without -O')
    if check(32,Path(__file__).with_name('long-loop.txt'))!=107084: raise ArithmeticError('changed peak')
