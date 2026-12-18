# Choosing how to build it

Default order: the user's existing stack, then plain code, then a framework
that removes real work. Check current APIs in the official docs before
writing code; frameworks change monthly.

| Option | Pick it when | Read first |
|---|---|---|
| **Plain code + model API** (tool-use loop you own) | Workflows; small agents; you want full control of prompts, context and flow (12-Factor) | Claude Cookbooks; Anthropic "Building effective agents" |
| **Claude Agent SDK** | You want Claude Code's harness (file system, bash, tools, subagents, hooks, permissions, context management) as a library; coding, ops, research agents | Claude Agent SDK docs; Claude Cookbooks |
| **OpenAI Agents SDK** | OpenAI models; light primitives (agents, handoffs, guardrails, sessions) with built-in tracing; sandbox agents | OpenAI Agents SDK docs |
| **LangGraph** | Explicit state machines; durable execution, checkpoints, interrupts for human approval, long-running stateful flows | LangGraph docs |
| **smolagents** | Code-action agents, minimal abstraction, open models | Hugging Face smolagents docs |
| **Google ADK** | Google Cloud / Gemini stack; multi-agent hierarchies, A2A, built-in eval | Google ADK docs |
| **CrewAI / AutoGen** | Role-based multi-agent prototypes; conversation patterns | CrewAI and AutoGen docs |
| **DSPy** | Many model calls whose prompts you want optimised against a metric | DSPy docs |
| **No-code (n8n, Make)** | Non-developer owner, SaaS glue, simple triggers | n8n and Make docs |

## Protocols
- **MCP**: expose tools, resources and prompts once, use them from any MCP
  client (Claude, IDEs, agents). Use it when tools should be shared or reused;
  skip it for a single in-process agent. See the Model Context Protocol docs.
- **A2A**: agent-to-agent calls across services or vendors. Rarely needed
  inside one system. See the A2A and ADK docs.

## Model choice per step
Route easy steps (classification, extraction, formatting) to a cheaper model
and keep the strongest model for planning and judgment. Measure, do not guess:
run the eval set on two tiers and compare cost per successful task.
