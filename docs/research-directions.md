# Emerging research directions

> **Status of this page.** Everything below is a **proposed consequence requiring independent
> scrutiny**. None of it is a theorem of the archived manuscript, none of it has been independently
> derived and audited, and none of it should be cited as established. These investigations are kept
> deliberately separate from `paper/`, which is the archived deposit
> ([10.5281/zenodo.25388902](https://doi.org/10.5281/zenodo.25388902)) and is not altered by anything
> written here. Nothing here will be promoted to a theorem without an independent derivation and a
> written audit.

---

## Research question 1 — Arithmetic density of optimal upper starts

### The proposal

Let `𝒴` be the set of positive integers `Y` such that the gap-four pair `(Y, Y−4)` attains the
earliest counted meeting of Theorem 1 for **some** `K` in the open interval `K₀ < K < K₁`. The
proposal is that `𝒴` has natural density approximately

```
3.5429828554122925 × 10⁻³⁰.
```

### Where the number comes from, and what has been checked

Each optimal history of length `M` fixes exactly one residue class of `Y` modulo `2^M` — this is the
dyadic realization of Section 1 of the manuscript, where adding `2^t` to `Y` changes the upper value by
the odd number `3^{J_R}`, so exactly one of the two lifts carries the next required parity. If distinct
records contribute **disjoint** classes, the density is the sum over admissible records of
`N_∞(M) / 2^M`.

A direct computation of the first three terms gives, exactly:

| Record | `M` | `N_∞(M)` | `N_∞(M)/2^M` |
| ---: | ---: | ---: | --- |
| `(84, 53)` | 118 | 1,177,358 | `3.542982855412292546066…×10⁻³⁰` |
| `(569, 359)` | 603 | 9.2666…×10⁵⁷ | `2.791483128112441…×10⁻¹²³` |
| `(1054, 665)` | 1088 | 8.7636…×10¹¹³ | `2.642687652552053…×10⁻²¹⁶` |

So **the proposed figure is the first term alone**, to every digit stated:
`1177358 / 2¹¹⁸ = 3.542982855412292546…×10⁻³⁰`. The second and third records change nothing before the
`123`rd decimal place. Reproduce the leading count independently with
`python3 -B verification/checks/small_example.py`, which replays `M = 118` from the shortcut map and
recounts `N_D(118) = 1,177,358` for every `D ≥ 41` with a fresh dynamic program. The counts at `603`
and `1088` are currently *reproduced* from the author's code (`early.py`), not independently derived.

### The tail is not the hard part

The entropy ceiling of Section 7 is a **finite** bound, not merely an asymptotic one: the corridor
forces `J_t ≥ t log₃2`, the partner word is determined by the reference word, and therefore

```
N_∞(M) ≤ Σ_{a ≥ M log₃2} C(M, a) ≤ 2^{θM},    θ = H₂(log₃2) = 0.9499555… < 1
```

for every `M`. Hence each term is at most `2^{−(1−θ)M} ≤ 2^{−0.0500444·M}`, the series converges
geometrically, and the contribution of every record beyond the third — the next admissible record
being `M = 25,815` — is bounded by roughly `2^{−1292} < 10^{−389}`. The "uniform tail estimate using
the 25,815-step prefix" is therefore available in principle, and is not where the difficulty lies.

### What actually needs scrutiny

1. **Disjointness of the meeting classes.** The argument to make precise is that a given `Y` has only
   one *first* counted meeting, so the events "attains the earliest meeting at `M = n+34`" for
   different records `n` are mutually exclusive. The complication is that the corridor condition and
   the minimality claim are both *per-`K`*, and the set of `K` realizing a given record is itself an
   interval. Membership in `𝒴` existentially quantifies over `K`, so the decomposition into records is
   not automatic.
2. **Dependence on `K`.** For each admissible record the admissible `K` form a sub-interval of
   `(K₀, K₁)`, with the extreme choice `K = K₀·3^m/2^n` allowed because the defining inequality is
   closed above. Whether the counted set is the same for every `K` in that sub-interval, or only for
   the extreme one, has not been checked. The counts `N_D(M)` in the manuscript are computed at the
   extreme `K`.
3. **Residue classes versus integers.** A residue class modulo `2^M` has density `2^{−M}`, but the
   manuscript's realization statement guarantees *a* positive lift, not that every member of the class
   works. Whether the class is exactly the set of valid upper starts needs stating.
4. **Natural density versus logarithmic density.** The claim as phrased is about natural density. The
   limit over an increasing union of residue-class families needs the usual care.
5. **The first three unrestricted counts** at `118`, `603`, `1088` should be recomputed independently,
   in particular the two large ones.

### Why it would be interesting

If it holds, it converts a statement about *how many parity histories* exist into a statement about
*how many integers* realize them, which is the form a number theorist can use. It also makes the
corridor constraint quantitatively visible: a density of `10⁻³⁰` is the price of confining both
trajectories for 118 steps.

---

## Research question 2 — Minimal versus typical displacement

### The two statements side by side

**Existence.** A displacement ceiling of `D = 31` always permits an optimal gap-four history. The
manuscript proves `31` is the *least attainable* value of `max|H|` over optimal gap-four histories, and
Section 4 exhibits integer witnesses realizing it — `s`-returns through `A` and through `B` and a path
through the shortened block `T` to the prescribed peak, all at cost exactly `31`. So `N₃₁(M) ≥ 1` at
every admissible record.

**Prevalence.** Along the admissible arithmetic records,

```
N₃₀₀(M) / N_∞(M) → 0    and    N₅₀₀(M) / N_∞(M) → 0.
```

### The derivation, and what it rests on

This follows from Theorem 3 together with the rate differences certified in Appendix A.1, as follows.
Appendix A.1 gives, by directed interval arithmetic at 700-bit precision,

```
h₅₀₀ − h₃₀₀ ∈ [2.63656481075596067, 2.63656481075596068] × 10⁻¹⁹   (positive)
h₇₀₀ − h₅₀₀ ∈ [6.5697, 6.5704] × 10⁻⁴¹                              (positive)
```

so `h₃₀₀ < h₅₀₀ < h₇₀₀`, strictly. Since `h_∞ = sup_{31 ≤ D < ∞} h_D ≥ h₇₀₀`, we get
`h₃₀₀ − h_∞ ≤ −(h₇₀₀ − h₃₀₀) < 0`, and Theorem 3 makes `log₂(N₃₀₀(M)/N_∞(M))/M` converge to
`h₃₀₀ − h_∞ < 0`. The ratio therefore decays exponentially, and likewise for `500`.

**Dependencies.** This inherits everything Theorem 3 depends on — including the two finite
substitutions at the entrance and the ending of a window, and the formal bands used at all phases —
plus the Appendix A.1 interval-arithmetic certificate for the positivity of the two rate differences.
It is not independent of the manuscript's computational content.

### The distinction being drawn

These two statements are not in tension, and the contrast is the point:

| | Existence | Prevalence |
| --- | --- | --- |
| Object | one history per record | the fraction of all histories |
| Quantifier | `∃` | asymptotic density |
| Cutoff `31` | always attainable | an exponentially vanishing share |
| Cutoff `300`, `500` | obviously attainable | also an exponentially vanishing share |

A small displacement ceiling never becomes *impossible*; it becomes *atypical*. An exceptional history
surviving a cutoff tells you nothing about what fraction of histories survive it, and a vanishing
fraction tells you nothing about whether any survive. The manuscript's half-count crossing lives
strictly inside the second column: it compares `N₃₀₀` with `N₅₀₀`, both of which vanish relative to
`N_∞`.

### The trap to avoid

It is tempting to read `N₃₀₀/N₅₀₀ → ` something, together with `N₃₀₀/N_∞ → 0`, as an estimate of how
far `500` is from unrestricted. **It is not.** For a fixed `D` with a positive rate gap the excluded
fraction tends to one, since it equals `1 − 2^{−M(h_∞−h_D+o(1))}`; a tiny excluded fraction measured at
a finite time therefore gives no upper bound at all on the limiting gap. The half-count crossing is a
statement about two conventions, and its interpretation rests on the open problem D in
[open-problems.md](open-problems.md).

---

## How to contribute to either question

Open a Discussion under *Open problems and extensions*, or an issue using the mathematical-verification
template. For question 1 the most useful single contribution is an independent recomputation of
`N_∞(603)` and `N_∞(1088)` plus a precise argument for or against disjointness. For question 2 it is
an independent check of the two rate-difference intervals in Appendix A.1.
