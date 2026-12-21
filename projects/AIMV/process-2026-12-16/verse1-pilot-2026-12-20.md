---
type: record
created: 2026-12-20
author: jep
project: AIMV
status: waiting
---

# Verse 1 pilot, 12-20 (regroup ruling 4)

Idi 12-20: "go ahead with the verse 1 pilot". Window 9.333-32.683 s. Plan and lead log: `D:\work\aimv-lab\pa-video\scratch\lead\v7\pilot-v1\PLAN.md`.

**Next move: Idi's tap** on `http://127.0.0.1:8777/static/timing-v1.html`, round 2 (1 card, 11.6 s clip with a p47 compare, about 3 min).

![[verse1-pilot-W01-sheet-2026-12-20.jpg]]
*The W01 look clip, one frame every 0.5 s (26.0-33.0): lock beat, then lines 9-10 typed on the whole phone.*

## Where it stands

| Step | State | Receipt |
|---|---|---|
| 0 red list at HEAD | done: RED 80 → 49 after 2 lead rulings in checks | `pay-attention-checks/out/checks-v1-head2/report.md` |
| 1 builder A, 9.333-27.74 | GREEN, 0 gate | `pa-pilot-v1` e840d0b, `out/a-final2/report.json` |
| 2 builder B, W01 phone look | GREEN, 0 gate; clip for his look tap | `pa-pilot-v1b` 27f5b9c, `D:\work\AIMVs\ours\pa-song\v7\pilot-v1\look-W01-r1.mp4` |
| 3 timing sheet | built, waits on his taps | `control-room/static/timing-v1.html`, data `data/media/tv1/` |
| 4 integrate + blind census | not started | after his taps |
| 5 his section review | not started | after 4 |

## Lead rulings in checks (each row carries its reason)

- `data/page-turns.json`: words on the S5 Socrates sheets may leave when their sheet turns (11.86, 13.48, 14.36), citing his 11-30 "Excellent work. You understood the assignment." His line 1 timing tap can overrule. Cleared 20 E1 rows.
- `data/twin-blind.json` 21.65-24.71: the calculator's dot-matrix letters are invisible to the twin (measured: no text at y 100-350 at 22.5, 23.5, 24.4). Size and sync come from the registry. 11 U0 rows to triage.
- g4 B1 counts frames at rest only, the rule B2 already used: a word in flight may cross a panel edge. Test 19.3-20.1: B1 0.
- `data/gate-allowed.json`: THE revealed by the growing blot (his S6 "revealed by the black ink"); g4 ignores clip(). Open: clip-aware g4.
- Commits: checks-as-code 9b9fd5e, ab06f6d, e8628af (cherry-picked onto both pilot branches).

## What the builders changed

- A: class plate registers lines 9-10 (23 words; 21/21 stills hash-identical before and after); HIS 53 → over 54 px; blot grows from the drop (census pop); INK haloed over the sheets (census bone-on-bone).
- B, his W01 words built: NOW THE POCKET scrolls away at 27.74; whole phone in frame (rim 1031 px tall, 1.05x vs p47's 2.3x push); lines 9-10 typed on the keyboard, each word on its sung frame; no lyric on bare black.
- B's calls his note did not cover (named on the look card): the room crane 31.6-32.7 dropped (it shrank the words under 54 px); the phone sits in a mostly dark frame with a faint desk grid.

## Open, for the step 4 census

- HE ISN'T DEAD streaks off right and is gone at 19.70, then appears on the sheet (his 11-05 one-space rule, "nothing materialises").
- INK crosses FILL IN THE BLANK in flight near 19.8.
- No fresh judge has accepted any beat yet; GREEN only means the gate checks found nothing.

## Round 2, 12-21

His round 1 taps: lines 1-3 "Timing right" (locked); phone beat "Close, tweak it" ("too basic... move the phone... maybe many other smaller phones"); lines 4-5 notes: calculator letters cyan cooling to white, paced to the singing; phone and lock "sequential processes". Lines 4-5 repeat S7 (11-30) and S8 (11-29): told before, and no check covered them.

- New gate checks W1 whole word, Y2 early, in `data/sequential.json` beats (calibrated: p47 line 5 11 of 11 flagged, builder B's typed words pass); W1 skips glow bridging rows (TONIGHT).
- Builder C (calculator, line 5 phone, lock, letter by letter on the sung span) and builder D (phone to the left third, 24 kids' phones beside it, requests on ASKING, eight turned messages on "Until I read the chat"); code written while the light was red (XCOM), rendered on green.
- Integration branch `pilot-v1-int` (`D:\work\aimv-lab\pa-pilot-int`): verse 1 GREEN, 0 gate. Clip `D:\work\AIMVs\ours\pa-song\v7\pilot-v1\look-v1-int-r1.mp4` (21.4-33.0, 1080p60 with the song).
- Calls on his card: lock breaks between NOBODY and CAN; calculator POCKET no longer held cyan; 0.2 s crossfade of the lock over the class at 27.85 (one-space risk); kids' requests readable only when paused.
