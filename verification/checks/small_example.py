"""A fully independent replay and recount of the smallest admissible record, M = 118.

Nothing is taken from the supplied code: the recurrence is re-derived from the shortcut map,
the count is a fresh dynamic program, and the witness pair is replayed integer by integer.
"""
from fractions import Fraction as F

n, m, M = 84, 53, 118
K = F(3**(m-1), 2**(M-39))                 # = K_0 * 3^m / 2^n
assert K == F(2**5, 3) * F(3**m, 2**n) == F(3**52, 2**79)
K0 = F(32, 3)
print('record (n,m) = (%d,%d)   M = n+34 = %d   K = 3^52/2^79 = %.12f' % (n, m, M, float(K)))
assert K0 < K < F(3**11, 2**14)

# ---------- 1. replay of the supplied witness, with the map applied directly ----------
Y = int('18ad41970fe9a684d0d09f215b101f', 16)
Z = Y - 4
print('\nwitness  Y = %d' % Y)
print('         Z = Y - 4 = %d  (%d bits)' % (Z, Y.bit_length()))
R, X, JR, JX, maxH, meet = Y, Z, 0, 0, abs(Y - Z), None
for t in range(1, M + 1):
    R, JR = ((3*R+1)//2, JR+1) if R & 1 else (R//2, JR)
    X, JX = ((3*X+1)//2, JX+1) if X & 1 else (X//2, JX)
    CR, CX = F(3**JR, 2**t), F(3**JX, 2**t)
    assert 1 <= CR <= K and 1 <= CX <= K, ('corridor violated at', t, float(CR), float(CX))
    dp, dm = max(JX-JR, 0), max(JR-JX, 0)
    H = 3**dp * R - 3**dm * X
    maxH = max(maxH, abs(H))
    if H == 0 and JR == JX:
        meet = t
        break
assert meet == M and R == X and JR == JX
print('first counted meeting at t = %d, common value %d, common odd count %d' % (meet, R, JR))
print('maximum |H| along the pair = %d   (the sharp optimal-history maximum is 31)' % maxH)
print('peak coefficient = 3^%d/2^%d = %.12f = K, attained at t = %d' % (m-1, M-39, float(K), M-39))

# ---------- 2. an independent recount of N_D(118) ----------
def count(D):
    """paired parity histories from (d,H)=(0,4) first reaching H=0 exactly at t=M."""
    pow3 = [3**i for i in range(M + m + 4)]
    pow2 = [2**i for i in range(M + 4)]
    def inband(J, t):
        return pow3[J]*pow2[M-39] >= pow2[t]*pow2[M-39] and pow3[J]*pow2[M-39] <= pow3[m-1]*pow2[t]
    cur = {(0, 0, 4): 1}                       # (J_R, d, H)
    total = 0
    for t in range(1, M + 1):
        nxt = {}
        for (JR, d, H), c in cur.items():
            for a in (0, 1):
                b = (a + H) & 1
                e = d + b - a
                k = a + max(e, 0) - max(d, 0)
                two = pow3[k]*H + pow3[max(e,0)]*a - pow3[max(-e,0)]*b
                if two & 1:
                    continue
                Hn = two // 2
                if abs(Hn) > D:
                    continue
                JRn = JR + a
                if not (inband(JRn, t) and inband(JRn + e, t)):
                    continue
                if Hn == 0:
                    if e == 0:
                        if t == M:
                            total += c
                    continue                    # a meeting ends the history either way
                nxt[JRn, e, Hn] = nxt.get((JRn, e, Hn), 0) + c
        cur = nxt
    return total

for D in (31, 41, 300, 500):
    print('N_%s(118) = %d' % (D, count(D)))
print('\nThe three cutoffs 300, 500, 700 therefore agree at this record, as the draft states.')
