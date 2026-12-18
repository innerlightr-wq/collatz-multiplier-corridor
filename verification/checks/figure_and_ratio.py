"""Independent recomputation of (a) the figure percentages from the enclosed extrema and
(b) the exact difference between the direct full-meeting cross-ratio and the starting-state
excess at depth 23."""
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path
import sys
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
getcontext().prec = 60
import pathlib as _pl
def _packages():
    """Locate the packages/ directory of the release, or the original kit."""
    here = _pl.Path(__file__).resolve().parent
    for cand in (here.parent/'packages', here.parent.parent/'incoming-kit', here.parent):
        if (cand/'Collatz-Corridor'/'verify.py').is_file():
            return cand
    raise SystemExit('cannot locate the three package directories')
KIT = _packages()
VER = KIT/'Collatz-Corridor'/'verification'
PH  = KIT/'Corridor-Phase-Checks'

def dec(f, places=None):
    return Decimal(f.numerator)/Decimal(f.denominator)

def ln(x):                      # x a Fraction > 0
    return dec(x).ln()

# ---------- 1. extrema -> G endpoints -> retained percentage ----------
def extrema(d):
    out = {}
    for line in (VER/f'hi{d}.txt').read_text().splitlines():
        parts = line.split()
        if parts[0] in 'BCT':
            a,b,c,e = map(int, parts[1:])
            out[parts[0]] = (F(a,b), F(c,e))           # (min, max)
        elif parts[0] == 's':
            out['s'] = int(parts[1])
    return out

E3, E5 = extrema(300), extrema(500)
# sigma = 0 -> lower comparison (min500/max300); sigma = 1 -> upper (max500/min300)
def onepl(letter, sigma):
    lo3, hi3 = E3[letter]; lo5, hi5 = E5[letter]
    scale = F(E5['s'], E3['s']) if letter == 'T' else 1
    return scale*(hi5 if sigma else lo5)/(lo3 if sigma else hi3)

X = [onepl('C',0), onepl('C',1)]
Y = [onepl('B',0), onepl('B',1)]
W = [onepl('T',0), onepl('T',1)]
print('x interval  ', *[ '%.24E'%(dec(t-1)) for t in X])
print('y interval  ', *[ '%.24E'%(dec(t-1)) for t in Y])
print('w interval  ', *[ '%.24E'%(dec(t-1)) for t in W])
assert F('4.50e-15') < X[0]-1 <= X[1]-1 < F('4.60e-15')
assert 0 < Y[0]-1 <= Y[1]-1 < F('2e-16')
assert 0 < W[0]-1 <= W[1]-1 < F('5e-15')
print('Section 5 coarse bounds 4.50/4.60e-15, 2e-16, 5e-15 all verified by cross multiplication')

lnX = [ln(X[0]), ln(X[1])]; lnY = [ln(Y[0]), ln(Y[1])]; lnW = [ln(W[0]), ln(W[1])]

def coords(n, m):
    p = 665*n - 1054*m; q = 485*m - 306*n
    assert 485*p+1054*q == n and 306*p+665*q == m
    return p, q

RECORDS = [(423372672964960618,267118416222671843),(1053490918490625383,664678765593058626),
 (1683609164016290148,1062239114963445409),(2313727409541954913,1459799464333832192),
 (2943845655067619678,1857359813704218975),(3573963900593284443,2254920163074605758),
 (4204082146118949208,2652480512444992541),(4834200391644613973,3050040861815379324),
 (5464318637170278738,3447601211185766107),(6094436882695943503,3845161560556152890),
 (6724555128221608268,4242721909926539673)]

print('\n        M            M/1e18   retained%% lower  upper   figure.log')
fig = {}
for line in (VER/'figure.log').read_text().splitlines():
    f = line.split()
    if len(f) == 3 and f[0].isdigit(): fig[int(f[0])] = (f[1], f[2])
rows = []
for n, m in RECORDS:
    p, q = coords(n, m); j = q - 23*p
    G = [(p-1)*lnX[i] + j*lnY[i] + lnW[i] for i in (0,1)]
    share = [(-G[1]).exp()*100, (-G[0]).exp()*100]        # G larger -> share smaller
    M = n + 34
    r = ['%.4f'%s for s in share]
    rows.append((M, r, G))
    assert r[0][:7] == r[1][:7], (M, r)
    print('%19d  %8.6f  %s %s   %s' % (M, M/1e18, r[0], r[1], fig[M][1]))
    assert fig[M][1] == r[0].rstrip('0').rstrip('.') or abs(float(fig[M][1])-share[0])<1e-3
    assert fig[M][0] == '%.6f' % (M/1e18)
print('All eleven figure points reproduced from the enclosed extrema alone.')
GU = rows[5][2]; GV = rows[6][2]
print('G(U) endpoints %.14f %.14f ; G(V) endpoints %.14f %.14f'
      % (GU[0], GU[1], GV[0], GV[1]))
assert GU[1] < Decimal(2)/3 < Decimal(2).ln() < Decimal(3)/4 < GV[0]
print('G(U) < 2/3 < ln2 < 3/4 < G(V) confirmed with the k=23 extrema')
print('Shares: U = %.4f%% (above half), V = %.4f%% (below half)' %
      (float((-GU[1]).exp()*100), float((-GV[0]).exp()*100)))

# ---------- 2. exact cross-ratio versus starting-state excess ----------
clock = {}
for line in (PH/'clock.txt').read_text().splitlines():
    Mv, d, N = map(int, line.split()); clock[d, Mv] = N
Q = {d: F(clock[d,50542], clock[d,25815]) for d in (300,500)}
dQ = Q[500]/Q[300] - 1
raw = {}
for line in (PH/'phase.txt').read_text().splitlines()[1:]:
    rule, d, part, k, t, mu, c = line.split()
    raw[rule, int(d), part, int(k)] = int(c)
a = {d: F(raw['local',d,'n',23], raw['local',d,'d',23]) for d in (300,500)}
da = a[500]/a[300] - 1
diff = dQ - da
print('\nDirect cross-ratio  Delta Q = %.17e' % float(dQ))
print('Depth-23 excess     Delta a = %.17e' % float(da))
print('Equal as fractions? ', dQ == da)
print('Exact difference    = %.6e   (num/den sizes %d/%d digits)'
      % (float(diff), len(str(abs(diff.numerator))), len(str(diff.denominator))))
assert dQ != da and abs(diff) < F(1,10**40)
print('Nonzero, and below 1e-40 as the draft states.')
