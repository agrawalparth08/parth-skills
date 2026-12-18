# Phase 3: Build the experiment

## Shape

One script per hypothesis family, named after what it tests, not after the cycle:
`brain_poison.py`, `hard_stats.py`, `hard_attackers.py`, `hard_cbm.py`, `hard_geometry.py`,
`probe_retrieval_realism.py`, `replicate_300.py`.

Each script:

- is **deterministic**: every seed is explicit, no wall-clock, no unseeded randomness
- prefers **stdlib only**, numpy if the math needs it. The v2 package is pure stdlib and runs anywhere
- runs in **seconds to a couple of minutes**, so review can execute it
- emits **both** a machine-readable `<name>_results.tsv` and a human-readable `<name>_console.txt`
- regenerates its own artifacts on every run, so the TSV can never drift from the code

Checksum everything into `SHA256SUMS.txt` at the end of a version. That is what makes "reproduce this"
a real claim.

## Structure inside a script

```python
"""<one-line what this tests, and which pre-registered hypothesis it maps to>"""

# ---- parameters (all named constants at the top, all reported in the TSV) ----
SEEDS       = [...]            # explicit, listed
N_ENTITIES  = ...
CONSOL_WT   = ...              # the parameter that turns out to set the level

# ---- world / simulator ----
def build_world(seed): ...

# ---- arms: one function per condition, named for the condition ----
def arm_naive(...): ...
def arm_cascade(...): ...
def arm_memoryless(...): ...   # the control

# ---- experiments: one per pre-registered question ----
def exp_hysteresis_curve(): ...
def exp_append_vs_overwrite(): ...
def exp_heal_sweep(): ...

# ---- emit: every row carries its full parameter set ----
```

Every TSV row carries the parameters that produced it. A row you cannot re-run from is not evidence.

## Arms and controls in the same script

Keep the control arms next to the treatment arms in one file. Running the falsification control in a
separate script is how a control quietly stops being run.

## Metrics to instrument from the start

- the **primary mechanism metric** in its natural space
- the **decision-level metric** (which choice does the system actually make, and what does it cost).
  These diverge by an order of magnitude and you need both from run one
- the **realized value of anything you claim is matched**. If you claim matched precision across
  conditions, print realized precision per condition per row and check it is bit-identical
- **variance**, not just the point estimate. A clean three-decimal table over a std of 0.8 is a lie by
  formatting

## When the review will execute your code

Assume it. That means: no hidden state between experiments, no cell-order dependence, no hardcoded
baseline numbers copied from a previous run (a real review caught a hardcoded 0.849 against a measured
0.838). If a number appears in the abstract, a script must print it.

## Corrections

When review finds a bug that changes results, write `<name>_correction.py` alongside the original
rather than editing in place. The original stays, the correction re-runs the affected comparison under
the faithful model, and the log points at both. That is how Cycle 3 stayed tamper-evident while
withdrawing two of its own claims.
