"""Independent cap comparison. Python 3.9+, standard library, no input data."""
from fractions import Fraction as F
from functools import lru_cache
from decimal import Decimal,localcontext

def require(condition):
    if not condition:
        raise ArithmeticError("certificate failure")

def bands(length,count,left,right):
    # Examine the count at the midpoint. Test its allowed interval and
    # the adjacent excluded levels at the two endpoints independently.
    mid=(left+right)/2
    out=[]
    lo=0
    for step in range(length+1):
        while mid*3**lo < 2**step:
            lo+=1
        hi=lo
        while mid*3**(hi+2) <= 32*2**step:
            hi+=1
        require(1<=hi-lo<=2)
        require(left*3**lo>=2**step and right*3**(hi+1)<=32*2**step)
        require(lo==0 or right*3**(lo-1)<=2**step)
        require(left*3**(hi+2)>=32*2**step)
        if left==1:
            require(3**(hi+2)>32*2**step)
        out.append((lo,hi-lo+1))
    require(out[0]==(0,3) and out[-1]==(count,3))
    return out

def letters():
    c=F(2**485,3**306)
    A=bands(485,306,c,F(3**359,2**569))
    B=bands(1054,665,F(1),c)
    T=A[:480]+[(304,2)]
    def steps(word):
        return [(w,v,b-a) for (a,w),(b,v) in zip(word,word[1:])]
    return [steps(x) for x in [A,B,T]]

def compute(D):
    # State (i,j,Z). The two offsets i and j are relative to the smaller
    # allowed count mu, Z = 3^(2-i) R - 3^(2-j) X = 3^(2-max(i,j)) H.
    A,B,T=letters()
    power=(9,3,1)
    states=[(i,j,h*power[max(i,j)]) for i in range(3) for j in range(3)
            for h in range(1,D+1) if i==j or h%3]
    index={s:k for k,s in enumerate(states)}
    n=len(states)
    s=index[0,0,36]
    peak=index[1,0,60]

    @lru_cache(None)
    def edges(w,v,inc):
        require(inc in (0,1))
        result=[]
        for i,j,Z in states:
            possible=[]
            if max(i,j)<w:
                for a in (0,1):
                    for b in (0,1):
                        u,t=i+a-inc,j+b-inc
                        if 0<=u<v and 0<=t<v:
                            z=3**inc*Z+a*power[u]-b*power[t]
                            if z%2==0 and (u,t,z//2) in index:
                                possible.append(index[u,t,z//2])
            require(len(possible)<=2)
            result.append(tuple((possible+[n,n])[:2]))
        return result

    def support(mask,live):
        for step in mask:
            rows=edges(*step)
            live={y for x in live for y in rows[x] if y!=n}
        return live

    # Compute a forward-closed envelope by expanding from s, with A and
    # B separately. It may be larger than the actual schedule needs.
    R={s}
    while True:
        W=R|support(A,R)|support(B,R)
        if W==R:break
        R=W

    # One vector update per row and time. Index n is the zero entry.
    def transfer(mask,vec):
        for step in reversed(mask):
            vec=[vec[x]+vec[y] for x,y in edges(*step)]+[0]
        return vec

    def unit(i):
        y=[0]*(n+1)
        y[i]=1
        return y

    def repeat(vec):
        for _ in range(23):
            vec=transfer(B,vec)
        return vec

    z=repeat(unit(s))
    require(z[s]>0)
    def extrema(v):
        require(all(bool(z[k])==bool(v[k]) for k in R))
        pos=[k for k in R if z[k]]
        l=u=pos[0]
        for i in pos:
            if v[i]*z[l] < v[l]*z[i]: l=i
            if v[i]*z[u] > v[u]*z[i]: u=i
        return ((v[l],z[l]),(v[u],z[u]))

    print("D",D,"forward envelope",len(R),"positive",sum(z[k]>0 for k in R),flush=True)
    B1=extrema(transfer(B,z))
    C=extrema(repeat(transfer(A,z)))
    H=extrema(repeat(transfer(T,unit(peak))))
    return B1,C,H,z[s]


def log_interval(a,b=1):
    # Enclose log2(a/b) with 190 fractional binary digits. Repeatedly
    # square the normalized argument with outward rounding. All compared
    # bits must be unambiguous, or terminate with a failed certificate.
    require(a>0 and b>0)
    if a<b:
        x,y=log_interval(b,a)
        return -y,-x
    e=a.bit_length()-b.bit_length()
    if b<<e>a:e-=1
    base=b<<e
    scale=1<<700
    lo,hi=a*scale//base,-(-a*scale//base)
    for _ in range(190):
        lo=lo*lo//scale
        hi=-(-hi*hi//scale)
        e*=2
        if lo>=2*scale:
            e+=1
            lo//=2
            hi=(hi+1)//2
        else:
            require(hi<2*scale)
    return F(e,1<<190),F(e+1,1<<190)

def show(x):
    with localcontext() as ctx:
        ctx.prec=32
        return str(Decimal(x.numerator)/Decimal(x.denominator))

def earlier():
    # Exact unrestricted prefix propagation to the three early peaks.
    # The 39 forced steps after the peak stay below H=21.
    for n,m in [(84,53),(569,359),(1054,665)]:
        tab={(0,0,36):4}
        mu=0
        power=(9,3,1)
        for t in range(1,n-4):
            lo=mu
            while 3**lo<1<<t:lo+=1
            hi=lo
            while 3**(hi+2)<=32<<t:hi+=1
            if t==n-5:lo,hi=m-2,m-1
            inc=lo-mu
            require(inc in (0,1))
            out={}
            for (i,j,Z),cost in tab.items():
                for a in (0,1):
                    b=(a+Z)%2
                    x,y=i+a-inc,j+b-inc
                    if min(x,y)<0 or max(x,y)>hi-lo:continue
                    w=3**inc*Z+a*power[x]-b*power[y]
                    h,rem=divmod(w,2*power[max(x,y)])
                    if rem or h<=0 or (x!=y and h%3==0):continue
                    key=x,y,w//2
                    out[key]=max(cost,h,out.get(key,0))
            mu,tab=lo,out
        peak=tab[1,0,60]
        print("Early record",n+34,"maximum H",peak)
        require(peak<=300)

def check(t300,t500):
    g,G=log_interval(3)
    require(665*g>1054)
    rho=[(485-306*v)/(665*v-1054) for v in (G,g)]
    require(23<rho[0]<rho[1]<24)
    # Each coefficient refers to a ratio of 500 and 300 counts.
    # For a lower bound take numerator min, denominator max. For the
    # upper bound reverse. Use precise disjoint caps in both directions.
    u=log_interval(t500[-1],t300[-1])
    error=F('7.26e-16')
    slopes=(F('2.63656481075596067e-19'),F('2.63656481075596068e-19'))
    for side in (0,1):
        vals=[]
        for f,e in zip(t500[:3],t300[:3]):
            x,y=f[side]
            z,w=e[1-side]
            vals.append(log_interval(x*w,y*z)[side])
        b,a,c=vals
        extremum=(min,max)[side]
        k=extremum((a+(r-23)*b)/(485+1054*r) for r in rho)
        j=u[side]+c-a-34*k+extremum(0,b-1054*k)
        require(-error < j < error and slopes[0]<k<slopes[1])
        print(("lower","upper")[side],"rounded slope",show(k),"offset",show(j))
    # Direct unimodular certificate without a record enumeration.
    M,m=3573963900593284477,2254920163074605758
    N,n=4204082146118949242,2652480512444992541
    require(m*(N-34)-n*(M-34)==1)
    require(0<n*g-(N-34)<n*G-(N-34)<m*g-(M-34))
    require(slopes[1]*M+error<1<slopes[0]*N-error)
    print("Last record above 1/2",M)
    print("First record below 1/2",N)

if __name__=='__main__':
    earlier()
    check(compute(300),compute(500))
