"""Check raw, locally compatible and realizable preterminal profiles.
Python >= 3.9. No external data. Keep assertions enabled.
"""
from functools import lru_cache
from itertools import product

s=(0,0,4)
peak=(305,304,20)
home=(306,306,4)
def masks(n):
    # A and B phase endpoints as exactly scaled ratios.
    lo,hi=(((2**485,3**306),(3**359,2**569)) if n==485 else
           ((1,1),(2**485,3**306)))
    out=[]
    k=0
    for t in range(n+1):
        while lo[0]*3**k < lo[1]<<t:
            k+=1
        u=k
        while hi[0]*3**(u+1) <= hi[1]<<(t+5):
            u+=1
        assert k==0 or hi[0]*3**(k-1)<=hi[1]<<t
        assert lo[0]*3**(u+1)>=lo[1]<<(t+5)
        out.append(range(k,u))
    return out
A,B=masks(485),masks(1054)
T=A[:480]+[(304,305)]

def unit(y):
    i,j,h=y
    return i==j or h%3!=0

@lru_cache(None)
def moves(d,h,rev):
    out=[]
    for a,b in product([0,1],repeat=2):
        if rev:
            e=d+a-b
            g,rm=divmod(2*h-3**max(d,0)*a+3**max(-d,0)*b,3**(a+max(d,0)-max(e,0)))
        else:
            e=d+b-a
            g,rm=divmod(3**(a+max(e,0)-max(d,0))*h + 3**max(e,0)*a-3**max(-e,0)*b,2)
        if not rm and g>0:
            out.append((-a,-b,g) if rev else (a,b,g))
    return out
def scan(M,ends,rev=True,units=True,cap=None):
    paths={y:y[-1] for y in ends if cap is None or y[-1]<=cap}
    for band in (M[-2::-1] if rev else M[1:]):
        new={}
        for (i,j,h),cost in paths.items():
            for a,b,g in moves(j-i,h,rev):
                if i+a not in band or j+b not in band: continue
                if cap is not None and g>cap: continue
                y=(i+a,j+b,g)
                if units and not unit(y):continue
                c=max(cost,g)
                if new.get(y,c+1)>c:new[y]=c
        paths=new
    return paths

def both(t,u=True,cap=None):
    return [scan(mask[t:],[end],True,u,cap) for mask,end in [(T,peak),(A,home)]]
def lifts(S,k):
    return {(i+k,j+k,h) for i,j,h in S}

def main():
    if not __debug__:raise RuntimeError('Assertions required')
    for lo in [0,407,445]:
        raw=both(lo,False)
        clean=both(lo)
        for m,n in zip(raw,clean):
            assert {y:v for y,v in m.items() if unit(y)}==n
        print(lo,'raw T,A',*[len(z) for z in raw],'local T,A',*[len(z) for z in clean])
        if lo==407:
            for x,y in zip(raw,clean):print('removed',sorted(x.keys()-y.keys()))
            for f,g in [raw,clean]:
                assert f.keys()<=g.keys()
                assert all(g[y]<=max(25,c) for y,c in f.items())
                print('cost increases',sum(g[y]>c for y,c in f.items()))
            q=scan(A[:408],[s],False)
            print('forward size, min, # at min',len(q),min(q.values()),sum(c==31 for c in q.values()))
            assert q==scan(A[:408],[s],False,False)
    f,g=both(445)
    E=set(scan(A[:446],{y for y,c in f.items() if y not in g or g[y]>c}))
    assert len(E)==58 and s not in E
    for mask,k in [(A,306),(B,665)]:
        assert set(scan(mask,lifts(E,k)))==E
        assert scan(mask,[s],False)[(k,k,4)]==31
    print('Verified 58-state invariant and A,B loops')
    for t,D in [(407,None),(445,None),(447,31)]:
        prefix=scan(A[:t+1],[s],False,True,D)
        f,g=both(t,True,D)
        for table in [f,g]:
            other=table.keys()-prefix.keys()
            prev=set(scan(A[:t+1],other,True,True,D))
            assert prev<=E
            print(t,'cap',D,'reachable',len(table.keys()&prefix.keys()),'excluded',len(other),'predecessor union',len(prev))
        assert all(y in g and g[y]<=f[y] for y in prefix.keys()&f.keys())
        print(t,'all reachable T rows can return without cost increase')
if __name__=='__main__':main()
