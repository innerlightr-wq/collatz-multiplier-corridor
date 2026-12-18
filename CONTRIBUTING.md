# Contributing

This is an ongoing mathematical discussion draft. **Independent verification, counterexamples and
mathematical feedback are welcome**, and a short reproducible counterexample is the single most
valuable contribution anyone can make.

You do not need permission to disagree, and you do not need to be right. A careful objection that
turns out to be wrong is still useful; several of this project's own objections were withdrawn after
being traced to a convention.

## Before you start

**Fix the phase convention.** The entry interval is `[1, 1/r]` at a `B` entrance and `[1/r, v/r]` at an
`A` entrance, the local clock restarts at every cut, and the block's baseline odd count is subtracted
while the boundary state carries through unchanged. Using one interval globally instead changes exactly
two of the 1,055 bands — at local steps 480 and 485, because `3³⁰⁵/2⁴⁸⁰ = (32/3)r` makes the `B`
ceiling hold at *equality* for the count 305. Two layers out of 1,055 move the comparison in its
fifteenth significant figure. **If your numbers differ from the repository's in the fifteenth digit,
check this first.** An earlier independent review reproduced every supplied figure except those
affected by this convention.

**Compare exact fractions, not decimals.** Agreement in leading decimals certifies nothing here.
Section 4.1 of the manuscript shows that an isolated-return product — a *different quantity*, smaller
by a factor of about `10²⁷` — still reproduces the first three significant figures of the cross-cutoff
ratio.

**Run the suite.** `cd verification && python3 -B verify-all.py` takes about ten seconds and needs no
compiler. See [`docs/verification-guide.md`](docs/verification-guide.md) for what each level of
checking actually establishes.

## Where to put what

| You have | Use |
| --- | --- |
| A question about a proof, a definition or a theorem statement | **Discussions → Mathematical verification** |
| A counterexample, a wrong sign, a missing predecessor, an error | **Issue** — mathematical verification template |
| An independent reimplementation, matching or not | **Discussions → Independent computational reproduction**, or an issue if it disagrees |
| A prior reference, an equivalent earlier result, a correction to a citation | **Discussions → Related literature**, or an issue — literature template |
| Progress on an open problem or a proposed extension | **Discussions → Open problems and extensions** |
| A verification run that fails or an environment problem | **Issue** — computational reproduction template |

See [`docs/open-problems.md`](docs/open-problems.md) for the prioritized list. Items A, B and C ask for
independent reconstruction of things currently reproduced from the author's code rather than derived
independently; those are the highest-value contributions. Please say in a Discussion if you are taking
one on, so the work is not duplicated.

## What a useful report contains

For a **mathematical** objection:

- the draft version and the **exact section, theorem or equation** at issue,
- the statement you believe is wrong, quoted,
- your own result, and the shortest input exhibiting the difference,
- for a path: the starting gap, the phase or record, the cutoff `D`, the local step, both count
  offsets, the displacement `H`, and the **expected and observed** next state,
- which other parts of the draft the issue would affect, if it holds.

For a **computational** report:

- the exact command, including flags,
- Python version, compiler version, GMP version, operating system,
- the expected output and the observed output, verbatim,
- the smallest failing trace, not the whole log.

For a **literature** report:

- the source with a resolvable link, and the **version** you read,
- the theorem, proposition or page number,
- the correspondence of hypotheses: the map, the meeting definition, the start gap, whether the
  corridor is imposed on one path or both, what is optimized, and the counting unit,
- whether you read the primary source or a secondary citation of it.

## Scope

Four things are outside the scope of this repository, and issues about them will be closed with a
pointer here:

1. **Proofs or disproofs of the Collatz conjecture.** Nothing in this work bears on it. Please do not
   open issues proposing one.
2. **Claims about divergence of a particular orbit.** The corridor constrains finite prefixes of two
   trajectories; it says nothing about the fate of a preassigned integer.
3. **Priority disputes.** No priority is claimed here for any statement. If something is prior art,
   open a literature report and it will be credited — that is a correction, not a dispute.
4. **Extrapolating from finite cutoffs to unrestricted entropy.** Comparisons between `D = 300` and
   `D = 500` do not give an effective approximation to `h_∞`. See
   [`docs/known-limitations.md`](docs/known-limitations.md).

## Changes to the repository

- **`paper/` is archived.** It matches the Zenodo deposit byte for byte and is not edited in place. A
  correction to the manuscript becomes a new version with a new deposit, recorded in `CHANGELOG.md`.
- **`verification/` is checksummed.** Any change there must leave both commands passing and the
  manifests regenerated. Verification failures must produce nonzero exit codes.
- **`experiments/` is free.** Rough work is welcome there; nothing in it is load-bearing, and nothing
  in `paper/` may come to depend on it. Promoting an experiment means deriving it independently,
  auditing it, and moving the certified part into `verification/`.
- **`docs/research-directions.md` holds proposals, not theorems.** Nothing there will be promoted
  without an independent derivation and a written audit.

## Conduct

Be precise and be plain. Criticism of the mathematics is the purpose of this repository; make it about
the mathematics. Reports that state a disagreement clearly, with a reproducible trace, get a
substantive reply.
