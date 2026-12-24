---
type: report
created: 2026-12-24
author: jep
project: AIMV
---

# 2026-12-24, morning: every look card is tapped

**Newest state: the evening section at the end.** The morning part below is kept as it was at 11:15.

Before this: [[projects/AIMV/process-2026-12-22/second-looks-2026-12-23|second looks 12-23]]. His words: `python -I D:/work/aimv-lab/control-room/cr.py reg show U164`.

## His fifteen taps, 10:35 to 11:10, all A

| id | card | his note | what follows |
|---|---|---|---|
| U164 | date stamp | none | numbers in raised rubber |
| U165 | newspaper | may the real essay replace the gibberish? | yes: GPT-3's essay from Mike Sharples' 2022 paper, CC BY 4.0, credit line in the video description |
| U166 | hand and phone | "Good concept/idea, terrible execution" | a hand sculpted by artists (Blender Studio, CC0); two stills to tap |
| U167 | SHOW YOUR WORK | "I love it!", hand "much MUCH better" | same sculpted hand |
| U168, U169, U170 | BY HEART, LEANED, gold star | none | into motion |
| U171 | WHYs | none | into motion |
| U173 | DIVIDE curve | every word grows more than the last | three stills; now 35 px to 80 px, 2.3 times |
| U175 | ANY QUESTIONS to SOME MORE | spread the last line around the room, word and hand light together | in the brief |
| U176 | INFINITY | skeleton "looks good (finally)"; bricks faster; INSIDE stands there unlit | in the brief, plus the top line stands in the room (rule U111) |
| U177 | heads | none | porcelain on all heads |
| U178, U179, U180 | questions, line-up, plate | none | the case glows; into motion |

## State of the three sections, 11:15 (light red since 10:31, code only)

| section | ready to render | in code |
|---|---|---|
| Trains, 81.3 to 101.9 | whole section, `fact/when-green.py` | nothing |
| Class, 32.4 to 56.9 | nothing | hand, newspaper, stamp, then 46.1 to 56.9 |
| Verse 4, 206.4 to 238.4 | theory board, `verse4/green_queue.py` | curve, INFINITY, heads, line-up, WHYs, classroom |

Not seen rendered by anyone: the trains' last fixes and the moving board. No clip of today has passed `checks.sh`.

## Order at green
1. Trains: rough pass, look, clip, checks, two blind judges.
2. Stills for Idi: curve, hand.
3. Theory board: stills, rough pass, clip.
4. The rest as the code gets ready. Then the merge of the three trees and film p49.

The connection was down from about 01:08 to 10:30: about nine building hours lost, no work lost.

# 2026-12-24, evening: three sections in motion (18:40)

**Idi's next move: nothing.** Next to reach him: one picture of the new grip, then the trains as a clip with sound.

## His taps since the morning

| id | card | his words | what follows |
|---|---|---|---|
| U181 | sculpted hand | None of these; "low-poly videogame asset", wrist HUGE, a stylized version instead | sculpted hand dropped |
| U182 | DIVIDE curve | C, Out of control | A, GROWTH and THAT may shrink after they are sung (exception in the size check, reason U182) |
| U183 | stylized hand | A, the artist's wooden hand | all six hand actions in wood |
| U184 | end of the ride | A, "WOW! The real machine looks GREAT! Excellent work!" | the ride goes through the machine's screen into the next scene |
| U185 | the grip | "The "grip", and specifically the thumb's position in-front of the screen looks bad" | phone held by its edges, thumb off the glass |

## State of the three sections

| section | green with clip | seen in motion, rough | open |
|---|---|---|---|
| Verse 4, 206.4 to 238.4 | classroom 225.6 to 231.0, movies 231.0 to 234.1, theory wall 234.1 to 238.4 | curve 210.8 to 216.9 | curve: new clip and checks; INFINITY and heads 217 to 225.6; cells 206.4 to 211.1; join; judges |
| Trains, 81.3 to 104.38 | nothing yet on the new code | 87.0 to 99.9 accepted | 81.3 to 87 and 99.9 to 104.38 in motion; full render; checks; judges |
| Class, 32.4 to 56.95 | nothing yet with the wooden hand | part 1 | grip, star hand over GOT, rough pass, full render, checks, judges |

Not done by anyone: any clip of today at full speed with sound; blind judges on any of the three.

## Decisions by jep (overrule by index)
1. The lit shed stands 11 m farther back, so that BUT and THE stay visible while WORTH THE RIDE is sung. It is about a fifth smaller in the tapped picture THE ANSWER'S ONE CLICK OVER, and its door is darker than RIDE.
2. Three wooden grips turned down at 18:33: the thumb hooks beside the hand. A straight thumb along the lower edge is in work.

## Measured
- Machine time per frame: curve 0.4 s, cells 0.8 s, movies up to 38 s (the open case).
- Messages reach a builder only when his turn ends: the class builder spent about 40 minutes on the dropped drawn hand after the tap. From now on builders end their turn after each point, and a tap that drops a direction stops the builder at once.
- `cr.py reg unfiled` said 0 while Idi's note on the hand card was in no register. It now compares his words (control room `82f79b5`, test added).

Where things lie: `D:/work/aimv-lab/pa-video/scratch/lead/v7/sections/`, trees `pa-pilot-class`, `pa-pilot-fact`, `pa-pilot-verse4`.

# 2026-12-24, night: the judges came first (21:50)

**Idi's next move: nothing.** Next to reach him: the trains as a clip with sound, both camera swings beside each other on the review page `sec-fact`.

| section | what the blind judges found | ruling | now |
|---|---|---|---|
| Trains, 81.3 to 104.4 | 49 rows, 24 seen by both judges | `fact/rulings-judges-1224.md`, 22 fixes | code, then a draft |
| Class, 32.7 to 56.95 | 52 rows, one judge | `class-r1/rulings-judge-1224.md`, 6 groups | code, GUIDE first |
| Verse 4, 206.4 to 238.2 | 77 rows, 34 seen by both judges | `verse4-r1/rulings-judges-1224.md`, 4 rules and 9 groups | code, then a draft |

All folders under `D:/work/aimv-lab/pa-video/scratch/lead/v7/sections/`. No section has a full render that counts.

- **GUIDE, found:** the singer holds it until 40.72, our word table ended it at 39.24. So the camera left 1.5 s early in every version, three times against Idi's word (S12). Measured on the isolated voice; table for all held words: `sections/holds-measured-1224.md`. RIDE has the same fault, and in film p48 also SIGHT and THERE.
- **New order for every section:** draft, my look, two blind judges, one fix round, only then the full render and the long check. The trains went the old way and cost an hour of rendering that did not count.
- **Grip:** U186, Idi took `pick-45.90-4k.png` for now.
