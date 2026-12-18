# Mathematical overview

*Companion to* **Earliest Collatz Meetings in a Shared Multiplier Corridor**, discussion draft v0.3.
This page explains what is being counted before any notation appears, then states the results
formally. It claims nothing beyond the manuscript.

## 1. The question in plain terms

Take the *shortcut* Collatz map: halve an even number, and send an odd number `x` to `(3x+1)/2`.
Start two different positive integers and run both. Sometimes the two trajectories fall onto the same
value and stay together from then on. The usual question is *when* that happens. Here we ask a more
restrictive question.

Along any trajectory, keep a running tally of how many of the inputs so far were odd. After `t` steps,
the value is a fixed multiple of the start plus a correction, and that multiple is
`3^(odd inputs) / 2^t`. Call it the **multiplier**. It goes up by `3/2` at an odd step and down by
`1/2` at an even step, so it wanders.

Now impose a rule on *both* trajectories at once: the multiplier must stay between `1` and some
ceiling `K` at every single step. This is the **shared multiplier corridor**. It is a strong
constraint — it forbids a trajectory from ever dipping below its starting scale, and forbids it from
climbing past `K`.

Finally, we only count a meeting if the two trajectories agree *and* their odd-input tallies agree at
the same step. A merge at mismatched tallies does not count, because the two tracks keep their labels.

Two things then become sharp questions:

1. **How soon can a counted meeting happen** when both trajectories are confined to the corridor?
2. **How many different parity histories** achieve that earliest time?

The answer to the first is a precise arithmetic law. The answer to the second is a number so large
that no enumeration could reach it, which is why the counting is done with finite integer matrices
instead.

## 2. Notation

| Symbol | Meaning |
| --- | --- |
| `F` | the shortcut map: `F(x) = x/2` if `x` is even, `F(x) = (3x+1)/2` if `x` is odd |
| `J_t` | number of odd inputs among the first `t` inputs of a trajectory |
| `C_t = 3^{J_t} / 2^t` | the multiplier at time `t` |
| `K` | the corridor ceiling; the condition is `1 ≤ C_t ≤ K` on **both** tracks at every prefix |
| `K₀ = 32/3`, `K₁ = 3¹¹/2¹⁴` | the critical threshold and the ceiling of the law's validity range |
| `R`, `X` | the two values, on the higher-labelled and lower-labelled track |
| `d = J_X − J_R` | the difference of odd counts |
| `H = 3^{d₊}R − 3^{d₋}X` | the **scaled displacement**, an integer |
| `D` | the cutoff: histories are counted only if `|H| ≤ D` at every step |
| `M` | the earliest counted meeting time |
| `N_D(M)` | the number of optimal gap-four histories surviving the cutoff `D` |
| `n₊(K)` | the one-sided approximation index defined below |

A **counted meeting** is the first time `t` with `R = X` and `J_R = J_X`. Note that `H = 0` with
`d = 0` is exactly a counted meeting, and that at positive times both values are units modulo three,
so `3 ∤ H` whenever `d ≠ 0`.

## 3. Three quantities that are easy to confuse

They are independent, and the manuscript keeps them apart throughout.

| | What it bounds | Where it enters | Effect |
| --- | --- | --- | --- |
| **`K`**, the multiplier ceiling | the real number `C_t = 3^{J_t}/2^t` on each track | the corridor condition, at every prefix | determines **`M`**, through `n₊(K)` |
| **`D`**, the displacement cutoff | the integer `|H|` | a filter applied *after* `M` is known | determines **how many** histories are counted, never `M` |
| **`M`**, the meeting time | nothing — it is an output | the length of the histories | fixed by `K` alone |

`K` is a real ceiling on a ratio of powers; `D` is an integer bound on an integer. Changing `D` does
not move `M`, and changing `K` moves `M` but not the definition of `D`.

## 4. The results

### 4.1 Threshold and the earliest meeting law

**No counted meeting exists when `K ≤ K₀ = 32/3`.** The certificate is a finite reverse search: start
from the contact state and work backwards, tracking which `(d, H)` states and which open multiplier
intervals are reachable at positive times. The search closes after fifty rows, and every one of the
seven states compatible with time one has a multiplier interval whose lower endpoint is at least `2`,
contradicting that both multipliers equal `3/2` there.

For `K₀ < K < K₁` put

```
n₊(K) = min { l ≥ 1 : 1 < 3^m / 2^l ≤ K/K₀ for some integer m }.
```

Then the earliest counted meeting time is exactly

```
M = n₊(K) + 34.
```

**Range of validity.** The interval `K₀ < K < K₁` is open at both ends. At `K = K₀` the certificate
forbids a meeting outright. At `K = K₁` the index would be `n₊ = 19`, because `3¹²/2¹⁹ = K₁/K₀`
*exactly*, and the strict inequality `K < K₁` excludes it. Inside the definition of `n₊`, the
inequality is **strict below and closed above**: `3^m/2^l` is allowed to equal `K/K₀`.

So `n₊(K)` is a *one-sided* Diophantine approximation index for `log₃2`: the admissible pairs `(n, m)`
are precisely the successive records for the least positive value of `m log 3 − n log 2`, that is, the
semiconvergents of `log₃2` from above. This is the arithmetic content of the law, and it is classical
structure, not new here.

### 4.2 The forced 39-step terminal structure

Before a meeting can occur, some earlier state must have multiplier above `K₀` with `(d, H)` equal to
`(−1, 20)` or `(−1, 29)`. From either of those crossings, a forward enumeration over `1,604` states in
`39` layers shows that **no counted contact is possible before step 39, and exactly one occurs at step
39**, from the crossing of height `20`. The two chronological parity words are

```
R : 01001 (011)^9 0011100
X : 01010 (110)^9 1001101
```

Relative to the multiplier at the crossing, the extrema over this ending are `3/32` and `1`, and its
maximum displacement is `20`.

**Where the 34 comes from.** At a crossing at time `t` the larger multiplier is `3^{J_R}/2^t`, and
`1 < 3^{J_R+1}/2^{t+5} = P/K₀ ≤ K/K₀` forces `t ≥ n₊ − 5`. Adding the forced 39-step delay gives
`M ≥ n₊ + 34`. The offset is literally `39 − 5`: the forced ending minus the crossing index. It is not
a fitted constant.

### 4.3 The sharp displacement ceiling of 31

Among all optimal gap-four histories, the **least attainable** value of `max|H|` is exactly `31`.
Testing every residue of the upper start modulo `256` leaves only `31` and `159` after eight steps,
with boundary profiles `(6, 7, 31)` and `(7, 6, 32)`; that is the obstruction. Individual optimal
histories can and do run higher — at `M = 118` the largest is `41` — so `31` is a floor on the best
case, not a bound on every history. This is why a cutoff of `D = 31` still admits an optimal history
at every admissible record.

### 4.4 The finite-state transfer construction

For `n > 1054` the record vector decomposes uniquely as `(n, m) = pA + qB` with

```
A = (485, 306),   B = (1054, 665),   det(A, B) = 1,
r = 3³⁰⁶/2⁴⁸⁵ < 1 < v = 3⁶⁶⁵/2¹⁰⁵⁴,   ρ = −log r / log v = 23.4167898…,   q = ⌈pρ⌉.
```

Each run of the schedule is `B²³A` or `B²⁴A` in chronological order, of length `24,727` or `25,781`,
and the final `A` is shortened to `480` steps to land on the prescribed peak. Admissible paths through
a block are counted by a nonnegative integer matrix indexed by boundary profiles, with the cutoff
enforced at every internal step.

**The phase convention is part of the definition.** The entry interval is `[1, 1/r]` at a `B` entrance
and `[1/r, v/r]` at an `A` entrance, the local clock restarts at every cut, and the block's baseline
odd count is subtracted while the boundary state carries through. Using one interval globally instead
changes exactly two of the `1,055` bands — at local steps `480` and `485` — and that is enough to move
the comparison in its fifteenth significant figure. Any independent implementation must fix this
first.

With `z = B²³e_s`, `C = B²³A` and `u = B²³t` at the start profile `s = (0,0,4)`, and with `β±, α±, γ±`
the row minima and maxima of the ratios of `Bz`, `Cz`, `u` to `z` on their common support,

```
z_s γ₋ α₋^(p−1) β₋^j  ≤  N_D(M)  ≤  z_s γ₊ α₊^(p−1) β₊^j,     j = q − 23p.
```

Products read left to right in chronological order. The support equalities — that `Bz`, `Cz` and `u`
have *exactly* the support of `z`, zero entries included — are what makes the row-extremal argument
valid, and they are established computationally, not by an argument. See
[known-limitations.md](known-limitations.md).

### 4.5 The first half-count crossing

Along the admissible records, the first `M` at which the cutoff `300` retains less than half of what
the cutoff `500` allows is

```
M = 4,204,082,146,118,949,242 shortcut steps,
```

immediately after `M = 3,573,963,900,593,284,477`. The retained shares `N₃₀₀(M)/N₅₀₀(M)` at those two
records are `52.0403 %` and `46.3797 %`, with `N₅₀₀` in the denominator. The proof compares two finite
integer products: exact cross multiplication of the extrema gives

```
4.50·10⁻¹⁵ < x < 4.60·10⁻¹⁵,    0 < y < 2·10⁻¹⁶,    0 < w < 5·10⁻¹⁵,
```

and with `t/(1+t) ≤ ln(1+t) ≤ t` these force `G(U) < 2/3 < ln 2 < 3/4 < G(V)` where
`G(M) = ln(N₅₀₀/N₃₀₀)`. Both bounds increase with `p`, and `M` increases with `p`, so every earlier
record is above one half and every later one below, once no record lies strictly between the two. That
last point is a determinant argument: with `L = V − U` one has `|det(U, L)| = 1` and
`0 < e(V) < e(U)`, so any positive-denominator improvement on `e(U)` has denominator at least that of
`V`.

**Nothing in this is iterated.** No trajectory is run for `4.2` quintillion steps; the certificate is
a comparison of finite products at two consecutive arithmetic records, and it stands with the limiting
results and every appendix deleted.

### 4.6 Limiting growth rates

For each integer `D ≥ 31` and for `D = ∞`, the limit

```
h_D = lim ( log₂ N_D(M) / M )
```

exists along the arithmetic records, and

```
h_∞ = sup_{31 ≤ D < ∞} h_D.
```

The proof is a superadditive argument over the Sturmian coding of the rotation by `ρ`, with an
estimate uniform in the starting phase, a covering of the circle by `p` translates of one interval,
and two finite substitutions at the entrance and the ending of a window. The relation
`h_∞ = sup_D h_D` comes from interchanging two suprema, which is legitimate because for a fixed number
of runs there are finitely many words and finitely many paths, so displacement heights are bounded.

**It supplies no rate.** Interchanging suprema says nothing about how fast `h_D` approaches `h_∞`. One
unconditional ceiling is available: since the corridor forces `J_t ≥ t log₃2` and the partner word is
determined by the reference word, `N_D(M)` is at most the number of single-track corridor-admissible
words, so

```
h_∞ ≤ H₂(log₃2) = 0.9499555… < 0.95,
```

which bounds the target but says nothing about the gap `h_∞ − h_D`.

## 5. The smallest example, in full

The least admissible record is `(n₊, m) = (84, 53)`, so `M = 118` and the extreme admissible ceiling
is `K = K₀·3⁵³/2⁸⁴ = 3⁵²/2⁷⁹ = 10.68896…`. Take

```
Y = 128,129,178,048,304,782,687,746,634,953,723,935,      Z = Y − 4.
```

Applying `F` directly to both integers: both multipliers stay in `[1, K]` for all `118` steps, the
peak `K` is attained at step `79 = M − 39`, the maximum `|H|` along the pair is exactly `31`, and the
first counted meeting is at step `118`, at the common value

```
234,532,296,313,163,904,932,472,712,259,968,202
```

with common odd count `75`. A direct enumeration of all optimal gap-four histories at this record
gives

```
N₃₁(118) = 27,000,      N₄₁(118) = N₃₀₀(118) = N₅₀₀(118) = 1,177,358,
```

the large cutoffs agreeing because the maximum displacement over all optimal histories here is `41`.
At the next two admissible records those maxima are `164` and `269`, so `300`, `500` and `700` agree
there too. Reproduce all of this with `python3 -B verification/checks/small_example.py`.

## 6. What is *not* claimed

- Nothing here resolves the Collatz conjecture, in either direction.
- Nothing excludes divergence of any particular orbit, or of any orbit at all.
- The half-count threshold is relative to the cutoff `500`. The corresponding threshold relative to
  **unrestricted** histories is undetermined, and comparing two finite cutoffs does **not** give an
  effective approximation to the unrestricted entropy.
- No priority claim is made for any statement. The record structure is classical; the paired dynamics
  and dyadic realization have precedents credited in Section 8 of the manuscript.
