---
type: report
created: 2026-12-23
author: jep
project: AIMV
---

# 2026-12-23, afternoon and evening: the tapped style becomes the film

**Idi's next move: ten cards at `http://127.0.0.1:8777/static/looks.html?set=lk4`** (class 0:33 to 0:57, rest of verse 4). Skimmed on 12-23: "most look good, with some looking great. I'll go through it properly tomorrow". Page lk3 is fully tapped.

Before this: [[projects/AIMV/process-2026-12-22/style-test-2026-12-23|style test]]. Rulings: `python -I D:/work/aimv-lab/control-room/cr.py reg show U148`.

## His taps and words today

| id | what |
|---|---|
| U148, U149, U150 | C, one real thing, for class, trains, verse 4: "they look GREAT! Good job!" |
| U151 | trains: the cyan light must not disappear where near tracks turn into far tracks |
| U152 | GPT, AND, Google light up cyan as they are sung, left, center, right |
| U153 | "The bounce feels right and the clip looks good. Excellent work!": 92.92 to 94.8 is locked |

## His ten taps on lk3 (21:35 to 22:22, 47 minutes)

| id | card | tap | what follows |
|---|---|---|---|
| U154 | INFINITY | None | back to the first version of 11-16 (level wall of the word, one straight zoom); last layer says INSIDE; near-black; cyan sphere becomes the dot of the question mark |
| U155, U156 | eight heads | faces, dark necks | rings make them "look kinda like worms": three new surfaces |
| U157 | eight questions | None | five are his; three by jep wait for his tap |
| U158 | gun | Dirty Harry's revolver | small plate CLINT EASTWOOD, 1930 - 2026 (death on 12-22 checked) |
| U159 | red herring | the line-up | herring clear in front, four men only suggested in the dark; briefcase gag in three versions |
| U160 | theory board | A | into motion |
| U161 | far signs | empty until sung | last-second reveal of 23; about eight lit words at most |
| U162, U163 | trains, both halves | A, "WOW! Good ideas and good execution!" | into motion; moon and clouds; coaster carries only the words as cargo |

## State of the three sections, 12-23 22:35

| section | done | in work |
|---|---|---|
| Trains, 81.3 to 101.9 (`pa-pilot-fact`, `sec-fact`) | all looks tapped; BUILT 'EM TOO has its own sign (was missing in the approved clip) | whole section in motion (`fact/brief-motion.md`) |
| Verse 4, 206.7 to 238.4 (`pa-pilot-verse4`, `sec-verse4`) | board tapped; eleven stills for the lines without a picture, on lk4 | INFINITY, heads, gun plate, line-up as new stills (`verse4/brief-look-4.md`, `brief-lineup.md`), then INFINITY clip and board in motion |
| Class, 32.7 to 56.9 (`pa-pilot-class`, `sec-class`) | judges' faults repaired in the clip to 46.2; stills for stamp, newspaper, hand and 46.1 to 56.9, on lk4 | waits for his taps |

Folder of all briefs, stills and clips: `D:\work\aimv-lab\pa-video\scratch\lead\v7\sections\`.

## What went wrong, and what holds it now

1. **Cyan rule (U101, since 12-03) broken three times in one day** (GPT and Google, INFINITY, MISSED). Nothing checked it. Now: check C3 in `checks.sh`, branch `checks-cyan`, `6cede24`: calibrated on the real fault, tests pass. It found BUILT 'EM TOO missing in the approved train clip the same evening.
2. **The class clip passed jep's eye with a low-poly year stamp**: 24 % lit planes, goal 5. The measure existed and nobody ran it on the clip. Now: `cr.py look`; `brief judge` and `deliver` refuse such a clip without a written reason (control room `9eac24c`, own test).
3. **BY AUGUST had no picture**, in the stills or in the approved clip. Found by comparing the word list with the pictures. The same comparison found seven lines in verse 4 and four in class.
4. **Y1 sync misses a late word in 8 of 15 words** when the camera moves; S1 skips words without a tall letter. Both closed in `c2032cd`. Also new: a report names the switches it tested, and a clip carries its own.

## Next, in order

1. Look at the trains (three stills, rough pass, full clip) and the verse 4 stills as they arrive; next page for Idi with INFINITY as a clip, heads, questions, line-up.
2. His taps on lk4: file each, then class in motion with the new stamp, newspaper and hand.
3. Per section: `checks.sh` GREEN, `cr.py look`, two blind judges, one fix round, `cr.py deliver`.
4. Merge the three trees, film p49, ship date from the measured speed of two delivered sections.

Not checked by anyone: any clip at full speed with sound. Agents see frames only.
