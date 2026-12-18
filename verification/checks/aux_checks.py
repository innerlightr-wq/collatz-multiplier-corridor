"""Three small independent checks: exact equality of the depth-23 extrema, the a priori
entropy ceiling from the single-path corridor count, and the unconstrained gap-four
first-meeting time."""
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path
from math import comb, log2
import sys
sys.set_int_max_str_digits(0)
getcontext().prec = 50

# --- 1. are the k = 23 row extrema equal as fractions? ---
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
for d in (300, 500):
    for line in (VER/f'hi{d}.txt').read_text().splitlines():
        f = line.split()
        if f[0] in 'BCT':
            lo, hi = F(int(f[1]), int(f[2])), F(int(f[3]), int(f[4]))
            print('D=%d %s  min==max ? %s   max/min-1 = %.3e' % (d, f[0], lo == hi, float(hi/lo-1)))

# --- 2. entropy ceiling: N_D(M) <= #{corridor words of length M} <= 2^{H(alpha) M} ---
alpha = Decimal(2).ln()/Decimal(3).ln()
H = -(alpha*(alpha.ln()/Decimal(2).ln()) + (1-alpha)*((1-alpha).ln()/Decimal(2).ln()))
print('\nalpha = log_3 2 =', str(alpha)[:22], '   H_2(alpha) =', str(H)[:22])
# direct sanity check of sum_{a >= alpha L} C(L,a) <= 2^{H L} for moderate L
for L in (50, 200, 1000):
    tot = sum(comb(L, a) for a in range(-(-int(alpha*L)//1), L+1))
    print('  L=%4d  log2(sum_{a>=ceil(alpha L)} C(L,a))/L = %.6f  <= H = %.6f'
          % (L, log2(tot)/L, float(H)))
    assert log2(tot)/L <= float(H) + 1e-9

# --- 3. unconstrained gap-four first meeting in the shortcut clock ---
def run(y, T):
    x, z, jy, jz = y, y-4, 0, 0
    for t in range(1, T+1):
        if x & 1: x = (3*x+1)//2; jy += 1
        else:     x //= 2
        if z & 1: z = (3*z+1)//2; jz += 1
        else:     z //= 2
        if x == z and jy == jz: return t
        if x == z: return None          # values merge with unequal counts: never counted
    return None
best = None
for y in range(5, 300000, 2):
    t = run(y, 80)
    if t and (best is None or t < best[0]): best = (t, y)
print('\nEarliest counted gap-four meeting with no corridor constraint:',
      'time', best[0], 'first witness Y =', best[1])
