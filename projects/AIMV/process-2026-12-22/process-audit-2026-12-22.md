---
type: reference
created: 2026-12-22
author: jep
project: AIMV
---

# "Pay Attention": process audit and plan, 12-22

**Verdict: your feeling is right, and the reason is small scope plus three quick looks from you. The code checks have added little so far, and today they can say GREEN when they never ran. Three things to fix, in this order: the film has no second copy, we work on one section at a time, and most process changes I promise never get a script behind them.**

Nothing was built, rendered or changed in the live system. Your light was red the whole time.

Words used: **checks** = scripts that must say GREEN before you see a clip. **Blind judge** = an agent that lists every fault in a clip without knowing what was changed. **Stop row** = a fault the judge thinks would make you stop the clip.

---

## 1. Is it better since the regroup?

Yes in outcome, equal in tokens, slower on the clock. Confidence: medium, because verse 1 is one section.

| Verse 1 only | Before (pass 1a) | After (pilot) |
|---|---|---|
| Your verdict | "Better, not there yet" | "Verse 1 is done" |
| Output tokens | 1.4 to 1.6 M | 1.36 M, plus 0.23 M to build the checks |
| Blind judges | 8 | 4 |
| Stop rows, mean of the last four judges | 5.25 | 3.0 |

1. **What earned it:** one section, three quick looks with you, and your exact words in every brief. You accepted the last look card on 12-21 at 21:56. The four judges and their fix rounds came after that and took 45 % of the working hours.
2. **What the checks earned:** all 12 stop rows the judges found sat in builds the checks had passed as GREEN. Of the 80 faults in the first red list, one was a visible size fault.
3. **Attack on "better":** verse 1 is a light section (3 of your 38 asks on p47). Verse 4 drew three times as many asks per second.

Source: `research/r-ledger.md`.

## 2. Where the time went

![[projects/AIMV/process-2026-12-22/mock/clock.png]]

1. **For 29.7 of 41.6 hours a page was with you and I had nothing else in work.** That is my scheduling fault. The pilot plan forbade a second section. 25 of those hours were two nights.
2. Inside working time, 68 % was machines: checks and renders.
3. At this rate the rest of the film takes 20 to 32 days, so about 01-12 to 01-23. With the changes in section 5 it takes 9 to 13 days. Confidence: low to medium, one section of data.
4. **The 12-24 ship date you approved on 12-16 is gone.** I found no report that told you so. Ruling 5 below asks for a new one.

## 3. What enforces our rules today

| | Total | Held by code | Held by habit or text | Dead or replaced |
|---|---|---|---|---|
| Process changes promised since 12-16 | 51 | 4 | 15 | 29 dead, 3 replaced |
| Rules for film and process | 96 | 30 (7 block fully, 4 partly, 19 only list, run by hand or hook) | 60 | 6 have nothing |

1. **The film has no second copy.** The engine, the control room and your latest notes sit on one hard disk. The three code folders have no remote, and `pa-video` (scripts, timing, judge files) is in no repository at all. The film's finished clips are on the same disk. I confirmed the missing remotes myself.
2. **A GREEN can be false.** If the check programs crash, the script reads yesterday's files and says GREEN. An agent reproduced it on a copy, and I confirmed the path in the code. No real case found. The report also names no build, so an old GREEN opens the delivery lock too.
3. **The final GREENs were stitched by hand** from 8 to 10 pieces, because one full check takes longer than the 10 minutes an agent's command may run. The builder said so in its report. The script should do the splitting.
4. **Review pages skip the lock.** It guards board cards, and 0 of 48 cards carry a report. The pilot reached you through a tap page.
5. **Changes die when they live in text.** The four that survived are code: the checks, the automatic red light, the disk forecast, the text measurements.
6. **Nobody reads 861 warnings.** The last GREEN report on verse 1 carries them. The instructions send them to the blind judge, and the judge's prompt forbids opening that folder.
7. **Rule search crashes on every query** since 12-20, when I filed your newest rulings in the wrong format. I ran it and got the error. One line fixes it.
8. **No check has a test of its own.** Four were changed after their only calibration. Ten saved measurements can replay all the rules in 71 seconds without a render.
9. **The checks cover 24 of 300 seconds**, and the flash check never ran on the pilot, where the ink flood at 0:16 was rebuilt.

## 4. What a blind judge is worth

I found a free experiment in our own records. The last five seconds of verse 1 (0:27.8 to 0:32.7) were pixel-identical in all four judged builds. Four judges saw the same picture.

1. One judge found 6 of the 10 faults the four found together. Two judges found 8.3 on average.
2. On the same lock dissolve, two judges said you would stop and two said you would not. **One judge's "stop" is a coin flip on a close call.**
3. After round 3, the stop counts of three of the four long sections show no change that chance cannot explain. Judges in series mostly measured noise.
4. Outside evidence agrees. In a 2026 test of code-made videos an AI judge named every broken picture and none of 30 delayed soundtracks. Sync belongs to code alone.
5. Of the 50 judged faults that no check could catch, 18 were things you had already settled. The judges had no list of what you accepted.

Confidence: high that verdicts flip, medium to low on the percentages (10 faults, four judges).

---

## 5. How we work from here (my calls, overrule by number)

| # | Change | What it does | What makes it happen |
|---|---|---|---|
| J1 | **Look first, always.** Heads, gun, herring, loot box and handwriting reach you as stills or short turns before anyone animates them | targets the 14 of your 38 p47 asks that were pure design | a section card cannot leave "building" without a look tap |
| J2 | **Ask once, early.** The first judge runs before your first look. Every clash between an old ruling and the new cut goes on that page as two clips | the page deletion took three rounds and came back to where it started; one question would have saved them | the page builder refuses a clash without two clips |
| J3 | **Two judges at once, one fix round, one short confirming look** at what changed | replaces four judges in a row; about 3 h less per section | the judge script starts both and merges the lists |
| J4 | **Judges get your accepted list** and yes/no questions for the rulings in that window | stops them from raising settled things; finds the told-before ones | built from the rulings file |
| J5 | **Check only the changed beat** during rounds, the full section once at the end | 68 % of working time was machine wait | a flag in `checks.sh` |
| J6 | **The newest ruling wins.** Clashing old lines get marked, starting with "cuts allowed on downbeats" in the style bible against your 12-07 ruling | builders and judges stop reading both | one script lists clashes |
| J7 | **A process change counts only when a script runs it.** Each one writes a "last ran" stamp, and the control room shows the ones that never ran | the cure for 29 dead promises, this plan included | the stamp file, shown in "Process health" |

## 6. New checks, gates and scripts

### Package 0: a second copy, first thing

A nightly job packs the three code folders, the text of `pa-video` and your notes onto the C: drive, a separate disk. Under 1 GB. The control room shows the age of the last copy. This survives a dead disk. It does not survive a lost PC; an outside copy would be your call, later.

### Package 1: repair what exists. No render, works on a red light

| # | Item | Stops this |
|---|---|---|
| 1 | `checks.sh` starts clean, stops on any crash, splits long runs and resumes by itself | false GREEN; hand-stitched reports |
| 2 | Report names its build, unsaved changes, rule version, time, and what it did not judge. The lock refuses any mismatch | an old GREEN opening the door |
| 3 | The lock covers review pages and the film join, and tests the watch file for 1080p and sound | unverified clips reaching you; silent or 720p files |
| 4 | **Test of the tests:** the ten saved measurements replay each time a check changes | a check that quietly stops working |
| 5 | Rule search fixed; new rulings go in through a command that checks the format; each ruling gets a field "held by" | rules told twice with nothing behind them |
| 6 | One render lock for the whole PC, freed at once when its owner dies | today each folder has its own lock, and a run over 70 minutes loses it |
| 7 | Flash, freeze, black frame, loudness and silence checks join `checks.sh` | the gap at 0:16 |
| 8 | The 0.1 s slack in the "leaves too early" check goes; windows run half a second past both ends | AGO passed by 3 ms, twice; 12 words at the end of verse 1 were skipped in silence |
| 9 | Warnings show only what is new against the last accepted build, grouped, top 20 to the judges | 861 unread rows |

### Package 2: checks that read measurements we already store. No render

Checks 10 to 14 ran today as prototypes on stored measurements. Check 15 is design only. Each one needs a run on a second section before it may block.

| # | Check | What it catches |
|---|---|---|
| 10 | Last word of a line stands whole for 12 frames | AGO: 6, 1 and 1 frames |
| 11 | A sung word never moves over 100 px a frame | INK at 0:19.7: 308 px |
| 12 | No word readable before it is sung, whole film | THEY ASK YOU BACK, 14 frames early |
| 13 | Pen and typing pace, one frame or more per letter | WROTE, 0.4 |
| 14 | Text never fades out in place | the lock pieces, which you kept, so they get an exception |
| 15 | Each rule in a window names what checks it | your typing rule S5, lost on 12-21 |

### Package 3: needs a green light

| # | Item | Why |
|---|---|---|
| 16 | Text 12 px clear of its panel, nothing over a sung word, words clear of the frame edge, HUD clearance | these families hold 351 of 1,296 past faults |
| 17 | **Approved pixels.** Your "done" stores a fingerprint of every frame. A later change to an accepted frame shows up as a before/after pair | accepted work that breaks again |
| 18 | **Planted faults.** Known faults put into a throwaway copy before a judge sees it | a judge who misses two of three planted faults is replaced |
| 19 | Three render tests: fresh start equals playthrough, one worker equals two, long range equals short range | one-frame blinks, "it looks different in the film" |
| 20 | Text reader on three frames per line | lyrics in voxels and handwriting that our measurements cannot see |

### Automations: what agents still do by hand

Counted from their command logs, 12-15 to 12-22.

| # | By hand today | Times | One command |
|---|---|---|---|
| 21 | Frame strips and stills | 349 | `look`: times in, labelled strip out |
| 22 | Clip cuts | 90 | `clip`: from, to, purpose |
| 23 | Polling for green light or the lock | 369 | the runner waits by itself |
| 24 | Card moves and banner texts, stale since 12-20 | 41 | `deliver`: stamps the build and updates page, card and film list together |
| 25 | Your taps read as raw files, never marked | 27 | `inbox`: files each tap and marks it read |

**Expected yield of the checks, stated soberly:** the fifteen checks the rules audit ranked would have caught 7 of the pilot's 12 stop rows and 34 of its 88 faults. 19 of those 34 are proven on stored data and 15 are by design only. Look calls stay with you.

### Two radical options

1. **Lyric cards that only the engine draws.** Scenes ask for a word at a place in the room. The engine sizes it, keeps it in front, sets the contrast and takes the time from the timing table. It would make 12 of our checks unnecessary on normal lyrics and aims at families holding up to 184 of 366 past stop rows. Price: less freedom for type that belongs to the scene, which is part of what you like. **Ruling 3.**
2. **A section with three checks and no judge.** Cheap proof of whether the judges earn their hours. I would leave it for the next video, because it spends your attention on a gamble.

---

## 7. The control room

![[projects/AIMV/process-2026-12-22/mock/control-room-v2.jpg]]

**Open the mock:** double-click `D:\work\vault\projects\AIMV\process-2026-12-22\mock\control-room-v2-mock.html`. It holds real records frozen at 14:20. Hover anything, click a section, press `S` for the sofa view, `?` for the keys.

**What is wrong with today's page:** the machine-fed panels are right and the hand-fed ones rotted. It still shows film p46, a banner from 12-20, "0 of 292 s accepted" and "pass 0". "Page data 19 s old" measures the collector, so old content looks fresh. It rebuilds itself every 5 seconds, which would kill any hovertext or fold.

| # | Your ask | In the mock |
|---|---|---|
| 1 | Denser | The film as a timeline with six lanes: frames, your verdict, checks, judges, newest picture, your notes. One look shows that 24 of 300 s are checked |
| 2 | Robust | Every panel carries its own age. A reading for the second copy, which says "none" today. Hand-fed ones say so and turn amber. Numbers come from files |
| 3 | Hovertext | Any moment of the film shows its frame and every lane. Every number explains itself |
| 4 | Collapsibles | Folds that stay how you left them |
| 5 | Feed | Three tiers. **Your move**: stays until you act. **Feed**: bright for 10 minutes, then dim, gone after a day, kept in a log. **Working now**: one line per agent, replaced in place |
| 6 | Reactive | "Since you last looked" strip. Hovering a feed line lights that moment on the film. Section panel follows your click |
| 7 | Nicer | One colour, one meaning: violet = yours, amber = waits on you or stale, red = problem. No endless animation |
| 8 | Game mode | On red the page updates once a minute and loads no pictures |

Nothing on it steers me. The only thing it saves is what you have seen and folded.

**Left out on purpose:** a raw stream of agent actions (about 50 per 10 minutes), sounds, pop-ups, gauges, scores, steering buttons.

**Honest limits of the mock:** it shows the judges' words on hover because you have already watched those clips; ruling 4 decides what shows before you watch. Plan usage is not wired; the numbers exist in the terminal's status line, and I have not tested whether background jobs can save them. The amber and red tones sit close for the eye, so each one also carries a word, a sign or its hover text.

---

## 8. Rulings

| # | Question | Options | What it does | My pick |
|---|---|---|---|---|
| 1 | How many sections may be open at once? | **A** one, as now. **B** three, with at most two waiting on you | B cuts about 20 to 32 days to 9 to 13. Your pages mix sections. Your total review time stays about 6 to 10 hours | **B** |
| 2 | Where may colours other than cyan appear? Your p47 note 15 asks to break the black, white and cyan monopoly; the older one-hue rule still stands | **A** on things whose colour is the joke or the brand: gold star, red herring, GOOGLE, loot. **B** A, plus one second colour per section. **C** gold star only | Settles the brand words, loot box and herring, and lets a check guard the rest | **A** |
| 3 | Try engine-drawn lyric cards? | **A** on one chorus, shown beside the normal version. **B** skip for this film | A costs one extra build and may remove most text faults in new sections | **A** |
| 4 | May the feed show how many faults the judges found before you watch? | **A** counts only. **B** nothing. **C** counts, places and text | C would steer your eye before you see the clip | **A** |
| 5 | Ship date, now that 12-24 is gone | **A** I set it after the next two sections, from measured speed. **B** a fixed 01-04, and the list gets cut to fit | A keeps the quality bar and moves the date. B does the reverse | **A** |

## 9. Order after your word

1. Package 0, the second copy. Light red is fine. About 10 minutes of my time.
2. Package 1, light red is fine. About 45 minutes: nine edits to scripts I have read, plus tests on copies.
3. Control room v2, light red is fine. About 1 hour. Basis: the mock took under half an hour; the live version adds the server, the collectors and probes. It also shows the age of the second copy and any unsaved code.
4. Package 2 and the automations. About 1 hour, then a validation run on green. All four estimates are my own working time, medium to low confidence.
5. On green: your two verse 1 choices, flash check, checks, then verse 1 into the film.
6. Then three sections open at once. The first page after that also carries look cards for verse 4 (heads, gun, herring), because design asks wait on you longest.

**Correction to today's handoff:** its steps 5 and 6 say that moving the code puts verse 1 in the film. The film is joined from rendered clips, so verse 1 also needs its own clip rendered and listed.

**Risks:** opening three sections could slide back to pass 1a, which delivered 187 s and got none accepted. The guard is that each section keeps the pilot's recipe, and you see looks before builds. Package 1 could also block good work on day one; every refusal prints its reason and the command that clears it.

**Two loose ends:**

1. The film folder holds an unsaved camera change in chorus 2 from 12-13. It is in no film. I will look at it and settle it before verse 1 goes in.
2. Outside AIMV: **the vault's nightly snapshot has failed since 11-28**, with no alert. The name scan before it eats the job's 10 minute limit. The commits every half hour still run. The fix is a longer limit, and the snapshot before the scan.

## 10. Limits

1. One section of data behind every "after" number.
2. The code audit ran on copies. Nothing was rendered, so the browser probes were read and never run.
3. The outside research was read by agents. I checked their claims about our own code where this plan depends on them, and did not reopen every paper.
4. None of the new checks has run on a second section.

**Full reports with sources:** `research/r-machinery.md` (scripts, locks, backups, 22 bugs), `research/r-ledger.md` (time, tokens, promises), `research/r-rules.md` and `r-rules.csv` (96 rules and what holds each), `research/r-web-gates.md` (outside evidence for checks), `research/r-web-room.md` (control room, 23 features ranked).
