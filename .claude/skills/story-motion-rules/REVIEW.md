# Review procedure

Use for a plan (script / shot list) or a rendered video, ours or anyone's. A review **reports**; it never edits the
video. Fixes go through the normal review loop (`catalyst-film/WORKING-RULES.md`: preview first, options, the user picks).

## 1. Plan gate (before building)

Fill this for the script or shot list:

```
Hook (first 2 s)      : what is on screen                         S1
Trigger               : the concrete situation                    S2
Scenario              : one sentence, start → end                 S3
Chapters              : 1 basic job / 2 reach / 3 judgement       S4
Hand-offs             : ch1 output → ch2 input → … → payoff        E3, S5
Cards                 : text (3–6 words) + the proof shot after    E1, E5
Rhyme                 : opening move ↔ closing move               S6
Effects per 30 s      : list (≥ 3 types, ≥ 1 match cut)           M2, M3
Move chain            : per cut: object out → MV-ID → object in · idea; ≥ 2 moves new vs last 2 films   M8
Close                 : summary line + logo hold (s)              S8
```

Any empty line = the plan is not ready.

## 2. Measure (rendered video)

```sh
python .claude/skills/story-motion-rules/bin/measure.py <video.mp4> <out_dir> --ffmpeg "<ffmpeg>"
# in a Remotion project: --ffmpeg "$(pwd)/node_modules/.bin/remotion ffmpeg"
# optional: --from 0 --to 30
```

Outputs in `<out_dir>`: `measure.md` (checks, shots, still runs, low-fill runs), `metrics.json`, `sheet_XX.png`
(10 fps, 6 s per sheet, timestamps in red). Needs Pillow; any Python 3.10+.

## 3. Watch

1. Read every contact sheet in order. Write a one-line beat map: time → beat (§1 of RULES.md).
2. For each beat, check the rules of that beat. Crop or extract a single frame only to confirm a finding.
3. Exclude chapter cards, the summary line and the logo from P2/P3 failures, and say so.
4. Check story rules by reading the beat map aloud: does each step follow from the one before ("because of that")?

## 4. Report format

```
# Story & motion review: <video> (<duration>)

Verdict: PASS / PASS WITH FIXES / FAIL   (FAIL = any MUST broken)

## Beat map
| Time | Beat | What is on screen |

## Measure
<paste the check table from measure.md>

## Findings (most important first)
| # | Rule | Time | What is wrong | Suggested fix | MUST/SHOULD |

## What already works
- 3–6 bullets, each with a rule ID and a time.
```

Rules for findings:
- Cite a rule ID and a timestamp for every finding. No finding without both.
- One finding per problem. Suggest a fix, but do not build it.
- Do not report taste ("could be nicer"). If no rule covers it, leave it out or put it under "Notes" at the end.
- Respect user rules and the user's own script choices; flag a conflict once, do not fail the video for it.
