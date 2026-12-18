# Plan: <topic> (v<N>)

<one line on what this extends, and the user pivot or question that motivated it>

## Thesis (falsifiable, pre-registered)

<Mechanism sentence. Why it happens. The consequence, stated so a number can contradict it.>

Constructs:
1. **<Name>** `<symbol>`: <definition as a formula>. Prediction: <direction, and where it saturates
   or crosses>.
2. **<Name>** `<symbol>`: <definition>. <the one auditable number an outsider could demand>
3. **<Carried from v<N-1>>** `<symbol>`: <definition>.

## Scope (what's in / out)

- IN: <regime, simulator description, what counts as the system's behaviour, what counts as impact>
- OUT: <real stack, real corpora, adaptive adversary, prevalence or absolute-novelty claims, ...>
  Those are the follow-on (see novel_ideas).

## Metric (primary) + Verify

- `<primary>(t) = <formula>`
- `<restoration or effect metric> = <formula>` (1 = <meaning>; 0 = <meaning>)
- Decision level: `<P(choice)>` and `<regret or cost>` at pre / post-naive / post-fix.
- VERIFY = the mechanism is real iff **all controls below pass**. Deterministic, <N> seeds,
  report mean +/- sd.

## Anti-over-determination controls (must pass, else the result is discarded)

- **C1 <off switch>** [BOUND]: <what is disabled>. Effect must go to ~0 for all <sweep var>.
  Any effect here means the simulator is mis-specified.
- **C2 <perfect fix>** [BOUND]: <the complete remedy>. Effect must go to ~0. The non-tautological
  version is the partial sweep in EXP-<n>.
- **C3 <falsifier>** [FALSIFIER]: <remove the structural precondition, keep everything else>. The
  effect must collapse. This is the control that can genuinely fail.

## Theory anchor and managerial framing

- Theory: <established literature this instantiates, with the classic result it leans on>
- Managerial line: *"<the sentence a practitioner repeats>"*
- KPI consequence: <what the current metric misses, and what should be audited instead>

## Success bar (this cycle)

<Numeric, pre-committed, allowed to fail.> Then write the extended abstract.
