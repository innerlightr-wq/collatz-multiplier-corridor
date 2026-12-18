"""Optional strengthening of the 73-step replacement, using only reachable prefixes.
Each of two obstructions is also replayed at an actual 25,815-step optimum.
"""
from representatives import A,B,T,s,peak,home,choices,scan,verify
from make_witnesses import reverse,pair
from replay import walk
from pathlib import Path
import hashlib

def pre(masks,targets,D=None):
    cur=set(targets)
    for band in masks[-2::-1]:
        nxt=set()
        for i,j,h in cur:
            for a,b,g in choices(j-i,h,True):
                if i+a in band and j+b in band and (D is None or g<=D):
                    nxt.add((i+a,j+b,g))
        cur=nxt
    return cur

def plus(states,k):
    return {(i+k,j+k,h) for i,j,h in states}

def excluded(t,D=None):
    f=scan(T[t:],peak,True)
    g=scan(A[t:],home,True)
    # In the unrestricted comparison even a difference in cost matters.
    bad={y for y,(c,_) in f.items() if (D is None or c<=D) and
        (y not in g or g[y][0]>(c if D is None else D))}
    e=pre(A[:t+1],bad,D)
    verify(len(e)==58 and s not in e)
    for masks,j in [(A,306),(B,665)]:
        verify(pre(masks,plus(e,j),D)==e)
    print('At',t,'cap',D if D else 'all','T support',len(f),'bad',len(bad),
          'inverse invariant',len(e),'excludes s')
    return e

def oddword(R,L):
    out=0
    for t in range(L):
        a=R%2
        out+=a<<t
        R=(3**a*R+a)//2
    return out

def actual(t,y,D):
    f=scan(T[t:],peak,True)
    g=scan(A[t:],home,True)
    verify(y in f and y not in g)
    prefix=scan(A[:t+1],s)
    verify(prefix[y][0]==D and f[y][0]<=D)
    print('Obstruction',t,y,'prefix cost',prefix[y][0],'suffix cost',f[y][0],'no A return')
    # The first upper record beyond 1054 has run B^24 A with T in place of A.
    # The 24 fixed B returns are encoded using the R parity word in pairs.tsv.
    first=(Path(__file__).parent/'pairs.tsv').read_text().splitlines()[1].split()
    verify(first[0]=='B')
    bits=oddword(int(first[6],16),1054)
    full=sum(bits<<(1054*k) for k in range(24))
    L=1054*24
    full+=reverse(A[:t+1],y,D)[s][1]<<L
    full+=reverse(T[t:],peak,D)[y][1]<<(L+t)
    full+=int(('01001'+'011'*9+'0011100')[::-1],2)<<(L+480)
    M=L+480+39
    verify(M==25815)
    R,X=pair(s,full,M)
    # Direct replay at the exact threshold K = (32/3) * 3^16266 / 2^25781.
    # Up to the peak use 32/3, at and beyond the peak use its exact ratio.
    J=24*665
    hmax=0
    pr=px=1
    prev_i=prev_j=0
    for k,(i,j,h) in enumerate(walk(R,X,0,0,M)):
        if i>prev_i: pr*=3
        if j>prev_j: px*=3
        prev_i,prev_j=i,j
        hmax=max(h,hmax)
        verify(min(pr,px)>=1<<k)
        if k<L+480:
            verify(3*max(pr,px)<=32<<k)
        else:
            if k==L+480:
                numerator=pr
                verify((i-J,j-J,h)==peak)
            verify(max(pr,px)<=numerator<<(k-L-480))
        if k==L+t:
            verify((i-J,j-J,h)==y)
        verify(h>0 if k<M else (h==0 and i==j))
    verify(hmax==D)
    print('Integer replay',M,'steps, max H',hmax,'SHA256 of lowercase R hex, no prefix or newline')
    print(hashlib.sha256(format(R,'x').encode()).hexdigest())
    return R

def main():
    e=excluded(445)
    verify(excluded(447,31)==e)
    f=scan(T,peak,True)
    g=scan(A,home,True)
    increases={y for y in f if f[y][0]<g[y][0]}
    verify(len(increases)==55 and increases<=e)
    print('All 55 increased entrance costs excluded. Remaining invariant states',sorted(e-increases))
    print('E in boundary coordinates')
    for i,j in sorted({(i,j) for i,j,h in e}):
        print(i,j,sorted(h for a,b,h in e if (i,j)==(a,b)))
    actual(446,(283,282,17),32)
    actual(448,(284,283,14),31)

if __name__=='__main__':
    main()
