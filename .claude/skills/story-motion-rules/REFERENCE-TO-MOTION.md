# Reference to motion: take the moves from a great video, not its look

Use this when a film needs new ideas, or when the user shares a video they like. The output is new rows in
[MOVES.md](MOVES.md), rebuilt in our brand. Same boundary as SKILL.md: we take **how things move and connect**;
we never take characters, colours, UI, wording, music, or a shot recreated 1:1.

## Good sources (product launch films)
Apple product films, Stripe Sessions, Linear and Vercel launch videos, Framer and Arc releases, Figma Config.
Prefer short launch cuts (30–90 s): they pack the most connecting moves per second.

## Procedure
1. **Get the file.** The user supplies the video, or downloads it (it goes to `~/Downloads/01-Junks`).
2. **Find the cuts and moves.** Run the measure script on it; it gives cut times and contact sheets:
   `python3 bin/measure.py <video> <scratch>/ref --ffmpeg "<ffmpeg>"` (REVIEW.md §2). Its `sheet_XX.png` files are
   already 10 fps with timestamps, so each transition can be read at 0.1 s steps.
3. **Look at each transition.** For every place one scene turns into the next, read the sheet that holds it (one
   sheet per transition, not single frames). Use `--from/--to` to re-run on a short window when you need more detail.
4. **Write a move card for each one** (in `reference/<source>-moves.md`):
   - time in the reference, out-object → in-object;
   - the mechanic in neutral words (what scales, moves, splits or draws, and in what order);
   - the timing measured from the frames (travel, overlap, stagger);
   - the idea it carries in *their* story, and the idea it could carry in *ours*.
5. **Match to the library.** If it is an existing move, note it as a variant only if something real differs.
   If it is new, add a row to MOVES.md with the next ID; "Seen in" = "reference: <source>, <time>".
6. **Rebuild, never trace.** When a film uses it, build it from the card with our objects, colours and type, at
   our timings. Different objects, different layout, same mechanic.

## Quick check before using a reference move
- Could someone watching both videos say "that shot is copied"? Then change the objects and the layout.
- Does the move carry an idea in *our* story? If not, it is decoration: don't use it.
