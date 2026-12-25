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

# 2026-12-25, night

**Idi's next move: two pages, about 5 minutes each.** Trains `http://127.0.0.1:8777/static/looks.html?set=sec-fact` (two cards), classroom `http://127.0.0.1:8777/static/looks.html?set=sec-class` (one card). Verse 4 is green too, `http://127.0.0.1:8777/static/looks.html?set=sec-verse4`, and gets handed over after his first tap: two sections at most wait on him (his ruling 12-22).

| section | judge rows, before → after the fixes | full render | code checks | clip under `D:/work/aimv-lab/` |
|---|---|---|---|---|
| Trains, 81.3 to 104.38 | 49 → fixes seen by jep, no second judge | done, two camera swings | GREEN `38f958e` | `pa-pilot-fact/out/fact-full-2-rise.mp4`, `-arc.mp4` (the arc has no run of its own) |
| Class, 32.4 to 57.1 | 52 → 34 (2 he would stop for, both fixed) | done | GREEN `259bb08`, 73 of 73 sung words cyan | `pa-pilot-class/out/full-35e893c/class-32.40-57.10-35e893c.mp4` |
| Verse 4, 206.4 to 238.2 | 77 → 42 (3 he would stop for, all fixed) | done | GREEN `1963228`, 106 of 106 sung words cyan | `pa-pilot-verse4/out/full/verse4.mp4` |

Every joined frame was compared with its piece (1385, 1482, 1908 frames, all equal). **Nobody has watched any of the clips at full speed with sound.**

New in the pictures, not tapped by Idi:
1. Class: the phone tips out of the opening hand and lands as SAID (46.2); the hand brings the books (51.4); after TOO LATE the hand sticks on a question mark, its dot flies into the next scene as the cyan spark (56.2 to 56.7).
2. Verse 4: a finished line goes out word by word in the order it was sung; the theory wall is a real mess behind lit cards; on MISSED light runs across the paper, cyan turns to ink behind it.
3. Trains: two camera swings around the closed answer, 99.3 to 102.0. A climbs (his idea of 11-30, recommended), B stays level and shows the lit door go dark.

Lead rulings of the night (overrule by index):
1. DIDN'T (49.05): the stamp covers the word for 0.08 s while it strikes. Stays.
2. NOW (44.78): the ticks build the word in grey 0.08 s before its voice; cyan on time. Stays (N20-09).
3. Trains: 15 page turns named, where the camera rides on after a word is sung.
4. A finished line goes out word by word, one per frame, in sung order.
5. NEW (225.18, "looking somewhere new"): 15 frames at full size from its first sound, then it shrinks with the eight heads while its last 6 frames still sound. Stays. Ready answer if he notes it: the heads stop at 82 % size.
6. SHE (219.65, "she grew"): grows from 24 to 53 px inside the letter D during its first 8 frames, then stands large for three seconds. Stays.

What the check runs taught:
1. Trains RED 57, class RED 30, **no picture fault among the 87**: 41 page turns nobody had named, 8 letters cut in two by the seam of the split-flap board, 8 words of the neighbour section, 23 words of ticks and handwriting the probe could not see, 7 single misreadings.
2. The checks are sharper now: drawn letters are read as text, an exception for size or contrast counts only while a proof script measures the clip or the scene and ends green, neighbour words at a section's edge are named. All of it stands in the class tree and has to go into the film's tree at the merge.
3. A judge's row can make a picture worse. The eyes of the turning question marks became small grey holes on a judge's row; the old eyes went back in, found by laying old and new frames beside each other.
4. jep cleaned up in a folder name a builder also used and deleted his small helper scripts. Restored from copies and his log, film code untouched.

5. The graphics driver reset the card 16 times: 6 on 12-24 (15:28 to 16:55), 10 on 12-25 (02:29 to 04:19), seven of those in one check run with four of verse 4's heaviest scenes open at once. One at a time ran without a reset. Trains and classroom had none during their render; verse 4 had three, its frames were compared with the accepted rough clip afterwards. Cause likely the driver's time limit on one long draw, a failing card is not ruled out.

Merge, stage A done at 05:14: tree `D:/work/aimv-lab/pa-film-p49`, branch `film-p49`, `d52ef5a`. No scene file collided; 18 stills equal their own section to the pixel (0 differences); the three stored check runs stay GREEN with the merged scripts. Five models of the wooden hand (63 MB) were in no commit, now they are. Two old faults of the render script are repaired (blocked port, lost last picture). Not proven yet: the merged tree against film p48 outside the three sections.

Stage B1, done at 06:33: the merged tree draws the rest of the film as p48 shows it (about 360 stills outside the three sections). Where a picture differs, p48 holds an older clip than the code. Rulings:
1. p49 keeps p48's clips for chorus 2 (146.5 to 162.75), the kitchen (162.75 to 195.47) and 199 to 204. A new render there would bring white threads over ASK and a dark wedge on the exam block.
2. Fault already in p48: old letters ("BUT I CAN STAY UP") on the lamp's light, 186.5 to 193.2. Goes to the kitchen section.
3. Held words, sung longer than the table said: ATTENTION, PRICE get their true end, no picture changes. GAME and DARK stay as in p48, the true end would break them. SIGHT gets repaired now: from 243.8 to 244.35 the picture stands empty while she still sings it. THERE (260.5 to 261.62) goes to the chorus 3 section, the dive to the receipt hangs on it.

Stage B2, the rehearsal, joined at 06:55: `D:/work/aimv-lab/pa-film-p49/out/rehearsal/p49-rehearsal-1080p.mp4`, 18,000 frames, sound identical to p48, nothing registered, nothing in the film folder. SIGHT is repaired (the pocket stays until 244.28). p48's picture runs one frame late from 81.2 to 139.5, a fault of jep's join script, in repair.

**Three hard cuts at the ends of the sections**, unseen by judges and code checks because every clip began or ended exactly there. All three are built:

| where | before | now | largest step in one frame, of 255 | state at 11:25 |
|---|---|---|---|---|
| 81.33 chorus 1 → trains | white dot on black, then the whole scene | the dot is the moon, the camera tilts down to the ticket printer (0.23 s) | 38.7 → 23.7 | GREEN, in p49 |
| 206.40 exam → PENCILS DOWN | half white picture, then almost black | the pencil's shadow runs over the white paper, behind its edge lies the dark sheet | 162 → 23.9 | GREEN, in p49 |
| 238.20 theory board → chorus 3 | lit board, then four black frames | the board goes dark from the outside in, the cyan thread winds up into the question mark | 45.6 → 10.2 | GREEN, in p49 |

The meter's lettering (bold in the new sections, thin in the old film) no longer jumps at 104.38 and 238.20, it changes over 16 frames. SIGHT is GREEN. The pages of trains and classroom show clips with one second of the neighbours on both sides.

p49 is one guarded command, `python -I D:/work/aimv-lab/control-room/tools/film_p49.py` (about 15 minutes); it refuses until all pieces are GREEN and his taps are in. The join script now cuts by frame number; proven by joining p48 again.

## 2026-12-25, morning: his taps, film p49

| tap | time | what it decides |
|---|---|---|
| trains, whole section: A | 08:47 | into the film (U187) |
| trains, camera after ONE CLICK OVER: B, around the side | 08:47 | over jep's pick A; the arc is the film version (U188) |
| classroom: A | 08:51 | into the film (U189) |
| verse 4: B, once my notes are done | 08:58 | one note, 3:51.0: lamps in cyan instead of white, "find a balance" (U190, U191) |
| the hands: B, lights up cyan and stays bright | 10:44 | over jep's pick A, cools to dim teal (U192) |

Three strengths of the hands were tried as stills. "Little" was dropped (white at 3:51 from 5.2 to 5.0 % of the picture). Middle 3.2 %, much 3.8 %. In the version he picked, the hands cover more cyan than the sung word on 116 of 138 frames; he saw that number on the card.

**Film p49 is joined, 11:24:** `D:\work\AIMVs\ours\pa-song\v7\film\PA-v7-film-p49-1080p.mp4`, 5:00, 1080p60 with the song.
- 0 faults in the clip checks on 300 s; 0 frames outside the new clips differ from p48; 4,829 frames are new (80.5 s).
- 16 seams measured on the finished film: no step above its surroundings. Sound bit for bit that of p48.
- New: classroom, trains with camera B, verse 4 with the cyan hands, three transitions (1:21, 3:26, 3:58), OUT OF SIGHT held to its end. Everything else is p48.
- **Not done:** nobody has watched it at full speed with sound. The parts from p48 keep their known faults.

**Finish date (his ruling 5 A, from measured speed):** the three sections, 79.6 s of film, took 45.4 hours from the first style commit (12-23 13:19) to his last tap (12-25 10:44), three builders at once, nights included. Accepted: 102.9 s of 300. The other 197 s at that speed: 4.7 days, 12-30. Plus two days for film-wide work and two spare days: **01-03**, medium to low confidence. It holds only if looks get tapped the day they arrive.

Film-wide work after the sections: `merge-p49.md` (meter look, chorus threads, old letters on the kitchen lamp).

List for the merge into film p49, fourteen points: `D:/work/aimv-lab/pa-video/scratch/lead/v7/sections/merge-p49.md`.
