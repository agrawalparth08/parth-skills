# Evaluating agents

Evals come before the build is called done, and the eval set starts in the
spec. Sources: Hamel Husain (evals, FAQ, field guide, LLM-as-judge), Eugene Yan,
Shreya Shankar, Anthropic "Demystifying evals for AI agents", Inspect AI docs.

## Start with error analysis, not metrics
1. Run the agent on 20-50 realistic inputs (from the user's examples; generate
   more by varying the dimensions that matter: input type, difficulty, persona,
   edge cases).
2. Read the traces end to end. Write a note on each failure.
3. Group the notes into failure categories; count them. Fix the biggest one.
4. Only then write automated checks, one per category that recurs.
Generic metrics ("helpfulness 4.2/5") hide the failures you need to see.

## What to measure in an agent
- **Outcome**: did the final state meet the success criteria? Prefer
  code-checkable assertions (state in the DB, file exists, test passes).
- **Trajectory**: right tools, right order, no wasted steps, no loops, stayed
  in bounds. Compare against a reference path or check properties of the path.
- **Components**: router accuracy (picked the right skill or branch), each
  tool's correctness, retrieval quality.
- **Cost and latency** per task, and turns per task.
- Agents are nondeterministic: run each case several times; report pass rate
  and pass@k / pass^k (all k attempts succeed) for reliability.

## LLM-as-judge, done properly
Binary pass/fail with a written critique beats a 1-5 scale. Calibrate the judge
against human labels from a domain expert; measure agreement (true positive
and true negative rates) on a held-out set; iterate the judge prompt until it
agrees. A judge you have not validated is a second untested model.

## Harness and tooling
- **Inspect AI**: tasks, solvers, scorers, sandboxes for agent evals.
- Framework tracing: OpenAI Agents SDK tracing, LangSmith, ADK evaluate.
- Keep the eval set in the repo; run it on every prompt, tool or model change
  (run it in CI). Grow it from production failures.
- Watch infrastructure noise: flaky tools and timeouts move agent scores
  (Anthropic, "Quantifying infrastructure noise").

## Benchmarks for orientation, not acceptance
tau-bench (tool-agent-user, pass^k), SWE-bench (coding), AgentBench. The
user's own eval set is the acceptance test.

## Lessons from a test build
- Read traces, not scores: the first "contradicts" verdict looked plausible and
  was wrong (two sources agreeing by different routes). Fix that held: a
  separate verifier call must confirm any high-stakes label, else downgrade.
- Check eval normalization before blaming the model: a "non-verbatim quote"
  was curly vs straight apostrophes.
- Measure recall of the gate on a gold set.
  Keyword BM25 ranked generic posts above core ones; a cheap batched model
  triage fixed precision; the remaining recall gap was the page cap, handled
  with a visible overflow list rather than silent drops.
- A verifier needs context, not two one-liners. With only the sentences, it
  confirmed a "contradiction" between a concurrency claim and a cost claim.
  Give it both surrounding passages and make it first decide whether they
  answer the same question about the same quantity.
- Regression-test a verifier with known negatives AND a planted positive;
  negatives alone cannot catch a verifier that always says no.
