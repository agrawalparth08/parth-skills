---
name: deck-motion
description: Motion design for HTML presentation decks (deck-stage / 1920x1080 click-build decks). Use whenever building or revising a presentation so diagrams animate with premium, click-driven motion. Pairs with the LottieFiles motion-design skill and the GSAP timeline skill if they are installed.
---

# Deck motion

If the `motion-design` skill is installed, load it for the underlying principles (timing tables, choreography, checklist). This file is how they apply to a talk deck.

## Personality: premium enterprise
- Standard 500ms, slow 800ms, dramatic reveal up to 1200ms. Zero overshoot on business content.
- Entrance ease-out `cubic-bezier(.05,.7,.1,1)`, on-screen `cubic-bezier(.2,0,0,1)`, ambient sine. Never linear on spatial movement.
- Same build = same motion everywhere in the deck.

## The presenter owns time
- Anything sequential is a click build (`data-a` > 2), never an autoplay chain. Only the frame (eyebrow, title, the question bubble) arrives with the slide.
- A slide that opens on a question shows only the question. Content follows on click.
- Within one click: setup 20-30%, action 30-40%, settle 30-40%. Total stagger under 500ms; children follow 50-150ms after parents.
- At most a third of the elements move at once.

## Motion must mean something
- Every animated diagram tells its point in motion: a wall drops between two contexts, a scale tips, a name label blurs to "?", a gauge fills only to its needle, a flow of dashes runs along a link that is shared and stops at a boundary.
- If the motion only fades text in, it is decoration. Redesign until the movement is the argument.
- One subtle ambient loop (flowing dashes, slow pulse) per visual at most, so a still slide still breathes.

## Engine notes
These class names are a convention. The deck needs its own small script and CSS to implement them; this skill does not ship one.

- Classes: `.fi` fade-up, `.dr` path draw (`pathLength="1"`), `.gw`/`.gv` grow; delay by `style="--d:Nms"`. They run when the slide is active and, inside a `[data-step]`, only once it is `.shown`.
- A `.dr` or `.gw` element that is itself `data-step` needs the `.shown` override rule or it stays invisible; or wrap it in a `<g data-a>`.
- Carousels: stacked panels with `data-a`; hide earlier ones with `.pnl.shown:has(~ .pnl.shown){opacity:0}`.
- Interactives must be `<button>` (clicks on buttons do not advance).
- Every carousel panel or case card carries its citation link.
- QA: `?static` for layout, then a live run with ArrowRight presses and screenshots mid-build. Check `prefers-reduced-motion` falls back to the final state.
- **Visuals teach, accurately.** Re-read the source before drawing. Each diagram states one lesson and shows the mechanism behind it.
