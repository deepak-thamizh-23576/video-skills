# Working rules: how a film is reviewed and finished

These rules come from every review round of the long-form films (Data Streams overview, AppSail agents overview,
Going live on Catalyst).
The user starts with a short prompt, Claude shows a version, the user asks for more depth or a change, and the film
converges through many small rounds. Follow these rules in every round. They override defaults; the user's explicit
words in the current session override them.

**Read `../visual-direction/SKILL.md` first.** It holds the generic rules of directing a viewer (think before
building, one focus, camera, flow and continuity, voice sync, restraint, consistency, options, the self-check before
showing). This file keeps only what is specific to Catalyst films and this Remotion kit.

## 1. The review loop
- **Every visible change is a preview first.** A design, copy, layout, timing, voice or music change is built as its
  own Studio composition (or `<Still>`) next to the film, never straight into the film. The user approves it, then it
  goes into the film and the preview is deleted ("update the main and delete the preview"). A clear bug (an element
  off its line, a typo, a misalignment the user pointed at) may be fixed directly; say what changed.
- **Options are named and side by side.** When the user asks for options, give 2–4 (never more), each a separate
  composition with a short descriptive id (`Close-A-Console`, `Thumbnail-F-Deck`), each one idea that differs clearly
  from the others. Say which one you would pick and why, in one or two lines.
- **Touch only what was asked.** "Reduce the icon" means the icon inside the box, not the box. "Edit F" means only F.
  Never change, rename or delete a version or element the user didn't name, even while tidying. If you removed
  something by mistake, say so and restore it exactly.
- **Delete only on request, and only what was named.** When the user picks, delete the versions they told you to
  delete, not the ones you think are unused. Project code you remove goes to the Trash, not `rm`.
- **Ask what a vague note means only when two readings lead to different work.** Otherwise pick the most likely
  reading, say it in one line ("I read this as …"), and build it.
- **If the user rejects a direction twice, change the concept, not the size.** Shrinking a flowchart that "looks
  crowded" doesn't fix it; a different single-object concept does.
- **Short answers, one point at a time.** Lead with the result, then the few facts that matter. Tables for
  comparisons. No recaps of what didn't change.
- **Script text first.** "Show me" a wording change means text options in chat (2–3, with a pick). Voice, timing and
  previews only after the user picks a line.

## 2. Studio and renders
- **One Studio tab.** Never open a new browser tab per preview (`open http://localhost:…/Comp`); name the composition
  and let the user pick it in the sidebar. Several Studio tabs on one port make Studio throw `AbortError: signal is
  aborted without reason` on every zoom (each tab refetches on the others' `storage` events).
- **Previews start at frame 0.** Never preview with a negative `<Sequence from>` offset: `OffthreadVideo` desyncs and
  per-frame overlays (blurs, dummy text) appear in the wrong place. To preview a late moment, register the scene
  itself, or pass the frame offset into the component.
- **Self-check before showing.** Render a still of every new preview and look at it (crop details) before telling the
  user it is ready. Check text clipping, overlap, alignment and the small-size view.
- **Never render the film unless asked.** When asked: typecheck, check the voice files exist, render to a temporary
  path, then verify the file (resolution, audio stream, length, a contact sheet of frames every 3s across the whole
  film, a full transcript against the script). Only when it all passes, move the old file to the Trash and put the new
  one in its place. Report what was checked.
- **Keep disk free before a render.** Chrome fails on large frames below ~5 GB free. Remove temporary bundles in a
  `finally`, and render stills one frame at a time with a bounded `offthreadVideoCacheSizeInBytes`.
- **QA pass before the final render** (Going live, 2026-11-27): two fresh reviewer agents, one per half of the film,
  each given the tools and the list of already-accepted items, checking every 0.5 s and every 2–3 frames through
  transitions, clicks and zooms. Confirm each finding yourself at full size, fix it, re-verify it, then render. They
  caught what self-review missed: an end card cut off, a radio that switched with no click, a grey cover on a cut row.
- **4K = `scale: 2`** in `renderMedia` (3840×2160, crf 16), written to `<slug>-4k.mp4` beside the review render (the
  render script's "single deliverable" cleanup must not run, so nothing is deleted). Going live: 201.7 s, 6,051 frames
  in 736 s at concurrency 6, 57 MB. Verify frames grabbed from the file itself, not from Studio.
- **The end card needs its room.** The lockup draws for ~2 s and must hold ≥ 1 s: its start is ≥ 3.0 s before the
  film's last cut. Re-check it after any timeline shift (shortening a pause moves the end too). For a voice-only film,
  extend the last cut and pad `mix.wav` with silence; the voice stays byte-identical.

- **Name the film's composition `main`** and keep only it plus the previews in Studio; old variants go once the user
  agrees. Point the film scripts (`stills`, `layout`, `render`) at `main`; `stills.mjs --comp=<id>` renders a preview.
- **Short labels when listing files or compositions** (`F1 · LiveCardPreviews.all5.tsx`) so the user can answer "trash
  F1–F5". Show what would be deleted and why, then wait.
- **Renaming or moving the repo kills running Studios** (they keep the old absolute paths and every request 404s):
  restart each Studio from the new path. Temporary Remotion bundles pile up in `$TMPDIR/remotion-*` (12 GB once, disk
  full): every script removes its bundle in a `finally`.
- **Check the root container** for stray `translate`/`scale` (a Studio visual-edit nudge of `-2px` shipped a black edge
  to LinkedIn) and check the export's four edges before delivering.
- **Window previews of only the fixed part** (a `<Sequence from={-start}>` inside a `<Series>`) worked for the
  2026-11-29 fix rounds, recordings included; still scrub the recorded clips in them for sync before showing.

## 3. Product truth (before any claim reaches the script or the screen)
- **Valid and safe claims only.** Every architecture or capability claim must be something the product team states
  or the docs state, and that works for real. When a product team objects (e.g. "AppSail can't guarantee the
  instance stays up after the response"), change the architecture and the film, don't argue around it.
- **Test the claim for real when it matters.** "What happens if the service goes down mid-task?" is answered by a
  real test (take it down, watch the job, check the data), not by reasoning. Report observed results separately from
  what you expected.
- **Use the docs' numbers and words.** Real limits (100 concurrent requests per AppSail instance, a new instance at
  80%) beat invented ones. Use the docs' term for the product (AppSail deploys "web services"; Slate deploys front-end
  "web applications") so sister products are never confused.
- **The thumbnail and screen promise only what the video shows.** No third-party logos or use cases (e.g. "vibe-coded
  apps") the video doesn't cover; no public mention of a sister product's current gap. Suggest a separate video instead.
- **Model-neutral.** Never promote one AI model or vendor; demos run an open-source model set by env vars.
- **The docs can be out of date: check the console.** On Going live, the docs said a card is needed before the first
  deployment (it wasn't), that deployment copies "data" (only schema and configuration arrive; rows don't), and that
  Development is "at no cost" (the Billing FAQ says usage in both environments is billed). When pages disagree, trust
  the newest page plus the live console plus the product team, and give the user each doc bug as page link · line ·
  exact quote · what the console did.
- **An example must be true end to end.** "Map a domain in Production, deploy it back to Development" failed because
  domain mapping exists only in Production. Check that the example works in the direction the line claims, or drop it
  and keep the general statement.

- **Support tickets show what viewers get wrong.** When the user shares tickets, list each confusion (Slate: root
  domain not supported, DNS records not copied exactly, Request never clicked), verify the fix in the docs and the
  console, then change the line and the visual so the film answers it. Read-only ticket tools only; refer to tickets
  by number, never by customer name or content.
- **A prototype is followed only where the docs agree.** When the film follows a console prototype, any rule the docs
  contradict follows the docs (Slate: environment variables exist for every framework, not only Next.js).
- **No step the product doesn't have.** Cut action words the UI doesn't need ("save the changes" when the dialog has
  no save step); they make the viewer hunt for a button.

## 4. Narration and script
- **Story first, plain words.** Open on a real moment or a plain definition, not a slogan; no generic AI claims.
  Sell it like the feature owner (`LEARNINGS.md` → Direction).
- **Point to an explainer where its term first appears.** "If you're new to Data Streams, we've got a separate
  video…" goes right after the first sentence that names Data Streams, not in the middle of another flow. Keep a
  technical flow (request → save → submit → reply) unbroken.
- **Visual beats land on their words** (`visual-direction` §5). A line that describes a possibility ("can scale down
  to zero") may show the real state first and then the possibility (1 live instance → back to 0).
- **No captions, ever.**
- **The voice describes the screen it plays over** (`visual-direction` §4). If a screen needs words (View Details),
  add a line for it; a new idea ("deployments work both ways") starts on its own screen, cued on the line's first word.
- **One hero gets the gradient** (`visual-direction` §2), e.g. a billing meter: gradient dollar figure, grey usage bars,
  one amber bar for the newest arrival.

## 5. Voice
- **The user's recorded voice is the source.** Re-recorded lines are spliced into the existing take at real silences
  (find the quietest 20 ms point inside each gap; 10 ms fades), so the total length changes only by the new words.
  Reordering a sentence is a splice too: cut at three silences, swap, and shift the visuals by the moved length.
- **Verify every voice edit by transcript** (faster-whisper `small`) against the script. Transcribers drop or misspell
  words ("AppSale", a skipped "So the"); check a suspected gap in the audio itself before reporting it.
- **Deliver a voice-only file on request** from the final render (`-vn`), at the film's length, so timings match.
- **Inserting a Kokoro line** (`timeline.json`): add it at its `at`, run `./film vo`, then shift every later line's
  `at` **and** its `words[].t0/t1` and every later cut by the new length plus the pause, and renumber every
  `word(line, …)` reference above the insert in **all** compositions that share the timeline. Then `./film sound --force
  && ./film mix --force`, copy the mix into `public/` and bump the audio `?v=` so Studio reloads it.
- **Changing one Kokoro line mid-film:** back up the old line file, regenerate only that line with its own seed
  (seed + line number, so every other line is unchanged), and rebuild the whole voice track as **one file** (each line
  wav at its `at`, pauses inserted at the timeline gaps, cut points checked by RMS to be silent). Never play stitched
  clips in the player: overlapping segments clash. Give the new track a new name (`vo-guide-5.wav`) and keep the old.
- **Holds live in the voice:** a pause after a word (`after(line, word, pad)` gap in `timeline.ts`; it takes the last
  match of the word) shifts every later line and cue together. Don't stretch the visuals to make room.
- **`word()` matches case-insensitively and takes the first hit:** "And" also finds "and". Pass the occurrence index for
  repeated words.

## 6. Design
- Generic finish rules (measured alignment, nothing touches, no stray lines, solid boxes) are in `visual-direction`
  §6. Kit specifics: when widths differ, mirror the edge that faces the subject, not the outer edge; avoid accidental
  wraps with `nowrap`; dots and pulses on a path use `offset-path` (it already centres them; never add negative margins).
- **A bigger thing is bigger on both sides.** A front card in a deck is taller above and below its neighbours, never
  top-aligned with them.
- **No childish labels.** "running your app" under an instance reads cheap; show state by design (a live dot, a load
  bar, a tile), not by a sentence.
- **Real brand marks in their real colours** for third-party runtimes and tools (Node, Python, Java, Docker), using
  files the user supplies when they do. White marks only when the design is deliberately monochrome.
- **Realistic, readable numbers.** Use plausible values from the docs, and show a number or a bar, not both, when
  space is tight.
- **No glowing hairline across content** as boxes open or fold. Remove a box by folding it (red boxes and grid-in-box:
  `visual-direction` §2, §6).
- **Nothing rides up beside the chapter tag.** When a camera move carries world content to the top-left tag's height,
  lay a black fade under the tag, but only while that camera is off its wide view (opacity from the camera's offset).
  A permanent fade read as a "black blur" over the console's top edge and hid the grid (user, Going live).
- **Big glides ≥ 1.4 s** (`visual-direction` §3): a ~770 px cross-frame glide read as a snap at 1.1 s; start it
  earlier so it still lands on its word.
- **A folding box keeps its rounded corners** all the way (`clip-path: inset(… round r)`); the old scene is gone
  before it opens (`visual-direction` §4).

## 6b. Fonts and licences (NEVER compromised — user, 2026-12-02)
Every pixel of text in a film ships on Zoho's channels, including text inside screenshots, captured pages, demo
sites, terminals, wall tiles and thumbnails. One unlicensed font is enough for a takedown or a claim that costs the
whole film. This rule outranks speed, looks and convenience; if a font can't be cleared, the text changes, not the rule.
- **Allowed:** **Zoho Puvi** (Zoho's own typeface; `FONT`, bundled in `public/fonts`), **Inter** (SIL OFL; load it,
  e.g. from Zoho's CDN `static.zohocdn.com/webfonts/inter…` the way the Catalyst console does), **JetBrains Mono**
  (SIL OFL; `MONO`, bundled with its licence `public/fonts/OFL-JetBrainsMono.txt`). Another font only after checking
  its licence allows commercial video, then add it to `bin/font-check.py` `LICENSED` with the licence file beside it.
- **Never render text in a system font:** Apple (SF Pro, SF Mono, `-apple-system`, `system-ui`, `ui-monospace`,
  Menlo, Monaco, Helvetica, Avenir, PingFang…), Microsoft (Arial, Georgia, Times New Roman, Segoe UI, Consolas,
  Verdana, Calibri…), or a bare generic (`sans-serif`, `serif`, `monospace`) that resolves to one. Apple licenses the
  SF fonts only for mock-ups of Apple-platform software; macOS/Windows system fonts are not cleared for our videos.
- **Naming a font is not loading it.** A stack whose first family is not loaded falls back silently (Slate film:
  storefront/hook/wall pages asked for "Inter", which isn't installed → screenshots came out in SF Pro; `MONO` was
  `'SF Mono', Menlo` → Menlo everywhere). Every page we build or capture loads its fonts (`@font-face` / font link),
  and every film stack starts with a loaded, licensed family.
- **Captured pages count.** Demo sites, storefronts, wall tiles, terminals, log panels: give each page its own
  `@font-face`, and override a prototype's system-font rules (e.g. a log panel's `ui-monospace, Menlo`) with an
  injected stylesheet in the capture script. Before capturing, probe the real rendered font in the capture browser
  (CDP `CSS.getPlatformFontsForNode`: anything marked system, e.g. `.SF NS`, is a fail).
- **The gate:** `./film fonts` (also inside `./film check` and before every `./film render`) runs
  `.claude/skills/catalyst-film/bin/font-check.py outputs/<film>`; it must print ✓ before any preview is shown, any
  capture round is used, and any render. A ✗ is fixed, never waived.

## 7. Screen recordings
- **Replace personal data, don't blur it.** Paint a dummy value ("developer@example.com") over each email, in the
  console's own font (**Inter** for the Catalyst console, verified by overlaying the real string at 28 px), in the
  text colour **as it appears in the render** (measure the neighbouring text in a rendered still; the render shifts
  colours slightly), on each row's own background, with feathered cover edges. Check the last, half-hidden row of a
  table too. Instance IDs and other non-personal IDs don't need hiding.
- **Patch a recording with a real screenshot** when the recorded state is wrong for the story (0 live instances where
  the voice talks about activity): take the panel from a real console screenshot at the same pixel scale, match its
  whites to the recording, and grow the spotlight with it.
- **Walkthrough camera:** establish, push in, hold, zoom out, click (`visual-direction` §3). Show only the page (crop
  the browser bar).
- **Retime the recording, don't re-record.** Cut each take into pieces so its own clicks land on their words; cut
  waits and blank loading frames.
- **Record past the end state** (after "Successful", keep going: details, back to the list). If a take stops short of
  a click, hold its last frame with the cursor painted out (patched from another frame of the same take) and draw the
  same arrow cursor gliding to the button and clicking.
- **No state changes without a click** (`visual-direction` §4). When stills are swapped (form A → form B), draw the
  click: remove the recording's resting cursor in a copy of the still, switch to it
  instantly (a crossfade leaves a ghost arrow), and let ours take over at the same spot and size (`41/35 × camera
  scale` for the console's arrow). It glides, clicks as the swap happens, rests, then hands over to the next cursor
  with no fade gap.
- **Edit pixels, not CSS patches, on stills.** A 1-px CSS line or box over a scaled screenshot never matches: the image
  is resampled, the rectangle isn't. Fix a copy of the PNG instead (copy clean neighbouring pixels over the cursor, or
  shift glyphs left to drop a typo such as "tasskBoard"), and keep the original file.
- **Paint out OS artefacts:** the macOS Caps Lock bubble under a text field (rebuild the field underline under it) and
  Chrome's status-bar link preview (crop ~50 rec px off the page bottom). Check every typing and hover moment.
- **Rows cut by a list's edge still get the dummy.** Draw it like a whole row and clip it at the edge, on the list's
  own bottom-shadow gradient, with the cover reaching 1–2 px past the edge (resampling bleeds the real text's last
  row). A blank cover there reads as a grey box. Scrolling lists are baked (`scripts/bake-clean.mjs`), so overlays
  can't drift in Studio. Re-bake after any cover change, then scan every frame for leftover real-address ink.

## 8. Music
- **Original only** (the kit synth), unless the user supplies a track. A pad-only bed reads as "humming that fills
  the silence"; a score needs **rhythm, a bass line and a recognisable hook**.
- **Audition 3 short options** (30s each, under the real voice, ducked) in clearly different styles before scoring
  the full film. Offer the YouTube Audio Library (no Content ID claims) as the alternative if none fits; the user
  downloads the track.
- Under a voice, music sits ~11–12 dB below the voice in gaps and ducks a further ~7–8 dB while speaking.

## 9. Thumbnail
See `production/thumbnail.md`. In short: one focal object, a 3–5 word line in the docs' terms, nothing in the
bottom-right corner, test at 320 px and 168 px wide and in greyscale, the product name in one colour, honest content.

## 10. Hard limits
| Limit | Value |
|---|---|
| Options per request | 2–4 |
| Thumbnail line | 3–5 words; product's official term |
| Smallest text on a 1280×720 thumbnail | 16 px |
| Visual beat vs its spoken word | ± 0.3 s |
| Text clear space | ≥ 56 px from art, ≥ 40 px between blocks (`./film layout`) |
| Music under voice | −11 dB in gaps, ducked a further 7–8 dB while speaking |
| Renders | only when asked; verified before replacing the old file |
| Studio tabs per port | 1 |
| Claims | docs- or team-stated and tested; nothing the video doesn't show |
| Fonts (code, captures, thumbnails) | Zoho Puvi · Inter (loaded) · JetBrains Mono — never a system font; `./film fonts` ✓ |
| Console walkthrough order | the console's real order; never back to an earlier screen |
| Gradient per frame | the hero only |
| End lockup start → film end | ≥ 3.0 s (draws ~2 s, holds ≥ 1 s) |
| Large camera glide / pull-out | ≥ 1.4 s |
| 4K render (scale 2) | ~3.6 s of render per second of film at concurrency 6 (Going live: 736 s for 201.7 s) |
