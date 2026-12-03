---
name: story-motion-rules
description: >
  Strict storytelling and animation rules for ANY of our videos (product films, LinkedIn/ad cuts, explainers,
  launch teasers, shorts), of any length. Covers what comes first, middle and last; how examples connect to the
  narration; the effect vocabulary; and keeping the screen full of visuals. Use it when writing a script or shot
  list (plan gate), before showing a preview (self-check), and to REVIEW a finished or rendered video (review gate,
  with bin/measure.py). Generic: product-neutral, brand-neutral. Learned from studying a reference launch ad frame by
  frame (narration + animation only; nothing else from it is used).
---

# Story & motion rules

These rules are **strict**. A video that breaks a MUST rule is not finished. They sit next to the other skills:

| Layer | Skill |
|---|---|
| Timing, easing | LottieFiles `motion-design` |
| Look, palette, brand motion | `catalyst-motion` (or the brand's own skill) |
| Directing the eye, voice sync, self-check | `visual-direction` |
| **Story order, examples, effects, screen fill** | **this skill** |
| Pipeline, voice, music, render | `catalyst-film` |

If this skill conflicts with a **user rule** (e.g. "no captions", a pasted script, the user's timings), the user wins.
Note the conflict in the brief.

## Files
| File | Open when |
|---|---|
| [RULES.md](RULES.md) | Always. The rules with IDs (S = story, E = examples, N = narration, M = motion, F = fill, P = pacing). |
| [MOVES.md](MOVES.md) | Planning or building any scene change. The named connecting moves (MV-01…), the move gate and the freshness rule. |
| [moves/USED.md](moves/USED.md) | Before choosing moves (last 2 films), and after delivery (add the film's row). |
| [REFERENCE-TO-MOTION.md](REFERENCE-TO-MOTION.md) | A film needs new ideas, or the user shares a video they like: break down its moves, never its look. |
| [REVIEW.md](REVIEW.md) | Reviewing a video (yours or someone's). The procedure, the measure script and the report format. |
| [reference/study-notes.md](reference/study-notes.md) | You want to see each rule in a real ad, with timestamps. Study only. |
| `bin/measure.py` | Review gate: cuts, shot lengths, still runs, screen fill, logo hold, contact sheets. |

## The three gates
1. **Plan gate (script / shot list).** Before building, map the plan to the beat table in RULES.md §1 and fill the
   plan checklist in REVIEW.md §1, including the **move chain** (MOVES.md: `object out → MV-ID → object in · idea`,
   2–3 options for the opening, the signature moment and each chapter change). Missing beat or failing rule = fix the plan first.
2. **Self-check (before any preview is shown).** Scrub the changed moments against RULES.md §3–§5.
3. **Review gate (after render).** Run `bin/measure.py`, read the contact sheets, write the report in REVIEW.md §4.
   Every finding cites a rule ID and a timestamp. Do not change the video during a review; report, then wait.

## What we take from references, and what we never take
- **Take:** story order, how examples connect, effect types, pacing, screen-fill methods.
- **Never take:** characters, mascots, colours, names, UI designs, wording, music or any shot recreated 1:1.
