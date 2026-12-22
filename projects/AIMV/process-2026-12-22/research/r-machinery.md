---
type: reference
created: 2026-12-22
author: jep
project: AIMV
---

# Machinery audit: scripts, gates, locks, hooks, branches (2026-12-22)

## Verdict

The checks find real faults. The reports around them cannot be trusted alone: a GREEN can come from old files, old code or old rules, and the card gate that reads GREENs has never passed a live card. No gate has an automated regression test. The engine, the rulings and the gate runner sit on one spinning disk, and I found no second copy.

Labels: **RAN** = reproduced today on a scratch copy. **READ** = seen in code or files, not run. **SCAN** = counted from command text in 98 agent transcripts, 12-15 to 12-22. SCAN counts can be a few off. Unlabelled facts are READ, high confidence. Doubt is stated per claim.

Paths: `LAB` = `D:/work/aimv-lab`. `CHK` = `LAB/pay-attention-checks`. `CR` = `LAB/control-room`. `V7` = `LAB/pa-video/scratch/lead/v7`. `PILOT` = `LAB/pa-pilot-int`. Times are local.

Terms: *twin* = the probe that loads the page twice, with and without text; the difference is the text on screen. *G4* = the probe that logs every 2D draw call. *Census* = a fresh model that reads frames without knowing the code.

## Fix first (ordered by damage)

| # | Fix | Why now | Section |
|---|---|---|---|
| 1 | Nightly `git bundle` of three repos, plus the text of `pa-video`, to C: | one disk failure takes the film's source and Idi's 57 latest notes and taps | 4 |
| 2 | `checks.sh` deletes old JSON first, stops on a failed step, stamps commit + dirty flag + gate version, splits and resumes by itself | a run whose probes all crashed returned GREEN, exit 0 (RAN) | 3, H1-H3 |
| 3 | Convert list tags to text in `registers.py` | every `reg find` and every `intake add` has crashed since 12-20 16:18 (RAN) | 7, B1 |
| 4 | Decide `v6-chorus2.ts` in the film tree before the verse 1 merge | a nine-day-old uncommitted camera change would enter the next whole render | 3, H8 |
| 5 | One lock path for all trees, owner check on release, heartbeat for age | a run over 70 min loses its lock (RAN with sleeps) | 3, H6 |
| 6 | `run-fixtures.py` over the ten saved probes | 71 s, CPU only, data already on disk | 2 |
| 7 | Review pages and the film join read the report too | p47 and the verse 1 pages reached Idi with no card report | 3, H4 |

## Four warnings for the next steps in handoff-2026-12-22.md

1. **Step 5, fast-forward.** `pay-attention` main is dirty: `app/src/scenes/v6-chorus2.ts`, 16 lines added, saved 12-13 19:49. The pilot does not touch that file, so git will fast-forward and keep the change. High.
2. **Step 6, "into the film".** The film is a join of rendered clips (`V7/build/join-film-v7.py:20-25` plus a patch list of 115 rows). Moving main changes no frame of it. Verse 1 needs its own rendered clip and a patch row, or one whole render. High.
3. **Step 6, the standing gate on the whole film.** Twin took 985 s for 23.35 s of song, 42 s per song second. 300 s of film is about 3.5 h under one lock, and the lock is removed after 70 min. High on the mechanism, medium on the time.
4. **Verse 1 cards.** P-003 asks for 9.33-32.7. The GREEN report covers 9.333-32.683. `card move` refuses it (RAN).

## 1. Inventory

### Gates and probes

| Script | Does | Called by | Last ran | Kind | Own test |
|---|---|---|---|---|---|
| `CHK/checks.sh` | twin, rules, G4, sync, one report | agents by hand | 12-21 whole; its steps by hand to 12-22 | deterministic | none |
| `CHK/app/scripts/twin.ts`, `twin-textoff.js` | finds all text on screen | `checks.sh`; by hand in pieces | 12-22 01:44 | deterministic | one determinism run 12-20 |
| `CHK/app/scripts/checks.py` | gate: S1 size, C1 contrast, E1 early exit, L1 short, W1 whole word, Y2 early, U0 unseen, U1 unregistered; plus triage | `checks.sh` | 12-22 01:44 | deterministic | none; hand calibration 12-20 |
| `CHK/app/scripts/report.py`, `checks-gate.json` | merges to RED or GREEN, applies allowlists | `checks.sh` | 12-22 01:54 | deterministic | none |
| `app/scripts/g4.ts` | gate: S1 size, B1 panel overflow; plus triage | `checks.sh`, `g4run.sh` | 12-22 01:53 | deterministic | none; hand calibration 12-18 |
| `app/scripts/check.ts --sync-only` | Y1: each sung word lit on its frame | `checks.sh` | 12-22 01:54 | deterministic | built-in negative control |
| `check.ts` full (edge, overlap, stillness, type scale) | older rule set | `kc.sh check`, `gates-window.sh` | SCAN: no full run found since 12-15 | deterministic | same control |
| `flips.ts` | large brightness jumps | `probe-full.sh`, `gates-window.sh` | 12-20 | deterministic | none |
| `clarity.ts`, `lifecycle.ts`, `inventory.ts` | contrast, lifetimes, string list | `gates-window.sh`, `gates-full.sh` | clarity 12-18; the others not since 12-15 | deterministic | none |
| `LAB/kit-tools/gates/flash.py` | 1-2 frame glitches | `gates-window.sh` | 12-18, one command | deterministic | planted faults 11-04, 4 of 4, by hand |
| `kit-tools/gates/master_gate.py`, `pay-attention/tools/avsync.py` | loudness, beat sync | `gates-*.sh`, hand | none since 12-15 | deterministic | master_gate: planted 11-04 by hand |
| `CR/tools/blast_radius.py` | frames changed outside a window | nothing | 12-16 only | deterministic | one hand calibration 12-16 |
| Blind census (prompts in `V7/pilot-v1`) | a fresh model reads the frames | lead by hand | 12-22 | **model-judged** | one recall probe: 2 of 3 withheld items found |
| Lead's eye on stills | strips and stills | lead | 12-22 | **model-judged** | none |

### Runners and locks

| Script | Does | Last ran | Light gate | Lock |
|---|---|---|---|---|
| `V7/checks-12-20/run.sh` | film env, light gate, lock; called at `checks.sh:9` | 12-22 | yes, refuses if the control room is down | `pay-attention/out/.render-lock` |
| `V7/pass1-12-18/g4/g4run.sh` | same idea for G4 | 12-20 | yes | same |
| `kc.sh` (one per tree) | stills, sheet, check, video | 12-20 (914 mentions, SCAN) | yes, but continues if `cr.py` breaks (`kc.sh:22-26`) | **its own tree** (`kc.sh:15`) |
| `lock.sh` (one per tree) | lock only | 12-22 | **none** | **its own tree** (`lock.sh:9`) |
| `render-full.sh`, `render-4k.sh` | whole song, "Knowledge Cutoff" lengths | not for this film | **none** | **none** |
| `gates-full.sh`, `probe-full.sh` | old whole-render gates, 194.1 s | not since 12-15 | none of their own | mixed |
| `pa-video/tools/`: `full-1080.sh`, `full-checks.sh`, `v5-full.sh`, `sweep-*.sh`, `assemble.sh`, `gates-window.sh` | v4 and v5 path, 292 s | not since 12-15 | none of their own | mixed |
| `V7/build/join-film-v7.py` | joins clips into the film | 12-20 02:18 (p47) | yes | none |

### Control room and housekeeping

| Script | Does | Called by | Last ran | Own test |
|---|---|---|---|---|
| `CR/server.py` | page on port 8777, collector, light | task "AIMV control room" | live now | none |
| `CR/cr.py` | cards, gate, banner, registers, intake | agents (555 mentions, SCAN) | today | hand test on a copy 12-20 |
| `CR/registers.py` | rulings search and time windows | `cr.py` | today, search crashes | none |
| `CR/janitor.py`, `tools/manifest_check.py` | deletion plan, apply, sanity check | hand | applied once, 12-16 | none |
| `CR/tools/stub_server.py` | server on a data copy | hand | 12-19 | it is the test bench |
| `CR/tools/`: `build_predictions.py`, `seed_2026_12_16.py`, `when_green_b2.sh`, `register-task.ps1` | one-off jobs | nothing | 12-16 to 12-17 | none |
| `CR/static/`: `review-p47`, `timing-v1`, `look`, `predict`, `rulings` | review pages | Idi's browser | 12-22 13:36 | by hand |
| `V7/pilot-v1/make_timing.py` | clips and JSON for the timing page | lead | 12-21 | none |

Unused for this film since 12-15 (SCAN): about 45 loose song scripts at the `LAB` root, `tools/type_*.py`, `pixeq*.py`, `gridview.py`, `qwen.py`, `detail.ts`, `errors.ts`, `stress.ts`, `q0-glass.ts`, `shutter-audit.ts`, and `v7s2a-check-dump.ts` (a 520-line stale copy of `check.ts`). Medium: a week without use is weak proof of dead. The song scripts may serve the next song.

## 2. Tests of the tests

**No gate has an automated regression test.** The engine and the control room hold no test file, no fixture folder and no test script. High.

Gates were calibrated by hand, then changed:

| Gate | Calibrated | Changed after | Measured again? |
|---|---|---|---|
| S1 size (twin) | 12-20 | `f48b314` 12-20 18:50, how cap height is read | No. `CALIBRATION.md`: "Not yet re-run on the census windows" |
| E1 early exit | 12-20 | `9b9fd5e` 12-20 20:29, page turns allowed | one window; three rows remove 20 flags on p47's verse 1 (RAN) |
| G4 B1 | 12-18 | `e8628af` 12-20 21:00, judged at rest only | one second of film, 19.3-20.1 |
| W1, Y2 | 12-21 13:22, verse 1 only | `738ceb7` 18 min later, skip tall groups | verse 1 only, no held-out window |
| Allowlist matching | none | `44fd106` 12-21 18:44, rows may name a string | one probe |
| Blast radius | 12-16 | floor never updated to its own result | see B15 |
| Card gate, registers, lock, light | hand tries 12-16 to 12-20 | tag format changed 12-20 | no, and search broke |

**An untested change already cost a miss.** G4 v9 was loosened on 12-18 and passed its own recall check. It let through a fault Idi had named twice (IS ASKING). The blind census found it (`V7/pass1-12-18/g4/CALIBRATION.md`, v10).

**A regression run is cheap.** Today's `checks.py` over ten saved probes took 71 s on CPU (RAN). Gate rows, saved verdict against today:

| Window | 12-20 | Today | Difference |
|---|---|---|---|
| `py-cl` | 29 | 29 | none |
| `qs-fact` | 81 | 81 | none |
| `qs-games` | 120 | 120 | none |
| `v-verse4` | 36 | 36 | none |
| `v-outro` | 43 | 43 | none |
| `py-verse1` | 61 | 56 | 20 E1 gone (page turns), 15 W1 new (new rule) |

### Fixture set, all on disk

| Fixture | File | Must stay true |
|---|---|---|
| bad: contrast | `V7/checks-12-20/cal/qs-fact.json` | C1 on THEY 97.07 and WAIT 97.23 |
| bad: early exit | `cal/v-verse4.json` | E1 on FRACTIONS 217.15 and AND THEN ANOTHER 229.68-230.05 |
| bad: unregistered | `cal/py-verse1.json`, `CHK/out/checks-w01` | U1 on 23 and 18 words, UNTIL 30.06 in both |
| bad: unseen | `cal/qs-games.json` | 113 U0 rows, one at 118.15 |
| bad: whole word | `PILOT/out/s5-cal/twin.json` | W1 on TWO, THOUSAND, YEARS, AGO |
| bad: size | `V7/pass1-12-18/g4/cal-verse1.json` | G4 S1 on FEELS, 20.2 px |
| bad: border | `g4/cal-games-played.json` | G4 B1 on "Remembering what they played", 61 px |
| bad: shrinking word | `g4/deliv/Pc.json` (passed) and `Pc-v11.json` (flagged) | S1 on ASKING |
| bad: old files | `PILOT/out/r3-checks` plus a runner that exits 1 | RED (gives GREEN today) |
| bad: missing step | any folder with one JSON removed | RED, `notRun` filled |
| good | `PILOT/out/e3-final/twin.json` | no gate rows besides 11 ruled U0 |
| card gate, registers, lock | the RAN cases in sections 3 and 7, on a `CR_DATA` copy | each bypass refused, each search answers |

These sit in ignored or unversioned folders. Copy them, compressed, into the engine repo as `tests/fixtures` (the six calibration files are 18 MB before compression).

This tests the rules only. `twin.ts`, `g4.ts` and `check.ts` need a browser. Three calibration trees at fixed commits exist (`pa-cal-py`, `-qs`, `-v`), so a job on green could replay one short window on each.

House precedent: the vault's name guard runs a self-test before every autocommit (`C:/Users/jep/hq/vault-autocommit.sh:20-27`). Copy that pattern.

## 3. Holes: how bad work passes with every gate green

| # | Hole | How | Happened? | Smallest fix |
|---|---|---|---|---|
| H1 | **Old files become a new GREEN** | `checks.sh:9-12` continues after a crash; `report.py:36-39` only asks if a file exists. I asked for 100-110 s with a runner that always fails, in a folder with old JSON: GREEN, exit 0, range 26.5-32.683 (RAN) | no case found | delete the JSON files first; stop on any failed step; compare asked and covered range |
| H2 | **The report names no commit** | all 24 reports on disk hold only status, range, gate, triage, notRun, gateChecks | yes: E's round 1 GREEN mixes pieces rendered before and after `92a30b0`. E disclosed it (`report-E.md:46`) | write commit, dirty flag, env hash and gate-file hash; `cr.py` compares with the tree |
| H3 | **GREEN under old rules** | no gate version recorded | yes: `PILOT/out/int-v1` was GREEN on 12-21 16:43. Today's rules give RED, 4 W1 rows (RAN). The census found that fault | re-judge saved probes when gate files change (seconds, no render) |
| H4 | **Work reaches Idi around the card gate** | the gate sits in `card move` (`cr.py:145`). Review pages are static files that post to `/api/note`. The film join reads no report | yes: 0 of 48 cards carry a report; `cards.json` last changed 12-19 18:49; p47 and the verse 1 pages went out after that | page builder and join refuse a clip without a fresh GREEN report beside it |
| H5 | **Four ways past `card move`** | all accepted on a copy (RAN): `card add --col eyes`; a film card with no range; an older GREEN from another branch; a hand-typed JSON with status and range | not on live data | refuse `eyes` and `done` in `add`; require a range; require the H2 stamp |
| H6 | **The lock is per tree and can be stolen** | path sits in each tree. After 70 min a waiter removes it (`lock.sh:11`). The first owner's exit then removes the second owner's lock (`lock.sh:15`) (RAN with sleeps) | theft: none found. Stale locks removed by hand: 3 (SCAN). One engine browser script ran with no lock, 12-19 (SCAN) | one absolute path; release only my own; touch it every minute |
| H7 | **Checked range narrower than the change** | nothing compares the range with the diff | yes: the pilot changed `_v7o-film.ts` (opening) and shared `engine/type.ts`. Checked so far: 8.9-32.683. Handoff step 3 names the first file and omits the second. By reading, `type.ts` adds fonts and a probe hook: low risk, medium confidence | blast radius on each delivery; report lists files changed against main |
| H8 | **Uncommitted code in the film tree** | nothing refuses a dirty tree | yes: chorus 2's camera change, rendered 12-13 19:51 as `S3v6s-seg-8790.mp4`, absent from p47's patch list, never committed | renders and joins refuse a dirty tree |
| H9 | **An allowance covers a neighbour** | a row without `what` matches any string in its window (`report.py:27`) | yes: the row for THE (15.4-16.0) also passed "There is grandeur in this view of life", 84.7 px past its panel at 15.816 (`int-v1/g4.json`). Whether it looks wrong is open | make `what` required |
| H10 | **Words the gate skips in silence** | three cases below | yes, in the final GREEN | print a "not judged" list; a sung word on it blocks |
| H11 | **Code reshaped until the logger is quiet** | text turned into cached pictures leaves G4's sight | yes, twice, both disclosed: commit `27f5b9c` and `report-C.md:30-31`. The twin still sees that text | fix the logger; list text G4 lost between two reports |
| H12 | **Checks GREEN leaves out** | flash, beat sync, edge, overlap, stillness and clarity are outside `checks.sh` | yes: I found no flash or beat-sync run in the verse 1 pilot's briefs or reports. U125's one-frame wipe is a full-page change, so flash matters there | run `flash.py` on the delivered clip, plus an audio hash |
| H13 | **861 triage rows, no reader** | the final verse 1 report holds 861; `report.py:75` prints 400 with no notice; the census prompts never mention them | yes | say how many are hidden; hand the top 20 to the census after its blind pass |
| H14 | **The light fails open** | an empty process list reads as green; only `XCom2.exe` is known (`server.py:79`) (both RAN). `render.ts`, `g4.ts` and `check.ts` never re-read the light mid-run; twin does | no case found | keep the last answer on failure; list Idi's games; re-check inside the scripts |
| H15 | **Status files go stale** | each is written by hand | yes, table below | one `deliver` command writes them all |

**H10 in numbers** (`PILOT/out/e3-final`, 84 sung words, GREEN):

1. Twelve words, UNTIL to TONIGHT, touch the end of the window, so E1 and L1 skip them (`checks.py:135,190,199`). The line ends at 32.74 and the window at 32.683. The next census window starts at 32.70. No window judges that exit. Fix: run 0.5 s past both ends.
2. Twenty-four words lose their twin size reading, because the lyric file spells them without a tall letter (`checks.py:153`). The screen often shows capitals. Film-wide: 309 of 773 words. G4 S1 may cover them from the box the scene declares (medium).
3. A sung word on screen 3 to 5 frames gets no size, contrast or short flag (`checks.py:143,200`). None in this window.

### The three final verse 1 GREENs were stitched by the builder

`twin.json` in `e-final`, `e2-final` and `e3-final` was merged from 8 to 10 pieces by a script in an ignored folder (`PILOT/out/e-final/merge.py`). It checks no gaps and no commits. The builder disclosed it (`report-E.md:9,46,66,83`). Cause: twin alone takes 16 min and a foreground command may run 10. The checking tool should do the splitting.

### Allowlists: small, and growing by the lead's hand only

| File | Rows | Rows quoting Idi | Effect |
|---|---|---|---|
| `gate-allowed.json` | 2 | 2 | loosens G4 S1 and B1 |
| `page-turns.json` | 3 | 1; the others say "same approval" or paraphrase | loosens E1 |
| `twin-blind.json` | 1 | 0, a measurement | moves 11 U0 rows to triage |
| `sequential.json` | 5 | 5 | tightens: turns W1 and Y2 on |
| `flips-`, `offgrid-`, `overlaps-allowed.json` | 0 | none | none |

Six loosening rows since 12-20. Nothing stops a builder from adding one, because the files sit in each builder's tree. All commits carry the author name `jep`, so git cannot tell lead from builder. Fix: read allowlists from the lead's branch, and print each row that fired.

### Section times: several sources that disagree

| Source | Verse 1 end | Film end |
|---|---|---|
| `CR/registers.py:23-27` | 32.7 | 292 |
| `CR/data/film.json` | not compared | 292, film p46 |
| pilot window, briefs, reports | 32.683 | none |
| `data/sequential.json` | 32.69 | none |
| `v6-class.ts:66` and the film env | 32.745 | none |
| the joined film p47 | by frame number | **300** |

Effects: `cr.py reg window 292 300` returns 0 rules, film-wide ones included (RAN). The verse 1 GREEN cannot close its card (RAN).

Word times have two files as well. `lyrics.json` and `lyrics-v7.json` differ by more than 20 ms on 234 of 773 words, up to 0.82 s. A run without `VITE_PA_V7=1` reads the old one (`engine/lyrics.ts:42-43`). Fix: one `sections.json` in the engine, read by all, and one lyric file.

### Status on the live board today

| File | Says | Truth |
|---|---|---|
| `banner.json` (12-20 02:37) | p47 is ready to watch | verse 1 closed 12-22 |
| `cards.json` (12-19 18:49) | 26 film cards in checking, 8 in building | p47 shipped 12-20 |
| `film.json` | p46, 292 s, nothing accepted | p47, 300 s, verse 1 done |
| `inbox.jsonl` | 188 unread of 188 | read by hand, never marked |
| `intake.json` | last entry 12-18 15:14 | 57 later notes and taps never entered |
| `light.json` | set 12-19 15:09 | `light-log.jsonl` is missing though the API writes it, so the file was probably edited directly (medium) |

## 4. Branch and file hygiene

| Tree | Branch, tip | Against main | Dirty | `out/` |
|---|---|---|---|---|
| `pay-attention` | main `1fb3f33` 12-20 | base | **1 file** | **125.8 GB** |
| `pa-pilot-int` | `pilot-v1e` `185babf` | 38 ahead | clean | 0.32 GB |
| no tree | `pilot-v1-int` `f4a2c33` | 34 ahead, inside `pilot-v1e` | | |
| `pa-pilot-v1` | `pilot-v1` `059be0d` | 23 ahead, inside `pilot-v1e` | clean | 0.02 GB |
| `pa-pilot-v1b` | `pilot-v1b` `18ad159` | 23 ahead, 9 commits outside `pilot-v1e` by hash | clean | 0.18 GB |
| `pay-attention-checks` | `checks-as-code` `f45bdc0` | 19 ahead; gate files identical to `pilot-v1e` | clean | 0.01 GB |
| `pay-attention-g4` | detached `bc4f743` | in main | clean | none |
| `pa-cal-py`, `-qs`, `-v` | detached | in main | 4 each, probe files laid over on purpose | none |
| `kc-engine` | main, 10-31 | own repo | clean | 0.57 GB |
| `control-room` | own repo | | 7 changed, 7 untracked | |

No branch is behind main. The gate code is on no main yet. After the merge, `pay-attention-checks`, `pa-pilot-v1` and `pay-attention-g4` hold nothing extra in git. Before removing `pa-pilot-v1b`, confirm its 9 commits came over as cherry-picks (likely, medium). List ignored files first in every tree.

**Backup risk. High.**

1. `pay-attention`, `kc-engine`, `knowledge-cutoff-public` and `control-room` have no remote. I found no bundle at either drive root.
2. D: is one 1 TB hard disk (WD10EZEX). C: is a separate Samsung SSD with 115 GB free.
3. `pa-video` is in no repo: 72 GB, 471 MB of it text. It holds `run.sh` (`checks.sh` needs it), `canonical-env.txt`, the join script, patch lists, calibrations, briefs and censuses.
4. Idi's own words sit untracked in `CR/data`, among them `inbox.jsonl`, `notes.jsonl`, `intake.json`, `concerns.json` and `predict-taps.json`.
5. The join reads one base clip from `pay-attention/out/` (`v7-S3b-S3C-seg-1.mp4`), a folder git ignores and a cleanup would target.

The three repos pack to about 80 MB. A nightly task can bundle them and copy the text files in under 1 GB.

**Space.** D: had 78.9 GB free against a warning floor of 50. The janitor's deletion classes (`janitor.py:103-133`) cover neither `pay-attention/out` nor `v7/pass1` (54 clips). It last applied on 12-16.

**Outside AIMV: the vault's nightly tag has failed since 11-28.** The last tag is `snapshot-2026-11-27`. The full-history name scan runs first in the same job and took about 9.7 min that night. The task limit is 10 min, and Windows reports "terminated". So the scan and the tag have both been off, with no alert. High on the facts, medium-high on the cause. Fix: raise the limit and tag before scanning.

## 5. Automation gaps

Counts are SCAN, 12-15 to 12-22, all agents.

| Done by hand | Count | One command |
|---|---|---|
| Strips and contact sheets | 232, by 41 agents | `pa look CLIP T...`, labelled in song time |
| Single stills with ffmpeg | 117, by 23 agents | same |
| Clip cuts with ffmpeg | 90 | `pa clip TREE FROM TO --use census` |
| Twin in pieces, then merged | 60 runs, 9 merges | `checks.sh` splits and resumes |
| Census prompt refilled per round | `e`, `e2`, `e3` have equal size and differ in names and commit | `pa census COMMIT FROM TO`: clip, rules, prompt |
| Frame diff against the previous build | ad hoc in builder P's and others' reports; `blast_radius.py` never used on a fix | part of delivery |
| Rulings typed into `rulings.json` | 52 commands touch it; U123-U128 broke the format, U125-U128 copied U124's tags | `cr.py reg add --quote --range` with a format check |
| Review-page JSON | 22 commands | `cr.py page build`, refuses clips without GREEN |
| Cherry-picks between builder branches | 10 | `pa integrate`: picks, then checks |
| Banner, card moves | 25 and 16; both files stale since 12-20 | `pa deliver`: segment, stamp, patch row, card, banner |
| Handoffs | 5 since 12-17, 55 to 92 lines each | generator for branches, dirty files, reports, open cards; the lead adds judgment |
| Reading `notes` and `inbox` files raw | 27 | `cr.py inbox` that marks and files each tap |
| Light and gate polling | 369 | wait-for-green built into the runner |

## 6. Hook points

**One Claude hook is configured.** `PreToolUse` on `Edit|Write|MultiEdit|NotebookEdit|Bash` runs `vault-write-guard.py` (user settings file). It protects vault folders. The vault's local settings hold permissions and no hooks. The AIMV repos have only git's sample hooks. The vault has the name-guard git hook. The 12-16 plan asked for process rules as hooks (A8) and a lock heartbeat (A10). Neither exists.

Two faults in that hook:

1. Its matcher leaves out the PowerShell tool, so a PowerShell write never reaches it. High (READ, not tried).
2. It matches words anywhere in a command. It refused four read-only commands of mine (`2>/dev/null` counts as a write) and the first save of this report, because the text named a protected settings file. I saved with the Write tool, which it checks by target path.

| Fix | Belongs in | Reason |
|---|---|---|
| Old-file cleanup, commit stamp, split and resume, "not judged" list | the script | holds for every caller, Codex included |
| Lock path, owner, heartbeat, light | the script | same |
| Fixture run when gate code or an allowlist changes | git `pre-commit` in the engine | catches every author, 71 s |
| Allowlist row without `what`, quote or measurement, date | same `pre-commit` | format check |
| Main moves only with a GREEN stamp for its tip | a `pa ship` script, backed by git's `reference-transaction` hook | a fast-forward skips `pre-commit`. Medium: test first |
| Refuse raw `bun scripts/render.ts`, `rm` on the lock, `timeout` around the lock | Claude `PreToolUse`, Bash and PowerShell | stops the act and states the right command |
| Rulings for the window handed to a builder | Claude `SubagentStart` | briefs stop repeating rules |
| Builder ends with no report, a dirty tree or a held lock | Claude `SubagentStop` | checks the receipt |
| Light, lock, dirty trees, unread taps | Claude `SessionStart` | the lead starts from facts |
| Backup, re-judge after a rule change | Windows task | needs no session |

Hook event names come from the 12-16 research and general knowledge. Test each here first. Medium.

## 7. Bugs (nothing was fixed)

| # | File and line | Cause | One-line fix |
|---|---|---|---|
| B1 | `CR/registers.py:126` | `tags` is a **list** in U123-U128, typed by hand; the join expects text. The handoff blames a null field; there is none. Every search reads every entry, so all fail, and `intake add` fails with them | line 79: join `tags` when it is a list, then rebuild the index |
| B2 | `CHK/checks.sh:9-12` | failed steps ignored (only exit 3 on the first counts); old JSON kept | `rm -f` at the top, exit 2 on any failed step |
| B3 | `CHK/app/scripts/report.py:67` | range comes from twin alone when present | RED if twin, G4 and sync ranges differ |
| B4 | `CR/cr.py:109` | `--col` accepts `eyes` and `done` | allow `queue` and `building` only |
| B5 | `CR/cr.py:145` | no range means no gate | refuse a film card without a range |
| B6 | `lock.sh:15`, same trap in `kc.sh` | exit removes whoever's lock is there | remove only if `owner` starts with my process id |
| B7 | `lock.sh:9`, `kc.sh:15` | lock path per tree; the comment says machine-wide | one absolute path; `server.py:19` must follow |
| B8 | `lock.sh:11` | age counts from the start, so a long run looks dead | touch the folder while running |
| B9 | `CHK/app/scripts/checks.py:153` | tests the lyric file's spelling while the screen may show capitals | read case from the drawn text; report `capUnmeasured` |
| B10 | `checks.py:143,200` | sung words of 3 to 5 frames fall between two rules | L1 floor of 6 frames |
| B11 | `checks.py:135,190,199` | words at a window's end skip E1 and L1 with no line in the report | pad the run, list the skipped |
| B12 | `report.py:75` | prints 400 triage rows and hides the rest | add a line with the count |
| B13 | `report.py:27` | allowance without `what` matches any text | require it |
| B14 | `registers.py:27`, `film.json`, `cr.py:256` | film end fixed at 292 | read 300 from one file |
| B15 | `CR/tools/blast_radius.py` | default floor 0.985; its calibration measured 0.971 on identical code with two workers | require one worker and compare hashes |
| B16 | `CR/server.py` `jread` | unreadable JSON reads as empty: broken cards become no cards, a broken light reads green (RAN) | raise on a bad file, default only when missing |
| B17 | `CR/server.py`, `cr.py` writes | read, change, write with no lock between page and agents | a lock file per write. Medium: by reading |
| B18 | `CR/server.py` light | a failed `tasklist` looks like "no game" | keep the last answer |
| B19 | `PILOT/out/e-final/merge.py` | no gap check; keeps the first piece's frame count (197 for 1,401) | retire it once `checks.sh` resumes |
| B20 | `V7/pilot-v1/make_timing.py` | window fixed in code; allowlists read from another tree than the clips | take both as arguments |
| B21 | `vault-write-guard.py` | see section 6 | ignore `2>/dev/null` and `2>&1`; add PowerShell to the matcher |
| B22 | task "Vault nightly tag" | 10 min limit | see section 4 |

When the control room is down, `kc.sh` renders anyway and `run.sh` refuses. My pick: refuse in both.

## 8. Limits of this audit

1. No page was rendered. The browser probes were read, or judged from saved files.
2. SCAN counts match command text. "Unused" means "in no command since 12-15".
3. I judged no picture.
4. Clips carry no commit, so links between a clip and its code rest on file times.
