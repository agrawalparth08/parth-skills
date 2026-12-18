---
name: pitch-deck
description: "Build client pitch decks, consulting proposals, workshop decks, and internal pitches (AI solutions, agentic AI, GTM). Use this skill whenever the user asks for a deck, presentation, proposal, or pitch: for a client, prospect, workshop, or internal audience: even if they don't specify format. Covers structure, client-palette extraction, and slide density rules."
---

# Pitch Deck Skill

For Parth's consulting/BD decks (e.g., AI-powered solutions pitches, workshop decks, internal enterprise pitches).

## Before drafting

1. **Read source material first.** Client website, brand assets, prior emails, filings. Never pitch based on assumptions about a client's business; if no material is provided and web search is available, research the client. Flag anything unverifiable.
2. Confirm: audience (CXO / operator / workshop attendees), decision being asked for, and delivery format (PPTX via pptx skill, HTML deck, Canva/Gamma). One clarifying round max.

## Client palette extraction

- Pull 2-3 dominant brand colors from the client's site/logo and build the deck in *their* palette, not Parth's (this signals effort).
- Keep one neutral (near-black or navy) for body text and one accent from the client palette for emphasis.
- Exception: Parth's own brand decks (newsletter, personal workshops) use his own palette; ask which one.

## Structure (default 10-12 slides, client pitch)

1. Title: client name first, Parth second
2. "What we heard" / their current state (grounded in real research on them, labeled if inferred)
3. The cost of the status quo, quantified only with real or client-provided numbers, otherwise framed qualitatively
4. The proposal, one slide, one sentence
5. How it works (2-3 slides max, demo-oriented over architecture-oriented for business audiences)
6. Proof: relevant experience (past roles, workshops, deployments). Only real, verifiable credentials.
7. Engagement model + phases
8. Investment (if pricing is known; otherwise "commercials" placeholder slide)
9. Risks and what we need from them (honesty slide; differentiator)
10. Next step: one specific action with a date

Workshop decks: replace 6-9 with agenda, exercises, and takeaway slides.

## Slide density rules

- One idea per slide. Headline states the takeaway as a full sentence (for example, "Most support queries repeat"), not a topic label ("AI Agents").
- Max ~30 words of body text per slide for CXO decks; workshop decks can go denser.
- No em-dashes. Short punchy fragments are fine on slides.
- Numbers: only real ones. Estimates labeled "est." on the slide. Never decorate slides with invented stats.

## Format routing

- PPTX requested → use the `pptx` skill if it is installed.
- HTML deck → self-contained file, same discipline as the `study-artifact` skill (no CDN deps).
- Canva/Gamma → use the connected MCP tools; for Gamma presentations pass the full outline; for Canva presentations the outline-review flow is mandatory.

## Delivery checklist

- [ ] Every claim about the client traces to read material or is labeled inferred
- [ ] Every credential/stat is real
- [ ] Headlines are takeaway sentences
- [ ] Client palette applied (or Parth system for own-brand)
- [ ] One clear ask with a date on the final slide
