"""<one line: what this tests, and which pre-registered hypothesis it maps to>

Deterministic. Regenerates <name>_results.tsv and <name>_console.txt on every run.
"""

import hashlib
import random
import statistics
import sys

# --------------------------------------------------------------------------
# Parameters. Every one of these is reported in the TSV so any row re-runs.
# --------------------------------------------------------------------------
SEEDS = [20260716, 111, 20240229, 999983, 424242, 70707]  # explicit, listed
BOOTSTRAP = 4000          # resamples for CIs on hardened runs
SWEEP = [1, 2, 4, 6, 8, 10, 12]
LEVEL_PARAM = 2.5         # the parameter the OAT sweep showed sets the level


# --------------------------------------------------------------------------
# World
# --------------------------------------------------------------------------
def build_world(seed):
    rng = random.Random(seed)
    return {"rng": rng}


# --------------------------------------------------------------------------
# Arms. One function per condition, named for the condition, controls included.
# --------------------------------------------------------------------------
def arm_treatment(world, g):
    raise NotImplementedError


def arm_naive_remedy(world, g):
    raise NotImplementedError


def arm_complete_remedy(world, g):
    """[BOUND] complete fix. Effect must go to ~0 at every g."""
    raise NotImplementedError


def arm_mechanism_off(world, g):
    """[BOUND] off switch. Effect must go to ~0 at every g."""
    raise NotImplementedError


def arm_falsifier(world, g):
    """[FALSIFIER] precondition removed, everything else held. Effect must collapse.
    This is the control that can genuinely fail, so run it before believing anything."""
    raise NotImplementedError


# --------------------------------------------------------------------------
# Measurement. Instrument the decision level and the realized "matched" values,
# not just the mechanism metric.
# --------------------------------------------------------------------------
def measure(world, arm, g):
    return {
        "effect": 0.0,            # primary, in its natural space
        "decision_cost": 0.0,     # what the system actually chose, and what it cost
        "realized_nuisance": 0.0, # prove matched conditions are matched, do not assert it
    }


def boot_ci(values, reps=BOOTSTRAP, seed=0, lo=2.5, hi=97.5):
    rng = random.Random(seed)
    n = len(values)
    means = sorted(statistics.fmean(rng.choices(values, k=n)) for _ in range(reps))
    return means[int(lo / 100 * reps)], means[int(hi / 100 * reps)]


# --------------------------------------------------------------------------
# Experiments. One per pre-registered question.
# --------------------------------------------------------------------------
def exp_main_curve(out):
    for g in SWEEP:
        for name, arm in (("treatment", arm_treatment),
                          ("naive", arm_naive_remedy),
                          ("complete", arm_complete_remedy),
                          ("mech_off", arm_mechanism_off),
                          ("falsifier", arm_falsifier)):
            vals = [measure(build_world(s), arm, g)["effect"] for s in SEEDS]
            lo, hi = boot_ci(vals, seed=g)
            out(exp="main_curve", arm=name, g=g, n_seeds=len(SEEDS),
                level_param=LEVEL_PARAM, mean=statistics.fmean(vals),
                sd=statistics.pstdev(vals), ci_lo=lo, ci_hi=hi)


# --------------------------------------------------------------------------
# Emit
# --------------------------------------------------------------------------
def main():
    name = "EXPERIMENT"
    rows, cols = [], []

    def out(**kw):
        if not cols:
            cols.extend(kw.keys())
        rows.append(kw)
        print("\t".join(f"{kw[c]}" for c in cols))

    exp_main_curve(out)

    with open(f"{name}_results.tsv", "w") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(str(r.get(c, "")) for c in cols) + "\n")
    print(f"\nwrote {name}_results.tsv  sha256="
          f"{hashlib.sha256(open(f'{name}_results.tsv','rb').read()).hexdigest()[:16]}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
