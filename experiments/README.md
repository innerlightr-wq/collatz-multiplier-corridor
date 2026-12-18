# experiments/

Working space for exploratory computation that is **not** part of the archived manuscript or the
verification suite.

Nothing in this directory is load-bearing. The continuous-integration workflows do not run it, the
checksummed verification manifest does not cover it, and no claim in `paper/` depends on it. Code here
may be rough, slow, wrong, or abandoned.

## What belongs here

- Probes of the questions in [`docs/research-directions.md`](../docs/research-directions.md), in
  particular independent recomputations of `N_∞(603)` and `N_∞(1088)`, and tests of disjointness for
  the arithmetic-density proposal.
- Attempts at the open problems in [`docs/open-problems.md`](../docs/open-problems.md), especially
  independent reconstructions of the 50-row reverse certificate and the forced 39-step ending.
- Searches for counterexamples: an earlier admissible meeting, a profile outside the asserted support,
  an admissible comparison depth `k ≤ 10` passing the product test, a phase where inequality (5) fails.
- Scaling experiments on other initial separations and other multiplier corridors.

## What does not belong here

- Anything a result in `paper/` depends on. Promoting an experiment means deriving it independently,
  auditing it, and moving the certified part into `verification/`.
- Large generated data. Commit the program and the parameters, not the output.

## Conventions

One subdirectory per investigation, each with a short `README.md` stating the question, the command to
run, the expected runtime, and the current verdict — including a negative one. Record refutations:
a closed route is a result, and the history of this project is mostly closed routes.

Before comparing any integer against the verification suite, fix the phase convention of Section 3:
the entry interval is `[1, 1/r]` at a `B` entrance and `[1/r, v/r]` at an `A` entrance, with the local
clock restarted and the baseline odd count subtracted at every cut.
