# Study notes: the reference launch ad (79 s, 30 fps)

A third-party product-launch ad, studied frame by frame (all 2,373 frames). **Study only.** Use it to understand the
rules; never reuse its characters, colours, names, UI or wording. Full shot list (42 shots):
`~/claude-control/test/marketing/datastreams-linkedin-ad/reference-breakdown-full.md` (local, not in git).

## Structure, with times

| Beat | Time | Rule |
|---|---|---|
| Cold open: finished title frame for 0.5 s, then cut away | 0.0–0.5 | S1 |
| Trigger: "launching in 2 weeks, I made a channel" notification | 0.5–3.9 | S2 |
| Title builds word by word, "beta" pops to "1.0" | 3.9–7.3 | S8 title, M-c, M-e |
| Chapter 1 (basic job): voice request → joins a call | 7.4–19.3 | S4, E2 |
| Card "Learns and makes recommendations" → proof: reads tester data, chart | 19.4–33.1 | E1, M-f, M-g |
| Card "Works with other bots" → proof: hands the finding to another assistant, which edits the ad headline | 33.2–50.5 | E3, M-c |
| Card "Knows your business" → proof: flags a sensitive slide before sharing | 50.5–62.1 | S4 judgement, E4 |
| Payoff: "campaign is live", ad wall, reaction counts climb | 62.2–69.9 | S5, M-f, F4 |
| Close: summary line, cast line-up, logo, 3.2 s hold | 70.0–79.1 | S8 |

## The thread (E3, S5)
Tester data says "lightness 89%" (ch1) → the headline is rewritten to "A lighter fit for longer days" (ch2) → that
line is on the live ad that collects the reactions (payoff). One fact travels through the whole film.

## Rhyme (S6)
Opens by pulling back out of a character's face into a UI element; ends by pushing into a reaction emoji until it
fills the screen. Same move, reversed.

## Effects seen (M)
- M-a pull back 0.5–2.0 s; push in 30.0–31.9 s and 68.3–69.9 s
- M-b element → avatar (1.9 s), → input bar (7.0 s), → cursor (41.7 s), emoji → full screen (68.3 s)
- M-c word-by-word title (3.9 s), letter-by-letter headline edit (45.0 s), delete-to-exit (7.0 s, 48.5 s)
- M-d input bar widens, icons arrive one by one (7.4 s, 51.9 s)
- M-e reactions pop one by one (27.7 s, 32.0 s, 38.0 s), five characters pop ~4 frames apart (72.6 s)
- M-f tooltip percentages count (25.2–26.4 s), revenue chart (55–58 s), reaction counts tick (65.6–68.3 s)
- M-g pointer rides the chart line (23.8–27.6 s, 55.8–58.2 s)
- M-h pan along a sentence (30–32 s), scroll a properties panel (40.4–42.9 s), scroll slides (54.3–58.2 s)
- N3 spoken request as giant scrolling type that shrinks into its bubble (9.0–10.0 s)

## Measured (`bin/measure.py`)
36 detected shots, average 2.2 s · longest body still 1.8 s · logo hold 3.2 s · low-fill only on cards, the title
build and the close.
