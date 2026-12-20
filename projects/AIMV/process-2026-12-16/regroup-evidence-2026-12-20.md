---
type: reference
created: 2026-12-20
author: jep
project: AIMV
---

# Regroup evidence: pass 1a, 12-18 to 12-20

Input for Idi's regroup (his words 12-19: "we keep wasting tokens on generating mistakes and then fixing them"). Numbers come from the blind census logs (`pa-video/scratch/lead/v7/pass1-12-18/census/convergence.md`) and the lead's rulings (`lead-rulings.md`, L1-L23).

## The curve: stop rows per fresh census, by window

| Window | Rounds | Shape |
|---|---|---|
| games | 13 13 13 11 8 8 10 5 3 | slow fall, 9 rounds |
| fact | 23 15 8 8 10 7 6 8 4 | fast fall, then a floor near 6 to 8 |
| class+late | 16 23 17 8 7 12 7 9 8 | no floor reached; rises after restores |
| verse 1 | 15 5 15 3 4 7 5 5 | noise: checker variance as large as the fixes |
| verse 4 | 15 | one census |
| outro+tail | 10 | one census |

- Total fresh censuses: 37 (corrected 12-20 from 39). Faults listed per census: 19 to 55. Stop rows per census: 3 to 23.
- No window met the stop rule (zero told-before, zero sung-word faults) in 9 rounds.

## Where the stop rows came from

| Source | Count (lower bound) | Cases |
|---|---|---|
| Lead rulings that made a fault | 8 | L9 lesson 14 read flat; L10 S34 boss ruled from memory (lost the steal gag); trick trim lost 9 p46 items; round-5 line held through the whip (a screen lock); L18 line far ahead (reads stuck); verse 1 bubble lift (glued to the lens); Qo handover left a blank board; tail ending A not checked before P rendered |
| Builder regressions (fix A broke B) | 6+ | rival captions dropped (Qk); kid flat, then sculpted, then silhouette (3 rounds); restores raised class+late 7 to 12; GOOGLE sign duplicated by a code branch (Qp); spark over text after the reroute; dust over YOU from the cut fix |
| Old p46 faults surfacing | most rows | each census finds finer faults once big ones go ("10 of 13 new", games Qf) |
| Checker variance | large | verse 1 15, 5, 15: new rows were older faults the last checker missed |
| Rule never checked | 10 + 4 | screen-stuck lyrics: 7 games censuses missed all 10 until the checklist asked; then 4 in verse 1 |

## Told-before items that came back (his "tell you things ONCE")

- ghosts in the lower right (N23): 3 rounds
- blank signs (N14): 4 rounds
- loot box: 4 rounds
- boss idle (S34): 3 rounds
- screen-stuck lyrics (11-05 rule): built into v7 before 1a, found only on day 2
- sung word under 54 px (I-004): 5 rounds across windows

## What worked

- G4 engine log: zero false passes on size after v11; caught Pv (ON MY 52.6 px) and the banner (53.5 px).
- The lock log (engine-measured lyric speed vs room speed): turned a judgement into a number in one round.
- Blind census as the gate: caught what builders and G4 missed every round.
- Firm rulings on 3rd-round items (drop the kid, type over spark): ended those loops.

## Cost

- About 19 h of the 48 h cap (pauses for his game not counted) and 23 % of the weekly limit by 12-19 22:00.
- Each round: about 2 h of clock and two census agents per builder delivery.

## Questions for the regroup (jep, not answers)

1. Fewer rows per round, or a different unit of work (one beat to done, then the next)?
2. Rules as code checks before any census (screen-lock, 54 px, blank frames, one-frame pops are all measurable from the engine)?
3. The lead reads the spec's verbatim words before every ruling: 3 of 8 lead faults came from ruling from memory.
4. Build new windows fresh rather than patching p46, where every round surfaces older faults?
