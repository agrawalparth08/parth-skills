---
name: research-cycle
description: "AI-Scientist-style research loop. Runs the full arc: frame a question, ideate and score candidates, pre-register a falsifiable plan with anti-over-determination controls, build a deterministic experiment, measure, get refuted by an independent model, revise honestly, harden with bootstrap CIs and disjoint-seed replication, and package for a venue. Use whenever the ask is to research a question, propose and test a mechanism, run an experiment or hypothesis, stress-test a claim, harden a result, write an extended abstract or paper skeleton, or run an adversarial review of research. Triggers include \"research this\", \"test whether\", \"run a research cycle\", \"propose a method and measure it\", \"is this claim real\", \"harden this result\", \"AI scientist\", \"peer review my experiment\"."
version: 1.0.0
---

# Research Cycle

The method behind the public `memory-hysteresis` project
(https://github.com/agrawalparth08/memory-hysteresis). It is built around one conviction: **a result does not exist
until a different model has tried to kill it and failed.** In that program, adversarial review
reversed two of six headline results and exposed two flagship numbers of an external package as true
by construction. Assume yours is next.

## The arc

| # | Phase | Output | Read before running |
|---|---|---|---|
| 0 | Frame | question + theory anchor + who reads it | this file |
| 1 | Ideate (optional) | `ideation-output.json`, scored candidates | `references/preregistration.md` |
| 2 | Pre-register | `PLAN.md`, written **before any code** | `references/preregistration.md` |
| 3 | Build | one deterministic script per hypothesis family | `references/experiment.md` |
| 4 | Control | controls run and pass, or the result is discarded | `references/controls.md` |
| 5 | Refute | independent-model review that executes the code | `references/adversarial-review.md` |
| 6 | Revise | `REVISION_LOG.md`, claims corrected not defended | `references/adversarial-review.md` |
| 7 | Harden | CIs, sweeps, disjoint-seed replication, claims ledger | `references/hardening.md` |
| 8 | Tribunal (high stakes) | `*_adjudication.md`, concessions on record | `references/adversarial-review.md` |
| 9 | Package | README, abstract, skeleton, verified citations | `references/packaging.md` |

Phases 5 and 6 are never optional. Phase 8 fires when the work is going to a venue, a professor, or
a public URL. Everything else scales with stakes.

## Non-negotiables

1. **Pre-register before code.** Thesis, constructs, primary metric, controls, and the numeric
   success bar go in `PLAN.md` first. A bar written after seeing results is not a bar.
2. **The builder never reviews.** Reviewer model must differ from the builder model, must be told to
   refute rather than praise, and must run the code, not just read it.
3. **Re-attribute, do not patch.** When review breaks a claim, change what the claim says. The v1
   rise in H(g) was re-stated as needing two conditions (severing AND accumulation) instead of being
   quietly fixed. That made the paper stronger and gave it a second mitigation.
4. **Withdrawn claims stay in the record.** Cycle 3 withdrew C1 and C2 in the log rather than
   deleting them. The record is tamper-evident or it is marketing.
5. **New version, new folder.** `-v1`, `-v2`, never overwrite. Old numbers must stay reproducible.

## Laws learned the hard way

Encode these in every write-up. Each one cost a reversal.

- **Levels are coordinates, not constants.** `H(g=8)=0.549` is a baseline coordinate set almost
  entirely by one parameter. Report the parameter alongside, and report a design law instead of a
  critical constant when you can derive one.
- **Say which parts are bookkeeping.** Endpoints like "perfect lineage restores everything" are
  near-definitional bounds, not findings. Label them as the bounds the effect lies between. The
  empirical content is the interior, the dissociations, and the dose-response.
- **Prefer the dose-response to the threshold.** The "fails past g>=10" threshold was a single-seed
  artifact. The smooth curve survived.
- **Score-space persistence is not harm.** H overstated decision harm by 10x to 25x. Co-report the
  decision-level residual, and check whether the harm survives a human in the loop (a top-5 shortlist
  had exactly zero regret while top-1 automation did not).
- **Quote the worst case for anything called a certificate.** Bounded memory averaged 0.096 and its
  worst case was 0.266.
- **Non-replication is a result.** The cross-entity gamma gap did not replicate. It shipped as an
  honest non-replication with the mechanism that explains it.
- **Check the sweep can move the measured quantity.** A sweep that structurally cannot is a failed
  manipulation check wearing a table.
- **Verify citations with WebSearch/WebFetch against arXiv, doi.org, or the publisher.** Citation
  connectors on free tiers run out after a handful of queries. Model-recalled DOIs are guesses.

## Model routing

Builder and reviewer must be different models.

| Work | Model |
|---|---|
| Framing, pre-registration, final claims | session model (fable-5.2 / opus-5.5) |
| Experiment code, sweeps, bulk runs | sonnet-5.5 subagents, low effort |
| Adversarial review, tribunal threads | a model that did **not** build it — `opus` or `fable` |
| Wide hardening (30+ agents) | `Workflow` fan-out, one bounded conversation per agent |

Long hardening runs go through `Workflow`, not one giant interactive session: each `agent()` call
caps its own prefix growth.

## Folder layout

```
research/<topic>-v<N>/
  PLAN.md               pre-registration, written first
  README.md             headline numbers + honest boundary
  REVISION_LOG.md       every review issue and what changed
  <hypothesis>.py       deterministic experiment, one per family
  <hypothesis>_results.tsv
  <hypothesis>_console.txt
  SHA256SUMS.txt        checksums of every artifact
  extended_abstract.md  venue-ready
  novel_ideas.md        curated next directions
```

## Stopping

Stop and report when any of these is true:

- Controls fail: the mechanism is mis-specified, the run is discarded, say so plainly.
- The pre-registered bar is missed: report the honest residue (Cycle 3 missed its bar and the
  defensible deliverable became a map of which remediation to use in which regime).
- Review reverses the headline and the corrected version is stable.
- Hardening moves a number outside its claimed band: reconcile to the reproducible number.

Always report outcome first, with the evidence file, and state failures without rounding them up.
