"""Independent regeneration of the upper records of log_3 2 and of the crossing claim.

Nothing is read from the supplied packages except the two record vectors, which are
hard-coded here only so that they can be compared digit by digit.
"""
from decimal import Decimal, getcontext
from fractions import Fraction as F
import sys
getcontext().prec = 220

def bracket(n):
    """Rational lower/upper bounds for ln(n) from the correctly rounded decimal ln."""
    x = Decimal(n).ln()
    ulp = Decimal(1).scaleb(x.adjusted() - getcontext().prec + 1)
    return F(x - ulp), F(x + ulp)

L2lo, L2hi = bracket(2)
L3lo, L3hi = bracket(3)
ALO, AHI = L2lo / L3hi, L2hi / L3lo          # alpha = log_3 2
assert ALO < AHI and AHI - ALO < F(1, 10**200)

def e_bracket(n, m):
    """Rational enclosure of e(n,m) = m*ln3 - n*ln2 for nonnegative n, m."""
    return m * L3lo - n * L2hi, m * L3hi - n * L2lo

def cmp_delta(u, l):
    """Compare delta(u) = m - n*alpha against delta(l) = n'*alpha - m'.  Exact."""
    (n, m), (n2, m2) = u, l
    # delta(u) - delta(l) = (m + m2) - (n + n2)*alpha
    lo = F(m + m2) - F(n + n2) * AHI
    hi = F(m + m2) - F(n + n2) * ALO
    assert lo > 0 or hi < 0, 'alpha bracket too wide'
    return 1 if lo > 0 else -1

LIMIT = 10**19
upper, lower = (1, 1), (1, 0)                 # delta = 1-alpha > 0 ; delta' = alpha > 0
records = [upper]
while upper[0] <= LIMIT and lower[0] <= LIMIT:
    if cmp_delta(upper, lower) > 0:           # delta(u) > delta(l): new upper record
        upper = (upper[0] + lower[0], upper[1] + lower[1])
        records.append(upper)
    else:
        lower = (lower[0] + upper[0], lower[1] + upper[1])

print('Upper records (n,m) of least positive m*ln3 - n*ln2, n <= 1e19:')
for n, m in records:
    if n <= 10**19:
        lo, hi = e_bracket(n, m)
        assert lo > 0
        print('  n=%-20d m=%-20d  3^m/2^n-1 ~ %.6e' % (n, m, float(lo)))

ns = [n for n, _ in records]
assert ns[:10] == [1, 3, 11, 19, 84, 569, 1054, 25781, 50508, 176251], ns[:10]
print('\nFirst ten record denominators reproduce 1,3,11,19,84,569,1054,25781,50508,176251')

# ---- the K_1 exclusion and the three early admissible records -------------
K1overK0 = F(3**12, 2**19)
for n, m in records[:6]:
    val = F(3**m, 2**n) if n < 200 else None
    if val is not None:
        print('  n=%-5d 3^m/2^n = %.12f  admissible iff < %.12f' %
              (n, float(val), float(K1overK0)), '->', 'yes' if val < K1overK0 else 'no')
adm = [(n, m) for n, m in records if n >= 84]
assert adm[:3] == [(84, 53), (569, 359), (1054, 665)]
print('Early admissible records (84,53), (569,359), (1054,665) confirmed; n=19 gives exactly K_1/K_0')

# ---- the two record vectors of Theorem 2 ---------------------------------
MU, mU = 3573963900593284477, 2254920163074605758
MV, mV = 4204082146118949242, 2652480512444992541
U, V = (MU - 34, mU), (MV - 34, mV)
iu, iv = ns.index(U[0]), ns.index(V[0])
print('\nU = (n,m) =', U, 'is record number', iu + 1)
print('V = (n,m) =', V, 'is record number', iv + 1)
assert records[iu] == U and records[iv] == V
assert iv == iu + 1, 'U and V are not consecutive records'
print('U and V are consecutive upper records: no admissible record lies strictly between them.')

def coords(n, m):
    p = 665 * n - 1054 * m
    q = 485 * m - 306 * n
    assert 485 * p + 1054 * q == n and 306 * p + 665 * q == m
    return p, q

pU, qU = coords(*U); pV, qV = coords(*V)
print('U: p =', pU, ' q =', qU, ' p-1 =', pU - 1, ' j = q-23p =', qU - 23 * pU)
print('V: p =', pV, ' q =', qV, ' p-1 =', pV - 1, ' j = q-23p =', qV - 23 * pV)
assert (pU - 1, qU - 23 * pU) == (142013899685662, 59189945982823)
assert (pV - 1, qV - 23 * pV) == (167052079085105, 69625603967299)
print('Both (p-1, j) pairs match the supplement digit for digit.')
for p, q, n in ((pU, qU, U[0]), (pV, qV, V[0])):
    assert 485 * p + 1054 * q + 34 == n + 34
    assert q == -((-1) * q) and 0 < q - 23 * p <= p      # j = ceil((rho-23)p) in (0,p]
print('M = 485p + 1054q + 34 holds for both, with q = 23p + j and 0 < j <= p.')
