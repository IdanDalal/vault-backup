---
type: proposal
created: 2026-12-16
author: jep
project: AIMV
status: awaiting Idi's ruling
---

# AIMV process plan, 2026-12-16

PROPOSAL. Nothing is built except one static mock page. Answers Idi's prompt of 2026-12-16 (verbatim in `idi-words-2026-12-16.md`, this folder). Every number below has a receipt in section 8.

![[control-room-mock-2026-12-16.png]]

The picture is a mock of the control room, drawn from real state. Clickable copy: `projects/AIMV/process-2026-12-16/mock/control-room-mock.html` (the PC light works in it).

> Addendum 1, 12-16: what online research changed, with 3 new rulings: [[aimv-process-plan-addendum-2026-12-16]]. Plan approved by Idi 12-16 with jep's picks on D1 to D7.

## 0. Verdict

1. Your read is right. Knowledge Cutoff (KC) took 20 days. Pay Attention (PA) stands at 45 days and open.
2. The whole film exists and plays today: `D:\work\AIMVs\ours\pa-song\v7\film\PA-v7-film-p46-720p.mp4` (4:52, with the song). It has been watchable since 12-13 19:45.
3. It did not reach you because of a rule I wrote: "repeat until a check comes back clean". 0 of 59 checks came back clean. You never set that rule.
4. The fix is mostly a return to the loop that made KC, plus the four things you asked for. The control room alone would not have prevented the slowdown: KC had no dashboard.

## 1. What the record shows

| Measure | KC | PA |
|---|---|---|
| Calendar days | 20, shipped | 45, open |
| Whole-film views by Idi | 7 in 14 days, median gap 2 days | 2 in 45 days, last one 22 days ago |
| Look foundations after the first | 1, on day 3 | 5 |
| Who decided "done" | Idi's eye on the whole film | a frame checker with a zero-fault test |
| Faults found late | written down, shown, shipped | each one blocked the whole film |
| Fix rounds | capped (3 renders, 1 fix round) | no cap: S1 reached round 10 |
| Session shape | new conversation per pass, 9 handoffs | one conversation, 1,547 lead messages |

Two periods, two causes.

1. **11-16 to 12-07: the look was built to full scale before a cheap whole-film test.** Four foundations (v4, v5, v6 look, v7 box scenes) were replaced after your verdict. They hold 53 % of the visible PA tokens. KC found its look with 5 whole-song versions in 2 days at 5 minutes per rebuild, then a 28 s proof, then a 90 s preview. The target also moved four times in your own words (3D, softness, darkness); the 11-30 audit put the larger share of that drift on jep.
2. **12-08 to 12-16: the exit test could not be passed.** 46 films, 59 checks, 252 listed faults, 0 clean checks. Faults caused by the fixes themselves rose from 8 % of new items (12-09) to 53 % (12-13). Faults a viewer would plausibly notice fell from 50 % to 13 % (a proxy from the fault descriptions; nobody watched). 41 % of the visible PA tokens were spent after the last delivery to you.

jep's errors, named:

1. The exit rule was mine and had no round cap and no size floor.
2. On 12-09 I told you to skip the S1+S2 clip and wait for the full film. The full film then never came.
3. The checker never played the film: frames only, no song, graded against a rule table. The 12-02 checker asked "would Idi stop the clip for it?" and that question was dropped.
4. Status reached you as numbers in a terminal.
5. Of 206 hours from 12-08 to 12-16, 160.6 were stops. 66.8 of those followed the last limit stop on 12-13. The limit itself covers at most 5 of them; for the rest no session resumed and nothing told you the next move was yours.

Where the record goes against your prompt:

1. **Point 2, "not enough resources on the process".** November spent a week on review rooms with no engine commit while v3 sat unwatched, and v6 ran 112 to 187 binding rules per plate (a plate is one scene of the film). Each new surface was praised and the film under it was rejected within days. The missing thing is process work that removes work: caps, machine checks, deleted rules.
2. **Point 1.** Visibility was a symptom of period 2. A loop that puts the whole film in front of you every 2 days makes most of the invisibility impossible. The control room is still worth building for the PC light, the drive, the limits and the board.

Methods you praised, kept: a short proof before fan-out (10-17, 11-04, 12-07); one whole film per pass (10-18 to 10-31); numbered options with a pick (11-03); the "Next" tab of proposals with one-tap verdicts (11-16); nearest-done first (11-25); spoken notes over a whole run (12-07); research, plan, approve (12-07); the style lock (12-03).

## 2. The new loop: the pass

A pass is one trip around the whole film that ends with the film in front of Idi. This is KC's loop with caps added.

| # | Rule | What it does |
|---|---|---|
| P1 | A pass starts from Idi's notes on the last film, plus jep's faults that clear the ship bar (D1) | finite list; progress becomes countable |
| P2 | Every item is a card: time range, done-state checkable by a frame or a script, 2 tries | no fuzzy targets enter the board |
| P3 | A fix that fails twice stops. The scene gets simplified, or the card goes to Idi with two stills | ends chains like S1 0:27 to 0:31 (10 rounds) |
| P4 | One assembly per pass (assembly = joining the section renders into one film) | 46 assemblies become about 2; saves about 3 GB each |
| P5 | One check per pass: scripted gates (flash, freeze, join, lag; zero tokens) plus one census at the ship bar. No fix loop after it | the checker can no longer hold the film |
| P6 | The film is delivered at most 48 hours after the pass starts, with a known-faults list | a film is never held back again |
| P7 | Idi watches once at speed and speaks or types notes (his 12-07 format). Target: 15 minutes | review stays review, QA stays with jep |
| P8 | A pass closes with a retro: one repeated mistake becomes a machine check, one rule that caught nothing is deleted | the process gets lighter each pass |
| P9 | New conversation per pass, started from a handoff file | 97 % of the tokens were re-reads of context, and one conversation held 61 % of them |
| P10 | 2 builders at once; every card is self-contained, so a fresh builder can take it after any stop | no more "builder generations" and lost rulings |

For the next video, before any section work: whole-song rough (minutes per rebuild), then a 30 s proof, then a 90 s preview, each with your verdict; then a ship date. PA's later foundations (v5, v6, v7) went from stills or short tests straight to full sections.

## 3. Your four points

### 1. Progress bars: the control room

1. A page on this PC (`http://127.0.0.1`, a local address only this machine can open), fed every 15 seconds by a collector, which is a script that reads files and spends no tokens. Sources: job states, the card list, git, the render lock, the drive, the GPU, the token counts in the session files.
2. Panels, as in the mock: STOPPED or RUNNING banner with who has the next move; PC light; plan usage with reset times; drive gauge; three film bars (rendered, no known fault, accepted by Idi); the film map with real frames and fault pins; "Ready for your eyes" with paths and a copy button; the board; who is doing what with time and tokens per card; next 12 hours on the PC; tokens against budget; mistakes that came back; the shelf; stops.
3. Rule for every panel: a number sits beside a frame or a place on the timeline.
4. Your inputs without the terminal: the PC light, your play and watch blocks, accept / fix / park on a card, a note with a time code. They land in files the agents read.
5. Clips: paths plus stills, as you offered. The page is local, so playing a clip inside it later would cost nothing; left out of v1.
6. The page shows its own last update. Past 2 minutes it turns red. Nothing on it is typed by hand, so it cannot rot the way `Today.md` did.
7. Not yet known: whether usage percentages and hooks work inside background jobs (undocumented; first hour of the build tests it; fallback is token volume against last week's volume at the limit).

### 2. Feedback loop

1. 20 % of every pass goes to process cards (violet on the board), visible like film cards.
2. Every fault gets a class. A class seen twice becomes a check the render runs by itself. Six rules were restated in briefs 3 to 60+ times each last loop; "word readable before it is sung" (11 times) can be read from the engine's own timing data.
3. One channel between agents: the card list. A tool names every file and appends to the patch list. Last loop had 3 file-name clashes, 2 overwrites and 7 nudges to builders that sat idle with cards queued.
4. The checker gets scored after each of your watches: of the things you noted, how many had it listed? On 11-30 that was 4 of 31. That number steers the checker.
5. Each retro deletes as well as adds.
6. Flywheel numbers on the page, per video: days from song lock to ship (KC 18, PA 43+), whole-film views per week (KC 3.5, PA 0.3), share of tokens spent after the last delivery (PA 41 %).

### 3. Dynamic work: the PC light

| Light | You are | jep may | jep may not |
|---|---|---|---|
| Green (default) | away or working lightly | render, join, run local models | |
| Yellow | watching a heavy 4K HDR file | write code and briefs, read frames, small jobs at low priority | use the GPU, load local models, run joins |
| Red | playing XCOM at 4K 120 | write code, briefs, plans | start any render, join or local model |

1. Enforced by the machine: the render and join scripts read the light before starting, and a hook (a script the harness runs before every tool call) refuses those commands with the reason. An agent cannot forget.
2. Evidence it is needed: on 12-09 19:19 XCOM held 12 GB and the film join was killed.
3. Switching to red while a render runs: see D5.
4. The light returns to green by a timer you set ("red until 22:00"). Auto-red when the game starts needs a test: my account may not see your processes.
5. jep posts heavy jobs before they start: what, how long, what they take, earliest start. Renders queue for green; nights are green by default.

### 4. Garbage collection: the shelf

| Class | Now | Shelf life | Proof before delete |
|---|---|---|---|
| Checker work folders | 65.3 GB | 24 h after the card closes | verdict is in the card list |
| Old films of the current build | 31.2 GB | keep the newest 2 and every film Idi watched | newer film passed its gates |
| Join run folders | 29.4 GB | until the join succeeds | the film plays end to end |
| Probe folders | 25.7 GB | 7 days | no script reads the path |
| Section renders | 29.5 GB | while the film uses them, plus one layer back | the film rebuilds without them |
| Finals, masters, anything sent to Idi, rulings, code | 19 GB + | forever | |

1. A janitor (a script, zero tokens) runs with the collector, applies the table, and logs every deleted file with its proof. First two runs are dry runs shown on the page.
2. Floors: under 50 GB the page warns; under 30 GB renders refuse to start; under 15 GB agents stop writing media.
3. Less is written to begin with: one assembly per pass, the join deletes its own run folder, checkers read clips in place.
4. First cleanup: 126 GB from the first three rows, each with a hash twin or join-script proof. It waits on D4.
5. Outside my reach: 519 GB of D: sits in root folders my account cannot read.

## 4. Pay Attention from here

1. **Watch the film now.** Nothing needs to be built or rendered first. The 6 known-fault windows are listed on the mock (left panel); no need to note those.
2. Your notes, spoken or typed, become the cards of pass 1.
3. Passes of at most 48 hours until you say ship. D7 sets the target.
4. The old loop is frozen as of today: no more every-frame rounds.

## 5. Build order

| Step | What | Done means | Cost (low confidence) |
|---|---|---|---|
| B0 | First cleanup, on D4 | D: above 150 GB free, log of every file | under 1 hour, no GPU |
| B1 | Control room v1 | one address; every panel live; stale alarm proven; screenshots as receipts | one session, no GPU |
| B2 | Guards: light in the render scripts and hook, drive floors, janitor, file-naming tool | red refuses a test render; a test file expires on schedule | same or next session |
| B3 | Pass 1 on PA, from your notes on p46 | whole film in "Ready for your eyes" within 48 h | one to two sessions |
| B4 | Retro 1, kit update for the next video | one machine check added, one rule deleted | part of B3's 20 % |

B1 is capped at one session. Pass 1 starts the session after, whatever state the page is in.

## 6. Rulings

Untapped = jep's pick stands.

| # | Question | Options | Effect | jep's pick |
|---|---|---|---|---|
| D1 | Ship bar | a: a fault counts if a viewer at normal speed, with the song, would notice it. b: every-frame faults count, 2 rounds per window at most | a: checks shrink to one per pass; small faults are logged and fixed when cheap. b: slower, still bounded | a |
| D2 | Your review per pass | a: one watch at speed, spoken or typed notes. b: a tap page per section | a: about 15 minutes. b: more precise, far more of your time (19 h in the week to 11-30) | a |
| D3 | Process share per pass | a: 20 %. b: 10 %. c: 33 % | sets how many violet cards a pass carries | a |
| D4 | Janitor authority | a: deletes by the shelf table after proof, logs everything; first run frees about 126 GB. b: dry run only, you approve each batch | a: the drive stays clear without you. b: you stay in the loop, the drive depends on you | a |
| D5 | Red while a render runs | a: pause within 60 seconds, resume on green. b: finish the current segment (up to 10 minutes), then stop | a: your game gets the PC at once. b: no half-done segment | a |
| D6 | After a limit reset | a: jep resumes the approved cards by itself. b: jep waits for your "go" | a: no more 66-hour gaps; needs a test that a scheduled start works. b: nothing moves until you type | a |
| D7 | Ship target | a: at most 3 passes, then the 4K render, target 12-24, known flaws listed. b: no date, you call it | a: a date ends the polishing, as "It's October" did for KC. b: open-ended | a |

## 7. Risks and unknowns

1. The viewer bar may pass a fault you notice. The checker score (section 3, point 2.4) measures that after every watch.
2. Hooks, the status line and a scheduled start inside background jobs are undocumented. Tested in the first hour of B1 and B2. Fallback: the light is enforced in the render scripts alone, and D6 falls back to b.
3. A weekly limit still stops everything. The page shows the stop and the reset time; it cannot remove it. Four weekly stops cost PA about 6.5 days.
4. Building the page could displace film work, as the rooms did 11-10 to 11-16. Guard: the one-session cap in section 5.
5. Visibility figures (50 % to 13 %) come from fault descriptions. Confidence low until you watch.
6. KC token totals no longer exist (the session files were swept), so the token comparison covers PA only, from 11-12.

## 8. Sources

All in `D:\work\aimv-lab\pa-video\scratch\lead\v7\plan-12-16\`:

1. `r-history.md`: KC and PA timelines, your verdicts by date, token tally (10.9 billion visible PA tokens, 11-12 to 12-13), stops, eight ranked causes.
2. `r-state.md` and `r-state-census.csv`: section map, 252 coded faults, 59 checks, friction log, repeated rules.
3. `r-disk.md`: drive inventory, 113 duplicate sets, reclaim candidates with the proof each needs.
4. Harness facts (hooks, usage fields, job states): Claude Code docs at code.claude.com/docs (hooks, statusline, agent-view, monitoring-usage), read 2026-12-16 by a research agent.
5. Mock: `mock/control-room-mock.html`, rendered in headless Edge at 1920 px, 0 elements past the viewport.
