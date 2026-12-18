---
name: agent-builder
description: Design and build AI agents and agentic workflows from a brief. Use when the user describes a workflow, process, agent idea or automation and wants it turned into a working agent ("build me an agent that...", "agentify this workflow", "design an agent for...", "plan this agent", "multi-agent system for..."). Interviews for only the decisions that change the design, decides workflow vs agent vs multi-agent, picks the framework, writes an agent spec with an eval plan, then builds, evaluates and hardens it.
---

# Agent builder

Turn a brief into an agent that works and can be shown to work. The failure
mode to avoid is building the impressive thing instead of the reliable thing:
most briefs need a workflow with one or two model calls, not an autonomous
agent, and every design choice should be the simplest one that clears the bar.

## The arc

**1. Understand the brief.** Restate the job in one paragraph: the trigger, the
input, what "done" looks like, who consumes the output. Then ask the questions
that would change the design, and only those. `references/intake.md` lists them
by dimension; usually 4-8 matter. Ask in one batch, offer a default for each so
the user can just confirm, and never ask what the brief already answers.

**2. Decide the shape.** Workflow (fixed path the code controls), single agent
(model chooses the path in a tool loop), or multi-agent (only with a reason
that survives the arguments against). `references/patterns.md` has the decision
guide, the named patterns, and when each one earns its cost. Say which shape
you chose and what you rejected.

**3. Write the spec before code.** Fill `assets/agent-spec.md`: tools and their
contracts, context and memory plan, control flow, human checkpoints, failure
handling, cost envelope, and the eval plan with real examples. Get the user's
OK on the spec. This is the cheapest place to be wrong.

**4. Build the smallest version that runs end to end.** Framework choice is in
`references/frameworks.md`; default to the user's existing stack and to plain
code when a framework adds nothing. Tools are the interface the model sees, so
design them as carefully as a public API (`references/patterns.md`, tools).

**5. Evaluate, then iterate.** Run the eval set from the spec; read the traces,
not just the scores; fix the top failure category; repeat.
`references/evals.md` covers error analysis, trajectory evals and judges.
Nothing is done until it has run on real examples.

**6. Harden for production** when the user needs it: durability, guardrails,
sandboxing, observability, cost. `references/production.md`.

## Check the current docs as you go

Framework APIs move. Read the official documentation for the chosen SDK before
writing code, and cite it when a decision rests on it, rather than relying on
memory.

## Working style

Show the plan before the build, and the eval results before calling it done.
When the brief is ambiguous in a way that changes the architecture, ask; when
it is ambiguous in a way a sensible default covers, pick the default and say
so. Prefer fewer, sharper tools; fewer agents; more evals.
