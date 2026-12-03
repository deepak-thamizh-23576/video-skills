# Moves library: named transitions and connecting moves

**Motion only.** Every move here works inside the brand you already have (colours, type, logo and look come from
`catalyst-motion` or the brand's own skill). A move changes *how things travel and turn into each other*, never
what they look like. If a move would break a brand rule (perspective, camera rotation, animated blur, animated
accent colour), use its brand-safe variant noted in the row.

The goal is a **connecting chain**: every scene ends on an object that becomes the first object of the next scene,
and the change of shape carries the next idea. The viewer's eye never has to jump, and each change pulls them on.

## How to pick a move (the move gate)
1. **Write the chain first.** For every cut: `object out → MOVE-ID → object in · the idea it carries`.
   Example: `Ana's phone → MV-01 → "Live dashboards" tile · the user's screen IS a use case`.
2. **2–3 options per key moment.** For the opening, the signature moment and every chapter change, write 2–3
   chain options that use *different* moves (same visuals, different motion). Pick one with a one-line reason, or
   show them as preview compositions when the user is reviewing (WORKING-RULES).
3. **Freshness (checked against [moves/USED.md](moves/USED.md)):**
   - the same move never twice in a row, and at most 2× per film (MV-01 and MV-02 may run 3×; they are the backbone);
   - each film uses **≥ 2 moves not used in the last 2 films**;
   - the **signature moment** uses a move new to the series, or a named new variant of an old one (`MV-01b`);
   - a move the film invents gets a new ID here before the film is delivered.
4. **Meaning test.** Say the chain row out loud. If "the idea it carries" is empty, the move is decoration: pick
   another or use a plain cut (MV-i in RULES.md).
5. **Readability.** A move with a shape change gets ~0.9–1.2 s: dissolve → details build → settle. On-screen words
   leave before the moving object crosses them.

## The library

| ID | Move | What happens | Carries the idea | Timing / recipe | Seen in |
|---|---|---|---|---|---|
| **MV-01** | Shared-element morph | The last object of a scene shrinks/grows into the first object of the next, starting at its own position and size. Mid-move it dissolves into the new shape, whose details build in. | "This thing *is* that thing" (a user's screen is a use case; a file is a record) | 1.15 s travel; swap starts −0.95 s before the cut, 0.36 s dissolve; details build 0.12 s after the swap, 3–5 frames apart; last 0.6 s tighten to final size | Data Streams LinkedIn, phone → "Live dashboards" tile (`main2/Explainer.tsx`, `Order` `exit="toTile"`) |
| **MV-02** | Glide and become | An object finishes its job, glides to the place its next role lives, then changes into that role. | The same part takes a new job (channel → hub) | glide 0.6 s, morph 0.6 s, overlapping by 0 s; the glow of its last job fades before the glide | Data Streams LinkedIn, channel → hub (`main2/SendScene.tsx`, `ChannelEnd`) |
| **MV-03** | Fan-out | One item splits into N copies that fly from the source and land on N targets **in the same frame**. | One action, many receivers, at once | copies leave at `at − 0.45`, land at `at`; scale 0.55 → 0.9 in flight; a ring pulse at the source | Data Streams LinkedIn, hub → four devices (`AllPreviews.tsx`, `EveryoneScene`) |
| **MV-04** | Push through | The camera pushes into a small element (a screen, a dot, a badge) until it fills the frame and becomes the next scene's background. | Going inside / zooming into the detail that matters | 0.8–1.2 s, decelerate; the next scene's content fades in over the last 30% | — |
| **MV-05** | Pull-out reveal | Start on a macro detail; pull out to show it is one part of a bigger system. | Scale: "this is one of many" | 0.8–1.2 s; the surrounding parts arrive staggered as they enter the frame | — |
| **MV-06** | Type hand-off | A word of the headline flies and scales down to become a label or a UI value in the next scene. | The word you just heard becomes real in the product | 0.5–0.7 s; the rest of the line exits first (exit 30–50% shorter) | — |
| **MV-07** | Split and reassemble | A card or panel splits into its parts; the parts rearrange into the next scene's layout (a grid, a row, a timeline). | One thing is made of many (a request → many updates; an app → its services) | split 0.3 s, travel 0.6 s, stagger 33–50 ms per part, group gap ~300 ms | — |
| **MV-08** | Light lead | A light/comet runs along a path and draws the next scene's outline (a cable, a card border, a route) as it travels. | Flow and cause: data moving makes the next thing exist | travel ≤ 1.2 s on the view's axes, right-angle turns only; outline draws behind the head; born → travels → dissolves | — |
| **MV-09** | Collapse to count | A list or stack of items collapses into one badge or one big number (or the reverse: a number expands into its list). | Volume and summary ("1,000 subscribers") | 0.6 s; items stagger 33 ms into the badge; the count ticks as they arrive | — |
| **MV-10** | Object wipe | A moving object (a card sliding, a phone rising) is the edge of the wipe: the new scene is revealed behind it. | Continuity without a cut; the object pulls the story on | the object's move 0.6–0.8 s; the reveal is a hard mask on its edge, no feather | built for Data Streams LinkedIn but not in the final cut (`Order` `exit="push"`) |
| **MV-11** | Collapse to line | A panel folds to a thin line (scaleY to 1 px), and that line becomes the next scene's cable, timeline or divider. | The connection between two things | fold 0.35 s, line extends 0.5 s | — |
| **MV-12** | Depth swap | Foreground steps back (scale 1 → 0.92, opacity → 40%) while the background steps forward to become the subject. Brand-safe "focus pull": no animated blur. | Attention moves from one part to another | 0.5–0.6 s, both on the signature ease | — |
| **MV-13** | Ripple sync | The same small reaction (a pulse, a tick, a check) runs on several objects with a rhythm (left → right, or all in one frame). | Everyone got it / it is consistent | 3–5 frames apart, or the same frame when the point is "at once" | — |
| **MV-14** | Cursor carry | A cursor or a finger drags an element out of one UI and drops it into the next scene's UI. | The user does it, the product answers | drag 0.6–0.9 s on an arc, drop = 5% overshoot (the film's one success moment, if not used elsewhere) | — |
| **MV-15** | Typed swap | A label types, holds, deletes back to a shared prefix and types its new ending (or keeps its eyebrow and types the name). Avoid "delete the whole thing → type a new name": it reads as replacing a deprecated product. | Renaming / revealing the real name | 0.05 s per letter; hold ≥ 0.7 s before deleting | Data Streams LinkedIn intro, eyebrow + typed name (`main2/TitlePreviews.tsx`) |
| **MV-16** | Mirror close | The opening move runs again in reverse at the end (pull out at the start → push in at the end; morph A → B at the start → B → A at the end). | The ending rhymes with the opening (RULES S6) | the same timing as the opening, so the rhyme is felt | — |

`—` = not used yet: these are the first candidates for the "≥ 2 new moves" rule.

## Adding a move
Copy a row, give it the next ID, and fill every column. A move comes from one of three places:
1. **A film:** you built a connecting move that worked; add it with its file and function name.
2. **A reference** ([REFERENCE-TO-MOTION.md](REFERENCE-TO-MOTION.md)): a move broken down from someone else's
   video, rebuilt in our look. Note the reference in [moves/USED.md](moves/USED.md), never in the row's look.
3. **A variant:** an old move with a real change (a different trigger, direction or object count) gets a letter
   (`MV-03b`) and its own row.
