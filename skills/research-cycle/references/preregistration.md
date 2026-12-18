# Phase 1-2: Ideate and Pre-register

## Ideation panel (optional, use when the question is open)

Fan out N agents (7 worked well) over the existing corpus and adjacent literature. Each returns
candidates in this shape, and the panel scores them:

```json
{
  "title": "short name for the construct or mechanism",
  "hypothesis": "one falsifiable sentence with the quantity and the direction",
  "why_novel": "what the closest prior work does instead, named specifically",
  "experiment_sketch": "the smallest offline setup that could refute it"
}
```

Save the whole panel output to `ideation-output.json`, not just the winner. The runners-up become
`novel_ideas.md` at packaging time, and that file is what seeds the next version.

Score on: is it falsifiable, can it be refuted offline in hours, does it survive the "what would make
this true by construction" question, and does it attach to a theory anchor.

## Pre-registration: PLAN.md

Written before any experiment code exists. Copy `assets/PLAN_template.md`. Six required sections.

### 1. Thesis

One falsifiable paragraph. It must name the quantity, the direction, and the condition under which it
fails. The template from the real one:

> A classical recommender forgets when you delete the poison; an agentic company brain does not,
> because poison is synthesised into derived memory and consolidated into the fact store, losing its
> provenance link. Therefore content moderation is a provably insufficient remediation for agentic
> memory: the residual distortion that survives source deletion is a lawful, growing function of how
> long the brain operated before cleanup.

Note the shape: mechanism, why, and the consequence stated so a number can contradict it.

### 2. Constructs

Name each one, give it a symbol, and give it a formula. New constructs are the contribution, so they
have to be measurable before they are interesting.

```
H(g)  memory hysteresis debt = post_naive_distortion / pre_distortion, as a function of cycles g
B     bakedness ratio        = residual after naive deletion / distortion before deletion
```

Carry forward constructs from earlier versions explicitly so continuity is visible.

### 3. Scope, IN and OUT

Write both lists. The OUT list is what stops scope creep mid-run and what becomes the honest boundary
section later.

```
IN:  synthetic, offline, deterministic mechanism study. <the exact simulated system>
OUT: real model stack, real corpora, adaptive attacker, prevalence or absolute-novelty claims
```

### 4. Primary metric and the verify rule

One primary metric. State the verify rule as a hard condition, for example: the mechanism is real if
and only if all three controls pass, deterministic, N seeds, report mean and sd.

Add the business or decision-level metric next to the mechanism metric from the start. Score-space
effects overstate decision harm, and if you only instrument score space you will find out too late.

### 5. Anti-over-determination controls

At least one falsification control that must make the effect vanish. See `controls.md`. State the
discard rule out loud: if a control fails, the result is discarded, not explained.

Label each control honestly as either a **bound** (endpoints the effect must lie between, mostly
definitional) or a **falsifier** (the effect should disappear and there is a real chance it will not).
Presenting a bound as a surprise is the single most common overclaim.

### 6. Success bar

Numeric, pre-committed, and allowed to fail. Example from the real plan:

> H(g) monotone-rising with a locatable g*; C1 and C2 both flat near zero; C3 replicates the v1 gap;
> business regret persists post-naive and vanishes post-cascade. Then write the extended abstract.

## Theory anchor and the managerial line

For anything aimed at a venue or a professor, add two things to the plan:

- **Theory anchor**: the established literature the construct instantiates. The memory-hysteresis work
  anchored on organizational memory theory (Walsh and Ungson 1991) and the classic result that
  organizations cannot selectively forget.
- **Managerial line**: one sentence a practitioner would repeat. "The brain didn't read a fake review
  once, it learned the lie as a fact." Then the KPI consequence: audit behavioural restoration, not
  documents removed.
