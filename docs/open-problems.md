# Open problems and verification priorities

Ordered by what would most change the standing of the draft. A–C are verification targets: they ask
for independent reconstruction of things currently *reproduced* rather than independently derived.
D–F are mathematical questions.

Each item names the exact statement at issue, what currently supports it, and what a useful reply
would contain. If you take one on, please open a Discussion under *Mathematical verification* or
*Independent computational reproduction* so the work is not duplicated.

---

## A. Independent verification of the 50-row reverse certificate

**Statement.** (Manuscript Lemma 2.1.) At some time before contact, the multiplier exceeds `K₀ = 32/3`
and `(d, H)` equals `(−1, 20)` or `(−1, 29)`. Equivalently, no counted meeting exists for `K ≤ K₀`.

**Current support.** A backward search from the contact state `(0,0)` with the open multiplier
interval `(1, 11)`, using the predecessor recurrence

```
e = d + a − b,    κ = a + d₊ − e₊,    H̃ = (2H − 3^{d₊}a + 3^{d₋}b) / 3^κ,
```

keeping positive integral `H̃`, discarding `3 | H̃` when `e ≠ 0`, intersecting
`(2ℓ/3^κ, 2u/3^κ)` with `(3^{|e|}, 11)`, and applying the unit-modulo-three filters above `11/2`. The
queue closes at **50 rows** and a fresh sweep verifies all **70** nonempty inclusions; the seven rows
compatible with time one all have lower endpoint at least `2`, contradicting that both multipliers are
`3/2` there. Reproduced by `verification/packages/Collatz-Corridor/verification/timing.py`.

**Why it matters most.** This is the single input to Theorem 1 that nobody has rebuilt from the
statement alone in independent code, and the whole threshold claim rests on it. It is also small: the
state space is tiny and the arithmetic is exact rationals.

**A useful reply contains.** Your own row count and inclusion count (a different valid overestimate is
fine and expected), the row at which your search closes, and — if you disagree — the specific
predecessor transition you believe is dropped, with `(d, H)`, the input pair `(a, b)`, the resulting
`H̃`, and the interval you obtain.

---

## B. Independent derivation of the forced 39-step ending

**Statement.** From either crossing state, no counted contact occurs before step 39, exactly one
occurs at step 39, from the crossing of height 20, and the two chronological words are

```
R : 01001 (011)^9 0011100
X : 01010 (110)^9 1001101
```

with extrema `3/32` and `1` relative to the crossing multiplier and maximum displacement `20`.
Together with `t ≥ n₊ − 5` this is where the offset `34 = 39 − 5` in `M = n₊(K) + 34` comes from.

**Current support.** A forward enumeration over `1,604` states in `39` layers, testing the
intersection with `K₀ < p₀ < 11` separately at each step — a relaxation, since it permits a fresh `p₀`
at every time, so it can only add candidates. Reproduced by `timing.py --rows`.

**A useful reply contains.** Your layer count and state count, confirmation or refutation of
uniqueness at step 39, and a replay of the two words against explicit integers. If you find contact
earlier than step 39, that refutes `M = n₊ + 34` and is the most valuable possible result.

---

## C. Verification of the phase intervals, support equalities and transfer extrema

Three separate targets inside the transfer construction. Any one of them failing would collapse
inequality (3) and with it Theorem 2.

**C1. Phase intervals.** The entry interval is `[1, 1/r]` at a `B` entrance and `[1/r, v/r]` at an `A`
entrance, the local clock restarting and the baseline odd count being subtracted at every cut. Check
the two-row table: at local step `480` the `B` interval admits `303, 304, 305` and the extended `A`
interval admits only `303, 304`, because `3³⁰⁵/2⁴⁸⁰ = (32/3)r` makes the ceiling hold at *equality*;
at step `485` the lower endpoint differs instead and `A` admits `306`. **Exactly two of the 1,055
bands differ.** Fix this convention before comparing any integer: it moves the comparison in the
fifteenth significant figure and it has already caused one false objection to Theorem 2.

**C2. Support equalities.** With `z = B²³e_s`, `C = B²³A`, `u = B²³t`: that `z_s > 0`, that the
reachable profile set `𝓡` is closed under both blocks, and that `Bz`, `Cz` and `u` each have
*exactly* the support of `z`, **zero entries included**. These are checked computationally at
`D ∈ {300, 500, 700}` by two of the author's independent engines plus a third Python implementation.
They are not established by an argument, and an argument for them would be a real improvement.

**C3. Transfer extrema.** The row minima and maxima `β±, α±, γ±` and the starting weights, from which
the coarse bounds `4.50·10⁻¹⁵ < x < 4.60·10⁻¹⁵`, `0 < y < 2·10⁻¹⁶`, `0 < w < 5·10⁻¹⁵` follow by exact
cross multiplication. Verify them in a third coordinate system or a different direction of
propagation. State-set sizes to match: `417/317` at `D = 300`, `759/575` at `500`, `1053/790` at `700`.

**A useful reply contains.** Exact rational inputs, cross-multiplied comparisons rather than decimals,
and — for a support disagreement — the specific profile you find inside or outside the support, with
its coordinates and the block that reaches it.

---

## D. Effective estimation of `h_∞ − h_D`

**Question.** Exhibit an explicit `ε(D) → 0` with `0 ≤ h_∞ − h_D ≤ ε(D)`.

**Status.** Open, and the most important mathematical gap in the draft. Theorem 3 gives convergence
with **no rate**: the proof interchanges two suprema, which supplies no speed. Raising a finite cutoff
produces lower bounds on the missing rate and never an upper bound.

**What is known.** One unconditional ceiling on the target, `h_∞ ≤ H₂(log₃2) = 0.9499555… < 0.95`,
which bounds `h_∞` but not the gap. Appendix C of the manuscript proposes a sufficient condition: with
`w_D(k) = sup_x E_D(x,k)/L_D(x,k)`, if

```
Q⁻¹ + Σ_{k≥1} w_D(k) Q^{−k} ≤ 1
```

for some `Q > 1`, then `h_∞ − h_D ≤ log₂Q / (485 + 1054ρ)`. Only two terms have been computed,
`w₃₀₀(1) = 4.23360·10⁻¹⁵` and `w₃₀₀(2) = 8.75252·10⁻¹⁵`, and **two terms are not a trend**. Only about
`9.38·10⁻²⁸` of two-run returns visit the start profile at the intermediate boundary, which makes a
decomposition at that single profile a demanding test.

**Useful contributions.** A proof of the condition with explicit `Q(D) → 1`; a counterexample to any
proposed tail estimate; a comparison applicable directly to the unrestricted count; or an excursion
with no capped return between the same endpoint states, which would invalidate a direct ratio and is
useful even without an upper estimate.

---

## E. Generalization to other initial separations and multiplier corridors

**Questions.** The counting restricts to starts four apart, and the corridor to `1 ≤ C_t ≤ K` with
`K₀ < K < K₁`.

- What is the analogue of `M = n₊(K) + 34` for other even separations? The gap-four case is singled
  out only because it attains the minimum over all distinct positive starts; whether other
  separations attain it for other `K`, and with what offset, is not addressed.
- What happens above `K₁ = 3¹¹/2¹⁴`? The bound `|d| ≤ 2` used throughout comes from `K < K₁ < 11`, so
  the state space grows and the sign argument needs redoing.
- What is the analogue of the threshold `K₀ = 32/3` itself? It arises from the identity
  `P/K₀ = 3^{J_R+1}/2^{t+5}`, so the `5` in `2^{t+5}` is doing specific work.
- For the `qx + 1` maps: the single-track corridor counts are known exactly in some ranges (Winkler;
  Houze), but the paired, corridor-constrained, meeting-constrained count is not.

---

## F. Which parts of the construction transfer to other arithmetic dynamics

**Question.** The machinery has four separable ingredients. Which of them are specific to `3x+1`?

1. A **one-sided Diophantine record structure** fixing the optimal time. This needs only the
   irrationality of a logarithm ratio, and should transfer widely.
2. A **forced terminal word** from a finite reverse search. This is arithmetic-specific — it uses
   units modulo three and the exact value `K₀ = 32/3`.
3. A **block decomposition with a unimodular basis** and a Sturmian run schedule. This needs the
   particular pair `A = (485, 306)`, `B = (1054, 665)` with `det = 1`; the analogue for other systems
   is a question about continued fractions.
4. A **superadditive limit over the induced subshift**, which is the most portable ingredient.

A concrete sub-question. Section 7's subshift is the Sturmian coding of the rotation by `ρ`, and the
matrix `[[485, −306], [−1054, 665]]` has determinant `1` and carries `log₃2` to `ρ`. So `ρ` and
`log₃2` are `SL₂(ℤ)`-equivalent and share a continued-fraction tail, and the subshift is **linearly
repetitive if and only if `log₃2` is badly approximable** — an open problem. That is exactly why the
standard uniform subadditive ergodic theorem for linearly repetitive structures cannot be quoted here
and the covering argument is needed. For which other arithmetic dynamical systems does the
corresponding equivalence make the standard theory available?
