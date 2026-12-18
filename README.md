# Earliest Collatz Meetings in a Shared Multiplier Corridor

**Elias De Jesus** · Discussion draft v0.3 · 18 December 2026

Arithmetic synchronization, earliest meetings and entropy in constrained Collatz dynamics. An ongoing
discussion draft with reproducible computational certificates and open research questions.

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25388902-blue)](https://doi.org/10.5281/zenodo.25388902)
[![Manuscript](https://img.shields.io/badge/manuscript-PDF%2017pp-informational)](paper/Collatz-Corridor-v0.3.pdf)
[![Verification](https://img.shields.io/badge/verification-quick%20%7C%20full-success)](verification/README.md)
[![Paper licence](https://img.shields.io/badge/paper-CC%20BY%204.0-lightgrey)](LICENSE-paper)
[![Code licence](https://img.shields.io/badge/code-MIT-lightgrey)](LICENSE-code)

| | |
| --- | --- |
| **Archived deposit** | [10.5281/zenodo.25388902](https://doi.org/10.5281/zenodo.25388902) (CC BY 4.0) |
| **Manuscript** | [`paper/Collatz-Corridor-v0.3.pdf`](paper/Collatz-Corridor-v0.3.pdf) · [LaTeX source](paper/Collatz-Corridor-v0.3.tex) |
| **Verification** | [`verification/`](verification/README.md) — `python3 -B verify-all.py` |
| **Start here** | [Mathematical overview](docs/mathematical-overview.md) · [Verification guide](docs/verification-guide.md) · [Known limitations](docs/known-limitations.md) |
| **Contribute** | [Open problems](docs/open-problems.md) · [Research directions](docs/research-directions.md) · [CONTRIBUTING](CONTRIBUTING.md) |

> ### Ongoing discussion draft — independent verification, counterexamples and mathematical feedback are welcome.
>
> This is not a finished paper. Several ingredients are *reproduced* from the author's code rather than
> independently derived, and they are listed as such in [known-limitations.md](docs/known-limitations.md).
> A short reproducible counterexample is the single most valuable contribution anyone can make.

---

## The problem, before any notation

Take the shortcut Collatz map: halve an even number, and send an odd number `x` to `(3x+1)/2`. Start
two different positive integers and run both trajectories.

Along each trajectory keep a tally of how many inputs so far were odd. After `t` steps the value is a
fixed multiple of the start plus a correction, and that multiple is `3^(odd inputs)/2^t`. Call it the
**multiplier**: an odd step multiplies it by `3/2`, an even step by `1/2`, so it wanders up and down.

Now impose one rule on **both** trajectories at once: the multiplier must stay between `1` and a
ceiling `K` at every single step. This is the **shared multiplier corridor**. It is a strong
constraint — neither trajectory may ever fall below its starting scale, nor climb past `K`.

Finally, count a meeting only when the two trajectories agree **and** their odd-input tallies agree at
the same step. A merge at mismatched tallies does not count; the two tracks keep their labels.

Two sharp questions follow. **How soon can a counted meeting happen** inside the corridor, and **how
many parity histories** achieve that earliest time? The first has an exact arithmetic answer. The
second produces numbers far beyond enumeration, so the counting is done with finite integer matrices.

## Notation

`F(x) = x/2` for even `x` and `(3x+1)/2` for odd `x`. Along a trajectory `J_t` counts the odd inputs
among the first `t`, and `C_t = 3^{J_t}/2^t`. For two starts `Y > Z > 0` write `R = F^t(Y)`,
`X = F^t(Z)`, and

```
d  = J_X − J_R,    d± = max(±d, 0),    H = 3^{d₊}R − 3^{d₋}X,    P = max(C_R, C_X).
```

The corridor condition is `1 ≤ C_t ≤ K` on both tracks at every prefix. A **counted meeting** is the
first `t` with `R = X` and `J_R = J_X`, equivalently `H = 0` with `d = 0`. Write `M` for the earliest
counted meeting time over all distinct positive starts, and `N_D(M)` for the number of paired parity
histories from gap-four starts that attain `M` with `|H| ≤ D` throughout.

### Three quantities that are easy to confuse

| | Bounds | Enters | Determines |
| --- | --- | --- | --- |
| **`K`** — multiplier ceiling | the real number `C_t = 3^{J_t}/2^t`, on each track | the corridor condition, at every prefix | **`M`**, through `n₊(K)` |
| **`D`** — scaled displacement cutoff | the **integer** `|H|` | a filter applied *after* `M` is fixed | **how many** histories are counted; never `M` |
| **`M`** — meeting time | nothing; it is an output | the length of the histories | fixed by `K` alone |

Changing `D` never moves `M`. Changing `K` moves `M` but not the meaning of `D`.

## Principal results

### The critical threshold `K₀ = 32/3`

No counted meeting exists when `K ≤ K₀ = 32/3`. The certificate is a finite reverse search from the
contact state that closes at **50 rows** and verifies **70** nonempty predecessor inclusions; every
state compatible with time one has a multiplier interval with lower endpoint at least `2`, while both
multipliers there equal `3/2`.

### The exact earliest meeting law

For `K₀ < K < K₁` with `K₁ = 3¹¹/2¹⁴`, set

```
n₊(K) = min { l ≥ 1 : 1 < 3^m/2^l ≤ K/K₀ for some integer m }.
```

Then

```
M = n₊(K) + 34.
```

**Precise range of validity.** The interval `K₀ < K < K₁` is **open at both ends**. At `K = K₀` the
certificate forbids a meeting outright. At `K = K₁` the index would be `n₊ = 19`, because
`3¹²/2¹⁹ = K₁/K₀` **exactly**, and the strict bound `K < K₁` excludes it. Inside the definition of
`n₊`, the inequality is **strict below and closed above**: `3^m/2^l` may equal `K/K₀`. The admissible
pairs `(n, m)` are the successive records for the least positive `m log 3 − n log 2`, i.e. the
semiconvergents of `log₃2` from above — classical structure, not new here.

### The forced 39-step terminal structure

Before any meeting, some earlier state has multiplier above `K₀` with `(d, H) = (−1, 20)` or
`(−1, 29)`. From either crossing, an enumeration over `1,604` states in `39` layers shows no counted
contact before step 39 and exactly one at step 39, from height `20`, with chronological words

```
R : 01001 (011)^9 0011100        X : 01010 (110)^9 1001101
```

and extrema `3/32` and `1` relative to the crossing multiplier. Since a crossing forces
`t ≥ n₊ − 5`, the offset in the law is literally `34 = 39 − 5` — the forced ending minus the crossing
index, not a fitted constant.

### The sharp minimum displacement ceiling of 31

Among optimal gap-four histories the **least attainable** value of `max|H|` is exactly `31`. Testing
every residue of `Y` modulo `256` leaves only `31` and `159` after eight steps, with profiles
`(6,7,31)` and `(7,6,32)`. Individual optimal histories run higher — at `M = 118` the largest is `41` —
so `31` is a floor on the best case, not a bound on every history.

### The finite-state transfer construction

For `n > 1054`, `(n, m) = pA + qB` uniquely, with

```
A = (485, 306),  B = (1054, 665),  det(A, B) = 1,
r = 3³⁰⁶/2⁴⁸⁵ < 1 < v = 3⁶⁶⁵/2¹⁰⁵⁴,  ρ = −log r/log v = 23.4167898…,  q = ⌈pρ⌉.
```

Runs are `B²³A` or `B²⁴A` of length `24,727` or `25,781`; the final `A` is shortened to `480` steps.
Admissible paths through a block are counted by a nonnegative integer matrix on boundary profiles,
giving

```
z_s γ₋ α₋^(p−1) β₋^j  ≤  N_D(M)  ≤  z_s γ₊ α₊^(p−1) β₊^j,    j = q − 23p,
```

with products read left to right in chronological order. **The phase convention is part of the
definition**: entry interval `[1, 1/r]` at a `B` entrance and `[1/r, v/r]` at an `A` entrance, local
clock restarted and baseline odd count subtracted at every cut. Using one interval globally changes
exactly two of the `1,055` bands and moves the comparison in its fifteenth significant figure.

### The first half-count crossing

Along the admissible records, the first `M` with `N₃₀₀(M) < N₅₀₀(M)/2` is

> ## `M = 4,204,082,146,118,949,242` shortcut steps

immediately after `M = 3,573,963,900,593,284,477`. The proof compares finite integer products at two
consecutive arithmetic records and needs neither the limiting rates nor any appendix. **No trajectory
is iterated**; nothing is run for 4.2 quintillion steps.

### Limiting entropy rates and `h_∞ = sup h_D`

For every integer `D ≥ 31` and for `D = ∞`, the limit `h_D = lim log₂N_D(M)/M` exists along the
arithmetic records, and

```
h_∞ = sup_{31 ≤ D < ∞} h_D.
```

The proof is superadditive, over the Sturmian coding of the rotation by `ρ`, with an estimate uniform
in the starting phase and a covering of the circle by `p` translates of one interval. The relation
`h_∞ = sup_D h_D` comes from interchanging two suprema, and **supplies no rate of convergence**. One
unconditional ceiling is available: `h_∞ ≤ H₂(log₃2) = 0.9499555… < 0.95`.

## The smallest example

The least admissible record is `(n₊, m) = (84, 53)`, so `M = 118` and `K = K₀·3⁵³/2⁸⁴ = 3⁵²/2⁷⁹`. With

```
Y = 128,129,178,048,304,782,687,746,634,953,723,935,      Z = Y − 4,
```

both multipliers stay in `[1, K]` for all 118 steps, the peak `K` is attained at step `79 = M − 39`,
`max|H| = 31`, and the first counted meeting is at step 118 at the common value
`234,532,296,313,163,904,932,472,712,259,968,202` with common odd count `75`. A direct enumeration of
all optimal gap-four histories gives

```
N₃₁(118) = 27,000        N₄₁(118) = N₃₀₀(118) = N₅₀₀(118) = 1,177,358
```

the large cutoffs agreeing because the maximum displacement over all optimal histories here is `41`.
Reproduce it with `python3 -B verification/checks/small_example.py`.

## Arithmetic records and meeting times

Admissible records are the upper records of `log₃2` with `n ≥ 84`; `n = 19` is excluded because
`3¹²/2¹⁹ = K₁/K₀` exactly. Here `M = n + 34`, and for `n > 1054` the schedule parameters are
`p = 665n − 1054m`, `q = 485m − 306n`, `j = q − 23p`.

| # | `n` | `m` | `M = n+34` | `p` | `j` | `N₃₀₀/N₅₀₀` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 84 | 53 | 118 | — | — | 100 % (counts equal) |
| 6 | 569 | 359 | 603 | — | — | 100 % (counts equal) |
| 7 | 1,054 | 665 | 1,088 | — | — | 100 % (counts equal) |
| 8 | 25,781 | 16,266 | 25,815 | 1 | 1 | — |
| 9 | 50,508 | 31,867 | 50,542 | 2 | 1 | — |
| 10 | 176,251 | 111,202 | 176,285 | 7 | 3 | — |
| 108 | 423,372,672,964,960,618 | 267,118,416,222,671,843 | 423,372,672,964,960,652 | 16,823,002,688,448 | 7,011,656,060,443 | 92.5545 % |
| 109 | 1,053,490,918,490,625,383 | 664,678,765,593,058,626 | 1,053,490,918,490,625,417 | 41,861,182,087,891 | 17,447,314,044,919 | 82.4871 % |
| 110 | 1,683,609,164,016,290,148 | 1,062,239,114,963,445,409 | 1,683,609,164,016,290,182 | 66,899,361,487,334 | 27,882,972,029,395 | 73.5147 % |
| 111 | 2,313,727,409,541,954,913 | 1,459,799,464,333,832,192 | 2,313,727,409,541,954,947 | 91,937,540,886,777 | 38,318,630,013,871 | 65.5183 % |
| 112 | 2,943,845,655,067,619,678 | 1,857,359,813,704,218,975 | 2,943,845,655,067,619,712 | 116,975,720,286,220 | 48,754,287,998,347 | 58.3917 % |
| **113** | 3,573,963,900,593,284,443 | 2,254,920,163,074,605,758 | **3,573,963,900,593,284,477** | 142,013,899,685,663 | 59,189,945,982,823 | **52.0403 %** |
| **114** | 4,204,082,146,118,949,208 | 2,652,480,512,444,992,541 | **4,204,082,146,118,949,242** | 167,052,079,085,106 | 69,625,603,967,299 | **46.3797 %** |
| 115 | 4,834,200,391,644,613,973 | 3,050,040,861,815,379,324 | 4,834,200,391,644,614,007 | 192,090,258,484,549 | 80,061,261,951,775 | 41.3349 % |
| 116 | 5,464,318,637,170,278,738 | 3,447,601,211,185,766,107 | 5,464,318,637,170,278,772 | 217,128,437,883,992 | 90,496,919,936,251 | 36.8388 % |
| 117 | 6,094,436,882,695,943,503 | 3,845,161,560,556,152,890 | 6,094,436,882,695,943,537 | 242,166,617,283,435 | 100,932,577,920,727 | 32.8317 % |
| 118 | 6,724,555,128,221,608,268 | 4,242,721,909,926,539,673 | 6,724,555,128,221,608,302 | 267,204,796,682,878 | 111,368,235,905,203 | 29.2605 % |

Records 113 and 114 are the pair `U`, `V` of the half-count crossing; they are **consecutive**, proved
by a determinant argument and confirmed by independent regeneration of the record sequence. The shares
are rounded from the enclosures of Section 5 and Appendix A.1; the times `M` are exact. Rebuild the
whole table with `python3 -B verification/checks/records.py`, which uses no input file.

## Reproduce it

```sh
git clone https://github.com/innerlightr-wq/collatz-multiplier-corridor
cd collatz-multiplier-corridor/verification
python3 -B verify-all.py            # quick check,  ~10 s, Python 3.9.14+, no compiler
python3 -B verify-all.py --full     # full rebuild, ~7 min, needs g++ (C++17) and GMP with gmpxx
```

Both validate every checksum first and exit **nonzero** on the first mismatch. The quick check runs in
continuous integration on every push and pull request; the full rebuild is a manually triggered
workflow. See the [verification guide](docs/verification-guide.md) for what each level establishes, and
[`verification/README.md`](verification/README.md) for the layout and the per-package commands.

**SHA-256 of the archived release assets.**

```
52c6efed8987f8943797a3d5b5ae842271e5e6df6bb131810f4273e6138131a3  Collatz-Corridor-v0.3.pdf
0e316d0b74524a73343ee62fb451c4e8562aded2f96a6af087e14e075e4040a2  Collatz-Corridor-Verification-v0.3.zip
```

The manuscript PDF here is byte-identical to the Zenodo deposit (346,608 bytes, MD5
`b664e1e47f22aedde9336f60f0a40aba`).

## What is not claimed

- **Nothing resolves the Collatz conjecture**, in either direction.
- **Nothing excludes divergence** of any orbit, or says anything about the fate of a preassigned
  integer.
- The half-count threshold is relative to the cutoff `500`. **Comparisons between finite cutoffs do
  not establish an effective approximation to the unrestricted entropy.** The corresponding threshold
  relative to unrestricted histories is undetermined, and Appendix C records that no tail bound for
  `h_∞ − h_D` is known.
- **No priority claim** is made for any statement. The one-sided record structure is classical, the
  paired dynamics and dyadic realization have precedents credited in Section 8, and a failed search is
  not evidence of novelty.

[known-limitations.md](docs/known-limitations.md) lists which ingredients are reproduced rather than
independently derived, and where the structural weak points are.

## Citation

```
Elias De Jesus. (2026). Earliest Collatz Meetings in a Shared Multiplier Corridor. Zenodo.
https://doi.org/10.5281/zenodo.25388902
```

Machine-readable metadata is in [`CITATION.cff`](CITATION.cff). Please cite the Zenodo DOI rather
than this repository; the repository tracks an evolving draft, the DOI is the fixed archived record.

## Licences

Manuscript and documentation: **CC BY 4.0** ([LICENSE-paper](LICENSE-paper)), matching the deposit.
Original verification code: **MIT** ([LICENSE-code](LICENSE-code)). The compiled PDF embeds Computer
Modern and AMS fonts under their own terms, which are not relicensed here.

## Provenance

This draft grew from research directed by Elias De Jesus, with ChatGPT, Codex and Claude assisting in
derivations, code, adversarial checking and drafting. Separate implementations provide computational
cross-checks. The results have not been refereed by a human specialist, and independent human review
is invited.
