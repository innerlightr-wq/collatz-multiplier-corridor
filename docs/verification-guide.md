# Verification guide

How to check this work, in increasing order of effort, and what each level actually establishes.

## Level 0 — read the two commands

```sh
cd verification
python3 -B verify-all.py          # quick check,  ~10 s, no compiler
python3 -B verify-all.py --full   # full rebuild, ~7 min, needs g++/GMP
```

Both validate every checksum first, exit **nonzero** on the first mismatch, and end with a single
pass/fail line. Run Python with assertions enabled: the scripts refuse to run under `-O`. The floor
is 3.9.14, not 3.9.0: the checks call `sys.set_int_max_str_digits`, backported in that release.

| Requirement | Quick | Full |
| --- | --- | --- |
| Python 3.9.14+ (standard library only) | yes | yes |
| `g++` with C++17 | no | yes |
| GMP with the C++ interface (`libgmp-dev`, `libgmpxx4ldbl` on Debian/Ubuntu) | no | yes |
| Network | no | no |
| Typical runtime | 9–12 s | 7–8 min on a modern desktop; 10–20 min on a CI runner |
| Disk | ~4 MB | ~4 MB plus temporary build directories |

Continuous integration runs the quick check on every push and pull request. The full rebuild is a
manually triggered workflow, because it compiles five C++17/GMP programs and regenerates several
thousand-digit integer tables.

## Level 1 — reproduce the stored computations

This is what the quick check does. It replays every integer table and every transcript in the three
packages and reruns the four independent checks, comparing output line by line.

A pass at this level means **the stored integers are self-consistent and the scripts reproduce them**.
It does not re-derive anything from the mathematics.

## Level 2 — regenerate every integer from source

This is the full rebuild. It recompiles `boundary.cpp`, `terminal.cpp`, `bounds.cpp`, `loops.cpp`,
`phase.cpp`, `columns.cpp` and `clock.cpp`, runs two *independent* transfer engines against each
other, and checks all 72 extremal fractions and all 12 starting weights exactly. It also regenerates
the four full-clock meeting counts forward in the original shortcut clock, with no block structure, no
phase, no transfer quotient, no reverse search and no prescribed ending.

A pass here means **two independently written implementations agree on every rational extremum**. That
is strong evidence against an implementation error and no evidence at all about the proofs.

## Level 3 — the four independent checks

Run individually from `verification/checks/`:

```sh
python3 -B records.py            # upper records of log_3 2 from rigorous rational bounds, no input file
python3 -B figure_and_ratio.py   # the three coarse bounds, all 11 figure points, the exact cross-ratio
python3 -B small_example.py      # replays M = 118 on a 117-bit pair, then recounts N_D(118)
python3 -B aux_checks.py         # extrema equality, the entropy ceiling, the unconstrained gap-four minimum
```

`records.py` is the one worth running first: it takes **no input whatsoever**, derives `log₃2` to 220
correctly-rounded digits widened by one ulp, and regenerates the record denominators
`1, 3, 11, 19, 84, 569, 1054, 25781, 50508, 176251, …` by an exact Stern–Brocot recursion. It then
locates the two records of Theorem 2 as records **113 and 114**, confirming their adjacency without
touching any supplied data, and recovers both `(p−1, j)` pairs digit for digit.

## Level 4 — re-derive it yourself

This is the level the project actually needs. See [open-problems.md](open-problems.md) for the
prioritized list. The three ingredients most worth an independent reconstruction are the fifty-row
reverse certificate of Lemma 2.1, the forced 39-step ending, and the support equalities behind
inequality (3).

Before comparing any integer with an independent implementation, **fix the phase convention**:

> The entry interval is `[1, 1/r]` at a `B` entrance and `[1/r, v/r]` at an `A` entrance. The local
> clock restarts at every cut and the block's baseline odd count is subtracted, while the boundary
> state carries through unchanged.

Using one interval globally over a 1,054-step length instead changes exactly two of the 1,055 bands,
at local steps `480` and `485`, because `3³⁰⁵/2⁴⁸⁰ = (32/3)r` makes the `B` ceiling hold at *equality*
for the count `305`. Two layers out of 1,055 move the comparison in its fifteenth significant figure.
An earlier independent review reproduced every supplied figure except those affected by this, and the
entire discrepancy traced to those two layers. If your numbers differ from the repository's in the
fifteenth digit, check this before anything else.

## Checksums of the archived release assets

The archived baseline is the Zenodo deposit at
[10.5281/zenodo.25388902](https://doi.org/10.5281/zenodo.25388902). Verify the assets attached to the
`v0.3` GitHub release against:

```
52c6efed8987f8943797a3d5b5ae842271e5e6df6bb131810f4273e6138131a3  Collatz-Corridor-v0.3.pdf
0e316d0b74524a73343ee62fb451c4e8562aded2f96a6af087e14e075e4040a2  Collatz-Corridor-Verification-v0.3.zip
```

The manuscript PDF is byte-identical to the file deposited on Zenodo (346,608 bytes, MD5
`b664e1e47f22aedde9336f60f0a40aba`). The verification ZIP is the self-contained archived package; the
repository re-lays out the same material with the manuscript under `paper/`, so
`verification/SHA256SUMS` is regenerated for the repository layout and differs from the ZIP's
top-level manifest by path only.

## What a passing run does not mean

- It does not review a single proof.
- It does not confirm that the counted object is the one the manuscript says it is.
- It does not check the literature comparison.
- It says nothing about the Collatz conjecture, and nothing about divergence of any orbit.
- Agreement in leading decimals certifies nothing here. Section 4.1 of the manuscript shows that an
  isolated-return product, which is a *different quantity* smaller by a factor of about `10²⁷`,
  nevertheless reproduces the first three significant figures of the cross-cutoff ratio. If you are
  comparing against the repository, compare exact fractions.
