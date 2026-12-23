---
type: report
created: 2026-12-23
author: jep
project: AIMV
---

# 2026-12-23, afternoon and evening: the tapped style becomes the film

**Idi's next move: ten cards at `http://127.0.0.1:8777/static/looks.html?set=lk3`.** His last ten cards took 50 minutes with notes (timestamps 11:30 to 12:20).

Before this: [[projects/AIMV/process-2026-12-22/style-test-2026-12-23|style test]]. Rulings: `python -I D:/work/aimv-lab/control-room/cr.py reg show U148`.

## His taps and words today

| id | what |
|---|---|
| U148, U149, U150 | C, one real thing, for class, trains, verse 4: "they look GREAT! Good job!" |
| U151 | trains: the cyan light must not disappear where near tracks turn into far tracks |
| U152 | GPT, AND, Google light up cyan as they are sung, left, center, right |
| U153 | "The bounce feels right and the clip looks good. Excellent work!": 92.92 to 94.8 is locked |

## State of the three sections

| section | done | open |
|---|---|---|
| Trains, 81.3 to 101.9 (`pa-pilot-fact`, `sec-fact`, `c6a934b`) | clip 4 (92.0 to 94.8, BY AUGUST added, AND gate 0.5 m higher), 13 more stills; every sung word has a picture | his taps, then motion |
| Verse 4, 206.7 to 238.4 (`pa-pilot-verse4`, `sec-verse4`, `a7f34c6`) | INFINITY clip 2, heads, guns, herrings, theory board | his taps; stills for seven lines without a picture (`verse4/brief-look-3.md`) |
| Class, 32.7 to 46.1 (`pa-pilot-class`, `sec-class`, `f1e4803`) | whole section in motion, `checks.sh` GREEN; two blind judges: 54 faults, 28 seen by both | fixes (`class-C/fixes-1.md`); stills for 46.1 to 56.9 (`class/brief-look-4.md`) |

Folder of all briefs, stills and clips: `D:\work\aimv-lab\pa-video\scratch\lead\v7\sections\`.

## What went wrong, and what holds it now

1. **Cyan rule (U101, since 12-03) broken three times in one day** (GPT and Google, INFINITY, MISSED). Nothing checked it. Now: check C3 in `checks.sh`, branch `checks-cyan`, in calibration.
2. **The class clip passed jep's eye with a low-poly year stamp**: 24 % lit planes, goal 5. The measure existed and nobody ran it on the clip. Now: `cr.py look`; `brief judge` and `deliver` refuse such a clip without a written reason (control room `9eac24c`, own test).
3. **BY AUGUST had no picture**, in the stills or in the approved clip. Found by comparing the word list with the pictures. The same comparison found seven lines in verse 4 and four in class.
4. **Y1 sync misses a late word in 8 of 15 words** when the camera moves; S1 skips words without a tall letter. Both with `checks-cyan`.

## Next, in order

1. His ten taps: file each with `cr.py reg add`, `reg unfiled` must say 0.
2. Class fixes, `cr.py look`, `checks.sh`, two new blind judges, then `cr.py deliver`.
3. Trains and verse 4 in motion as tapped; same gates.
4. Second look page for class 46.1 to 56.9 and the seven verse 4 lines.
5. Merge the three trees, film p49, ship date from the measured speed of two delivered sections.

Not checked by anyone: any clip at full speed with sound. Agents see frames only.
