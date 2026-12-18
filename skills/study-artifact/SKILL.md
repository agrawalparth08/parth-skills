---
name: study-artifact
description: "Build study artifacts (case briefs, framework explainers, revision tools, interactive study pages) in one consistent house style. Use this skill whenever the user asks for a study artifact, case summary, exam prep tool, framework one-pager, or any coursework deliverable: even if they don't say \"house style\"."
---

# Study Artifact Skill

Produces self-contained HTML study artifacts in one house style. No frameworks, no build steps, no external dependencies.

## Non-negotiables

1. **Single self-contained HTML file.** Inline CSS and vanilla JS only. No CDNs, no React, no Tailwind. Must open offline on mobile.
2. **Epistemic labeling on every substantive claim.** Three labels, visually distinct:
   - `SOURCED`: from the case, the user's notes, or a named verifiable source. Name the source.
   - `INFERRED`: Claude's reasoning from sourced material. Phrase as inference.
   - `UNCERTAIN`: contested, unverified, or memory-based. Say so plainly.
   Never fabricate citations, statistics, or quotes. If a number isn't in provided material, don't invent one.
3. **No em-dashes anywhere.** Use commas, colons, or sentence breaks.
4. **Attribute frameworks** to their published author (e.g., "Porter, 1996"). If the author is unknown, omit rather than guess.

## Design system

Read `references/design-tokens.css` and paste it into the artifact's `<style>` block. Summary:

- **Palette:** deep navy primary, brick terracotta accent, warm off-white background, muted sand for cards. Terracotta is for emphasis and interactive states, never for body text.
- **Type:** Fraunces (serif) for headings, IBM Plex Sans for body, IBM Plex Mono for data, labels, and numbers. Load via `@import` from Google Fonts (acceptable exception to the no-CDN rule; artifact must still degrade gracefully to serif/sans-serif fallbacks offline).
- **Layout:** mobile-first, max-width ~760px for reading columns, generous whitespace, short paragraphs (2-4 sentences).

## Standard artifact structure

1. Header: module name, case/topic, source attribution, date
2. "Why this case exists": the one paragraph takeaway
3. Core framework(s), each with a small diagram or structured layout (pure CSS/SVG)
4. Case facts vs. analysis, clearly separated and labeled
5. Exam-angle section: likely questions, traps, one-line answers
6. Epistemic footer: legend for the three labels + list of anything flagged UNCERTAIN

Interactive elements (tabs, reveal-answer cards, sliders for sensitivity analysis) are encouraged when they aid revision, implemented in vanilla JS.

## Content sourcing rules

- If the user provides case material or notes, read them fully before drafting. Ground every SOURCED claim in that material.
- If drafting from memory of a well-known case , mark case-specific numbers as UNCERTAIN unless the user confirms them.
- Check whether one of the framework skills in this plugin covers the module (start with `decide`); if so, read it before writing.

## Workflow

1. Confirm module, case, artifact type (brief / interactive tool / one-pager) if ambiguous. One question max.
2. Read the relevant framework skill + any user-provided material.
3. Draft HTML using `references/design-tokens.css` and `references/template.html` as the base.
4. Self-check: no em-dashes, all claims labeled, offline-safe, mobile-legible.
5. Deliver the file.
