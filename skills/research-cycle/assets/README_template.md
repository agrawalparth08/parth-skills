# <Topic>: <Hardened v<N> Package | Research Outputs (v<N>)>

**Thesis (one line):** <mechanism, consequence, and the condition under which it is removed>

Produced by an AI-Scientist-style cycle (plan -> mechanism experiment -> decision-impact measurement
-> adversarial peer review -> honest revision <-> hardening). All work is <synthetic, offline,
defensive>.

## Headline numbers (<N> seeds, <M>-resample bootstrap)

- **<Claim 1>:** <value> [<CI>] at <condition>, rising to <value> [<CI>] at <condition>; every CI
  excludes 0; monotone in <k/k> configs and under all <n> variant models.
- **<Claim 2, the conjunction>:** <arm A> <value> [<CI>] vs <arm B> <value> [<CI>]; paired difference
  <value> [<CI>].
- **<Claim 3, the fix>:** <value> [<CI>] (ns) at every <sweep var>; partial dose-response
  <v> -> <v> -> <v> -> <v> -> <v>.
- **<Claim 4, the dissociation>:** <A> decays <v> -> <v> -> <v>; <B> plateaus at a persistent floor
  (<v>, range <lo>-<hi> across configs, driven almost entirely by <parameter>).
- **Crossover:** <var>* = <value> at baseline (first <var> where <criterion>). Design law:
  <var>* ~ <closed form>.
- **Decision level:** <pre-intervention capture> [<CI>]; post-<naive> residual <values>; <fix> drives
  it to 0.

## What changed vs v<N-1>

**Confirmed (survived hardening):**
1. <claim>
2. <claim>

**Qualified (value or scope revised):**
- <old> -> **<new with CI>**; <why, and how it should be reported now>

**Dropped:**
- <claim>: <the artifact that produced it, and what the truth is instead>
- <claim>: does **not** replicate (<numbers>, null); mechanism: <the explanation>. Reported as an
  honest non-replication.

**New in v<N>:**
1. <the design law, the dial, the certificate numbers>

## Files

| File | Description |
|---|---|
| `extended_abstract.md` | <venue> extended abstract: R1-Rn, explicit "what is not a result" and dropped-claims sections. |
| `PLAN.md` | pre-registration: scope, constructs, metric, anti-over-determination controls. |
| `<experiment>.py` / `<experiment>_results.tsv` | <which hypothesis, seeds, what it emits> |
| `REVISION_LOG.md` | the independent <model> adversarial review and how each issue changed the claims. |
| `novel_ideas.md` | curated next directions. |

## Reproduce

```bash
python3 <main>.py      # <what it regenerates>
python3 <sweep>.py     # <...>
```

<Dependency line. Pure stdlib is worth stating if true.> Each script regenerates its own artifacts.

## Honest status and boundaries

- **All results are within-simulation.** Nothing here is a field measurement. <Which endpoints are
  near-definitional bookkeeping>; the empirical content lives in <the interior, the dissociations, the
  dose-response>, the last being the field-testable fingerprint.
- **Seed depth is uneven:** <N>-seed rigor applies to <run> only. <Which claims rest on thin evidence.>
- **<Gap> (PARTIAL | RESOLVED):** <state, and what closes it, with the deadline if there is one.>
- **Known text errors (FIXED):** <what was wrong, what it says now.> Remaining cross-file nits: <...>
- **<Unpriced side of a mitigation>:** <why it is not yet a certificate.>
