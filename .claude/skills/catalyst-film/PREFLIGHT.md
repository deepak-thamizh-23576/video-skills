# Pre-flight: settle these before the first preview

Learned from ~570 messages over three films (Going live on Catalyst, 20–27 Nov 2026, ~400 review rounds; the Data
Streams LinkedIn film, 27–29 Nov; the review/fix rounds, 29 Nov). Almost every round was a correction the user had
already made once. Each item below names the time sink it prevents. Read it with `WORKING-RULES.md` and
`../visual-direction/SKILL.md`; the user's words in the current session override all three.

## 0. Keep the film's memory alive
- **One film = one chat, start to finish.** Never send the user to a new chat mid-film ("why in new chat? still we
  haven't complete this video"). A new film starts in a new chat.
- **Keep `outputs/<film>/wishes.md`** (template at the end). After every round, add the user's new decisions in one line
  each, with their words. Read it at the start of every round and after any context compaction: compaction dropped a
  whole film's decisions once, and the agent then claimed the film was made "in another chat".
- **Before changing a scene, check its history:** `wishes.md` first, then search the session transcript for the scene.
  Never undo a choice the user made (a fade they picked, a hold they asked for, an image they supplied).

## 1. The opening and the words (prevents: whole first cut rejected; ~8 title rounds; copy churn)
- **Agree the opening concept in words first:** what the product *is*, explained so a 12-year-old gets it, then how the
  name arrives ("Introducing" → name). Show 2–3 written concepts, wait for a pick, then build.
- **Title card like the earlier films:** the feature's own name (no "Catalyst …" prefix, no "in Catalyst"), the icon
  exactly as the console shows it, in Catalyst colours, in a circle, then the text.
- **Write the full on-screen text list early** and get it approved (copy it to the user's clipboard on request):
  short declarative lines, **no full stops at line ends**, the product name said once (a CTA at the end, not the name
  again), a real CTA command **tested before it is shown**.
- **Script facts are checked before the script is shown** (`WORKING-RULES.md` §3): docs + the live console + the team.
  Flag pricing, "free", "everything is copied", and direction claims ("both ways") explicitly. Billing wording that the
  user approved: "based on the resources your application uses … compute time, storage, requests, and other operations".

## 2. House look, reused (prevents: ~15 framed-layout rounds relearned by correction)
Open the previous film's code (`outputs/go-live-production/video`, `outputs/datastreams-linkedin/video`) and reuse:
- Catalyst logo **top-right for the whole film** (equal margins, like a YouTube watermark), gone only for the end lockup.
- Topic tag **top-left**, light; the usual grid background that stays still; boxes align to the grid.
- **No grid lines inside any box, even dimmed** (dim with brightness). Rounded corners, inner = outer.
- The console frame border from the Data Streams film; it dims when the camera focuses on something and during pop-ups.
- Minimal chrome: no stray lines, dots, arrows, borders or red boxes. Every line must mean something and connect.
- Catalyst colours; the gradient on the hero only. **Dim what isn't the focus strongly**, not slightly.
- Long-form YouTube films: dark framed stage. Short LinkedIn launch films: **white mode**, 16:9, stageshow kit.

## 3. Product footage (prevents: re-shoots, stills swapped for recordings late, ~6 rounds hiding leaked UI)
- **Demo pages and captures load their own fonts** (Zoho Puvi / Inter via @font-face, JetBrains Mono for code) and
  are probed in the capture browser before shooting; a page that falls back to SF Pro, Menlo or Georgia is re-shot.
- **Seed the demo project first** (Catalyst MCP) so no screen is empty or shows zeros; light, believable values.
- **Give the user a recording shot list** (screen · action · what must be visible · record past the end state) and
  collect recordings from the Desktop before designing the walkthrough. Real recordings beat stills.
- **List every sensitive or leaked string per recording before the first preview** (emails, "free of cost", other
  projects) and paint each out with the console's font and rendered colour, checked frame by frame through scrolls. No
  blur, no visible patch ("I said you clearly dont show that something is hidden").
- Crop the browser bar, the Mac wallpaper and window edges; show only the page.
- **The real console's flow and order**, not the voice's: one cursor, every change has its click (Close, Cancel,
  Minimize only closes the pop-up), never jump back to an earlier screen.

## 4. Storyboard per cut (prevents: ~10 "connect the shots" and sudden-swap rounds)
For every cut, write three things in the brief before building, and check them in review:
1. **Carry-over:** which element of this shot becomes or leads into the next ("a screen's focusing point should drag the
   view point to the next screen's"). Phones turn into the next thing; they don't just vanish.
2. **Camera:** establish the whole screen → push in on what the voice names → hold to the click → zoom out → click → next
   screen. One smooth move per intent, zoom inside the frame, no zig-zag, no zoom on what is already readable.
3. **Word:** the voice word (or, for music-only films, the beat) the change lands on, from the word timings.

## 5. Gates before showing anything (prevents: 12+ one-at-a-time spacing fixes, glitch reports)
- **Font gate (never waived):** `./film fonts` prints ✓ (WORKING-RULES §6b): every text, including text inside captured
  pages, demo sites and thumbnails, is in Zoho Puvi, a loaded Inter, or JetBrains Mono. No system font, ever.
- **Layout gate:** no empty quadrant, no cramped end, gaps even (both too tight and too wide count), nothing clipped,
  nothing touching or overlapping, the hero fills its zone, frames full but never congested.
- **Motion gate:** scrub every transition frame by frame: no blink, jump, shake, double cursor, half-pixel softness on
  small text (whole-pixel positions, no resting transform).
- **Holds:** the user asked for "a few more milliseconds" four times in one film. Give each key moment ~0.3 s more
  than feels needed, and let every animation finish before the next starts.
- **Readable, not waiting:** an explainer card holds ~2 s still after its last row; a voice pause over ~1.5 s with
  nothing new reads as waiting (Slate, 2026-12-02).
- **Options are real alternatives** (different concepts, not reordered or recoloured). When the user asks for 5, give
  5; otherwise 2–4. Say which you'd pick.

## 6. Music and voice (prevents: ~4 music rounds)
- Previews are silent unless the user asks. Offer 2–3 tracks once, matched to the edit's rhythm; the pick is reused.
- Voice-over films: the user records in ElevenLabs from the exact script copied to the clipboard and drops the files in
  `~/Downloads/01-Junks`. Check for glitches and gaps after every voice change; cut long silences everywhere.
- No stray sound effects or noise unless asked.

## 7. Before the final render (prevents: the LinkedIn black edge, re-renders)
- Full validation with fresh reviewer agents (`WORKING-RULES.md` §2), then render only when the user asks.
- `./film fonts` ✓ on the final code and captures (it also runs inside `./film render`).
- Check the export itself: resolution and aspect for the platform (LinkedIn uses 16:9 here), **all four edge columns
  and rows** (a stray `translate` on the root left a 2 px black line), loudness, length, and the logo hold.
- Deliverables go to `~/Downloads/01-Junks` with the name the user gives; the old file goes to the Trash.

## 8. Reviews and fix rounds
- Give an external reviewer the **newest** render (not an older file in the film folder) and a short list of what
  changed since the last review.
- Triage a review by impact for the user: what is a real defect vs a rule that doesn't fit this format vs a choice the
  user already made. Recommend moving on when what is left is polish.
- Fix rounds: previews of **only the fixed stretches**, from a copy of the code (`src/fix/`); main is untouched until
  the user picks; then merge, delete the previews, and prove the voice timings and audio are unchanged.

## wishes.md template
```markdown
# <film> — the user's decisions (newest last; one line each, with their words)
- 2026-MM-DD scene/thing: decision — "user's words"
```
