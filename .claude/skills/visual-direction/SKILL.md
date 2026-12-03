---
name: visual-direction
description: >
  How to direct a viewer's eye in any video, animation, screen walkthrough, thumbnail or banner: think before
  building, one focus per beat, camera language, flow and continuity, voice-to-picture sync, restraint, consistency,
  deep (not cosmetic) options, and a self-check before anything is shown. Generic: not tied to a product or tool.
  Load it FIRST, before the first preview, for any film, motion, explainer, walkthrough, thumbnail or banner work,
  and re-read it before every review round. It holds the corrections a reviewer made ~400 times on one film.
---

# Visual direction — direct the viewer, not the pixels

A viewer watches once, at speed, and never pauses. They don't know the product, the screen or where to look. Every
frame has one job: put their eye on the thing the voice is naming, at the moment it's named, long enough to
understand it, and then carry them smoothly to the next thing. Everything below serves that.

Where these rules came from: one 3-minute film (Going live on Catalyst, Nov 2026) took ~400 review rounds over 31
active hours. Roughly: camera 30 · flow/continuity 30 · finish I should have caught 45 · voice sync 20 · too much on
screen 15 · shallow options 12 · rushing 10 · inconsistency 10. None of them needed taste the model lacked — they
needed it to **slow down, think as the viewer, and check its own work.**

## 1. Think before building (most rounds were lost here)
1. **Read the voice line first.** What must the viewer understand by the end of this line? One sentence.
2. **Pick the one thing that shows it.** The real object (the real screen, the real button, the real state), not a
   diagram about it. If you can't name the hero in two words, you don't have one yet.
3. **Decide the order the eye travels** — what appears first, what next, what leaves — and tie each step to a word.
4. **Only then decide the look** (layout, motion, colour).
- **For anything with more than one moving part, say what you understood before building** ("I read this as: … Then
  I'll …"). Wait only if two readings lead to different work; otherwise build right after saying it.
- **Don't rush.** Speed is not the goal. A considered version beats three quick ones the reviewer has to correct.
  "Don't urge" means: re-read the request, check the whole sequence around the change, verify, then show.
- **Think like a director and a UX designer**, not like someone fulfilling a ticket. A literal fix of exactly the
  words asked, done minimally, is usually wrong: understand the intent, then make it good for the viewer.

## 2. One focus per beat
- **One hero per moment.** Everything else is dimmed, smaller, or absent. If two things move, the eye splits and
  both are lost.
- **Never add elements to look rich or innovative.** Each element must earn its place by explaining the line. When
  something is "congested", remove — don't shrink.
- **Viewers don't pause.** Never pack several facts into one frame "so they can read it". Show one fact, simply,
  big enough to read at once, then the next.
- **Dim what's secondary** (lower brightness), so the hero is the brightest, most saturated thing. Colour accents
  (gradients, brand colour) go on the hero only; a second accent nearby cancels the first.
- **No pointer decorations:** no red boxes, rings, arrows or highlight frames around UI. The camera and the real
  cursor guide the eye.
- **No empty staring.** Never show empty boxes, placeholders or a static frame while the voice talks about something
  else. If there's nothing to show yet, the picture isn't ready.

## 3. Camera language (think like a film)
- **Establish, then push in.** Every new screen first appears whole, so the viewer learns where things are. Then push
  in on exactly what the voice names. Never open zoomed in on an unfamiliar screen.
- **Zoom out, then act.** Before a click that changes the screen, pull back to the whole view, click, and let the next
  state arrive in context.
- **Hold to the action.** Stay on the target until it's clicked or explained; don't drift off mid-sentence.
- **One smooth move per intent.** No zig-zags, no up-and-down wobble, no shake, no chained small corrections. A move
  starts once, eases in and out, lands, and holds. Big glides take ≥ 1.4 s.
- **Count the moves.** At most about one camera move per 1.5 s of voice. Five pushes and pulls in a 4-second line
  read as a zig-zag even when each one is smooth.
- **Zoom within the frame.** Push in on content inside its frame; don't blow the whole frame past the screen edge
  ("scary").
- **The camera follows the action.** When something travels (a light, a dot, a file), the camera travels with it and
  frames where it lands, centred. The background stays still; only the subject and the camera move.
- **Hide what the current zoom doesn't need** (guides, dashed lines, far elements); show them again on the pull-out.
- **Spotlight a list once, in reading order** (whole → first → second → whole), under one slow straight push-in.
  Spotlight jumping up and down, or the camera sliding sideways while the spot moves, reads as a zig-zag (Slate DNS records).

## 4. Flow and continuity (the real world has no jump cuts)
- **Connect the shots.** Every shot's closing element hands the eye to the next shot ("a screen's focusing point should
  drag the view point to the next screen's view point"). Plan the carry-over for every cut before building; an object
  transforms into the next thing rather than disappearing (a phone folds into the dashboard tile it stands for).
- **Move only what changes** (the number and its label, not the whole card); **hold a little longer** than feels needed.
- **A progress line never runs ahead of its stops.** It reaches each stop as that stop's tick lands on its word, and
  the stop's label appears when the line arrives, not before ("the line just passed first … later coming back to the
  tick marks"; Slate recap).
- **Make room only as far as the new element needs.** To show a side card, slide the screen just far enough that the
  part the voice is about stays visible (Slate: 580 px, the typed domain still in view), dim it, open the card once the
  slide has settled, and fold the card before the screen returns. A reference film shows the principle, not a layout
  to copy ("i dont want exactly the same, I just showed that as an example").
- **Nothing appears or disappears suddenly.** Every element arrives and leaves with motion that fits it. No blinks,
  no pops, no one-frame flashes — especially at the start and end of zooms and cuts.
- **No state change without its cause.** A selection, page, dialog or pop-up changes only when the cursor clicks
  it. Close a pop-up by clicking its close button, not by fading it. If the footage lacks the click, recreate it
  faithfully (the product's own cursor gliding to the real button) rather than skipping it or asking for a retake.
- **Behave like the real product.** A click triggers what really happens next (loading, a notification, the
  detail view), in the real order. Never jump back to an earlier screen to fit the narration.
- **Continue from where the last shot ended.** The next scene picks up the last scene's object and position; don't
  restart fresh when you can continue.
- **Paths are continuous.** Anything moving from A to B visibly leaves A and visibly reaches B along one line; it
  never vanishes and reappears elsewhere.
- **One transition style per idea.** Two parallel things (e.g. two environments) enter and leave the same way.
- **Old scene out before new scene in.** Let a closing thing finish closing before the next opens; no leftovers
  sweeping over new content.
- **Don't reverse to exit.** When a scene is done, let it disappear forward; don't play its entrance backwards.

## 5. Voice and picture together
- **The picture shows what the voice says, when it says it** (± 0.3 s, from word timings, never by eye).
- **Give each screen time to land.** After a key word, hold ~1 s before moving on; a new idea gets a breath before
  it starts. Too fast is a bug.
- **Cut dead air, cut dead lines.** A long silence or a line that adds nothing relevant should go — shorter is better
  than padded.
- **Every word the voice names must be visible.** If the voice says "Production", Production is on screen then.
- **Quick lists ("build, configure, and test") stay visible word by word without moving the camera.** Hold one
  framing and let each item appear or light up in place on its own word. Don't skip the words to avoid motion, and
  don't move the camera once per word. (Agent test 2026-11-27: one plan held a still frame over "configure… test" — the
  exact thing the reviewer had corrected.)
- **An explainer card stays fully still ~2 s after its last row lands**, so it can be read; write the hold into the
  voice as a pause rather than cutting the card short ("it just came … suddenly disappeared"). Silence beyond ~1.5 s
  reads as waiting ("too much of wait time"): trim the pause, not the card's still time.
- **If the line is too short for what must be shown, say so — don't cram.** Propose the fix (a pause in the voice,
  fewer screens, or dropping a screen the words don't need) instead of shortening holds and glides.

## 6. Restraint and finish
- **Nothing is cut off** that matters. Nothing touches. Spacing is even and measured, not eyeballed.
- **Centred means measured:** equal gaps on both sides, in pixels.
- **Boxes are solid:** background patterns (grids) never show inside a box, even when it's dimmed (dim with
  brightness, not opacity).
- **No line without a reason.** Every line, border, divider or connector must mean something; otherwise remove it.
- **Crop the junk:** browser chrome, OS wallpaper, empty white margins, status bars, personal data (replace with
  dummy values; never blur).
- **Icons and labels come from the real product** (its own icons, its own words), simplified only enough to read
  at the final size.
- **A recognisable outside icon may help** (a designer's note: a git-branch icon before branch names). Use the
  ecosystem's own glyph (GitHub Octicons for Git), check its licence and keep the licence file with the asset.

## 7. Consistency
- **Match what's already agreed** — corner radii, colours, fonts, logo and tag placement, the look of earlier videos
  in the series. Before designing, look up the existing values in code; don't approximate.
- **Inside and outside agree:** if the frame is rounded, the content is rounded; don't mix sharp and curved.
- **Persistent elements stay persistent** (channel logo, chapter tag): they don't vanish mid-film.

## 8. Options that are worth showing
- **2–4 options, each a different idea**, not the same idea resized, recoloured or reordered. Reordering labels
  is not a new version.
- **Different perspectives:** e.g. a literal UI view, a metaphor, a flow, a before/after. Don't copy the reference
  you were shown; take its principle.
- **Say which you'd pick and why**, in one line.
- **"That flow was fine, just fix the mistake" means keep the layout.** Show options of the same design with the flaw
  fixed different ways (pacing, line motion, label timing), not new concepts. Two rounds of redesigns were rejected on
  Slate before this.
- **When rejected twice, change the concept**, not the size.
- **"Go back" means exactly the previous accepted state.** Keep the earlier version so you can restore it.

## 9. Before you show anything — the self-check
Scrub every changed moment frame by frame through its transitions (every 2–3 frames through cuts, zooms and clicks),
then answer each line honestly. If any fails, fix it before showing.
- [ ] One hero per beat; the eye knows where to go; nothing extra.
- [ ] Each screen is established before it's pushed in on; zoom out before each click.
- [ ] No blink, pop, jump, wobble, zig-zag or one-frame glitch at any cut or zoom boundary.
- [ ] Every state change has its click; the order matches the real product.
- [ ] Each visual lands on its word and holds long enough; no dead air, no empty staring.
- [ ] Nothing cut off, nothing touching, spacing even, centred groups measured.
- [ ] No grid inside boxes; no stray lines; no browser/OS chrome; no personal data; no white margins.
- [ ] Matches the agreed values (radius, colours, fonts, placements) of the rest of the work.
- [ ] Only one cursor; the cursor sits above what it clicks.
- [ ] Edges clean: scan all four edge rows/columns of every frame. Off-frame elements sliding in show as thin slivers;
      if the scan is clean, a "line at the side" in a Studio screenshot is the player's background, so say that.
- [ ] Viewed at the final size (and for a thumbnail: 320 px, 168 px, greyscale) — still reads.

## 10. Working with the reviewer
- Previews in the editing tool (one tab), never in other viewers. Change only what was named; delete only what was
  named. Render only when asked. Short answers: result first.
- When the reviewer points at one flaw, look for the same flaw everywhere else in the work and fix all of it.
- When a rule here conflicts with the reviewer's explicit words, follow the reviewer and note it.
