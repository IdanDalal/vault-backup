---
type: proposal
created: 2026-11-30
author: jep
status: active
---

# Pay Attention: why v6 is slow and off-look, and what to change (2026-11-30)

Idi's ask (11-30): brainstorm, research alternatives, optimize the workflow; first rule out a simple cause (his own inconsistency, too many rules). Method: 5 independent audits, evidence on disk in `D:\work\aimv-lab\pa-video\scratch\lead\diag-2026-11-30\` (A rules, B feedback, C judges, D research, E look). Nothing built.

![[look-drift-sheet-2026-11-30.png]]

## Diagnosis, ranked by share of the problem

| #   | cause                                                               | evidence                                                                                                                                                                                                                                                                                                                                                                                                                                         | owner       |
| --- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------- |
| 1   | **Defects leak to Idi.** His review is doing jep's QA.              | 11-30 notes: 21 defects, 16 taste calls, 3 praise. Judges caught 4 of 31 defects (13 %; 23 % with partials); builder gates 0. jep recommended the defect in 5-7 cases (fact b04 "Lock it" with invented ChatGPT colours and logo; "keep the shadow"; more gold on late)                                                                                                                                                                          | jep         |
| 2   | **The pass bar was broken.** "Beats the refs clearly" meant little. | Judges saw 384x216 stills, 8 fps, no audio, listed only 5 worst faults (a ranking, never a census). LGTM window from 20 s = instrumental intro (0 sung words on open and chorus1). RIA window from 60 s = its weakest verse. Losses re-judged until a win: 20 of 22 verdicts favour ours. No style line at all.                                                                                                                                  | jep         |
| 3   | **The timing source is wrong in places.**                           | class b03: `lyrics.json` puts TWO ~0.2 s early (vocal stem: 34.17 s); the stamp hides at 34.0. The sync gate checks code against the same file, so it passed. Other words unchecked.                                                                                                                                                                                                                                                             | jep         |
| 4   | **Look drift, ordered then amplified, never measured.**             | Near-black share of frame: targets 86 %, KC 70 %, v5 54 %, v6 6 %. Specks on black: 58 / 12 / 18 / 0. Line detail: targets 3.09, KC 3.06, v6 1.98 (IP 1.93). 0 of 98 v6 frames sit nearer the targets than IP.                                                                                                                                                                                                                                   | both        |
| 4a  | Idi's part                                                          | 11-24: refs go "too far with a high-contrast, narrow color palette ... much softer, tamer, milder"; "MUCH more 3D than 2D". 11-28: "Too grey". 11-30: mourns the "high-contrast/particle-heavy 2.5D" look. One real reversal.                                                                                                                                                                                                                    | Idi         |
| 4b  | jep's part                                                          | R24 (11-04, his override: "not like the low-poly-scene-vibe refs ... more like the particle-heavy ones") fell out of every brief at the 11-18 restart; never re-asked. All 3 film-space options offered on 11-24 were 3D, none 2.5D. "Softer" became rule 6 "never a high-contrast black-and-one-accent frame". R25's particle target dropped. No look gate.                                                                                     | jep         |
| 5   | **Rule bloat, with gated rules beating taste.**                     | 112 binding rules per plate (games at round 7: 187). Scripted gates always won collisions: 3:1 contrast gate made the dark shadows he called atmosphere-ruining; jep's "no word-free frame" item made the dim ghost words. 32 % of 230 fix items are crops/edges/overlaps (cost of "one unbroken shot" + travelling 3D camera + held lines). Same pattern as KC's 10-17 audit (116 rules; Idi then: "forget my constraining/conflicting rules"). | mostly jep  |
| 6   | **The review format eats hours.**                                   | 6 plates: 8,533 words of jep text + 58 questions; ~2 h 20 min; ~80 min per film-minute; ~19 h of his time 11-23 to 11-30 vs a 2 h budget (15 min/day). Verdict taps understate scope ("Polish only" then a redesign in the note).                                                                                                                                                                                                                | jep         |
| 7   | **Idi's inconsistency.**                                            | Real but small: fixing it would remove fewer than 1 in 10 of his 11-30 notes. Repeat losses outnumber reversals (GUIDE hold reported 3 times, spawns from nothing 4 times, "own grappling hook" 11-08 then literal Matrix rain 11-29).                                                                                                                                                                                                           | Idi (small) |

Simple-cause check, answered: too many rules = a real, partial cause (fix it). His inconsistency = one real reversal (rule it once, in one line), otherwise minor. The largest causes are #1, #2 and #4.

## What the reference makers do (auditor D, sources in D-research.md)

- P(Doom) (mexicat), Simulation's Ending + LGTM (Degenerative Pixels), Run It Again (System Prompt): solo, Claude-written code, "every frame built in code (no image generators)" (stated in their descriptions). Same family as our engine.
- Look from technique: dark mostly empty frames, bloom only on one signal colour, motivated additive particles, thin lines. P(Doom) plates use 7-25 three.js scene calls; ours 31-167.
- Cadence ~1 video a week in November; views fell 10-100x from launch hits (LGTM 2.6 M; DegPix Nov 16-36 k).
- Review by exception: whole clips, timestamped free notes. Imaginative Prompting: a fresh agent consolidates all notes per scene into one brief ("I had a lot less notes than before"); public one-shot pipeline (MIT): "A critic's note never becomes a rule ... A pile of accepted cautions is how a film ends up timid."

## Process changes jep makes regardless (HOW, jep's call; no tap needed)

1. Defect census before Idi sees anything: judges watch real video with audio, list every fault against a checklist built from Idi's past notes (spawns, crops, holds, sync, ghosts, facts), no ranking, no "beats clearly" claims on any page.
2. Style judge: ours vs the strongest matched windows of P(Doom), Simulation's Ending, Run It Again; plus a measured look gate (dark share, specks on black, line detail, one accent hue) with the target numbers above.
3. Sync gate against the vocal stem, never against `lyrics.json`; re-time `lyrics.json` from the stem.
4. Facts and brands verified from sources before a builder draws them; never recommend an unverified fact.
5. One brief per section, written fresh from all rulings, short enough to read once; judge and critic notes never become rules; gates never override a look ruling.
6. Review format: one whole section clip with audio, a 3-line known-issues list first, one free text box with timestamps, one tap (ship / fix / rethink). Target 15 min per session.

## The ruling Idi owns: what happens to Pay Attention

All three options assume the 11-30 target replaces the 11-24 "much softer, MUCH more 3D" ruling: the look is P(Doom) / Simulation's Ending / Run It Again (2.5D, near-black field, one accent per section, thin crisp lines, particles on black), with Knowledge Cutoff as the house proof. Axis: how much of v6 survives.

| option | what it does | his time | risk | jep cost |
|---|---|---|---|---|
| **A. Reskin v6** | keep every v6 scene and camera move; relight to the target look (black field, one accent, crisp lines, specks) | lowest | high: v6's lit 3D sets stay IP-grammar in the dark ("IP at night"); the crop/overlap tax of the 3D camera stays | low-medium |
| **B. Keep the ideas, rebuild the look (jep's pick)** | keep his liked content (receipt open + token tape, verse1 eras + ink + dot-matrix calculator + laser lock, class stamp/paste/ticks, fact stoplight, games boss/post, chorus sequins and THERE?, every punchline); rebuild visuals per section in the target 2.5D grammar on the KC/P(Doom) engine path; style frames first (2-3 stills beside ref stills, he taps one), then one section at a time, reviewed whole | medium, front-loaded on style frames | medium: a rebuild of 13 plates; mitigated by section briefs and the new gates | high |
| **C. One-shot rerun** | one story prompt + one look message + section directions; run the film unattended; he reviews the whole film once by exception | lowest per round | high: most of his beat-level ideas and rulings do not survive; quality floor unknown on our engine | medium |

Why B: the content ideas are where his 11-30 praise went ("Excellent work. You understood the assignment", "Looks great", "Fix the issues and it's perfect"); the look and the leak are where his time went. B keeps the first and rebuilds the second. A keeps the 3D grammar that caused the drift; C throws away the ideas he likes.

First step under B (≈1 session, no builders on plates): re-time lyrics from the stem; write the 4 section briefs; render 3 style frames (one verse, one chorus, one punchline beat) beside ref stills on a one-screen page; he taps one.

## Confidence and gaps

- Defect and catch counts: medium-high (C and B classified by keyword and reading; class/late verdict files were gone, handoff summaries used).
- Look metrics: high for darkness, specks, detail (measured on 822 frames); "2.5D vs 3D" is by eye.
- Reference makers' methods: stated in their own descriptions for 3 channels; Bright Mirror's method unstated.
- Review-time target of 15 min per section: practitioner evidence, untested here.
