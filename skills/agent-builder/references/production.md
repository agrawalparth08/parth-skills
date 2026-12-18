# Production hardening

- **Durability**: checkpoint state between steps so a crash resumes instead of
  restarting (LangGraph persistence, workflow engines, or a state file). Make
  runs pausable for human approval and resumable after.
- **Long-running work**: a harness with a progress file, a plan the agent
  updates, incremental commits, and compaction between context windows
  (Anthropic, "Effective harnesses for long-running agents").
- **Guardrails**: input checks (injection, PII, off-topic), output checks
  (format, policy, grounding), run in parallel with the main call where
  latency matters. Treat every tool result and fetched page as untrusted data.
- **Permissions and sandboxing**: least privilege per tool; read-only by
  default; approve-first for irreversible actions; run code and shells in a
  sandbox with network and file-system limits.
- **Observability**: trace every model call and tool call with inputs,
  outputs, tokens, latency; tag runs with user, version and outcome so
  production failures feed the eval set.
- **Cost**: prompt caching with a stable prefix, cheaper models for easy
  steps, cap turns and tokens per run, measure cost per successful task.
- **Failure handling**: retries with backoff for transient tool errors,
  errors compacted into context so the agent can recover, a dead-letter queue
  or human review for what it cannot finish, loud failure over silent wrongness.
- **Versioning**: version prompts, tools and model IDs together; roll out
  behind the eval suite; keep the previous version runnable.
- **Fail loud when the model is unavailable.** A wrapper that turns a refused
  or failed call into "empty result" lets a usage limit or outage produce a
  confident, empty output and mark the run as done. Count failures; abort when
  most calls fail; only advance checkpoints/state after the core output exists
  and passes a minimal sanity check.
