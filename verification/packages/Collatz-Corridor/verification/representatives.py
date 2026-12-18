"""Recompute all minima by shortcut moves on small positive integers.
Uses no input data and no a priori displacement bound.
"""
from fractions import Fraction
from functools import lru_cache

s = (0, 0, 4)
r, v = Fraction(3**306, 2**485), Fraction(3**665, 2**1054)

def verify(test, *where):
    if not test:
        raise ArithmeticError(where)

def bands(n, low, high):
    # Scan rational endpoints. At most two neighbours can be borderline
    # since successive multipliers are in ratio three.
    out = []
    u = 0
    for t in range(n+1):
        while low*3**u < 2**t:
            u += 1
        verify(u == 0 or high*3**(u-1) <= 2**t, t)
        w = u
        while high*3**(w+1) <= 32*2**t:
            w += 1
        verify(low*3**(w+1) >= 32*2**t and 2 <= w-u <= 3, t)
        if low == 1:   # initial phase
            verify(low*3**(w+1) > 32*2**t)
        out.append(tuple(range(u, w)))
    return out

A = bands(485, 1/r, v/r)
B = bands(1054, Fraction(1), 1/r)
T = A[:480] + [(304,305)]
BA = B + [tuple(i+665 for i in row) for row in A[1:]]
peak, home = (305,304,20), (306,306,4)

def H(i, j, R, X):
    return 3**max(j-i,0)*R - 3**max(i-j,0)*X

def step(y):
    return y//2 if y%2 == 0 else (3*y+1)//2

def options(y, reverse):
    if reverse:
        yield 0, 2*y
        if y%3 == 2:
            yield 1, (2*y-1)//3
    else:
        yield y%2, step(y)

@lru_cache(None)
def choices(d, h, reverse):
    # All pairs on this line differ by an integer multiple of (f,g).
    f, g = 3**max(-d,0), 3**max(d,0)
    R = h+1 if f == 1 else h+f
    X = (g*R-h)//f
    verify(H(0,d,R,X)==h and R>0 and X>0)
    moves = set()
    for z in range(3 if reverse else 2):
        for a,U in options(R+f*z, reverse):
            for b,V in options(X+g*z, reverse):
                i,j = (-a,-b) if reverse else (a,b)
                w = H(i,d+j,U,V)
                if w>0 and (i==d+j or w%3):
                    moves.add((i,j,w))
    return sorted(moves)

def scan(masks, start, reverse=False):
    # Each entry stores (minimum peak, number of paths without a cutoff).
    table = {start:(start[2],1)}
    for band in (masks[-2::-1] if reverse else masks[1:]):
        new = {}
        for (i,j,h),(cost,n) in table.items():
            for a,b,w in choices(j-i,h,reverse):
                if i+a in band and j+b in band:
                    y = (i+a,j+b,w)
                    old, count = new.get(y,(max(cost,w),0))
                    new[y] = (min(old,max(cost,w)),count+n)
        table = new
    return table

def shift(rows, k):
    return {(i-k,j-k,h):val for (i,j,h),val in rows.items()}

def compare(left,right,floor):
    verify(left.keys() <= right.keys())
    extra = [(y,left[y][0],right[y][0]) for y in left if right[y][0]>left[y][0]]
    verify(all(new<=floor for y,old,new in extra))
    print('Rows',len(left),'in',len(right),'higher costs',len(extra),
          'largest new cost among increases',max((e[2] for e in extra),default=0))

def audit():
    verify(BA[485]==(307,308) and B[0]==(0,1,2))
    verify(all(tuple(k+306 for k in B[t])==BA[t+485] for t in range(1,1055)))
    print('All 1054 shifted entrance bands agree from step one')
    f = shift(scan(B,s),665)
    g = shift(scan(BA,s),971)
    u = scan(T,peak,True)
    w = scan(A,home,True)
    compare(f,g,0)
    compare(u,w,25)
    verify(tuple(map(len,[f,g,u,w]))==(689,960,575,705))
    verify(f[s][0]==w[s][0]==u[s][0]==31)
    print('Minimax for B loop, A loop, T from s',f[s][0],w[s][0],u[s][0])
    short = scan(T[407:],peak,True)
    ret = scan(A[407:],home,True)
    compare(short,ret,25)
    verify((len(short),len(ret))==(39,49))
    key = max(short,key=lambda y:short[y][1])
    print('Largest T suffix count',short[key][1],'at',key)
    verify(short[key][1] == 4090940 < 2**22)
    for t in range(408,481):
        x = scan(T[t:],peak,True)
        z = scan(A[t:],home,True)
        verify(x.keys()-z.keys(), t)
        if t==408:
            y = (259,258,4)
            verify(x[y][0]==20 and y not in z)
    print('No later common cut gives inclusion of the full reverse supports')
    for n,m in [(84,53),(569,359),(1054,665)]:
        test = scan(B[:n-5]+[(m-2,m-1)],(m-1,m-2,20),True)
        verify(test[s][0]==31)
        print('Early record',n,'peak prefix least cost',test[s][0])
    print('Short table with absolute counts at step 407')
    print('i j H  T_min A_min T_count')
    for y,(c,count) in sorted(short.items()):
        print(*y,' ',c,ret[y][0],count)

if __name__ == '__main__':
    audit()
