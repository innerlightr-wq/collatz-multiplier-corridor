# Changelog

All notable changes to this draft. Versions correspond to the archived Zenodo deposits; the
repository tracks the evolving draft, the DOI is the fixed record.

## [v0.3] — 2026-12-18

Archived at [10.5281/zenodo.25388902](https://doi.org/10.5281/zenodo.25388902) (CC BY 4.0), concept
DOI [10.5281/zenodo.25388901](https://doi.org/10.5281/zenodo.25388901). First public release of this
repository. 17-page manuscript.

```
52c6efed8987f8943797a3d5b5ae842271e5e6df6bb131810f4273e6138131a3  Collatz-Corridor-v0.3.pdf
0e316d0b74524a73343ee62fb451c4e8562aded2f96a6af087e14e075e4040a2  Collatz-Corridor-Verification-v0.3.zip
```

The PDF in `paper/` is byte-identical to the Zenodo deposit (346,608 bytes, MD5
`b664e1e47f22aedde9336f60f0a40aba`).

### Added

- **Section 6, Proposition 6.1** — the least comparison depth. Eleven auxiliary `B` blocks suffice to
  certify the half-count crossing, and every admissible depth `k ≤ 10` fails the product test. Scoped
  precisely: `C = B²³A` and `u = B²³t` stay fixed, only the comparison column `z_k = B^k e_s` varies,
  the same auxiliary `k` is used at both cutoffs, and the physical runs still contain 23 or 24 copies
  of `B`. The depth-23 proof of Theorem 2 is unchanged and remains primary.
- **An unconditional ceiling** `h_∞ ≤ H₂(log₃2) = 0.9499555… < 0.95`, in Section 7. Follows because
  the corridor forces `J_t ≥ t log₃2` and the partner word is determined by the reference word, so
  the paired count is dominated by the single-track corridor count; the bound itself is due to Houze.
- **A remark on why the standard hypothesis is unavailable.** The matrix `[[485,−306],[−1054,665]]`
  has determinant 1 and carries `log₃2` to `ρ`, so the two are `SL₂(ℤ)`-equivalent and share a
  continued-fraction tail. The Sturmian subshift of Section 7 is therefore linearly repetitive **iff
  `log₃2` is badly approximable** — an open problem — which is exactly why the uniform subadditive
  ergodic theorem for linearly repetitive structures cannot be quoted in place of the covering
  argument.
- **A small replayed example**, `M = 118`, with the 117-bit witness pair, `max|H| = 31`, the peak at
  step `79 = M − 39`, and an independent recount giving `N₃₁(118) = 27,000` and
  `N₄₁ = N₃₀₀ = N₅₀₀ = 1,177,358`.
- **Four independent checks** in `verification/checks/`, including a regeneration of the upper records
  of `log₃2` from rigorous rational bounds with no input file, which locates the two records of
  Theorem 2 as records 113 and 114.

### Changed

- **The phase convention is now a boxed statement** in Section 3, with the two-row band table at local
  steps 480 and 485 and the identity `3³⁰⁵/2⁴⁸⁰ = (32/3)r` that makes the `B` ceiling hold at
  equality. Its omission from v0.2 caused a false objection to Theorem 2 in an independent review; the
  entire discrepancy traced to two of the 1,055 bands.
- **Section 4.1 rewritten** around why multiplying isolated returns misses histories: `π_D ≈ 9.38·10⁻²⁸`
  means a single forced return discards all but one part in `10²⁷`, and the near-cancellation of the
  two `π_D` is why leading decimals agree anyway — so agreement in leading decimals certifies nothing.
- **The exact difference** between the direct full-meeting cross-ratio and the depth-23 starting-state
  excess is now given as `5.896·10⁻⁷⁴`, in place of "less than `10⁻⁴⁰`".
- **Notation disambiguated.** `κ` is the one-step exponent of equation (1) and `k` is reserved for the
  comparison depth; the reverse-search displacement is `H̃`, freeing `G` for the log ratio alone;
  Section 7 uses `Φ_k` and `Γ_p`. A notation table was added to Section 1.
- **Sharpness of 31 restated correctly** as the *least attainable* maximum displacement over optimal
  gap-four histories, not the maximum over all of them — at `M = 118` the largest is `41`.
- **References checked against primary records.** Said Duran and Leen are now primary citations rather
  than cited through a secondary source; the shared constant `34` with Weaver's gap-four construction
  is addressed directly (with no corridor the earliest counted gap-four meeting is at step 8, witness
  `Y = 17`); Grigorchuk–Lenz–Nagnibeda–Sell, Damanik–Lenz and Winkler were added. Houze is cited by the
  primary SSRN DOI `10.2139/ssrn.7671945`, confirmed against Crossref metadata.
- **Appendices restructured** into proved refinements (A), proposals labelled by evidence (B), and the
  open quantitative question (C), with B.1's unverified step and B.2's weak link named in the text.
- **Figure 1** now labels both axes and the half-count line, and its caption states that the times are
  exact while only the shares are rounded.

### Removed

- The Rayleigh-quotient explanation of the depth-6 agreement. Appendix A.2 gives the exact
  cancellation identity instead, together with the fact that the all-row interval for `x` at `k = 6`
  contains zero.

### Fixed

- The digit counts of the four full-clock meeting counts are 2,933 and 5,774, not the figures stated
  in an earlier draft of this revision.

## [v0.2] — 2026-12-17

Not deposited separately. Introduced Section 4.1 — the distinction between a return to the initial
state at a prescribed cut and a sum over every boundary profile with a valid continuation — spelled
out both signed bounds and the terminal term in Section 5, and added the four full meeting counts
measured in shortcut time. The cutoff, transfer rules and crossing were unchanged from v0.1. Its
verification distribution is preserved in `verification/packages/Collatz-Corridor/`, minus the
superseded manuscript files.

## [v0.1] — 2026-12

Not deposited separately. First complete statement of the timing law, the forced ending, the transfer
construction and the half-count crossing.
