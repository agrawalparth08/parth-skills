# Shapes and patterns

## Workflow, agent, or multi-agent
Anthropic's distinction ("Building effective agents"): **workflows** orchestrate
model calls through predefined code paths; **agents** let the model direct its
own process and tool use in a loop. Start with the simplest thing:

1. A single well-prompted model call with retrieval and examples.
2. A **workflow**, when the steps are knowable in advance.
3. A **single agent** (model + tools + loop), when the path depends on what is
   found and the task is open-ended.
4. **Multi-agent**, only when there is a concrete reason (below).

Agents trade latency, cost and predictability for flexibility. Pay that only
where flexibility buys something the user values.

## Workflow patterns (Anthropic's names)
- **Prompt chaining**: fixed sequence; add programmatic gates between steps.
  Use when the task decomposes cleanly (outline, check, write).
- **Routing**: classify, then send to a specialised prompt or model. Use when
  inputs fall into distinct categories handled differently; route easy ones to
  a cheaper model.
- **Parallelization**: sectioning (independent subtasks at once) or voting
  (same task several times for confidence). Use for speed or for guardrails
  run beside the main task.
- **Orchestrator-workers**: a model breaks the task into subtasks it cannot
  predict in advance and delegates them. Use when subtasks depend on the input.
- **Evaluator-optimizer**: one call generates, another critiques in a loop. Use
  when there are clear evaluation criteria and iteration measurably helps
  (Andrew Ng calls this reflection).

## Agent essentials
- **The loop**: think, act (tool call), observe, repeat until done or a stop
  condition (max turns, budget, human checkpoint). ReAct is the root paper.
- **Ground truth each step**: the agent must see real tool results, not its own
  guesses. Stop conditions and turn limits are mandatory.
- **12-Factor Agents** (HumanLayer): own your prompts, own your context window,
  tools are just structured outputs, own your control flow, small focused
  agents, make it pausable and resumable, contact humans with tools, compact
  errors into context. Most production "agents" are mostly deterministic code
  with model calls at the decision points.

## Tools: the agent-computer interface
Tool design is the highest-leverage work (Anthropic "Writing effective tools
for agents"; SWE-agent's ACI finding).
- Fewer, higher-level tools beat many thin API wrappers. Build tools around the
  agent's task (schedule_event) not your endpoints (list_users, list_events).
- Names, descriptions and parameter docs are prompts. Write them like
  onboarding docs for a new hire. Use unambiguous parameter names.
- Return meaningful, compact results: resolve IDs to names, paginate and
  truncate with sensible defaults, offer a concise vs detailed mode.
- Errors should say what to do next, not just what failed.
- Namespace related tools; poka-yoke the arguments (absolute paths, enums).
- Test tools with the model itself and read the transcripts; let the model
  propose fixes to its own tool descriptions.
- Code as the action space (CodeAct, smolagents) works well when actions
  compose; MCP when tools should be shared across clients.

## Context engineering
The context window is the agent's working memory and it degrades as it fills
("context rot"). Curate it (Anthropic "Effective context engineering", Manus,
LangChain, Breunig).
- Smallest set of high-signal tokens. System prompt at the right altitude:
  specific guidance, not brittle if-else rules, not vague platitudes.
- **Just-in-time retrieval**: keep identifiers (paths, queries, URLs) and let
  the agent load content when needed, instead of stuffing everything up front.
- **Long runs**: compaction (summarise and restart with the summary),
  structured note-taking to an external file, sub-agents with clean contexts
  that return condensed results.
- Keep the prompt prefix stable for KV-cache hits; append, do not rewrite;
  mask tools rather than removing them mid-run (Manus).
- Failure modes to design against: poisoning, distraction, confusion, clash
  (Breunig, "How long contexts fail").

## Memory
- **Within a run**: the context window plus scratch files.
- **Across runs**: explicit stores the agent reads and writes through tools
  (MemGPT/Letta's tiers; LangGraph long-term memory: semantic facts, episodic
  examples, procedural rules). Decide what is written, when, and how stale
  memory is corrected. Memory is a feature with its own evals.

## Planning and self-correction
Plan-then-execute for long tasks (write the plan to a file, check items off).
Reflection or evaluator loops where criteria are clear (Reflexion). Tree
search only when branches are cheap to evaluate (Tree of Thoughts).

## Multi-agent: when it earns its cost
For: work that splits into independent, parallel, breadth-first subtasks with
little shared state, such as research across many sources (Anthropic's
research system used ~15x the tokens of chat and won on breadth). Also for
hard isolation of context or permissions.
Against: tasks needing shared context and consistent decisions, such as
most coding (Cognition, "Don't build multi-agents"); sub-agents that each make
implicit decisions produce conflicting work. "Why do multi-agent LLM systems
fail?" catalogs the failure modes: spec ambiguity, inter-agent misalignment,
weak verification.
If you go multi-agent: one orchestrator, explicit task specs to each worker
(objective, output format, tools, boundaries), workers return condensed
results, the orchestrator keeps the full picture.

## Human in the loop
Put checkpoints at irreversible actions and at low-confidence decisions. Make
the approval a tool call the agent makes, with the proposed action and its
reasoning, so the run pauses and resumes cleanly.
