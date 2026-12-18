# Phase 9: Package

## The file set

| File | What it is |
|---|---|
| `README.md` | headline numbers, what changed vs the previous version, reproduce block, honest status |
| `extended_abstract.md` | venue-ready: framing, results as numbered R1..Rn, what is NOT a result, dropped claims, limitations |
| `paper_skeleton.md` | journal-length outline with HYP1..HYPn mapped one-to-one to hardened claims, each with status and CI |
| `field_study_protocol.md` | how a real deployment would test the fingerprint (design, identification strategy, what would falsify it) |
| `related_work.md` | grouped literature map, every citation DOI-verified |
| `<pitch>.md` | one page for the specific human you want to collaborate with |
| `novel_ideas.md` | curated next directions, sourced from the ideation runners-up plus what the tribunal opened |
| `SHA256SUMS.txt` | checksums for every artifact |

## The README contract

Copy `assets/README_template.md`. It leads with the one-line thesis, then headline numbers with their
seed count and CI method in the heading itself ("50 seeds, 4000-resample bootstrap"), then the claims
ledger from `hardening.md`, then a file table, then a reproduce block, then **Honest status and
boundaries** as a real section with real content:

- what is within-simulation and what is not
- which endpoints are near-definitional bookkeeping, and where the empirical content actually lives
- uneven seed depth, named by claim
- unresolved gaps, marked PARTIAL or RESOLVED, with what would close them
- known text errors, marked FIXED, and remaining cross-file nits

A boundary section that is three lines of boilerplate tells a reviewer to go hunting. One that names
its own weakest claims buys credibility for the strong ones.

## The abstract's two unusual sections

Both are worth the space:

- **"What is not a result"**: kills the reader's over-reading before a reviewer does it for you.
- **"Dropped claims"**: names what the previous version said and why it is gone. Reviewers who have
  seen v1 will look for this, and its absence reads as concealment.

Number the results R1..Rn and mark each confirmed or qualified, so the skeleton and the pitch can
reference them without restating.

## Citations

Verify every one with WebSearch and WebFetch against arXiv, doi.org, or the publisher page. Citation
connectors on free tiers exhaust after a handful of queries, and model-recalled DOIs are guesses that
a reviewer will check. If a citation group is unverified at write-up time, say so in the README with
the deadline for closing it, do not ship a plausible-looking DOI.

## Optional spin-outs

Two of these turned out to be worth more than the paper:

- **A reusable library.** The simulator became a gym-style package with a stable API
  (`make(env).reset(seed).inject(attack).run(cycles).remediate(defense).observe()`), a memoryless
  control environment, and bring-your-own-data. It was validated as a **bit-exact port** of the
  original experiment (parity test, max abs diff 0.0), which is the only reason its numbers are
  citable.
- **An interactive artifact.** A single self-contained page with a client-side port of the simulator,
  the one-pager, and the verified references, so a collaborator can move the dials themselves. It made
  the pitch land in a way the PDF did not.

If you build either, consolidate into one folder with one command to serve it, and reuse your existing
style rather than inventing a look. Publishing anything public needs explicit approval first.
