# Phase sensitivity and the least comparison depth

Discussion supplement to *Earliest Collatz meetings in a shared multiplier corridor*, v0.2, Sections 3–5. Elias De Jesus, 18 December 2026.

This package checks the phase bands and the transfer estimates for the two cutoffs 300 and 500. It takes the timing law, the prescribed schedule and the adjacent record data from the main draft. Independent review is welcome. The earlier draft is unchanged.

## What the minimum means

All physical runs still contain 23 or 24 copies of B followed by A, with the final A shortened for the terminal count. The auxiliary integer k controls only the comparison column. The same k is used for both cutoffs. The certificate bounds the B, C and terminal columns separately by their extremal row ratios, then compares the resulting upper and lower products at U and V. Within this family 11 is the least depth that certifies the crossing. Other comparison columns, restrictions of the state space, grouping of factors, or different estimates may have different costs.

## Reproduction

The PDF and its self-contained LaTeX source are in the top directory. From that directory, run any of the checks below. Python 3.9 or later is needed. Keep assertions enabled. The two compilation commands also use g++, C++17 and GMP with C++ headers and libraries. All executables are built in temporary directories. Rebuilding can take several minutes.

| Command | What it tests |
| --- | --- |
| `python3 -B check.py` | Checks every phase layer with exact fractions, then uses the enclosed integer outputs to verify the cancellation identity and inequalities. |
| `python3 -B check.py --rebuild` | Rebuilds the phase counts and the column tables before checking the same deductions. It compares all output integers with the stored data. |
| `python3 -B second.py` | Recomputes the extrema with the separate transition code from v0.2. It compares all 72 extremal fractions and all 12 starting weights exactly. |

The first transfer engine, in `verification/columns.cpp`, constructs the one-step transitions from pairs of representative integers. It permits signed displacements and grows a set from s until it is closed under both A and B. The second engine, in `verification/second/`, works directly with the scaled displacement recurrence and checks closure of the profiles reached after k copies of B. Both test the zero entries when comparing the column supports. The alternative implementation's diagnostic spread values are informational only.

The two raw d-files contain one row per depth and operator. Each row begins with D, k, the letter B, C or T, the number of reachable states and the number of positive entries. Three groups then give the minimum, maximum and starting quotient, each as three state coordinates, numerator and denominator. T identifies the column u of Section 4, including the 23 leading B blocks. For the terminal factor, the checker multiplies by the starting weight before taking the cross-cutoff ratio. The phase table lists each rule, D, numerator or denominator, k, elapsed steps, baseline count and exact return count.

The two-record argument in the PDF covers all smaller admissible depths by positivity, even those absent from the tables. The checks do not derive the meeting classification afresh. They make no assertion about individual infinite orbits.

## A challenge for a reviewer

Try to find an admissible depth at most 10 for which the specified upper product at U is below two. Check whether multiplying the B inequalities by a nonnegative power of B preserves their order, whether the support requirement justifies the maximum-ratio argument, and whether the terminal factor is bounded in the stated direction. At depth 11 check the slight relaxation in the y bound. Please report any failing inequality with the cutoff, depth, profile, and exact rational inputs.

AI assistance in derivation, code and writing is disclosed in the main draft. The scripts and this supplement are supplied for independent testing.
