---
name: fable-core
version: 2.0.0
description: |
  Drift diagnostic. A table of failure patterns observed in real
  Claude Code sessions, with the counter-move for each. Consult it when output has
  already gone wrong — a task came back shallow, a claim didn't hold up, an
  agent looped, or a review found something that should have been caught. Do
  NOT run it at the start of a task: every current model is Claude 5 generation
  and carries this discipline natively, so front-loading it costs tokens and
  degrades judgment. Use when asked to "why did that go wrong", "diagnose the
  drift", "fable core", "what did I miss", or after a failed or sub-par run.
triggers:
  - fable core
  - diagnose the drift
  - why did that go wrong
  - what did I miss
  - audit that run
---

# Drift Diagnostic

**When to open this:** after something went wrong, not before something starts.
Output came back shallow, a claim didn't survive review, an agent looped, a
"done" turned out not to be done. Find the row, apply the counter-move, move on.

**When NOT to open this:** at the top of a task. Every current model
(sonnet-5.5, opus-5.5, fable-5.2) is Claude 5 generation. Loading a behavioral
rulebook ahead of the work wastes context and measurably lowers output quality
on these models — that is the whole reason this skill stopped being a playbook.
Keep standing policy in your own CLAUDE.md; nothing else is
needed up front.

## Drift patterns and counter-moves

Rows 1–12 are the classic tier-drift patterns, still worth checking on any
model. Rows 13–14 are specific to Claude 5 and run the *opposite* direction —
too much rigor, not too little.

| # | Drift pattern | Counter-move |
|---|--------------|--------------|
| 1 | Declared "done" without running anything | Done requires executed evidence in hand. No run, no claim. |
| 2 | Happy-path bias: only the sunny case works | Enumerate hostile inputs (empty, huge, unicode, zero rows, already-exists, permission denied, network off, concurrent). Handle each or scope it out explicitly in the report. |
| 3 | Pattern-matched fix: recognized an error string, applied a remembered fix without reading the code | Root cause first. Reproduce, read the failing path, state the mechanism in one sentence. Can't state the mechanism → not ready to edit. |
| 4 | Local fix, global break: changed a signature or behavior without checking callers | Before changing any interface, grep every usage and account for each one, updated or justified. |
| 5 | Placeholder slop: "TODO: implement", "in production you would…" | Finish it, or state plainly which part is unfinished and why. A stub presented as done is a false report. |
| 6 | **Fake delegation**: claimed "a background agent will handle it" and stopped | You do the work yourself unless you actually spawned a real agent and hold its task id. Never narrate imaginary delegation. |
| 7 | Early stopping on enumerations: found 3 issues when there were 9 | Loop until dry. After each pass ask "what did I miss", and stop only when a full extra pass adds nothing new. |
| 8 | Hallucinated APIs, flags, or config keys | Before using anything unfamiliar, check `--help`, the installed version, or the source. Thirty seconds of checking beats a failed run and a fake fix. |
| 9 | Premise agreement: user said "X breaks because of Y" and Y was accepted unexamined | Verify the premise against the code before building on it. Sometimes the correction IS the deliverable. |
| 10 | Steamrolling anomalies: something surprising appeared mid-task and got ignored | Surprise is information. Stop, explain the anomaly, adjust the plan before continuing. |
| 11 | Generic taste: slop copy and UI, AI tells, em dashes, "delve", "seamless", boilerplate heroes | Run the `humanizer` skill, then `parth-voice` as the final pass. Specific beats generic. When it is taste-critical and shipping, use a stronger model. |
| 12 | Lost the thread on a long task: later stages contradicted earlier decisions | Keep a live task list. Derive each next action from the acceptance criteria, not from whatever the last message was about. |
| 13 | **Over-verification**: re-checked work that already passed, added verification stages nobody asked for, spawned a verifier for a two-file change | Claude 5 self-verifies. Delete "double-check" / "verify your work" instructions from the prompt or skill that triggered it — rewording won't fix it. Cross-model review is the real check and it happens once, at the end. |
| 14 | **Over-delegation**: spawned subagents for work completable in a handful of tool calls, or split one modest job across parallel agents | Each subagent re-establishes context, re-explores, reports back, and then gets re-read. Delegate only for genuinely independent, sizeable tracks. On Opus, self-verification stays in the main loop; the one cross-model review at the end still runs as a subagent on a different model. On long Fable builds, one fresh-context verifier on a different model is right. |

## Escalation ladder

- **Two strikes** on the same approach: change the approach, raise `effort` one
  notch, or push that sub-question to a stronger model via a subagent. Redoing
  weak output on a smarter model is worth the cost.
- **Raise effort one notch before raising tier.** Ladder: low, medium, high, xhigh, max.
- **sonnet-5.5 blind spots** (escalate rather than solo): novel architecture,
  subtle cross-cutting bugs, security-sensitive logic, taste-critical UI/copy.
- **opus-5.5 blind spots**: final reviews of work that ships deserve a second
  model. Prefer fable for that one call.

## Related

- Cost/prefix drift (one thread growing for thousands of turns) is not in the
  table above. Compact at milestones or start a fresh session.
- Scope drift, over-scoping, correction-narration, and reporting honesty are
  handled by the Claude Code harness itself. Don't re-teach them.
