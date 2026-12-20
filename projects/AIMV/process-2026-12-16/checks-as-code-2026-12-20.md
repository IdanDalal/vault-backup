---
type: report
created: 2026-12-20
author: jep
project: AIMV
status: done
---

# Checks as code (regroup step 0), 2026-12-20

Idi 12-20: "Your picks are fine, start with the code checks." Budgets dropped as caps (register U123).

![[checks-12-20-sheet.png]]

## Verdict

- Built: a twin probe that sees every lyric and caption as it lands on screen, from any renderer (2D, 3D planes, outline type), plus 20 rule checks, one RED/GREEN report, and a control-room lock.
- Honest yield on 25 census stop rows: the gate stops 5 by itself (3 by a gate check on the fault, 2 by a coverage gap), triage points the census at 12 more, 8 need another method.
- **The gate is narrow on purpose**: only checks that measured right on held-out windows block a delivery. The rest rank what the blind census reads first.

## What a builder now runs

- `bash checks.sh FROM TO OUTDIR` in the engine tree (branch `checks-as-code`, `D:\work\aimv-lab\pay-attention-checks`): twin probe, checks, G4, sync, report. Exit 0 GREEN, 2 RED.
- `cr.py card move ID eyes --report OUTDIR`: a film card with a range reaches Idi's eyes only with a GREEN report covering the range (control room 7c8903e; tested on a data copy: refused without a report, refused on RED, refused on a short range, moved on GREEN covering).
- Rules in `CHECKS.md` at the engine root.

## First real run: W01 at HEAD (26.5-31.7 s, the p47 code)

- `checks.sh` end to end: RED, 37 gate faults, 91 triage, nothing skipped. 7.5 min for 5.2 s (twin 4, G4 3, sync 0.2): about 87 s per song second, so about 36 min for a 25 s section.
- 36 of the 37: the class plate (`_v7s1b-class.ts`, from 27.74 s) registers no lyric boxes, so EVERY KID IN CLASS... and UNTIL I READ THE CHAT (18 words) were never size-, exit- or sync-checked, in p47 or before. The gate turns that into the first builder task: register the plate's words, re-run.
- 1: G4 B1 panel overflow on "LOCK · 2/6 CUT" at 27.75 (72.8 px), not yet checked by eye.

## Gate (blocks delivery)

| Check | Rule | Evidence |
|---|---|---|
| S1 size | sung word cap >= 54 px over its first second | cap matches the registry (61 vs 61.3, 65 vs 67.5); x-height bug fixed f48b314 |
| C1 contrast | sung word >= 4.5:1 (3:1 at 40 px+) | caught THEY WAIT 2.4:1 on a held-out window |
| E1 early exit | sung word gone > 0.1 s before its line ends | caught 2 held-out stop rows (dimmed FRACTIONS line, backspace) |
| L1 short | sung word on screen < 3 frames | data fact |
| U0 / U1 | sung word never seen, or never registered: its checks did not run | caught the unregistered UNTIL line (23 words) and the v6 voxel lyrics |
| Y1 sync, G4 S1/B1 | as calibrated 12-18 | g4/CALIBRATION.md |

## Triage (ranked for the census)

X1 crop, K2 crossing/structure, K1 overlap, S2 small unsung, K3 occluded, X2, L2, pops and snaps, flips, C2. Blind labeller precision on held-out crops: K1 4/6, S2 4/6, X1 2/6 (3 were a line merged into the word; fixed a94acbe), K2 2/6, K3 2/6, C2 0/6 (all junk).

## Blind spots (another method needed)

1. Faint text (under 64 levels from its backing): signal labels in fact.
2. Letters built from read-back pixels or strokes: voxel lyrics, film strip, INFINITY hatching, handwriting, vine.
3. An object jumping while it moves: the outro pen.
4. HUD faults: meter overprint, meter slide.
5. Lines that touch without overlapping.

## Receipts

- Engine commits on `checks-as-code`: 9738757, 928e160, d5a23af, 7d1d5ea, ca99cdf, 91676c0, 1215716, a94acbe, 6ad8fdd, f48b314.
- Calibration: `D:\work\aimv-lab\pa-video\scratch\lead\v7\checks-12-20\CALIBRATION.md` (method, per-window stop table, precision table, files).
- Determinism: two pages, 60 frames, 0 pixels differ (`out/twin/det-v1.json`).
- Time-only scoring was void (shifted rows scored 15-19/32 by chance); stop rows were judged on frames with every flag drawn (`checks-12-20/stop/`).

## Not done

- X1 back in the gate: needs one validation render with the glyph-level edge.
- Off-palette check: waits on a palette ruling.
- The new S1 cap rule has run only on W01, not on the six census windows.
- Rulings 2 to 5 and 7 of the regroup (look gate, timing sheet, verse 1 pilot, Gemini planted-fault test, Unlimited-SVG test): not started.
