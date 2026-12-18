# Earliest Collatz meetings in a shared multiplier corridor

Elias De Jesus · Discussion draft v0.2 · 17 December 2026

Two shortcut Collatz paths start at different positive integers. We require their multiplicative coefficients to stay between 1 and K at every step. A counted meeting means that both values and cumulative odd counts first agree. When is the earliest such meeting, and how many paired parity words realize it?

For the count we use starts four apart. We compare two bounds, 300 and 500, on the scaled displacement H defined on page 2. At successive record times the smaller cutoff retains 52.04% and then 46.38% of the larger count. The second time is the first at which it retains less than half. The calculation uses finite integer transfers and a short inequality. Nobody needs to iterate a trajectory for 4.2 quintillion steps.

## What changed in v0.2

The cutoff, transfer rules and crossing are unchanged. Section 4.1 distinguishes a return to the initial state at a prescribed cut from a sum over every boundary profile with a valid continuation. Section 5 now spells out both signed bounds and the terminal term. The new boundary test also compares four full meeting counts measured in shortcut time. The exact results at those two records give a useful check of the size of the effect. The proof over all records requires the uniform inequalities of Section 4.

Products follow chronological order from left to right, with starting states indexing rows. The comparison column is evaluated by applying the rightmost matrix first. The displacement cap is applied directly to the integer H at each step. P supplies the multiplier constraint. The data and code for the previous three cutoff tables are unchanged.

## Invitation to test the draft

Please try to find a missing predecessor, an inadmissible splice, a state with the wrong support, or an earlier arithmetic record that changes the conclusion. A reproduction in different coordinates or a reference to earlier equivalent results would also help. The most useful reports include a checkable example or a short proof.

- **Pages 2–7** give the timing and finite counting results. These are the first review targets.
- **Pages 8–9** give a separate proof about limits along the records. Questions about this argument can be considered independently of the finite comparison.
- **Page 10** lists related work, sources and research assistance. The two citations identified as secondary still need direct comparison with their originals.
- **Appendix A** gives tighter numerical bounds and later substitution times. **Appendix B** contains proposed extensions. **Appendix C** asks for an effective bound on the gap to the unrestricted rate. No estimate for that full tail is claimed.
- This comparison concerns optimal finite histories. It gives no conclusion on divergence of any specified Collatz orbit. The threshold refers to the share relative to the cutoff of 500. The corresponding threshold relative to unrestricted histories remains undetermined.

## Reproduce the checks

Extract the ZIP and change into the directory containing this README. Use Python 3.9 or later with assertions enabled. The Python checks use only the standard library. Work offline. Read the scripts before running them. The commands check the manifest first and compare regenerated output with the included transcripts. Verified hashes establish file consistency within this bundle.

| Command | What it does |
| --- | --- |
| `python3 -B verify.py` | Rebuilds the timing certificate and early records, replays integer pairs, checks the crossing, log bounds, figure, profile computations, ratios and long return. It uses supplied extrema and large count tables. |
| `python3 -B verify.py --boundary` | Focuses on Section 4.1. Rebuilds the individual return and continuation counts in C++17/GMP, regenerates four direct meeting counts and prints the numerical comparisons. Uses the supplied min/max tables to check containment. |
| `python3 -B verify.py --independent` | Adds a separate Python transfer calculation in different coordinates for 300 and 500, compares each exact extremum and starting weight, regenerates the witness table and tests the proposed decoder on examples. |
| `python3 -B verify.py --build` | Includes the boundary calculation and a C++17 rebuild of the extrema for 300, 500 and 700, and of six direct counts at the two smaller test lengths 25,815 and 50,542. |
| `python3 -B verify.py --extended` | Includes the C++ rebuild and regenerates the one-run and two-run tables for 31, 300 and unrestricted displacement. These tables test Appendix C. |

The boundary, build and extended commands require g++, GMP and the C++ interface to GMP, including headers and libraries. They compile in a temporary directory. Flags may be combined. A complete run uses `python3 -B verify.py --independent --extended`. Allow several minutes, depending on hardware. The final line should read `Requested checks passed.` A successful run means the specified computations agree. The proofs and identification of the counted objects still require review.

To check a single question, run the relevant script inside `verification/` with `python3 -B`. These are the main entry points.

| Question | Files |
| --- | --- |
| Does the reverse closure exclude an earlier meeting? | `Timing.md`, `timing.py --rows`, `early.py` |
| Can the listed profiles be realized by actual integers? | `pairs.tsv`, `replay.py`, `make_witnesses.py` |
| Which profiles are counted at a cut? | `boundary.cpp`, `boundary.txt`, `boundary.py`, `boundary.log` |
| Can the half-count threshold be reproduced without using the supplied tables? | `Alternate-check.md`, `alternate_caps.py` |
| Do the two implementations agree on each rational bound? | `compare_raw.py`, `bounds.cpp`, `hi300.txt`, `hi500.txt` |
| Do the coarse proof and the fine enclosures agree? | `crossing.py`, `intervals.py`, `figure.py`, `terminal.cpp` |
| Which return substitutions survive? | `profile_layers.py`, `reachable.py`, `encode.py` |
| What is known about excursions? | `long_loop.py`, `long-loop.txt`, `ratios.py`, `loops.cpp` |

The alternate transfer still uses the timing and schedule established in the note. To avoid inheriting those assumptions, first derive the schedule and forced ending directly from the two paths. In the C++ loop tables, 0 denotes an unrestricted cutoff. The raw coefficient files use exact integers. Their B, C and T lines each give a minimum numerator and denominator followed by a maximum numerator and denominator. T refers to the column after the 23 preceding B blocks. The final line gives the starting weight.

## Direct checks of Section 4.1

The C++ driver computes forward rows and backward columns and takes their dot products. The raw file `boundary.txt` contains integers. Each R row gives D, total number of B blocks, number before A, and the s-return count. Each K row gives D, the length k of the following B string, the number of contributing profiles, the numerator and denominator of the quotient in Section 4.1, and the contributions of s and (1,2,169) to that numerator. The last B row for each D supplies the s-return count through 24 copies of B.

For a short test, compare the R rows with 23 B blocks and 0 or 23 before A. Then compare the K rows at k = 0 and k = 23. The latter division allows different states at the cut. Their total contribution is required for the starting-state quotient. The all-state bounds come separately from `bounds.cpp` or `alternate_caps.py`.

To print results from the included data use `python3 -B verification/boundary.py`. To compute the transfer bounds in Python without reading any archived data use `python3 -B verification/alternate_caps.py`. The latter checks its own output by exact arithmetic. The word “Matched” in the top-level runner means that a newly computed output also agrees with a stored transcript.

## Reporting a discrepancy

Include the draft version, section and equation, the exact claim at issue and your own result. For a computational example give the command, software versions, input and smallest failing trace. For a path include the starting gap, phase or record, cutoff, local time, odd counts, H, and the expected and observed next state. For a literature match include the source, version, theorem number and the correspondence of hypotheses. Please indicate which parts of the note the issue would affect.

## Typesetting

**Note for the v0.3 release.** The superseded v0.2 PDF and LaTeX source have been removed from this directory; the manuscript of record is `Collatz-Corridor-v0.3.pdf` at the top level of the release, and its source is `Collatz-Corridor-v0.3.tex` beside it. Everything else in this directory is unchanged, and the figure coordinates are still reproduced in `verification/figure.log`. Because two files were removed, `SHA256SUMS` in this directory was regenerated to cover exactly what is shipped here; it is no longer the manifest issued with the standalone v0.2 distribution. Recompiling inside the distribution may change the PDF hash. Use an unmodified extraction for verification.
