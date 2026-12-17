---
type: report
created: 2026-12-17
author: jep
project: AIMV
---

# Domino 1: predicted notes on film p46, hold-out score

Page: `http://127.0.0.1:8777/predict` (link on the control room's first panel). 58 cards, each with a frame, a 720p clip with sound, three taps (agree, disagree, already knew), one optional text box. Taps land in `cr.py inbox`.

## Score, before any prediction

| Number | Value |
|---|---|
| Clean hits on the 9 things Idi named 12-17 | 1 of 9 (receipts) |
| Partial hits | 4 (train tracks, colour, pie chart, logos) |
| Missed in the opposite direction | 4 (praised paste gag, eight heads, lantern hand; rejected games) |
| Rejects on things he called good | 1 of 3 (games) |
| Specs checked / broken | 67 / 12 |

Verdict: weak simulator on how finished things look; usable on broken specs.

## The nine, item by item

| Idi 12-17 | Critics | Mark |
|---|---|---|
| receipts good | c1 praise 1, c2 praise 14-15 | hit |
| train tracks good | c1 praise 12; c1-N15 also predicts a downgrade note | partial |
| colours oversaturated, narrow | c1-N12 teal field; c1 ref strip (Run It Again: near-black, one accent) | partial |
| app pie chart placeholder | c2-N7 reject: right moment, reason = the eating gag is missing | partial |
| logos placeholder | c2-N6 stock icons, c1-N16 brand accuracy, both could-be-better | partial |
| games good | c1-N19 reject, grounded in his 12-07 "cheap knock-off" | opposite |
| THE KIDS JUST PASTE regressed | c1 praised it as spec S11 met | opposite |
| eight heads placeholder | c2 praise 11 (hydra of question text, 3:40 to 3:45) | opposite |
| hand holding the lamp placeholder | c2 praise 13 (lantern, 4:08 to 4:15) | opposite |

## Causes traced

1. Paste gag: `specs.json` S11 state note summarises 12-07 as "left side stays and only the right changes". His 12-07 words: "split half from left to right and duplicated... only the lyrics/text On the right side changed". The summary dropped "duplicated"; c1 judged the summary. p46 never shows the line twice. Rule for domino 2: registers show his full quote, a summary never replaces it.
2. Games: his 12-07 words ("cheap knock-off") and his 12-17 words ("as good as they ever did") disagree, with no film change to the games recorded between them in this session's knowledge. First live test case for the domino 2 conflict check.
3. Look level: only one asset called a placeholder (kitchen lamp, c2-N11), and it is not on his list. Stills judges see spec breaks and miss craft level. Same finding as 11-30 (4 of 31).
4. Soft spot in the hold-out: jep wrote the rubric agent's search themes after reading the 12-17 words (placeholder look, amateur 2D look, laziness, saturation). The critics were never told assets or moments.

## Eye check on the 3 rejects (jep)

| Card | Verdict |
|---|---|
| c1-N1 ticks, 0:40.7 to 0:41.0 | confirmed on 60 fps strip: blob to CORRECT. in 3 to 4 frames |
| c1-N19 games, 1:44 to 2:18 | description accurate (frames mostly empty grid); verdict contradicts 12-17; kept for the score |
| c2-N7 pie, 2:32.8 to 2:35.8 | confirmed: no slice eaten; flat grey disc with outline icons |

## Receipts

- Critic outputs: `D:\work\aimv-lab\pa-video\scratch\lead\v7\predict-12-17\predicted-c1.json` (26 notes), `predicted-c2.json` (32 notes), `.md` beside each; strips in `strips\c1\`, `strips\c2\`.
- Score and review: `holdout.json`, `lead-review.json` in the same folder. Key written before reading critic output (job tmp, copied as `holdout-key.md`).
- Recovered Idi turns 11-16 and 11-24 (cut in the extracts): `recovered-turns.md` in the same folder.
- Control room commit `065ff9d`: `static/predict.html`, `/api/predict`, `tools/build_predictions.py`.

## Not done

- Domino 2 (rulings and concerns panel) and domino 3 (pass 1).
- Clips were cut once from p46; a new film needs `python -I tools\build_predictions.py` again.
