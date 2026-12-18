"""Integer interval certificates for capped returns and finite comparisons.
No floating-point value is used in an assertion. Python 3.9 or later.
"""
from fractions import Fraction as Q
from decimal import Decimal as D,localcontext
from pathlib import Path
import sys
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
if not __debug__:raise RuntimeError('Use python without -O')
root=Path(__file__).resolve().parent
P=1<<384
assert 18*P < 8*281*3**281

def ceildiv(a,b):
    return -((-a)//b)

def small(y):
    # ln y, 1 <= y <= 2. Atanh series through degree 279.
    # Use interval multiplication by z twice to advance each odd power.
    # The omitted tail is <= 18/(8*281*3^281) < 1/P.
    assert 1<=y<=2
    z=(y-1)/(y+1)
    a,b=z.numerator,z.denominator
    zl,zh=P*a//b,ceildiv(P*a,b)
    x,X=zl,zh
    m=M=0
    for j in range(1,280,2):
        m+=2*x//j
        M+=ceildiv(2*X,j)
        for _ in range(2):
            x=x*zl//P
            X=ceildiv(X*zh,P)
    return Q(m,P),Q(M+1,P)

l2,u2=small(Q(2))
def lg(x):
    x=Q(x)
    assert x>0
    k=x.numerator.bit_length()-x.denominator.bit_length()
    if x<Q(2)**k:k-=1
    a,b=small(x/Q(2)**k)
    return k+a/u2,k+b/l2

def show(x,fmt='.30E'):
    with localcontext() as ctx:
        ctx.prec=65
        return format(D(x.numerator)/D(x.denominator),fmt)

def read(D):
    ls=(root/f'hi{D}.txt').read_text().splitlines()
    d,k,j,live,reach=map(int,ls[0].split())
    assert d==D and j==k==23 and live<=reach
    table={}
    for name,line in zip(['B','C','T'],ls[1:4]):
        label,*q=line.split()
        a,b,c,e=map(int,q)
        assert name==label and Q(c,e)>=Q(a,b)>0
        table[name]=(lg(Q(a,b))[0],lg(Q(c,e))[1])
    table['s']=lg(int(ls[4].split()[1]))
    print('D',D,'reachable',reach,'positive weight',live)
    return table

# Use exact log bounds. In particular log base 2 of v and 1/r
# are simple integer linear combinations of 1 and log base 2 of 3.
g,G=lg(3)
rho=((485-306*G)/(665*G-1054),(485-306*g)/(665*g-1054))
assert 23<rho[0]<=rho[1]<24
def rate(b,c,x):
    return (c+(x-23)*b)/(485+1054*x)
def envelope(w,side):
    b,c,t,s=[w[k][side] for k in ['B','C','T','s']]
    # For fixed n, p and q: b(q-23p)+c(p-1)+t+s.
    # With theta=q-p*rho this is rate*M + (t+s-c-34 rate)
    #                                      + theta*(b-1054 rate).
    extremum=max if side else min
    h=extremum(rate(b,c,x) for x in rho)
    return h,t+s-c-34*h,b-1054*h

def change(high,low,side):
    dif={k:tuple(high[k][i]-low[k][1-i] for i in [0,1]) for k in high}
    h,z,r=envelope(dif,side)
    return h,z+(max(0,r) if side else min(0,r))

def records(target):
    # Remaining errors for the two Farey neighbours have opposite signs.
    L=(1,0);U=(1,1)
    out=[U]
    while U[0]+34<target:
        n,m=L[0]+U[0],L[1]+U[1]
        if m*g>n:
            U=n,m
            out.append(U)
        else:
            assert m*G<n
            L=n,m
    return out

def main():
    w={d:read(d) for d in [300,500,700]}
    for d,tab in w.items():
        h,H=(envelope(tab,i)[0] for i in (0,1))
        assert H>=h and H-h<Q(1,10**41)
        print(d,'h in rounded display',show(h,'.48f'),show(H,'.48f'))
    lines=(root/'terminal.log').read_text().splitlines()
    assert len(lines)==12
    for header,count in zip(lines[::2],lines[1::2]):
        meta=header.split()
        d,M=int(meta[7]),int(meta[1])
        p,q={25815:(1,24),50542:(2,47)}[M]
        val=lg(int(count.split()[1]))
        for i in range(2):
            col=w[d]
            b,c,t,s=[col[k][i] for k in ['B','C','T','s']]
            bound=b*(q-23*p)+c*(p-1)+t+s
            assert (bound<=val[0]) if i==0 else (bound>=val[1])
        print('Entire terminal count passes envelope',M,d)
    for big,small,lo,hi,err,stop in [
        (500,300,'2.63656481075596067e-19','2.63656481075596068e-19','7.26e-16',10**19),
        (700,500,'6.5697e-41','6.5704e-41','3.55e-37',10**41)]:
        h,a=change(w[big],w[small],0)
        H,b=change(w[big],w[small],1)
        assert Q(lo)<h<=H<Q(hi) and -Q(err)<a<=b<Q(err)
        print('Difference',big,small,'strict slope bounds',lo,hi,'absolute intercept allowance',err)
        print('Computed lower and upper slopes',show(h),show(H))
        print('Intercept bounds',show(a),show(b))
        seen=[]
        for n,m in records(stop):
            if n<=1054: continue
            M=n+34
            p=665*n-1054*m
            q=485*m-306*n
            assert p>0 and 485*p+1054*q==n and 306*p+665*q==m
            assert p*rho[1]<q and p*rho[0]>q-1
            if Q(hi)*M+Q(err)<1:
                assert not seen or seen[-1][0]=='below'
                seen.append(('below',M,m))
            else:
                assert Q(lo)*M-Q(err)>1
                seen.append(('above',M,m))
        i=next(i for i,x in enumerate(seen) if x[0]=='above')
        assert i>0 and seen[-1][0]=='above'
        # A direct two-neighbour certificate of adjacency.
        _,M1,m1=seen[i-1]
        _,M2,m2=seen[i]
        n1,n2=M1-34,M2-34
        assert n2>n1 and m2>m1 and m1*n2-n1*m2==1
        assert 0<m2*g-n2<=m2*G-n2<m1*g-n1
        assert (m2-m1)*G<n2-n1
        for side,M,m in seen[i-1:i+1]:
            print('bracket',side,'M',M,'m',m,'bits',show(h*M+a,'.14f'),show(H*M+b,'.14f'))
    print('All rational interval tests passed')

if __name__=='__main__':main()
