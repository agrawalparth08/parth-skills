# Phases 5, 6, 8: Refute, revise, tribunal

This is the highest-yield step in the whole method. In the source program it caught two headline
reversals and both by-construction wins in an external package.

## The reviewer brief

Spawn with a model that did **not** build the work — `opus` or `fable`, whichever did not build it.
(The original run used fable-5 to build and the then-current opus tier to review.)
Give the reviewer the code, the plan, and the draft claims, and tell it plainly:

> Your job is to refute, not to praise. For each headline claim, re-compute it under a reasonable
> alternative choice and report whether it survives. Execute the code, do not only read it. If a claim
> is true by construction, say which construction makes it true. Default to "not identified by this
> experiment" when the experiment cannot distinguish the claim from a nuisance explanation.

Point the reviewer at `controls.md` and ask it to run checks 1, 3, 5, and 8 by name.

Three independent lenses beat one long review. Run them in parallel and let them disagree.

## Review output shape

```json
{
  "soundness": 6, "novelty": 5, "significance": 4,
  "recommendation": "borderline",
  "key_weaknesses": [
    "the claim is verified sound but near-tautological under this proxy because ...",
    "headline variance is under-reported: std 0.80 against a point estimate of 0.322 ...",
    "factual mis-report: the abstract states 0.93 at eps=0.75, the code output says ..."
  ],
  "reversing_bugs": [{"where": "...", "why_it_reverses": "...", "verified_how": "20/20 runs at ..."}]
}
```

Keep the raw JSON in the folder (`peer-reviews.json`, `adversarial-review-output.json`). The verdict
summary goes in the log, the raw stays for the record.

## REVISION_LOG.md

Copy `assets/REVISION_LOG_template.md`. One entry per issue, each with:

- **severity and the issue** stated in the reviewer's terms, not softened
- **Response** starting with one of: accepted, accepted and reframed, or disputed with evidence
- what actually changed in the claim text

Rules:

- **Re-attribute rather than patch.** R1 broke "provenance-severing causes the rise". The fix was not
  a code tweak, it was a new experiment and a new claim: the rise requires severing AND accumulation.
  The paper gained a second mitigation from being wrong.
- **Reframe bounds as bounds.** R2 pointed out two controls were near-tautological. They were not
  deleted, they were relabeled as the endpoints the effect lies between, and the non-tautological
  version (the partial dose-response) became the load-bearing evidence.
- **Replace tuned single numbers with curves.** R3 showed a crisp dissociation was heal-budget-tuned.
  The honest and stronger statement was that the two differ in *kind*: one decays toward zero, the
  other plateaus at a floor. Transient versus persistent, not small versus large.
- **Close with a net-effect paragraph** naming the one sentence that changed, and mark each claim safe
  or must-soften so the abstract can be edited mechanically.

Withdrawn claims stay in the document with the word WITHDRAWN and the bug that killed them.

## Tribunal: three threads (high-stakes only)

Before a venue, a professor, or a public URL. Pick three threads that a hostile expert would pull.
For the memory-hysteresis work they were **mechanism realism**, **metric validity**, and the
**business claim**. Run each as its own adversarial thread, then adjudicate in one document with this
fixed structure per thread:

```
## Thread N: <name>
### The claim
### The strongest attack
### The defense
### What we concede
### What we change
### New evidence          <- a probe_*.py script written to settle it, not an argument
### Open questions
## Scorecard
## The biggest concession
```

Two things make this work. First, **every thread must produce a new executable probe**, so the
adjudication is settled by evidence rather than rhetoric. Second, **the verdict must be allowed to be
"defend with concessions"**, and the concessions must be real. The three that landed:

- the metric is a persistence ratio in score space, not harm, and overstates decision harm 10x to 25x,
  so the decision residual is now co-reported
- "complete lineage required" became "complete scope required (lineage OR entity purge)"
- an objection backfired usefully: realistic sparse retrieval *amplified* the effect rather than
  removing it, and that became a headline

Write down the biggest concession as its own section. A tribunal with no concessions did not happen.
