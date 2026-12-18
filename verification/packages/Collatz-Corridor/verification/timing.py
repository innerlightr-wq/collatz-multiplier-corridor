"""Self-contained timing lower bound and forced 39-step ending.
Run python3 -B timing.py. Standard library, exact arithmetic, no data files.
Use --rows to print the complete 50-row interval certificate as well.
"""
from fractions import Fraction as F
from itertools import product
from collections import deque
import sys

K0 = F(32, 3)
K = F(11)  # strict upper relaxation
types = {(-1, 20), (-1, 29)}

def check(ok, *details):
    if not ok:
        raise ArithmeticError(details or "failed check")

def pos(d):
    return max(d, 0)

def predecessors(d, H, interval):
    # At any positive time P=max(C_R,C_X) satisfies 3^|d| < P < 11.
    lo, hi = interval
    for a, b in product((0, 1), repeat=2):
        e = d + a - b
        k = a + pos(d) - pos(e)
        check(k in (0, 1))
        G, rem = divmod(2*H - a*3**pos(d) + b*3**pos(-d), 3**k)
        if rem or G <= 0 or (e != 0 and G % 3 == 0):
            continue
        low = max(F(3**abs(e)), 2*lo/3**k)
        high = min(K, 2*hi/3**k)
        if low >= high:
            continue
        # The larger multiplier must have come from an odd input above 11/2.
        # w is the displacement in the order of decreasing cumulative counts.
        w = G if e < 0 else -G
        if ((e == 0 and G % 3 != 0)
            or (e != 0 and w % 3 != 2)
            or (abs(e) == 2 and (2*w-1) % 9 == 0)):
            high = min(high, K/2)
        # Test the hypothesis of no type-20 or type-29 crossing above K0.
        if (e, G) in types:
            high = min(high, K0)
        if low < high:
            yield (e, G), (low, high)

def backward():
    rows = {(0, 0): (F(1), K)}
    todo = deque([(0, 0)])
    while todo:
        d, H = todo.popleft()
        for key, (lo, hi) in predecessors(d, H, rows[d,H]):
            if key in rows:
                l, u = rows[key]
                lo, hi = min(lo,l), max(hi,u)
                if (lo, hi) == (l, u):
                    continue
            rows[key] = (lo, hi)
            todo.append(key)
    # Check every interval inclusion directly after construction.
    edges = 0
    time_one = []
    for (d, H), (lo, hi) in rows.items():
        check(3**abs(d) <= lo < hi <= K, d,H,lo,hi)
        if d == 0 and H and H % 3 == 0:
            time_one.append(lo)
        for key, (x,y) in predecessors(d,H,(lo,hi)):
            l,u = rows[key]
            check(l <= x < y <= u, key, x, y)
            edges += 1
    check(len(rows) == 50 and rows[0,0] == (1, K))
    check(len(time_one) == 7 and min(time_one) == 2 > F(3,2))
    print("Closed rows",len(rows),"contained transitions",edges)
    print("Candidate time-one rows",len(time_one),"smallest lower endpoint",min(time_one))
    return rows

def forward():
    # The input peak coefficient p is in (32/3,11).
    # Keep the origin height to distinguish types. j is the extra R odd count.
    live = {(H,d,H,0): 1 for d,H in types}
    total = largest = 0
    for t in range(1, 40):
        nxt = {}
        for (origin,d,H,j), count in live.items():
            for a in (0,1):
                b = (a+H) % 2
                e, i = d+b-a, j+a
                # The two coefficients are p*3^i/2^t and p*3^(i+e)/2^t.
                # Shift the smaller exponent by one since i+e can be -1.
                check(min(i,i+e) >= -1)
                if 11 * 3**(min(i,i+e)+1) <= 3 * 2**t:
                    continue
                if 32 * 3**max(i,i+e) >= 33 * 2**t:
                    continue
                G, rem = divmod(3**(a+pos(e)-pos(d))*H
                                + a*3**pos(e) - b*3**pos(-e), 2)
                check(not rem)
                key = (origin,e,G,i)
                nxt[key] = nxt.get(key,0) + count
        hits = {(g,j): v for (g,d,H,j),v in nxt.items() if d == H == 0}
        check(hits == ({} if t < 39 else {(20,23):1}), t,hits)
        live = nxt
        total += len(nxt)
        largest = max(largest,len(nxt))
    print("States over 39 layers",total,"largest layer",largest)
    print("No contact before 39. One hit from type 20 with 23 and 24 extra odd inputs.")

def replay():
    rword = "01001" + "011"*9 + "0011100"
    xword = "01010" + "110"*9 + "1001101"
    check(len(rword) == len(xword) == 39)
    d,H = -1,20
    c,x = F(1), F(1,3)
    low, high, peak = x,c,H
    for t,(a,b) in enumerate(zip(map(int,rword),map(int,xword)),1):
        check(b == (a+H)%2)
        e = d+b-a
        H,rem = divmod(3**(a+pos(e)-pos(d))*H + a*3**pos(e) - b*3**pos(-e),2)
        check(not rem)
        d = e
        c *= F(3**a,2)
        x *= F(3**b,2)
        low,high,peak = min(low,c,x),max(high,c,x),max(peak,H)
        check(H > 0 and (not d or H%3) if t < 39 else H == d == 0)
    check((low,high,peak)==(F(3,32),1,20))
    print("Forced R word",rword)
    print("Forced X word",xword)
    print("Relative coefficient range",low,high,"maximum H",peak)

if __name__ == "__main__":
    table = backward()
    forward()
    replay()
    if "--rows" in sys.argv[1:]:
        for (d,H),(lo,hi) in sorted(table.items()):
            print(d,H,lo,hi)
