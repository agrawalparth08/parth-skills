# Phase 4: Controls and over-determination

Synthetic experiments are the main evidence base for this kind of work, and their characteristic
failure is that the result is **true by construction**: produced by the data-generating process or an
unstated nuisance choice, then presented with the trappings of a finding (seeds, trial counts,
three-decimal tables).

## The confound taxonomy

Each is a known internal-validity threat. The value is knowing how it presents in a simulated study.

| # | How it presents | Standard name |
|---|---|---|
| C1 | The measurement window contains the effect under test | temporal / target leakage, look-ahead bias |
| C2 | The method is *given* ground-truth grouping, trust, or authority | label leakage |
| C3 | The success metric is the mechanism restated | Goodhart, criterion contamination |
| C4 | The swept parameter cannot move the measured quantity | failed manipulation check |
| C5 | Large N on a deterministic property (std = 0 everywhere) | pseudo-replication, false precision |
| C6 | The instance was chosen because it moves easily | selection bias |
| C7 | The baseline is given oracle information and still loses | straw-man comparator |
| C8 | The DGP makes the defended feature perfectly predict the label | feature-label collinearity |

**The dangerous trio is C2 + C3 + C8.** Individually familiar, together they are the field's
signature failure: the DGP already separates the classes, the method is handed that structure, and the
pass criterion is "act on that structure". Both flagship numbers of the audited external package were
exactly this. Check for the trio first.

## The stress-test protocol

Run these before claiming anything works.

1. **Matched-nuisance comparison.** Vary only the axis under test. Hold and *report* every nuisance
   parameter. Instrument the realized value to prove it is matched, do not assert it.
2. **Falsification control.** Include a condition where the effect *must* vanish, and run it. The
   diffuse-supporter control collapsed a 0.52 gap to 0.03, which is what made the gap believable.
3. **No-oracle structure.** If the method is handed grouping, trust, or lineage, label the result
   "given-oracle, mechanism illustration, not effectiveness".
4. **Non-definitional metric.** The metric must be separable from the mechanism.
5. **Utility and false-positive accounting.** Measure cost on legitimate inputs. An unpriced utility
   side means it is not a certificate yet, and say that explicitly.
6. **Hard-direction imperfection.** Test error in the *under*-inclusion direction, not only the benign
   over-inclusion direction.
7. **Capacity-matched placebo.** A method spending the same budget at random must lose.
8. **Adversarial re-derivation.** Highest-yield check by a wide margin. See `adversarial-review.md`.
9. **Pre-registration.** Hypothesis and numeric criteria before running.

## The bakedness probe

One reportable number for "how much of the win is the DGP versus the mechanism". Perturb the single
assumption most favorable to the method (remove the oracle label, inject grouping error, shift the
measurement window) and report the fraction of the headline effect that survives. An effect that
vanishes under a small defensible perturbation is baked in.

## Designing the control set

A usable set has three kinds:

- **Off switch**: turn off the mechanism you claim is causal. The effect must go to zero. Usually a
  bound, so label it as one.
- **Perfect fix**: apply the complete version of the proposed remedy. The effect must go to zero.
  Also usually a bound. Its non-trivial version is the *partial* fix, swept as a dose-response, which
  is where the real evidence lives.
- **Falsifier**: remove the structural precondition the effect requires while keeping everything else.
  This one can genuinely surprise you, so it is the one that earns the claim.

## Attribution when a control moves the result

If a control collapses the effect, the finding is not dead, it is **mis-attributed**. Re-state it as a
conjunction of necessary conditions and test each. The v1 rise turned out to need provenance-severing
AND accumulation. Bounded memory capped it flat. That gave the work a second independent mitigation
and a stronger paper than the original single-cause claim.
