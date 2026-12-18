---
name: launch-teaser
description: >
  Produce premium launch-teaser videos (35-50s, LinkedIn/X) in the kinetic-type + real-product
  style: judged concept panel, word-timed beat sheet, Remotion
  build on a reusable motion library, synthesized rights-clean audio bed, frame-verified proof
  loop, blind adversarial QA. Use when asked for a "launch teaser", "product teaser video",
  "announcement video", "buzz video", or a social card. Also covers 20s follow-up cuts and 4:5 still cards from the same system.
---

# Launch Teaser

The style, distilled: designed for SILENT autoplay (kinetic type carries the story, music is
optional depth), real product evidence over stock metaphors, hard cuts and springs (never
crossfade slush), specific verified numbers over adjectives, one CTA, end card held 1.5s+.
Think Apple/Linear launch films built from the product's own truth.

Bundled: `assets/lib.tsx` (the motion library), `assets/TeaserSkeleton.tsx` (comp skeleton),
`assets/gen_audio_template.py` (bed synth), `assets/qa_contact_sheet.sh`.

## Pipeline (gates in bold)

1. **Brief**: product, audience, ONE CTA, verified-claims list (every number with a source;
   nothing else may appear on screen), available-assets list, forbidden list (client names,
   ROI promises, "first/best" claims, fake humans).
2. **Concept panel** (Workflow tool): 3 writers per film on distinct angles, opus, structured
   schema (hook_first_2s, word-timed beat_sheet, music_direction, cta_end_card, claims_used);
   1 judge scoring scroll_stop / clarity / honesty / premium_feel / feasibility, who also
   names grafts from losers. You synthesize winner + grafts. A one-product STORY arc (winner ad dies at day 7 → slop
   trap → direction resurrects it) beats montage when "better storytelling" is requested.
3. **Beat sheet contract**: every beat = t_start/t_end + concrete visual from real assets +
   on-screen text + camera grammar (push-in, mask reveal, count-up, stamp; never "epic zoom").
   35-50s total, hook lands inside 2s, product name by midpoint, end card 1.5-3s hold.
4. **Project**: start from `TeaserSkeleton.tsx`. Remotion v4, 1920x1080@30. Assets go in `public/`
   (`staticFile` reads only from there). NEW VERSION per regeneration (v2 filenames or
   folders), never overwrite a shipped master.
5. **Assets, three lanes**: (a) real product UI captured via Playwright in a REAL rAF-enabled
   headless Chromium at deviceScaleFactor 1.75-2 (WebGL maps never paint in backgrounded
   preview tabs); (b) generated stills (mflux Z-Image ≈ 8-12 min/frame on a 16GB Mac
   REGARDLESS of steps: budget it, run as ONE tracked background batch, never parallel with
   renders); (c) frames from an existing production pipeline (often the most honest choice). Portrait sources cover-crop fine at 16:9 if you
   set objectPosition per shot and keep KenBurns scale ≤1.15.
6. **Audio bed**: synthesize, don't license. Build on a WARM MAJOR-KEY chord loop (the
   bundled default is vi-IV-I-V / Am-F-C-G, the "uplifting pop/documentary" progression),
   with rounded mid-register bass notes, bright plucky chord stabs, an airy shaker for
   rhythm, and a smooth ascending "swell" on reveal beats. `gen_audio_template.py`
   parameterizes all of this (`CHORDS`, `BASS`, `bass_note`, `chord_stab`, `shaker`, `swell`,
   `_walk_progression`). Target peak ≈ -3 dBFS (soft tanh limit). Verify with ffmpeg
   volumedetect, and if you want an objective gut-check beyond listening, an FFT energy-band
   split (20-90Hz vs 90-250Hz vs 250-1200Hz) should show 90-250Hz and 250-1200Hz dominating,
   not 20-90Hz.
   **AVOID BY DEFAULT (these read as horror/thriller scoring, not premium launch music):**
   pitch-bent sub-bass "thump" hits (fast-decay tone sliding downward), noise-based tension
   risers, metallic ticking-clock sounds, bare open fifths/octaves with no major third, and
   near-silence dips before a reveal (a jump-scare structure even without a jump-scare sound).
   If a beat needs weight (a "death"/loss moment), hold a single soft minor chord quietly
   rather than dropping the mix to near-mute — wistful, not dreadful.
7. **Proof loop** (the money gate, cheap): render `--scale=0.5 --crf=28`, extract 10-15
   frames at beat boundaries with ffmpeg, LOOK at them, fix, repeat. Only then full render
   `--crf=17`. Typical catches: type on light UI needs a Scrim; overlay chips colliding with
   the app's own header; wrong geography/content in captures; counters overlapping panels.
8. **Blind QA**: build a 5x2 contact sheet per film (`qa_contact_sheet.sh`), give it to a
   fresh-eyes agent on a different model than the builder (opus built it: `fable`) that knows NOTHING ("what is this product? would you stop? defects?
   list every defect with a confidence"). **Verify every finding against the actual film before acting**: contact
   sheets undersample (frame 1 is often pre-stamp black; the last sample usually misses the
   end card), so "no CTA" style blockers are frequently sampling artifacts. Fix only what
   survives verification, re-render, re-extract the changed beats.
9. **Ship**: masters + poster frames (ffmpeg -ss at the strongest beats) + a 20s follow-up
   cut of the payoff section (-ss re-encode, faststart) + per-platform: native upload, 16:9
   both platforms, captions unnecessary (type IS the captions).

## Component vocabulary (assets/lib.tsx)

| Component | Job | Feel rule |
|---|---|---|
| `Sec` | Sequence in seconds | beats are hard-cut Secs, no crossfades |
| `Stamp` | word punch-in (spring scale 1.24→1, opacity step) | headline moments, one thought per stamp |
| `TypeOn` | cursor-style clip-path reveal | quieter lines, sub-claims, CTAs |
| `CountUp` | tabular-nums counter | every number animates; uses the local number format |
| `KenBurns` | pan/zoom stills + `pos` objectPosition | ≤1.15 scale on upscaled sources |
| `Scrim` | bottom gradient | mandatory under type on light backgrounds |
| `Grain` | jittered SVG-noise overlay | 0.05-0.09, sells "footage" |
| `Ticker` | scrolling mono strip | real data as ambiance (survey numbers) |
| `Redacted` | hatched bar + lock + pulse | privacy-as-feature beats |
| `RuleDraw` / `SlowPush` / `Vignette` | underline draw / 2% creep / edges | restraint knobs |

Set-piece patterns to build: procedural slop wall (dull gradient tiles + cheesy
text: never generate fake-human slop), cascading variant wall (crops of 4 stills + accent
type tiles), fatigue clock (SVG ring drain), evidence ledger rows stamping in on-beat,
language-cycle caption tile, split dead-ad-vs-living-wall, price card with rule draw.

## Hard rules

No em dashes on screen or in copy. No fake humans, no fabricated testimonials, no avatars
implying human experience. Every number from the verified-claims list only. Individual
persons' names gated; companies are public record but prefer entity-type-only on screen.
Mobile type floor ≈ 40px at 1080p for anything that must be read. Brand/sign-off as ONE
constant in the comp so renames are a one-line edit.

## Gotchas that cost hours (do not relearn)

- Contact-sheet "blockers" are often sampling artifacts: verify before editing.
- ffprobe: one file per invocation. zsh: don't `set -- $var` for word-splitting loops.
- Renders die under memory pressure if a GPU generation batch runs concurrently: serialize.
- Detached `(cmd &)` subshells silently die at turn boundaries: use tracked background Bash.
- Maps and other WebGL: capture with real headless Chromium + generous waits; wheel-zoom anchors at
  the CURSOR, so mouse.move to the target before zooming; screenshot timeout 90s at high DSF.
- mflux full-precision models thrash 16GB (31G weights): but even 4-bit is ~8-12 min/frame.
- A `Still` composition (4:5 card) reuses the whole design system for the follow-up posts.
