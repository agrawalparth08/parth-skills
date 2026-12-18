# Intake: questions that change the design

Ask only what the brief leaves open AND would change the architecture. Batch
them, give a default for each, number them so the user can answer "1 yes, 3 b".

## The job
- **Trigger and cadence.** On demand, scheduled, event-driven (email, webhook,
  file drop), or always-on? Changes: hosting, durability, queueing.
- **Input and output.** What arrives (shape, size, format, how messy)? What
  must come out, in what format, consumed by whom (human, another system)?
- **Definition of done.** How would a human expert judge one output good or
  bad? Ask for 2-3 real examples of good output. This seeds the eval set and
  is the single most valuable question.
- **Volume.** Runs per day and size per run. Changes: cost envelope, batching,
  model tier, whether caching matters.

## The path
- **How fixed is the procedure?** If an expert could write the steps down,
  it is a workflow. If the steps depend on what is found along the way, it is
  an agent. Ask the user to describe how they do it by hand today.
- **Branching and judgment points.** Where does a human currently decide
  something? Those are candidate model calls or human checkpoints.
- **Length and duration.** Seconds, minutes, or hours of work? Long runs need
  checkpointing, resumability and a harness, not just a loop.

## The world it touches
- **Systems and data.** Which APIs, databases, files, browsers, SaaS tools?
  Read-only or read-write? Existing MCP servers? Auth model?
- **Actions with consequences.** Anything that sends, pays, deletes, publishes
  or changes records? Each needs a decision: auto, approve-first, or never.
- **Knowledge.** Does it need private documents (RAG), long-term memory across
  runs, or user-specific state?

## Constraints
- **Stack.** Language, existing framework, model provider, where it runs
  (laptop, cloud function, container, inside an app). Default to what exists.
- **Latency and cost ceiling.** Interactive (seconds) or background? Budget
  per run or per month?
- **Risk and compliance.** PII, regulated data, audit trail, who is accountable
  when it is wrong.
- **Failure tolerance.** What happens if it is wrong 5% of the time? Silent
  error vs loud error vs human review queue.

## Questions not to ask
Anything the brief states. Framework preferences when the user has no stack
(recommend one). Model choice in the abstract (pick per step from cost and
difficulty). "Do you want evals?" (yes, always).
