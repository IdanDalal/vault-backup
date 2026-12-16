---
type: project-note
created: 2026-12-16
author: jep
project: AIMV
---

# AIMV process plan, addendum 1: what online research changed (2026-12-16)

Adds to [[aimv-process-plan-2026-12-16]]. Idi's order, 12-16: "If you didn't - do it now and see if you can improve the plan."

## 0. Verdict

1. The first research round read local sources plus the Claude Code documentation. It read nothing from other video makers or agent engineers. Idi caught that.
2. Three online agents ran on 12-16: 41 searches and about 46 pages read on video practice, 29 pages on agent engineering, one round on Windows PC and disk practice with 7 local probes.
3. The plan's shape holds: whole-film passes, caps, one check, the control room, the PC light, the shelf. Sources support each (section 5).
4. The research adds **two things the plan missed** and both aim at the measured causes of the last loop: a gate that stops a fix from damaging frames outside its own window (fixes caused 53 % of new faults by 12-13), and a test of the checker itself before it judges anything (the old check passed 0 of 59 films).
5. Three changes touch what Idi sees or does. They are rulings R1 to R3 in section 1, each with jep's pick. Untapped = jep's pick, as before.
6. Limits: no source covers a code-rendered, type-led music video end to end, and no source measured anything on video made by agents. Every transfer from code or studio practice to this film is jep's inference and is marked "transfer".

## 1. Rulings for Idi (3)

| # | Change | What it does | jep's pick |
|---|---|---|---|
| R1 | Watch film p46 before reading the known-fault list, then tap "saw it" or "did not see it" on each of the 6 | Tests ruling D1 directly: how many known faults a real viewer notices unprompted. Gives the checker its first honest score in both directions. Costs 6 taps | **a. Adopt.** Already live on the control room page: the list is held back behind one button |
| R2 | Faults a viewer would not notice get the studio status "could be better" (CBB) and the middle progress bar "No known fault" goes | Stops a zero-fault count from returning to the screen as the measure of progress. CBB items are worked only in the last pass before the ship date, cheapest first | **a. Adopt.** Bars become: rendered, accepted by Idi, final 4K |
| R3 | Two named locks on the next video (look lock after the 30 s proof, timing lock after the whole-song rough) and a third class for every note: "change of direction" | A note that reopens a lock comes back to Idi with its cost in days before any work starts. Aims at the cause of period 1: 22 days and 53 % of tokens on replaced foundations | **a. Adopt** |

Why R1 is partly spent already: the plan and the mock showed Idi the six time codes this afternoon. The test still runs, with that caveat on its result.

## 2. Adopted by jep (HOW changes inside the approved plan)

Index: plan line → change → source → confidence.

| # | Plan line | Change | Source | Confidence |
|---|---|---|---|---|
| A1 | P5, P2 | **Blast-radius gate.** After a fix renders, a script compares every frame outside the card's time range with the previous render. Any difference rejects the fix before assembly and counts as a try. Zero tokens | ffmpeg `framemd5`, `ssim` filters (ffmpeg.org/ffmpeg-filters.html); Spotify's scope judge vetoes about 25 % of agent sessions (engineering.atspotify.com, 2025-12, their own count); Playwright snapshot tests | High that the tools do it. Medium that the engine renders the same frame twice on this PC (untested; A2 tests it) |
| A2 | B2 guards | **Determinism test and lint.** Render one unchanged segment twice and compare hashes. Lint scene code for wall-clock time and unseeded random. Record the graphics backend with each render | Remotion docs (remotion.dev/docs/flickering), Chromium GPU testing doc | Medium-high |
| A3 | P5, D1 | **Calibrate the checker on a film Idi already accepted.** Run the viewer-bar census on the shipped "Knowledge Cutoff". If it lists ship-bar faults there, the prompt is at fault. Put 6 to 10 of Idi's own past notes into the prompt as worked examples | Anthropic eval guide: "a 0% pass rate across many trials ... is most often a signal of a broken task"; Hamel Husain, hamel.dev/blog/posts/llm-judge | Medium-high on the practice. Transfer |
| A4 | P5 | **Checker output has classes, and zero items is a valid report.** BLOCKER (a viewer would notice), NIT (logged, no card), PRE-EXISTING (in the last film Idi watched and absent from his notes; no card). A cheap second step re-opens each BLOCKER and drops what it cannot confirm | Claude Code review docs (find, verify, rank); best-practices page: "A reviewer that's asked to find problems will always find something" | High on structure. Transfer |
| A5 | P5, D1 | **The checker is as uncued as the viewer.** No list of what changed, sampling at viewing pace, lyric timing as its only map. Anything found only by zoom or frame-stepping is CBB | Rensink, O'Regan, Clark 1997 (change found "much faster" with a cue, measured); Smith, Henderson 2008 (viewers told to spot edits missed a quarter of same-scene edits, measured). Abstracts read | Medium: findings solid, transfer to a model reading stills is inference |
| A6 | P5 | **Every scripted gate carries a stated tolerance and its source.** Flash safety: fail only above 3 flashes in any second over a quarter of the screen (ITC/Ofcom guidance note, 2001). Freeze: the ffmpeg default of 2 s would miss both recorded freezes (15 and 20 frames); set it to a few frames and exempt declared holds. New audio gate: muxed audio hash equals the master, plus loudness and silence checks. No check in the old loop touched the audio | ofcom.org.uk gn_flash.pdf; ffmpeg filters doc; EA IRIS (github.com/electronicarts/IRIS) | High for flash, freeze, audio |
| A7 | 3.2 point 2 | **The engine logs text geometry.** Bounding box of every text element per sampled frame; a script flags text off-frame, overlapping, covered, or too small. Zero-token version of the checker's best true findings (46 census rows were cut or covered sung words) | Vincent Schmalbach, "How to make videos with Claude Code", 2026-09-30 (does this every 0.25 s; his own report) | Medium-high |
| A8 | 3.2 point 2, B2 | **Process rules become hooks first** (rules repeated 30 to 35 times each in briefs). Idle builder with cards queued → hook hands it the card. Card cannot close with empty receipt fields. Deny overwriting a delivered file or deleting the render lock. A hook injects one rules map of about 100 lines at agent start; briefs stop carrying rules. Every refusal states the fix | Claude Code hooks reference ("Hooks from settings files ... also run inside subagents"); OpenAI "Harness engineering": "When documentation falls short, we promote the rule into code" | High that the events exist. Medium that all fire in background jobs (plan risk 2 stands) |
| A9 | P9, P10 | **Three token leaks named.** (1) Subagents keep their prompt cache 5 minutes, the main conversation 1 hour, so a checker that waits longer on a render re-reads its whole context: set the subagent cache to 1 h and measure one run. (2) A 16-tile contact sheet costs the same 2,691 tokens as one full frame: census reads sheets first, full frames for suspects only. (3) Every message to the lead resends its full context: builders report by writing the card file | Claude Code docs: prompt-caching, costs; platform vision docs. Mechanics documented, saving unmeasured | High on mechanics |
| A10 | B2 | **Render lock carries owner and heartbeat.** The page shows it; a dead owner's lock clears after 3 silent minutes. Stale locks idled builders on 12-10 and 12-12 | Cursor, "Scaling agents": "Agents would hold locks for too long, or forget to release them entirely" | High |
| A11 | P2, P3 | **A try has a size.** Each card carries a turn budget beside its 2 tries; builder agent files set `maxTurns`. The number comes from pass 1's per-card counts | Claude Code sub-agents docs; Anthropic multi-agent research post: "Agents struggle to judge appropriate effort" | Medium |
| A12 | D6 | **Resume after a limit splits in two.** 5-hour limit: a lead running in an interactive terminal waits and continues by itself, capped at 3 continuations (documented). Weekly limit or background lead: no built-in wait, so the scheduled start is still needed and still untested. A `StopFailure` hook writes the stop and the reset time to the page banner | Claude Code docs (errors, scheduled-tasks) | High on the text, untested here |
| A13 | 3.1 | **Usage feed and forecast.** The status line receives the plan's 5-hour and weekly percentages; a script copies them to a file for the page. Needs one interactive session open. The page adds a forecast ("at this pace the window fills at HH:MM") and a word beside every usage number: official, estimate, stale. The collector keeps its own daily token ledger because old transcripts get swept | Claude Code statusline docs; community monitors (ccusage, Claude-Code-Usage-Monitor READMEs) | High on fields, medium on background visibility |
| A14 | D5 | **On red, a running render stops at a segment boundary and resumes on green.** Suspending the process is ruled out: no documentation found that a suspended process releases graphics memory, and graphics memory is what killed the join on 12-09. Renders write 30 to 60 s segments so a stop loses one at most | Microsoft WDDM docs describe suspension as driver-managed; the rest is the agent's inference | Medium |
| A15 | 3.3 PC light | **The light turns red by itself when the game runs.** jep's account can read process names in Idi's session. DONE 12-16: `XCom2.exe` detected live, render refused | Local probe by the research agent and by jep | High, measured |
| A16 | 3.4 shelf | **Days until the render floor**, from free-space samples every 10 minutes, beside the fixed floors. DONE 12-16 (figure appears after one hour of samples) | Prometheus `predict_linear` practice (robustperception.io) | High on method |
| A17 | P4 | **Draft films are free, delivery films stay at one per pass.** Segments cached under a hash of their inputs and joined without re-encoding; "the film as of now" can sit on the watch list at all times | Manim segment cache; Schmalbach (1,762 frames in 47 s, his timing); ffmpeg concat docs | Medium-high, saving on this engine unmeasured |
| A18 | 3.2 point 6 | **New flywheel number: edit-to-eye time**, seconds from a code edit to seeing the changed 10 s with the song | Ctrl-Alt-Test, "A dive into the making of Immersion", 2018: "Iteration time is king" | Medium |
| A19 | P6, P7 | **Each delivery asks Idi at most 3 time-coded questions** beside the known-faults list | CG-Wire guide to dailies (vendor blog) | Low-medium, cost near zero |

## 3. Held, with the reason

| # | Idea | Why held |
|---|---|---|
| H1 | Subtitle timing numbers as lyric gates (0.3 s per word, 2-frame lag limit: BBC and Netflix guides) | Written for dialogue subtitles; the BBC guide says song subtitles follow the song. Kept as starting values to tune on pass 1 |
| H2 | Yellow light runs captures on the CPU renderer and encodes at low priority | Low priority does nothing for graphics memory. Measure first |
| H3 | One 5-minute measurement of XCOM frame times with a render running | Costs Idi time. Red already means nothing runs |
| H4 | Checkers read segment lists in place; kept films as hard links | Saves disk the first cleanup already freed. Revisit if D: tightens again |
| H5 | A disk quota on jep's account, a separate fast volume | Needs an administrator, so Idi's hand. No need at 176 GB free |
| H6 | A marker key in the player during the watch | The control room strip already starts a note at a clicked time |

## 4. What changed on the build order

1. B1 control room v1: built 12-16, plus A15 and A16.
2. B2 guards, in this order: A2 determinism test (10 minutes, decides whether A1 can use exact hashes), A1 blast-radius gate, A10 lock heartbeat, A8 hooks after the first-hour hook test, A13 usage feed, A12 resume test.
3. Before pass 1's check: A3 calibration on "Knowledge Cutoff", A4 and A5 in the checker prompt, A6 tolerances in the gate file.
4. Pass 1 itself is unchanged: Idi's notes, cards with 2 tries, one assembly, one check, film within 48 hours.

## 4b. Control room v1: what is live on 12-16

![[control-room-live-2026-12-16.png]]

Screenshot of the live page at 18:03, light red by itself because `XCom2.exe` was running.

- **Address**: `http://127.0.0.1:8777` in any browser on this PC. Data refreshes every 15 s; a red bar appears when the data is older than 2 minutes.
- **Code**: `D:\work\aimv-lab\control-room\` (own git repo). `server.py` page and collector, `cr.py` the agents' tool, `janitor.py` cleanup, `data\` state files.
- **Runs**: inside jep's current session. The Windows auto-start task was refused by the permission classifier and waits on Idi's word.
- **PC light**: 3 buttons with a timer; red by itself when a program on the list runs (list: `data\auto-light.json`, now `XCom2.exe`); GREEN pressed during a red overrules it; play blocks by clock time.
- **Enforced**: `kc.sh` (stills, sheet, check, video) and the film join script exit with code 3 on yellow, on red, and under 30 GB free. Tested on red: both refused, no lock taken, no file written.
- **Left of ruling D5**: a render that is already running when the light turns red is not stopped yet.
- **Film**: 3 bars, film strip, 13 sections (click one for 3 frames), known-fault list held back until "I have watched it", then "saw it" or "did not see it" per fault.
- **Idi's inputs**: light, blocks, card taps (accept, fix, park), notes with a time code. All land in `data\inbox.jsonl`; jep reads them with `cr.py inbox`.
- **Live from the machine**: free space on D:, GPU load and memory, sessions and agents with last move and output tokens today, render lock, shelf sizes per class, last cleanup.
- **Seeded by hand, 12-16**: fault windows, cards, mistake counts, flywheel numbers.
- **Missing**: plan usage percentages (needs the status-line feed, A13), the limit-stop banner (A12), the janitor on a timer.
- **First cleanup**: 122.5 GB deleted, 55,890 files, D: 54.1 → 176.7 GB free. Log: `data\janitor\deleted-20261216-174725.jsonl`. Proofs before deleting: all 117 join inputs exist, film p46 decodes end to end, 0 manifest entries outside their class folder.

## 4c. Measured the same evening (19:44 to 20:00, on green)

The research flagged one untested assumption under A1: does the engine render the same frames twice. Measured:

| Test | Result |
|---|---|
| Same 2 s (1:40 to 1:42) rendered twice, two render workers (the default) | 119 of 120 frames differ by hash; lowest similarity (SSIM, 1.0 = identical) 0.971 |
| Same 2 s rendered twice, one worker | **120 of 120 frames bit-identical**; 45.0 s per render against 28.1 s |
| Lint of scene code for unseeded random | 0 uses |
| Film p45 against p46, whole film | 15,887 of 17,520 frames identical; every picture change sits between 3:28.0 and 3:39.4, where p46's patch (a 605-frame segment from 3:27.9) went in |
| Same pair, noise outside the patched segment | 334 frames differ by hash from re-encoding, lowest similarity 0.976 |

What follows:

1. A frame's pixels depend on which of the two workers rendered it. One worker gives a deterministic engine.
2. The blast-radius gate (A1) works with exact hashes when fix renders use one worker, at 1.6 times the render time. Script: `D:\work\aimv-lab\control-room\tools\blast_radius.py`.
3. With two workers the gate needs a similarity floor near 0.96, and a floor that low misses small damage (one missing glyph barely moves a whole-frame score). So one worker for fix renders until the cause is found.
4. Open question, low confidence: worker disagreement may itself cause some of the one-frame faults the old checks kept finding. A worker-dependent blink was seen on 12-07. Card P-07 on the board.
5. Auto-start of the page: the task is registered but never starts. jep's account has no desktop session, and Windows refused the passwordless background logon for a Standard account. It needs jep's password stored once, by Idi's hand.

## 5. Plan lines that outside sources support as written

1. Two tries, then simplify or escalate: Cursor reports "Agents occasionally run for far too long"; Carlini (Anthropic) reports that Claude "left alone, will happily spend hours".
2. A new conversation per pass from a handoff file: Anthropic context-engineering post names context rot; Chroma's study measured quality falling with input length on simple tasks.
3. Ship with a known-faults list: Escape Studios reports that "many of the CBBs never got actioned" and the director was still satisfied; Blender Studio adds leftover CBBs only when it is no hassle.
4. Whole-film views early and often: Pixar's "The Making of Toy Story" describes story reels looped until changes no longer fit the schedule; a Disney producer reports 75 % of an animatic returning to development at each screening.
5. One reviewer with final say: the dailies guide names "a single clear authority".
6. A state file read from outside the agents: `claude agents --json` is the documented way to read session state.

## 6. Sources

Full source tables with every URL, date and evidence label live in the three research files:

1. [[aimv-online-research-agents-2026-12-16]]: agent engineering, 29 pages opened, list in its section E.
2. [[aimv-online-research-video-2026-12-16]]: video and animation practice, source table S1 to S38.
3. [[aimv-online-research-pc-disk-2026-12-16]]: Windows PC load and disk practice. This agent's search tool returned summaries only, so its web claims rest on result summaries; its 7 local probes were measured on this PC.

Replication status: the two perception studies (Rensink 1997, Smith and Henderson 2008) are peer-reviewed measurements; change blindness has been replicated many times and the edit-blindness figure less often (jep's reading of the field, unchecked today). The freeze threshold (van Kester 2011, n = 23) is one small study. Studio practice items are reports without measurement. Vendor numbers were left out of the arguments.
