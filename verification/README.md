# Verification suite

Everything asserted in the manuscript that is a finite computation can be rebuilt from this
directory. Read the scripts before running them. Work offline; nothing here needs a network.

## Two commands

```sh
python3 -B verify-all.py          # quick check   — no compiler needed, about 10 seconds
python3 -B verify-all.py --full   # full rebuild  — recompiles every C++ program, 7–15 minutes
```

Both validate the manifest in this directory and each package's own `SHA256SUMS` before running
anything, and both exit nonzero on the first mismatch. The last line is a single pass/fail statement.

| | Quick check | Full rebuild |
| --- | --- | --- |
| Python | 3.9.14 or later, assertions enabled (do not pass `-O`) | same |
| C++ | not needed | `g++` with C++17, GMP and `gmpxx` headers and libraries |
| Runtime | ~10 s | ~7 min on a modern desktop, longer in CI |
| What it does | replays every stored integer table and transcript, reruns the four independent checks | additionally regenerates every raw integer from source, including all transfer extrema, the phase counts, the four full-clock meeting counts and the long one- and two-run tables |

On Debian or Ubuntu the full rebuild needs `g++ libgmp-dev libgmpxx4ldbl`. The suite has been run on
Linux with Python 3.14 and GCC 16, and in GitHub Actions on Python 3.9, 3.11, 3.12 and 3.13; it
uses only the standard library on the Python side. The floor is 3.9.14 rather than 3.9.0 because
the checks call `sys.set_int_max_str_digits`, which was backported in 3.9.14.

## Layout

| Path | Contents |
| --- | --- |
| `verify-all.py` | the driver for everything below |
| `SHA256SUMS` | manifest of this directory, regenerated for the repository layout |
| `checks/` | four independent checks written for v0.3, with their reference transcripts |
| `packages/Collatz-Corridor/` | the v0.2 verification distribution: timing certificate, witnesses, transfer tables, figure and ratio computations, C++17/GMP programs |
| `packages/Corridor-Depth-Verification/` | the comparison-depth supplement behind Proposition 6.1, with two independent transfer engines |
| `packages/Corridor-Phase-Checks/` | the phase diagnostic, the 480/485 band table and the four full-clock meeting counts |

Each package keeps its own `README.md` and its own entry points, and the paths inside the packages
are unchanged so that their documented single-question commands still work, for example

```sh
(cd packages/Collatz-Corridor && python3 -B verify.py --independent --extended)
(cd packages/Corridor-Depth-Verification && python3 -B check.py --rebuild && python3 -B second.py)
(cd packages/Corridor-Phase-Checks && python3 -B check.py --rebuild --reference ../Collatz-Corridor/verification)
```

`packages/Corridor-Depth-Verification/` and `packages/Corridor-Phase-Checks/` are byte-for-byte
extracts of the distributions they came from, with their issued manifests intact.
`packages/Collatz-Corridor/` is the same except that the superseded v0.2 PDF and LaTeX source have
been removed — the manuscript of record is in `paper/` — so its `SHA256SUMS` was regenerated and its
`README.md` records the change. No verification program, data file or transcript was altered in any
package.

## The four independent checks

These were written from the definitions in the manuscript and read no result from the packages
except the raw integer tables they are checking.

| Script | What it establishes |
| --- | --- |
| `checks/records.py` | Regenerates the upper records of log₃2 from rigorous rational bounds on ln 2 and ln 3, with **no input file at all**. Reproduces the denominators 1, 3, 11, 19, 84, 569, 1054, 25781, 50508, 176251, …; confirms that n = 19 gives 3¹²/2¹⁹ = K₁/K₀ exactly; and finds the two records of Theorem 2 as records **113 and 114**, hence consecutive, with both (p−1, j) pairs matching the manuscript digit for digit. |
| `checks/figure_and_ratio.py` | Re-derives the three coarse bounds of Section 5 by exact cross multiplication, rebuilds all eleven points of Figure 1 from the extrema alone, and compares the direct full-meeting cross-ratio with the depth-23 starting-state excess as exact fractions. |
| `checks/small_example.py` | Replays the smallest admissible record, M = 118, by applying the shortcut map to a 117-bit integer pair, then recounts N_D(118) with an independent dynamic program. |
| `checks/aux_checks.py` | Tests whether the depth-23 row extrema coincide as fractions (they do not), checks the entropy ceiling H₂(log₃2) numerically, and finds the earliest counted gap-four meeting with no corridor constraint. |

## What a passing run does and does not mean

A pass means the specified computations agree with the stored integers and with each other. It does
not review the proofs, the identification of the counted objects, or the literature comparison.
Several ingredients — Lemma 2.1's fifty-row reverse certificate, the forced 39-step ending, the
support equalities behind inequality (3) — are *reproduced* here from the author's code rather than
independently re-derived. `docs/open-problems.md` lists those as the first targets for outside work.

## Reporting a discrepancy

See `CONTRIBUTING.md` at the repository root. Fix the phase convention of Section 3 before comparing
any integer across implementations: the entry interval is [1, 1/r] at a B entrance and [1/r, v/r] at
an A entrance, with the local clock restarted and the baseline odd count subtracted at every cut.
