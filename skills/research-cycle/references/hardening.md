# Phase 7: Harden

v1 answers "is there an effect". v2 answers "what exactly is the effect, how big, under which
conditions, and which v1 claims were artifacts". Ship v2 into a **new folder**, never over v1.

This is the phase that most benefits from a `Workflow` fan-out. The real v2 ran 35 agents; the
tribunal ran 33 across three threads. Each `agent()` call is its own bounded conversation, so the
prefix does not grow the way one long interactive session does.

## The five hardening runs

| Run | Question | Shape |
|---|---|---|
| Main estimation | what is the effect, with uncertainty | 50 seeds, 4000-resample bootstrap CIs on every reported number |
| Parameter OAT | which parameter sets the level | one-at-a-time sweep, ~11 configs, report monotonicity count (11/11) |
| Variant sweep | is it invariant to the adversary or the driver | 5 variant models, effect present under all, fix zero for all |
| Capacity / dial sweep | how good is the mitigation, worst case | mean AND worst case per setting |
| Replication | do the numbers hold on data you did not tune on | **disjoint** seed set, 300 seeds, separate script |

The replication is the one people skip and the one that pays. It moved a headline capture rate from
0.76 to 0.817 [0.769, 0.856] and forced the abstract to report a band instead of a point.

## Rules for the numbers

- Every headline gets a CI, and you state whether the CI excludes the null. A CI that *straddles* the
  threshold means you do not have the threshold, say "straddles" not "excludes".
- **Uneven seed depth must be disclosed.** If the 50-seed rigor applies only to the main run and the
  sweeps are 12-seed with no CIs, the boundary section says exactly that and names which claims rest
  on the thin evidence.
- **Worst case for certificates.** A mitigation quoted at its mean is not a certificate.
- **Derive a design law when you can.** `g* ~ N_eff / (P_CONSOL * CONSOL_WT)` is worth more than any
  critical constant, because it survives parameter changes and tells a practitioner what to tune.
- **Anything a sweep reveals as the level-setter gets named in the headline.** If one parameter drives
  the magnitude and no real system exposes it, that is a limitation, not a footnote.

## The claims ledger

The single most useful artifact of v2. Three lists in the README, no hedging between them.

**Confirmed** (survived hardening): restate each with its hardened numbers.

**Qualified** (value or scope revised): show the move explicitly.
```
H(g=8) ~ 0.58  ->  0.549 [0.522, 0.575]; level set almost entirely by CONSOL_WT, report as a coordinate
g* = 6         ->  g* = 8 at baseline; seed and parameter sensitive; report the design law
92% capture    ->  74% [60,84] at 50 seeds, 82% [77,86] at 300; report the 0.74-0.82 band
"flat at 0.10" ->  mean 0.096 but worst case 0.266; genuine partial mitigation, never reaches 0
```

**Dropped** (with the reason):
```
the g>=10 failure threshold: single-seed artifact, the truth is a smooth dose-response from g>=6
the cross-entity gamma gap:  does not replicate (0.192 vs 0.189, null). Mechanism: the aggregator is
                             concave in supporter count (24x notes -> 6.07x distortion), exactly the
                             nonlinearity the claim required. Reported as an honest non-replication.
```

**New in this version**: the things hardening produced that v1 could not have, such as a closed-form
design law or a binary fix turned into a measurable dial.

## What hardening is not

It does not turn a within-simulation result into a field result. The boundary section still says
"all results are within-simulation, nothing here is a field measurement", and the interesting output
of hardening is often a **field-testable fingerprint**: the one signature (here, transient decay
versus a persistent floor) that a real deployment could be checked against. That fingerprint is what
the field-study protocol is built on.
