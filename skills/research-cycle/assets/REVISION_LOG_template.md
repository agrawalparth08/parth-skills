# Revision Log: adversarial review and responses

Discipline: every "it works" claim must survive an independent adversarial re-derivation by a
*different* model than the builder. Builder: <model>. Reviewer: <different model>. The reviewer was
instructed to **refute**, not praise, and to execute the code.

## Reviewer verdict (verbatim summary)

**<VERDICT>.** <One paragraph in the reviewer's own framing, including what it confirmed.>

## Issues raised and how each was addressed

### R1 (<severity>): <the issue in the reviewer's terms>

<What the reviewer found, and the check that established it (the run, the counts, the numbers).>

**Response: <accepted | accepted and reframed | disputed with evidence>.** <What changed. If a claim
was re-attributed, state the old sentence and the new one. If a new experiment was added, name it.>

### R2 (<severity>): <issue>

<...>

**Response: <...>.** <...>

### R3 (<severity>): <issue>

<...>

**Response: <...>.** <...>

## Withdrawn claims

- **WITHDRAWN: C<n>** ("<the claim as originally stated>"): <the bug or alternative explanation that
  killed it, and how it was verified>.

## Reviewer-confirmed robustness (kept as-is)

- <what survived, and the check that confirmed it>
- All numbers reproduce deterministically (<N> seeds).

## Net effect

<Which single sentence changed, old wording -> new wording.> Claims the reviewer marked **safe** are
stated plainly; claims marked **must-soften** are qualified in-line in the abstract.
