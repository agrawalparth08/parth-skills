# Agent spec: <name>

## 1. Job
One paragraph: trigger, input, output, who consumes it, what done looks like.

## 2. Shape
Workflow | single agent | multi-agent. Pattern(s) used. What was rejected and why.

## 3. Steps or loop
Workflow: the steps, which are model calls vs code, the gates between them.
Agent: system prompt intent, stop conditions, max turns and budget.

## 4. Tools
| Tool | Purpose | Inputs | Returns | Side effects | Approval |
|---|---|---|---|---|---|

## 5. Context and memory
What is in the prompt; what is fetched just in time; what persists across
runs and where; how long runs compact.

## 6. Humans
Checkpoints, what the human sees, what happens on reject or timeout.

## 7. Failure handling
Transient errors, bad tool output, can't-finish cases, where they go.

## 8. Stack
Language, framework, models per step, hosting, secrets.

## 9. Cost and latency envelope
Expected runs, tokens and cost per run, latency target.

## 10. Evals
- Success criteria (checkable):
- Eval set: N cases, sourced from:
- Checks: outcome / trajectory / components / judge (calibrated how):
- Pass bar to ship:

## 11. Open questions
