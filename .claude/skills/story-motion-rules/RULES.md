# Rules

**MUST** = a review fails if broken. **SHOULD** = a review flags it; keep it unless there is a written reason.
Times scale with length; the shares in §1 hold for 15 s to 5 min.

## 1. Story order (S)

| Beat | Share of runtime | Job |
|---|---|---|
| Hook / cold open | 1–5% | Show the payoff, or the sharpest moment, before anything is explained. |
| Trigger | 3–8% | One small, real situation that starts the story (a need, a deadline, a request). |
| Name / title | 3–8% | The product or feature is named, built on screen, with one state change. |
| Chapters (2–4) | 55–70% | Each chapter = one capability shown doing real work. Basic job first, then "it connects", then "it's smart / safe". |
| Payoff | 8–12% | The result of everything earlier, with proof (numbers move, people react, the thing goes live). |
| Close | 8–12% | One line that sums it up, then the logo with a hold. |

- **S1 MUST** Open on a picture, not an explanation. The first 2 s show the payoff, the product moving, or the trigger. Never a logo, a title card alone, or a slow fade from black.
- **S2 MUST** Start from a concrete trigger a viewer recognises (a person, a task, a moment), not a market statement.
- **S3 MUST** One scenario runs through the whole video. Chapters are steps of the same story, not separate demos.
- **S4 MUST** Chapters escalate: the basic job first, then reach (works with other parts), then judgement (prevents a mistake, adds trust).
- **S5 MUST** The payoff uses something set up earlier (the same data, the same message, the same object).
- **S6 MUST** The ending rhymes with the opening (the hook frame returns, or the opening move is mirrored: pull out at start, push in at end).
- **S7 SHOULD** Time moves forward on screen (clock, dates, progress) so the viewer feels one continuous run.
- **S8 MUST** Close = one summary line, then logo. The logo holds 2–4 s with nothing else moving.

## 2. Examples connect to the narration (E)

- **E1 MUST** Claim, then proof. A chapter card (or VO line) states one benefit; the next shots prove it on screen within 2 s. Never proof first and claim later, never a claim with no proof.
- **E2 MUST** Every example is the real product doing the job (its own screen, its own message, its own output), never a generic illustration standing in for it.
- **E3 MUST** Each chapter hands something to the next: an output of chapter N is an input of chapter N+1. The viewer should be able to say "because of that, this".
- **E4 SHOULD** Include one small human moment per chapter (a request, a reply, a reaction, a "good catch"). People recognise their own day.
- **E5 MUST** Chapter cards: 3–6 words, one benefit, plain, 1.2–1.8 s, hard cut in and out. At most one card per chapter.
- **E6 MUST** The example a line talks about is on screen while the line plays (sync with `visual-direction` §4).

## 3. Narration (N)

- **N1 MUST** The story is told by what happens on screen: messages, requests, replies, results. If there is a voice-over, it speaks like a person in the scenario or a guide pointing at it, and it describes the screen it plays over.
- **N2 MUST** No captions of the voice-over (user rule). On-screen text = in-story text (a message, a request, a label) or chapter cards only.
- **N3 SHOULD** Spoken requests inside the story may appear as large kinetic type (key words, ≤ 8 words) that then lands in its UI home (bubble, field). This is in-story dialogue, not a caption.
- **N4 MUST** One idea per line. A line that needs two examples is two lines.
- **N5 SHOULD** Leave the product's reply on screen long enough to read: 0.25 s per word, minimum 1 s.

## 4. Motion and effects (M)

Pick from this vocabulary; every effect is tied to an event (a word, a click, a message, a result).
The effects below are what happens *inside* a shot; how one scene turns into the next comes from the named moves in [MOVES.md](MOVES.md).

| ID | Effect | Use for |
|---|---|---|
| M-a | Pull back out of an element / push into an element | Open and close; reveal context; end on a detail |
| M-b | Match cut by scale: an element shrinks or grows into the next scene's UI piece | Joining scenes without a plain cut |
| M-c | Text writes itself: word by word (headlines, messages), letter by letter (edits), delete to exit | Titles, messages, edits |
| M-d | UI assembles: container widens, parts arrive one by one (~3–5 frames apart) | Introducing a tool or panel |
| M-e | Springy pop with stagger (~4 frames) | State changes, reactions, new items joining |
| M-f | Live numbers: counters, percentages, chart lines drawing, counts ticking | Proof and payoff |
| M-g | Guide element: a pointer/cursor rides a line or moves across items | Leading the eye through data |
| M-h | Camera on UI: push in, pan along a sentence, scroll a panel, pull back to reveal | Reading and focus |
| M-i | Hard cut | Chapter breaks, cards, big context changes |

- **M1 MUST** Every shot has a primary motion tied to an event. Nothing moves "just to move".
- **M2 MUST** At least 3 different effect types per 30 s, and the same transition never three times in a row.
- **M3 MUST** At least one match cut (M-b) per film over 20 s.
- **M4 MUST** Text never just appears whole when it is the focus: it writes, builds or lands (M-c, N3).
- **M5 SHOULD** Pops and arrivals stagger (3–5 frames); nothing important arrives in the same frame as something else.
- **M6 MUST** Motion inside shots, cuts between chapters. No cross-dissolves as the default transition.
- **M7 MUST** State changes are caused (a click, a message, a voice line) as in `visual-direction`.
- **M8 MUST** Scenes connect through named moves from [MOVES.md](MOVES.md): every scene change is a row in the move chain, the same move never twice in a row, ≥ 2 moves not used in the last 2 films ([moves/USED.md](moves/USED.md)), and the signature moment uses a move new to the series. Motion only: the brand's look never changes.

## 5. Screen fill and pacing (F, P)

- **F1 MUST** Crop, don't shrink: show the slice of UI that matters large (one button, one bubble, one chart point) rather than a whole small window. The focus element fills ≥ 20% of the frame (content box) outside cards and the close.
- **F2 SHOULD** Let big elements bleed off the frame edges; it makes the frame feel full.
- **F3 MUST** Full-bleed backgrounds with intent (tint, gradient, scene colour). No empty flat frame except chapter cards and the close.
- **F4 SHOULD** For "many results" moments use rows, grids or collages that fill the frame, not one item alone.
- **F5 SHOULD** Big type runs wide: kinetic text and hero lines span most of the frame width.
- **P1 MUST** Average shot length 1.3–3.2 s (`measure.py`). Longer films may use the top of the range.
- **P2 MUST** No still run longer than 1.8 s, except chapter cards (≤ 1.8 s) and the final logo hold (2–4 s).
- **P3 MUST** No low-fill run (content box < 20%) longer than 2.5 s, except chapter cards, the summary line and the logo.
- **P4 MUST** A shot longer than 4 s has continuous motion inside it (camera, building UI, live numbers).
- **P5 SHOULD** Rhythm alternates: fast build → short hold to read → next. Do not run three fast shots with no hold.

## 6. Limits used by `bin/measure.py`

| Check | Limit |
|---|---|
| Average shot length | 1.3–3.2 s |
| Longest still run (body) | ≤ 1.8 s |
| Longest low-fill run (content box < 20%) | ≤ 2.5 s (exceptions listed in the report) |
| End logo hold | 2–4 s |

These were calibrated on the reference ad (36 shots / 79 s, avg 2.2 s, longest body still 1.8 s, logo hold 3.2 s).
The measure is a smoke test: a PASS does not replace watching the contact sheets; a FAIL in an excepted beat is listed, not failed.
