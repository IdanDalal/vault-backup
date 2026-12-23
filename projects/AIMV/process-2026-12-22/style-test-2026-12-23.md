---
type: report
created: 2026-12-23
author: jep
project: AIMV
status: active
---

# Style test, 12-23: how 3D may look in "Pay Attention"

Step 1 of [[projects/AIMV/process-2026-12-22/handoff-2026-12-23|handoff 12-23]]. Page for Idi's 3 taps: `http://127.0.0.1:8777/static/looks.html?set=lk2`. Sheet: [[projects/AIMV/process-2026-12-22/style-test-2026-12-23.jpg|references, A, B, C]].

**Treatments.** A = as tapped 12-23. B = the whole set drawn in thin lines of light on black. C = B plus one finely made real object. jep's pick: C for all three (medium confidence, stills only).

## Measured (`look_drift.py`, final stills)

| still | dark | crisp | lit flat surfaces | sits with the references |
|---|---|---|---|---|
| class A / B / C | 33 / 72 / 70 % | 1.76 / 4.26 / 4.24 | 32 / 0 / 0 % | 0 / 100 / 100 % |
| fact A / B / C | 43 / 63 / 62 % | 1.90 / 5.00 / 4.82 | 12 / 0 / 0 % | 0 / 100 / 100 % |
| case A / B / C | 13 / 68 / 65 % | 1.65 / 5.71 / 5.14 | 35 / 0 / 0 % | 0 / 100 / 100 % |
| P(Doom)'s own 3D frames | 69 to 70 % | 2.37 to 3.89 | 0 to 3 % | 100 % |

- The tool's alarm "dark under 75 %" stays on for all B and C. Written reason: P(Doom)'s own 3D frames raise it too.
- Fact B and C miss jep's goal of 65 % dark by 2 to 3 points: two whole trains in lines. Not fixed.
- **Lesson:** darkness does not separate his references from low-poly 3D. Lit flat surfaces do: 0 to 3 % there, 12 to 35 % in the looks tapped this morning.

## Blind judge
19 shuffled, unnamed stills. All six B and C landed in one group with P(Doom)'s 3D frames, the three A in a group of their own. 3D quality of 10: A 5 / 4 / 5, B 7 / 7 / 7, C 8 / 8 / 8; P(Doom) 9 / 8 / 6, Imaginative Prompting 3 to 5.
Limits: one judge; these were the FIRST versions. The final stills fix the judge's faults and were checked by jep's eye only.

## Checked
- Film untouched: with the style switch off, class, fact and verse 4 equal the engine's old frames pixel for pixel (4K, 0 differences).
- Page: 12 of 12 pictures load at 1920 and 484 px, no tap sent by the test, his quotes equal the register.

## Not checked
- **Motion.** Thin lines and grain may shimmer. Cost by estimate: up to 9 to 19 minutes of render per film second at 60 frames, page start included, so the real figure is lower.
- Whether C holds in scenes with no natural hero object.

## Where it lives
- Stills, briefs, recipe, research, first versions (`round-1`): `D:\work\aimv-lab\pa-video\scratch\lead\v7\sections\style-test\`
- Code behind `VITE_PA_STYLE=B|C`, local commits: `pa-pilot-class` `f873a76`, `pa-pilot-fact` `cbf220e`, `pa-pilot-verse4` `777e0a4`
- Prepared for after the taps, nothing built: `sections\verse4\brief-look-2.md` (heads, guns, herring, board, INFINITY), `sections\class\lead-3.md` (check marks by hand)

## Next
1. Idi taps 3 cards.
2. jep files the taps, then one moving clip of about 2 s in the tapped treatment, before any scene is built out.
3. Handoff steps 2 to 6.
