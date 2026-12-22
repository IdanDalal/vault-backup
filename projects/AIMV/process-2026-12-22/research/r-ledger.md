---
type: reference
created: 2026-12-22
author: jep
project: AIMV
---

# Process ledger: is progress since the 12-20 regroup measurably better?

Audit of the process, 12-16 to 12-22 14:15. The film itself was not judged. No renders, no GPU.

## 0. Verdict

1. **Better in outcome, equal in token cost, slower on the clock.** Idi accepted 23.35 s of verse 1 (U128). Pass 1a delivered 187 s and he accepted none of its 14 windows.
2. **The cleanest comparison is the same window.** Verse 1 cost about 1.4 to 1.6 M output tokens in pass 1a and ended at "Better, not there yet". The pilot cost 1.36 M (1.59 M with the checks build) and ended at "Verse 1 is done". Confidence medium.
3. **The acceptance came from his look rounds.** He accepted the last look card at 12-21 21:56 ("Do it in the film"). The four blind censuses and their fix rounds came after that. They took 45 % of the working hours and half the tokens.
4. **The biggest waste is waiting in series.** For 29.7 of 41.6 h (71 %) the next move was Idi's and no other section was in work.
5. **Of 51 promises, 4 are enforced by code and in use.** 15 are hand habits, 29 are dead, 3 were superseded.
6. **At the measured rate the rest of the film takes 20 to 32 days**, so about 01-12 to 01-23. The approved target was 12-24 (D7).

Terms: a census is a blind AI checker that lists every fault in a clip. A stop row is a fault the checker thinks Idi would stop the clip for. The gate is the set of code checks that must be GREEN before delivery. "Working hours" means an agent or a render was busy.

## 1. Pass 1a against the pilot

Windows: pass 1a = 12-18 17:15 to 12-20 02:40, 187.1 s delivered (9.33-69.98, 81.2-138.33, 207.92-238.22, 261-300). Pilot = 12-20 20:00 to 12-22 13:36, 23.35 s (9.333-32.683). Tokens come from the session files, deduplicated by message id, maximum per message.

| Measure | Pass 1a | per s | Pilot | per s | Confidence, basis |
|---|---|---|---|---|---|
| Song seconds Idi judged done | 0 | - | 23.35, two changes still unbuilt | - | high; `notes.jsonl` rv-W01 to W14, tv1-V1 |
| Clock, wall | 33.4 h | 10.7 min | 41.6 h | 107 min | high; session timestamps |
| Clock, working | 23.4 h | 7.5 min | 9.8 h | 25 min | high for the pilot, medium for 1a (gaps over 6 min removed) |
| Output tokens | 8.31 M | 44 k | 1.36 M | 58 k | high; sessions 4a801c37, 283e2030, dce579a1 |
| Total tokens | 2,232 M | 11.9 M | 343 M | 14.7 M | high; 96 to 97 % are cache reads |
| Same, with step 0 (checks build) | - | - | 13.5 h, 1.59 M, 413 M | 35 min, 68 k, 17.7 M | high; 3.7 h wall on 12-20 |
| Fix rounds after a census | about 37 | 0.20 | 3 (plus 3 look rounds) | 0.13 | medium; `convergence.md`, `report-E.md` |
| Blind censuses | 37 | 0.20 | 4 | 0.17 | high; files counted |
| Stop rows per census | 9.8 mean | 5.2 per 10 s of song (first censuses) | 3.0 mean (2, 3, 4, 3) | 1.3 per 10 s | high count, low meaning (see 1b) |
| Idi's review time | 85 min of taps | 0.46 min | 33 min of taps, about 35 to 45 with watching | 1.4 floor, 1.5 to 1.9 | tap spans high; watching time low, page opens are not logged |
| Cards | 14 | 0.07 | 12 in 4 visits | 0.51 | high |
| Verdicts that were accept | 0 of 14 (9 better, 3 fixed but broke, 2 not fixed) | - | 5 of 9 build cards; 3 choice cards | - | high; "Fixed" was an option on the p47 page and was never tapped |
| Regressions caused by fixes | 14 or more (6 builder, 8 lead rulings) | 0.07 | 4 builder | 0.17 | low; both are lower bounds, the pilot was read more closely |
| Told-before items that came back | 6 families | 0.03 | 4 (S7 letters, S8 whole words, S5 typing, S5 deletion) | 0.17 | low; counted by different methods |

### 1a. Same window, verse 1 only

| | Pass 1a | Pilot |
|---|---|---|
| Censuses | 8 | 4 |
| Stop rows | 15 5 15 3 4 7 5 5 | 2 3 4 3 |
| All faults | 31 38 33 23 19 31 29 28 | 23 20 24 21 |
| Mean of the last four | 5.25 stops, 26.8 faults | 3.0 stops, 22.0 faults |
| Output tokens | 1.4 to 1.6 M | 1.36 M |
| Total tokens | 0.36 to 0.43 B | 0.34 B |
| His verdict | "Better, not there yet" (12-20 12:42) | "Verse 1 is done" (12-22 13:36) |

Basis: builder P's tokens were split by the window named in each of its commit messages, plus the 8 verse 1 censuses, plus a 22 % share of the lead. Confidence medium.

### 1b. Where the two are not comparable

1. **Order.** The pilot started from pass 1a's verse 1 (`1fb3f33`, after about 15 builds and 8 censuses). Its result includes that spend.
2. **Selection.** Verse 1 is a lighter section. It drew 3 of his 38 asks on p47, 0.13 per second. The other delivered windows drew 0.21 per second, verse 4 about 0.39 (`idi-p47-notes-sorted.md`). S5 and S6 had his approval since 11-30.
3. **Scope.** Pass 1a ran two builders on 187 s in parallel. The pilot ran one section alone, so its wall clock per second is inflated by waiting.
4. **The checker brief changed.** The pilot brief marks 21.4-33.0 as accepted by his taps. The calculator panel pinned to the screen was a stop row in pass 1a (`Py-verse1.md` row 4). In the pilot the same kind of fault reads "no (inside 21.4-33.0, which he accepted)" (`v1-e-r1.md` row 7). Pilot stop counts are therefore lower by at least 1 in that census.
5. **Finished has two meanings.** U125 and U126 are ruled and unbuilt. Film `main` is still at `1fb3f33` from 12-20 02:17. No film contains the pilot yet.

## 2. Is it better? Both claims attacked

**Against "it is better"**

1. The stop curve is flat: 2, 3, 4, 3. Pass 1a's verse 1 also sat at 3 to 7. Neither converged.
2. The pilot's own exit was "GREEN + blind census with no stop rows on sung words" (`PLAN.md` step 4). Census 4 had two stop rows on sung words: AGO deleted while sung, and old rows under YOUR TEACHER BET. The lead moved both to Idi's list and logged "Stop rule met".
3. Fixes still break things. Of the 9 follow-up items sent to builder E in rounds 2 and 3, at least 4 repaired E's own earlier work (INK route, FEAR pop, one-frame flood, two-tone INK). That is 44 %. The figure before the process plan was 53 % (12-13).
4. The gate caught few visible faults. The first red list had 80 rows. 46 were one bookkeeping gap (23 words not registered, counted twice). 31 were cleared by two lead rulings. 2 were a check fault. **One was a visible size fault: HIS at 53 px, floor 54** (`checks-v1-head/report.json`).
5. Later reds on the pilot were mostly measurement faults. Builder B's three gate-fix commits left "the picture unchanged" (`report-B.md`). Two of builder C's did the same. The THOUSAND letter timing and the SI REPLY label were real.
6. All 12 stop rows came from builds the gate had passed as GREEN.
7. The last review was 4 taps in 63 seconds (13:35:30 to 13:36:33). The game started at 13:39:25. Watching before the first tap is not logged. The acceptance is real; its depth is unknown.
8. One stage's work was thrown away. Census 1 called the one-frame deletion a stop row. Three rounds went into it. Idi then chose "Select all, one wipe", which is how the build stood before those rounds.

**Against "it only feels better"**

1. Zero accepted windows became one accepted section at the same token cost for that section.
2. His notes changed kind. On p47 he listed broken things. On the first pilot card he wrote: "technical/agent aspects fixed, now we can focus on artistic/my aspects."
3. The better brief found a told-before fault. S5's whole-word typing sat in the film through eight pass 1a censuses and none listed it. The first pilot census did, because its brief carried his full words from the register.
4. His repeated complaint became a check within minutes. He tapped lines 4 and 5 by 13:16; check W1 was committed at 13:22 (`13dc92b`) and flagged 11 of 11 words on the old build.
5. The fresh judge after each round caught the builder's regressions before Idi saw them.

**Reading (medium confidence):** the gain comes from small scope, three quick look rounds with him, and his exact words in the briefs. The gate and the four censuses added safety, with little visible yield so far. This is one section, so n = 1.

## 3. Time ledger, verse 1 pilot

41.6 h, from "go ahead with the verse 1 pilot" (12-20 20:00:30) to the V1 tap (12-22 13:36:33).

| From | To | Hours | Who held the next move |
|---|---|---|---|
| 12-20 20:00 | 22:51 | 2.84 | builders A and B; 2.47 h of it checks and renders running |
| 12-20 22:51 | 12-21 12:51 | 14.00 | waiting on Idi (night included), 6 cards |
| 12-21 12:51 | 13:19 | 0.47 | Idi tapping and writing |
| 12-21 13:19 | 13:42 | 0.38 | builders C and D, code only, light red |
| 12-21 13:42 | 15:08 | 1.44 | waiting on the green light |
| 12-21 15:08 | 16:47 | 1.65 | builders and lead; 1.51 h of it checks and renders |
| 12-21 16:47 | 18:26 | 1.65 | waiting on Idi, 1 card |
| 12-21 18:26 | 18:34 | 0.14 | Idi |
| 12-21 18:34 | 19:02 | 0.47 | handoff, then the lead builds round 3 |
| 12-21 19:02 | 21:56 | 2.90 | waiting on Idi, 1 card |
| 12-21 21:57 | 12-22 02:25 | 4.47 | census 1, builder E rounds 1 to 3, censuses 2 to 4 |
| 12-22 02:25 | 13:35 | 11.17 | waiting on Idi (night included), 4 cards |
| 12-22 13:35 | 13:36 | 0.02 | Idi |

| State | Hours | Share |
|---|---|---|
| Waiting on Idi | 29.7 | 71 % |
| Checks and renders running | 6.7 | 16 % |
| Builder or lead reading and writing | 2.1 | 5 % |
| Waiting on the green light | 1.4 | 3 % |
| Blind census reading | 1.1 | 3 % |
| Idi reviewing | 0.6 | 2 % |
| Idle with work assigned | about 0 | - |

1. **Single biggest waste: 29.7 h with one card out and nothing else queued.** 25 of those hours are the two nights. Pass 1a worked 14.4 h straight through the night of 12-18. The pilot plan forbade a second section ("before any other section", `PLAN.md`).
2. Second: inside working time, **68 % is machine wait**. A full verse 1 check took 25 to 48 minutes. Nine runs over all or most of the window add up to about 4.3 h (`out/*/report.json` file times).
3. Each pickup waited for Idi to type in the terminal. A tap alone wakes nobody. He typed within 1 to 3 minutes each time, so the loss was small.
4. The hours of red light are only partly known. `light-log.jsonl` does not exist, so this table uses his messages and the refusals in `gate-log.jsonl`.

## 4. Promise ledger

LIVE = enforced by code and in use. HABIT = done by hand. DEAD = no evidence of use. SUPERSEDED = replaced by a later ruling or rule. Code was opened for every LIVE claim. `cr.py`, `server.py` and `data/` are in `D:/work/aimv-lab/control-room`.

### 4a. Plan of 12-16

| # | Promise | Status | Evidence |
|---|---|---|---|
| P1 | pass starts from his notes, classed | HABIT | `cr.py:117-128` refuses a film card without a source. Last intake entry is 12-18 15:14 (60 items). His 43 p47 items and all pilot notes never went in |
| P2 | every item a card, 2 tries | DEAD | 41 film cards, every one at 0 tries. Last card edit 12-19 18:49. The pilot made no cards |
| P3 | a fix that fails twice stops | SUPERSEDED | by the 3-round cap. `cr.py:164-170` holds the counter; one call ever, on 12-16 |
| P4 | one assembly per pass | HABIT | p47 is the only film since 12-16 |
| P5 | one check per pass | DEAD | 37 censuses in 1a, 4 in the pilot |
| P6 | film in 48 h with known faults | HABIT | met once: p47 at 33.4 h, known items on the page (`76c027e`). The pilot delivered no film |
| P7 | one watch, 15 minutes | DEAD | p47 took 85 min of taps |
| P8 | retro: add a check, delete a rule | HABIT | checks added (`13dc92b`, `f45bdc0`). No deleted rule found |
| P9 | new conversation per pass | HABIT | handoffs used. Sessions still ran out of context 4, 2 and 1 times. Cache re-reads 97 % then, 96 % now |
| P10 | 2 builders, fresh ones per card | HABIT | the pilot used five fresh builders. In 1a the same two ran 32 h (3,549 and 2,713 messages) |
| D1 | only faults a viewer would notice | DEAD | the checker prompt still says "list EVERY fault" and steps at 60 fps (`check/census-prompt.md`, dated 12-02) |
| D2 | one watch at speed | SUPERSEDED | tap pages per window, `review-p47.html`, `timing-v1.html` |
| D3 | 20 % process share | DEAD | `budget.json` says "pass 0 (setup)", untouched since 12-16 |
| D4 | janitor keeps the drive clear | DEAD | ran once, 12-16. D: fell from 176.7 to 53.9 GB by 12-20 00:02; a builder deleted its own files by hand |
| D5 | red pauses a running render in 60 s | DEAD | `kc.sh:20-21` asks only before the start. On 12-19 15:08 Idi had to type it |
| D6 | resume alone after a limit | DEAD | limit stop 12-19 07:50; work resumed at 12:15 when Idi typed |
| D7 | 3 passes, ship 12-24 | DEAD | the date appears only in the plan file |

### 4b. Addendum of 12-16

| # | Promise | Status | Evidence |
|---|---|---|---|
| A1 | blast-radius gate | DEAD | `tools/blast_radius.py`: 7 calls on 12-16, none since. Pass 1a compared builds by hand |
| A2 | determinism test, one worker | HABIT | tested 12-16; builders pass `--workers 1` by hand. The wrapper does not set it |
| A3 | calibrate the checker on Knowledge Cutoff | DEAD | no such census found. A 3-item recall test on 12-21 is a partial stand-in (2 of 3 found) |
| A4 | BLOCKER, NIT, PRE-EXISTING classes | DEAD | absent from the prompt |
| A5 | checker as uncued as a viewer | DEAD | same frame-stepping prompt |
| A6 | gates with tolerances; flash, freeze, audio | DEAD in the pilot | flash gate: 100 calls in 1a, **0 in the pilot**. Naked-cut check: 93, then 0. Freeze 0, audio 1 |
| A7 | engine logs text geometry | LIVE | `app/scripts/g4.ts`, `twin.ts`, gate in `report.py:11-13,66`. Only on the pilot branches; `main` has no `checks.sh` yet |
| A8 | process rules as hooks | DEAD | `~/.claude/settings.json:7-20` holds one hook, the vault write guard |
| A9 | three token leaks | DEAD | every subagent cache write still has the 5-minute life (45.4 M in 1a, 12.4 M in the pilot, 0 at one hour). Reports by file are a habit |
| A10 | lock with owner and heartbeat | DEAD | owner is written (`kc.sh:29`), no heartbeat, stale after 70 minutes (`kc.sh:26`), promised 3 |
| A11 | turn budget per card | DEAD | no agent files exist, no budget on any card |
| A12 | split resume, stop banner | DEAD | no hook; see D6 |
| A13 | usage feed on the page | DEAD | `server.py:372` reads `usage.json`; the file does not exist. The terminal status line shows it |
| A14 | stop at a segment boundary on red | DEAD | see D5 |
| A15 | light turns red by itself | LIVE | `server.py:77-93`; 136 refusals logged |
| A16 | days to the render floor | LIVE | `server.py:241-257`; 15.4 days today at 78.9 GB free |
| A17 | draft film always ready | DEAD | no draft since p47 |
| A18 | edit-to-eye time | DEAD | `flywheel.json` untouched since 12-16 |
| A19 | at most 3 questions per delivery | HABIT | last delivery: 1 watch card and 3 choices. p47 had 14 cards |
| R1 | "saw it" taps on 6 known faults | DEAD | all six untapped, list still hidden |
| R2 | drop the "No known fault" bar | DEAD | still drawn, `static/index.html:226` |
| R3 | two locks, direction notes held | HABIT | `cr.py:346` holds such notes; last used 12-18. Meant for the next video |

### 4c. Regroup of 12-20

| # | Promise | Status | Evidence |
|---|---|---|---|
| 0 | checks as code on every render | LIVE | `checks.sh`, `report.py:66`, exit 2 on RED. Of 11 families named, 3 gate (size, contrast, early exit). Collision, crop, pop, cut and gag time only rank. Screen-lock, layer order and off-palette are absent |
| 1 | look gate per hero element | HABIT | once, the phone beat. No heads, props or handwriting |
| 2 | timing sheet before the build | HABIT | once, 5 lines with clips. No grey-box, made after the build |
| 3 | one beat to done, then locked | DEAD | builders took the whole window. Locks are sentences in briefs |
| 4 | he sees only what passed | HABIT | every page followed a GREEN report. The code door (`cr.py:145-159`) has 0 uses outside its own test |
| x1 | 3 rounds per item | HABIT | held; AGO went to him after 3 |
| x2 | then rewrite the brief, change the whole design | DEAD | no rewritten brief found |
| x3 | a fresh judge accepts each beat | SUPERSEDED | done per section, 4 times |
| x4 | lead quotes his words before a ruling | HABIT | `brief-E.md` quotes per item |
| x5 | no red check reaches him | HABIT | see step 4 |
| r5 | Gemini planted-fault test | DEAD | login tried 12-20, no clip sent |
| r7 | Unlimited-SVG handwriting test | DEAD | not started |

## 5. What the documents say and the evidence contradicts

1. **"Builders cannot deliver a red" and the "control-room lock".** The lock guards cards. The pilot used a tap page and no cards, so the lock never ran on real work.
2. **"Triage goes to the blind census first"** (`CHECKS.md`). The census prompts never mention it. The final report holds 861 triage rows that nobody read. Builder A wrote "619 rows unread by me".
3. **"The render lock is machine-wide"** (`kc.sh:12`). It sits in each tree's own `out/` folder. Two builders in two trees can render at once through `kc.sh`. Checks are safe, because `run.sh` uses one shared lock.
4. **"About 19.5 h of the 48 h"** (banner, 12-20). Measured without red light and the limit stop: 23.4 h.
5. **"It caught two of builder E's own regressions"** (handoff 12-22). The lead log names four.
6. **"Stop rule met"** (`PLAN.md`, census 4). Three stop rows stood, two on sung words.
7. **"Verse 1 done, into the film"** (handoff title). Not in the film yet, and two changes are open.
8. **Review estimates.** Round 1 was announced as about 12 minutes; the taps span 25.5.
9. **The control room is stale.** It shows film p46, the banner of 12-20 02:37, 0.0 s accepted and "pass 0". Its light, disk and lock readings are current.
10. This audit's brief names `light-log.jsonl`. The file does not exist.

One gap to close before the film render: builder E rebuilt the black ink flood at 15.9-16.07 and **no flash gate ran on it**. The handoff's step 3 does not list one either.

## 6. Projection for the rest

Film 292 to 300 s, verse 1 is 23.35 s, so 269 to 277 s remain.

| Scenario | Clock | Finish | Idi's time | Assumption |
|---|---|---|---|---|
| A. As the pilot ran | 20 days | about 01-12 | 7 to 9 h | every second costs what verse 1 cost, one section at a time |
| B. As the pilot ran, weighted | 31 to 32 days | about 01-23 | 11 to 14 h | sections weighted by his p47 asks per second: verse 4 3.1x, class to tricks 1.7x, games 1.6x, fact and outro 1.0x. Kitchen, exam and choruses assumed 1.5x, opening 0.25x. Mean 1.58x |
| C. With the three changes below | 9 to 13 days | about 12-31 to 01-04 | 6 to 10 h | 2 to 3 sections overlap, one render queue, 70 % uptime as in pass 1a |

1. Working time is far smaller than clock time: 113 to 184 h for A and B, against 480 to 770 h of clock.
2. Tokens are unlikely to be the limit. He reported 23 % of the week used on 12-19 23:33, at 2.0 to 2.8 B tokens. The rest at the pilot rate is about 4 to 6.3 B, so one third to three quarters of one weekly limit. Low confidence: the plan's weighting is not public.
3. Confidence in A and B is low to medium. They rest on one section. New look rejections (verse 4, the instrumental) would push past B.

### The three changes that cut it most

| # | Change | Saves | Basis | Confidence |
|---|---|---|---|---|
| 1 | **Overlap sections.** While one waits on Idi, the next one is built. Every page he opens carries cards from 2 or 3 sections. Nights always hold queued renders | 9 to 16 days | 29.7 of 41.6 h had no work in progress. 25 h of it at night | medium-high |
| 2 | **Ask him earlier and once.** Run the first census before his first look. Put every conflict with a spec or an accepted beat on that first page as two clips. No fix round on an item that waits for his choice | 1 to 2 of 4 visits per section: 4 to 7 days in series, 1 to 3 days once sections overlap | the old calculator rows were flagged 12-21 22:23 and asked 15 h later. The deletion took 3 rounds and returned to its start. S7 and S8 were on record since 11-29 and 11-30 | medium |
| 3 | **Shrink verification.** Check only the changed beat during rounds, the full window once at the end. One census, one fix round, one confirming census on changed beats | about 3 h of the 9.8 working hours per section, so 1.5 days in series, 2 to 3 days once the render queue is the limit | 68 % of working time was machine wait. Builder E already re-ran one piece of ten and merged it | medium |

Order: 1 first. It needs no new code. Change 3 matters most after 1, because overlapping sections share one render queue.

## 7. Method and limits

1. Tokens and hours: Python over the session files, aggregate output only. Three sessions: `4a801c37`, `283e2030`, `dce579a1`, with 62 subagent files.
2. Machine wait = the union of check, render and polling calls with the file times of the check reports.
3. Census totals were read from each census file and match `convergence.md` (two rows differ by a dismissed fault).
4. Tap times show when he tapped. They do not show when he opened a page or whether he was asleep.
5. "DEAD" means no trace in code, state files or the commands of the six AIMV sessions since 12-16. A use outside those sessions would be missed.
