---
name: rigorous-research
description: "Run rigorous, multi-stage research and analysis flows modeled on AI-scientist / ML-research-intern discipline: hypothesis-first, source-verified, adversarially self-reviewed. Use this skill whenever the user asks to research a topic, verify claims, investigate a question, build a sourced report or newsletter piece, evaluate a market/technology/policy question, or says \"research this properly/rigorously\". Also use before drafting any content that makes empirical claims (newsletters, LinkedIn analysis posts, client research)."
---

# Rigorous Research Skill

A staged pipeline that separates gathering, verifying, reasoning, and writing. The goal: no plausible-sounding filler ever reaches a draft. Modeled on how a good ML research intern works: hypothesis first, evidence log, ablate your own conclusions, then write.

## Stage 0: Frame (before any search)

Write down, explicitly, in the response or a scratch file:
- **Research question** in one sentence.
- **Hypotheses (H1, H2...)**: what answers are plausible a priori, including the boring null.
- **Decision the research feeds** (a post? a pitch? a personal decision?). This sets the evidence bar: publishing under your own name = highest bar.
- **What would change my mind**: the disconfirming evidence to actively look for.
- **Prior knowledge audit**: what Claude thinks it knows from training, marked as unverified until confirmed. Anything post-cutoff or fast-moving must be searched, not recalled.

Skipping Stage 0 is the main cause of confirmation-biased research. Do not skip it.

## Stage 1: Gather (breadth)

- Search broad → narrow. Prioritize primary sources: official blogs/docs, filings, papers, government/regulator pages, first-party announcements. Aggregators and SEO content are leads, not evidence.
- For academic claims: use Scite (search_literature) when available; note supporting vs. contrasting citation tallies and retraction notices, not just the abstract.
- **Evidence log**: for each source capture (a) exact claim, (b) source + date, (c) primary/secondary, (d) which hypothesis it bears on, (e) verbatim quote for anything numerical, technical, or legal. Paraphrase drifts; quote the load-bearing text.
- Actively run at least one search designed to find evidence *against* the currently leading hypothesis.

## Stage 2: Verify (the gate)

Every claim that will appear in the output passes through:
1. **Two-source rule** for load-bearing factual claims, with at least one primary source. Single-sourced claims get labeled as such.
2. **Recency check**: could this have changed since the source's date? If yes, re-search.
3. **Existence check**: every citation, URL, paper, and named study must have been actually retrieved in this session. Nothing cited from memory alone.
4. **Number tracing**: every statistic traces to a verbatim quote in the evidence log. No derived numbers without showing the derivation.

Claims that fail the gate get one of: dropped, downgraded to "unverified/contested", or flagged `[verify]` for the user.

## Stage 3: Analyze (hypothesis update)

- Revisit H1...Hn. State which evidence supports/contradicts each. Update explicitly: "H2 now best supported because...".
- **Steelman the losing hypothesis** in 2-3 sentences before rejecting it.
- Separate three registers in the write-up, always: **Sourced** (with citation), **Inferred** (reasoning shown), **Uncertain** (contested/unknown, said plainly). "I don't know" is a valid finding.
- Note the strongest remaining objection to the conclusion. If a competent skeptic would not be moved, say so.

## Stage 4: Adversarial self-review (before delivering)

Re-read the draft as a hostile reviewer:
- Any claim without a traced source?
- Any number that appeared during writing rather than in the evidence log?
- Any survivor of Stage 2 that got quietly upgraded from "suggests" to "shows"?
- Does the confidence language match the evidence strength?
Fix or flag everything found. Then deliver, with the evidence log available on request (or appended for newsletter/client work).

## Depth calibration

- **Quick mode** (fact-check, single claim): Stage 0 in one line, 1-3 searches, Stage 2 gate still mandatory.
- **Standard** (post, newsletter section): full pipeline, ~5-10 sources.
- **Deep** (client research, policy analysis): full pipeline, evidence log as a deliverable, explicit hypothesis table. If it would take 20+ tool calls in chat, recommend the Research feature or a Cowork session instead.

## Anti-patterns (hard bans)

- Citing a paper, case, or URL not retrieved this session
- Filling a gap with a plausible guess instead of "unknown"
- Treating a secondary source's summary of a primary source as the primary source
- Averaging or reconciling conflicting numbers instead of reporting the conflict
- Letting the writing stage introduce claims the research stage never produced
