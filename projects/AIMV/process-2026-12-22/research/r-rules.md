---
type: reference
created: 2026-12-22
author: jep
project: AIMV
---

# Rule enforcement audit: "Pay Attention"

**Verdict: 208 of 1,296 past faults (16 %) sit under a rule that a machine fully gates. The gate itself exists only on side branches, and the film tree has none of it.**

Data: `r-rules.csv` beside this file, 96 rules (63 film, 33 process). Nothing was rendered. Prototypes ran on probe files already on disk.

**Path key.** `checks.py`, `g4.ts`, `check.ts`, `report.py`, `checks-gate.json` = `D:/work/aimv-lab/pay-attention-checks/app/scripts/`. `checks.sh`, `CHECKS.md`, `lock.sh` = that tree's root. `cr.py`, `registers.py` = `D:/work/aimv-lab/control-room/`. `fault-classes.csv` = `D:/work/aimv-lab/pa-video/scratch/lead/v7/regroup-12-20/`. Censuses = `.../v7/pilot-v1/census/`. Stored probe runs = `D:/work/aimv-lab/pa-pilot-int/out/`. Bible = `D:/work/vault/projects/AIMV/kit/v7/bible-2026-12-02.md`.

**Words used.** Gate = a red result blocks delivery. Triage = the machine lists it, nobody is stopped. Census = a blind agent that looks at every frame. Stop row = a fault the census says must be fixed before he sees it.

## 1. Five findings

1. **The film tree has no checks.** `pay-attention` main (1fb3f33) holds no `checks.sh`, no `twin.ts`, no `checks.py`. They arrive when main moves to `pilot-v1e`. Confidence: high, listed on disk.
2. **Nobody reads the triage list.** `CHECKS.md:37` sends it to the blind census first. The census prompt (`census-prompt-v1-e.md:33`) forbids opening that folder. Each verse 1 run leaves about 860 rows unread. Those rules cover 390 past faults (30 %). Confidence: high.
3. **Rule search is broken.** `cr.py reg find` crashes on every query. The six newest rulings (U123 to U128) store `tags` as a list, and `registers.py:127` joins it as text. I ran it: `TypeError`. The fix is one line. Confidence: high.
4. **One beat receives 102 rules as text.** `cr.py reg window 14.4 15.4` prints 11 local rules and 91 film-wide ones. No step asks which check, still or person holds each rule. S5 was lost that way on 12-21. Confidence: high on the count, medium on the cause.
5. **A stop row passed the gate by 3 milliseconds, twice.** AGO left the screen at 15.3833 s. The early-exit limit was 15.3800 s, because `checks.py:195` allows 0.1 s of slack. Builds 2979814 and 185babf were both GREEN. Confidence: high.

## 2. Counts per enforcement class

| Class | Film rules | Process rules | Past faults under it | Share |
|---|---|---|---|---|
| GATE, full | 4 | 3 | 208 | 16.0 % |
| GATE, partial | 4 | 0 | 213 | 16.4 % |
| TRIAGE | 8 | 0 | 390 | 30.1 % |
| SCRIPT | 0 | 10 | 0 | 0 % |
| HOOK | 0 | 1 | 0 | 0 % |
| BRIEF-TEXT | 35 | 3 | 467 | 36.0 % |
| MEMORY-ONLY | 7 | 15 | 14 | 1.1 % |
| NOTHING | 5 | 1 | 4 | 0.3 % |

- Weight = rows in `fault-classes.csv`: 37 censuses, 1,296 rows, 366 stop rows. Each fault family maps to one rule, so nothing counts twice. Five big families were split by word search. Confidence on the splits: medium.
- "Under a gated rule" is an upper bound for "caught". In calibration the gate fired on 3 of 25 known stop rows, plus 2 through missing coverage (`CALIBRATION.md`).
- **Partial gates.** Word readable early and letter by letter: 5 beats, 12.1 s of a 300 s film (`data/sequential.json`). Text inside its panel: fires above 2 px of overflow, while lesson 12 asks for 12 px clear (`g4.ts:310`). Gag size: flat strings of 2+ words only.
- **Text-only or unenforced rules: 66 of 96.** 26 of them convert cheaply. Those 26 carry 259 past faults.
- **Hooks.** The one hook on this machine guards vault folders. No hook carries a video rule. It also never sees PowerShell commands.

## 3. The 15 best checks to add

Score = past breaks x ease. Ease 3 = reads data already stored, no render. Ease 2 = code exists or needs one more logged field, plus one validation render. Ease 1 = new engine log.

| # | Check | Rules | Breaks x ease | Pass when |
|---|---|---|---|---|
| 1 | Text clear of its panel edge | lesson 12, c1-N4, c1-N21 | 109 x 2 = 218 | gap is 12 px or more at rest |
| 2 | Nothing covers a sung word | c1-N20, c2-N27 | 100 x 2 = 200 | under 10 % of its ink is crossed for 3 frames |
| 3 | Sung word clear of the frame edge | census item crop | 81 x 2 = 162 | 0 frames at rest with ink on the edge |
| 4 | Sung word speed | mistakes.json, p47 note 36 | 48 x 3 = 144 | never over 100 px a frame for 2 frames in a row |
| 5 | Text fades out in place | U53, craft note 12-05 | 42 x 3 = 126 | no still text loses 40 % contrast in 3+ steps |
| 6 | Colour outside the cyan band | U95, U96, U108 | 62 x 2 = 124 | 0 % of pixels with saturation over 0.35 outside cyan |
| 7 | HUD and meter clearance | bible:41 | 61 x 2 = 122 | 12 px from any other box |
| 8 | Word readable before it is sung, whole film | U92 | 35 x 3 = 105 | first ink at most 2 frames before the onset |
| 9 | Gag reading time | lesson 14, c2-N12 | 51 x 2 = 102 | full string up 0.25 s a word + 0.5 s |
| 10 | Rule coverage lint | S1-S62, U118 | 33 x 3 = 99 | every rule id in a window names a check, a still or "none" |
| 11 | String lint | bible:75, craft 4, U83 | 26 x 3 = 78 | HUD counts add up, no repeated word, no split word without a hyphen |
| 12 | Landing hold | U125, census item holds | 24 x 3 = 72 | last word stands whole 12 frames or more |
| 13 | Flips and naked cuts block | U112, craft 2, lesson 15 | 23 x 2 = 46 | 0 unlisted luma jumps of 60+, 0 unlisted cuts |
| 14 | Accepted window lock | lesson 17, U128 | 22 x 2 = 44 | still hashes unchanged outside the ruled change |
| 15 | Pen and typing pace | U102, S5, S7, S8 | 12 x 3 = 36 | 1 frame or more per letter, words of 4+ letters |

Details, by number. "Tested" means I ran a prototype on stored probe data today.

1. **Panel edge.** Input: `g4.json`. It stores that a panel exists and drops the rectangle, so one field is missing. Bad: 31.2 to 32.68 at 2979814 (3 px under kid_14). Good: 28.0 to 28.6 at 185babf (14 to 21 px, census 4). False positives: medium; the message pile needs a U124 allow row. Files: `g4.ts`, one allowlist.
2. **Sung word covered.** Input: `twin.json` boxes and ink groups, already logged; `check.ts:348` holds an unused version. Bad: 19.17 to 19.42 at 2979814 (INK chopped). Good: 28.0 to 28.6 at 185babf. False positives: high. Tested: a quick version flagged 17 and 18 pairs on two builds, mostly harmless passes. The falling INK also carries no lyric box at 19.3, so big unregistered text must count too. Files: `checks.py`, `checks-gate.json`, allowlist.
3. **Crop.** Input: `twin.json`, logged; check X1 exists. Bad: 52.63 (ON MY, 8 px from the top, census Pb). Good: 28.08 to 32.67 at 185babf. False positives: high until validated; blind precision was 2 of 6 and the rest filter came later. Files: `checks-gate.json` after one run.
4. **Speed.** Input: `twin.json` boxes, logged. Tested. Bad: 19.67 to 19.78 at 92a30b0 (up to 308 px a frame) and 19.83 at 185babf (147 px). Good: 9.38 to 18.80 (80 px at most). It also flags NOW at 24.75 (478 px), a whip that two censuses listed. False positives: low, 0 others in 23 s. Files: `checks.py`, allowlist for ruled whips.
5. **Fade.** Input: `twin.json` ink contrast, logged. Tested. It flags the six carved lock pieces at 27.80 to 27.88 in all four builds and nothing else among 168 to 189 tracked texts per build. Good: p47, 9.33 to 27.74 (0 of 131). He kept that fade (R2, U128), so it needs an allow row. False positives: low for text. Fading objects stay unseen. Files: `checks.py`, allowlist.
6. **Colour.** Input: rendered frames; the twin probe already holds them and stores no colour figure. Bad: magenta in the loot box (census Ql). Good: verse 1 at 185babf, 94 frames with 0 stray pixels (census 4). **Blocked** until he rules on brand colours (p47 note 15) and the gold star (I-012). Files: `twin.ts`, `checks.py`, palette list.
7. **HUD.** Input: HUD strings and boxes in `g4.json`, logged. Bad: 15.83 to 16.35 at a848414 (eye ring on SHEET 5/5). Good: 25.0 to 27.7 (no HUD row in four censuses). False positives: medium. Props such as the phone edge need a registered box. Files: `g4.ts` or `checks.py`, plus props per beat.
8. **Early word.** Input: `twin.json`, logged; check Y2 exists for 5 beats. Tested. Bad: 95.43 in the fact section (THEY ASK YOU BACK, 14 frames early, census Qm). Good: 24.72 to 27.74 at 185babf (0 early). INK shows 9 frames early by his S6 design. U60, S6, S8 and U124 need allow rows. False positives: medium. Files: `checks.py`, allowlist.
9. **Gag time.** Input: `g4.json`, logged. Bad: 176.76 (BLINK, 2 frames) and 13.83 to 14.53 (STEPHANUS, 0.70 s whole). Good: BUSICOM caption, 21.8 to 24.8. False positives: high. The present test flags 63 of 212 strings and misses STEPHANUS, because typing time counts as reading time. A gag flag in the scene code fixes both. Files: `g4.ts`, scene strings.
10. **Coverage lint.** Input: register `index.json` and `sequential.json`. Bad: 12-21, S5 says "typing one black letter at a time" and had no row. Good: S7 and S8. Needs a time window per beat: S5 to S8 all carry 9.33 to 32.7 today. False positives: none, it asks a question. Files: `cr.py`, one map file.
11. **Strings.** Input: `g4.json` text, logged. Bad: SHEET 5/5 twice at a848414; "photosynthe / sis" at 28.0. Good: SHEET 1/6 to 6/6 at 185babf (checked). False positives: low. Dot matrix and 3D text stay unseen. Files: one new script.
12. **Landing.** Input: `twin.json`, logged. Tested at 12 frames. Bad: AGO 6, 1 and 1 frames in the last three builds; POCKET 8 by box width, 2 by the census; IT 7. Good: DEAD and READ, 14 frames each; all five lines of p47 pass. False positives: low. Drop the 0.1 s slack in the early-exit gate at the same time. Files: `checks.py`, `checks-gate.json`.
13. **Flips and cuts.** Input: `twin.json` luma, logged; F1 and F2 exist. Bad: 16.033 at 92a30b0 (luma 167 to 66, unread in triage); 141.45 to 141.55 in p46. Good: 185babf (0 rows); 34.267 is an accepted whip (L14). False positives: medium. Files: `checks-gate.json`, `flips-allowed.json`.
14. **Accepted lock.** Input: stills by film time, which match pixel for pixel between runs (0 px over 60 frames). Bad: the floating hand back at 97.0 to 100.1 (c1-N18). Good: two runs of 185babf. Video files differ between identical runs, so `blast_radius.py` with its 0.985 floor would alarm on nothing (measured noise: 0.971). False positives: low with stills. Files: one new script, `cr.py accept`.
15. **Pace.** Input: `twin.json`, logged. Tested. Bad: FEARED at 92a30b0 (0.5 frames a letter), WROTE at 2979814 (0.4). Good: 185babf (1.5 and 1.6). It misses one fast stroke inside a slow word (SOCRATES). False positives: low. Files: `checks.py`, `sequential.json`.

**Below the line, by score:** dark share per section (28), still camera 2 s (22, written in `check.ts:370` and skipped), one-space lock log (17). I would still build the lock log fourth. 9 of its 13 screen-lock rows were stop rows, seven censuses missed it, and it returned in p47 notes 19, 27 and 28. Confidence: medium.

**Six small process fixes, no render needed:**

1. `registers.py:127`: accept a list in `tags`.
2. `cr.py card move` and the review page builder both demand a GREEN report path. Today 0 of 48 cards carry one, and the pilot reached him through `timing-v1.html`, which nothing gates.
3. `checks.sh` adds the try to the card. Tries read 0 on all 48 cards after 9 verse 1 census rounds, so the cap never fired.
4. `lock.sh` stores the process id and frees a dead lock at once. Today it waits 70 minutes (`lock.sh:11`).
5. `cr.py watch` runs ffprobe: height 1080 or more, one audio stream.
6. A report turns GREEN only when each triage row has a verdict. Cut the list first: 860 rows for 23 s is too many for any reader.

## 4. Verse 1 pilot: what the gate could have caught

Four blind censuses, 88 fault rows, 12 stop rows. All four builds were GREEN when judged, so **the gate as it ran caught 0 of 88.**

| | Existing gate, with the S5 row added 12-21 | Top 15 | Neither |
|---|---|---|---|
| Stop rows (12) | 1 | 7 | 4 |
| All faults (88) | 4 | 34 | 50 |

- Proof level for the 34: 19 shown on stored data, 15 by design only. For the 7 stop rows: 6 shown, 1 by design (INK chopped at 19.30).
- Of the 50 in "neither", 18 were settled by his taps or rulings. 32 are real misses.
- Rows repeat across builds. The same lock fade counts four times.

Stars mark stop rows.

| Census | Build | Faults / stops | Existing gate | Top 15 | Neither, real | Neither, settled by him |
|---|---|---|---|---|---|---|
| 1 | a848414 | 23 / 2 | F1* F2 F3 F4 | F9 F10 F12 F15 F16 F18 F21 F22 F23 | F6 F8 F11 F13 F14 F17 F19 F20 | F5* F7 |
| 2 | 92a30b0 | 20 / 3 | none | 2* 3* 4 5 11 13 17 | 1* 6 8 9 10 12 18 | 7 14 15 16 19 20 |
| 3 | 2979814 | 24 / 4 | none | 1* 2* 4* 6 7 14 20 21 23 24 | 3* 8 10 11 12 13 16 17 22 | 5 9 15 18 19 |
| 4 | 185babf | 21 / 3 | none | 1* 3* 4 11 12 14 17 20 | 2* 5 8 10 13 18 19 21 | 6 7 9 15 16 |

**What the 12 stop rows were:**

1. The page deletion at 15.4 s: 4 rows. Census 1 flagged the one-frame wipe. The builder made it a backspace. The backspace then cost three more stop rows. On 12-22 he ruled the one-frame wipe right (U125). One question to him after census 1 could have prevented those three rows. No check replaces that question.
2. Old PaLM numbers under the new lyric: 2 rows, plus 2 lighter ones. He ruled on it on 12-22 (U126). A check needs the 3D display to log its rows.
3. The lock fade at 27.8: 2 rows. He had already kept it on 12-21 (R2). The censuses had no list of accepted things.
4. INK jumping and INK chopped at 19.2 to 19.8: 2 rows. Checks 2 and 4.
5. TWO THOUSAND YEARS AGO arriving whole: 1 row. The gate has it now.
6. The Greek line drawn twice at 9.33: 1 row. Neither. It is a seam between two scene files.

So 6 of 12 stop rows came from rows 1 and 3, where the missing piece was his answer or a list of his answers. Confidence: high on the count, medium on what one question would have prevented.

## 5. Contradictions and rot

**Rules that conflict**

1. **Cuts.** Bible line 27 allows cuts on downbeats. Line 31 bans a cut that hides a seam. U112 (12-07) asks for very few cuts, each masked. Craft rule 2 also still allows downbeat cuts. Every builder and census reads the bible. Fix: change lines 27 and 31.
2. **S5 against U125.** S5 says the cursor deletes the text. U125 says select all, one wipe. `reg window` prints both as standing with no mark on S5.
3. **S6 and S7 against U128.** Verse 1 is accepted whole. Censuses still raise the teal HE FEARED (S6) and the POCKET line break (S7). Fix: a list of accepted deviations in the census prompt.
4. **Two frames.** S48 hopes two frames is enough for BLINK. His 12-18 note says it is not enough. S48 still stands unmarked.
5. **Early words.** U92 bans a readable word before it is sung. S6, S8, U60 and U124 ask for exactly that in named beats. Check 8 needs those beats as allow rows.
6. **Colour.** L7 makes logos monochrome and U96 allows one hue. His p47 note 15 asks for brand colours. I-012 wants a gold star.
7. **Gag size.** L2 bans unsung text from 12 to 27 px. The accepted phones carry 12 to 14 px (U124, U128).
8. **Fades.** U53 rejects fade-outs, and its register status is "unclear". L21 ruled a 0.1 s fade in, and R2 kept the lock fade.
9. **U61 is a gate on an "unclear" ruling.** The register says the wording came from jep. His verse 1 taps then accepted three page turns that break it.
10. **Punctuation.** U83 and the song text keep it. p47 note 8 asks to drop a period.
11. **Who reads triage.** `CHECKS.md:37` against the census prompt, line 33.

**Written, called by nothing**

1. `check.ts` box checks: text-safe margin, overlap, still camera, type scale, off-grid. `checks.sh` passes `--sync-only`, which skips them.
2. `lifecycle.ts`, `clarity.ts`, `flips.ts`, `detail.ts`, `p-locklog.ts`, `q-locklog.ts`, `shutter-audit.ts`, `tools/camflow.py`, `refcheck.sh`.
3. `gates-full.sh` and `inventory.ts`: hard-coded to 194.1 s, the length of the last song. `check.ts:143` still carries its tempo.
4. `cr.py card try`, `cr.py accept`, `cr.py mistake`. `mistakes.json` has not changed since 12-16. All six classes still say "rule in a brief".
5. `blast_radius.py`: used once.
6. Intake: 58 of 60 notes still read open. Nothing closes them.
7. `look.html:70` still saves notes on Enter only, after the 12-20 fix to the two newer pages.

Confidence for this list: high. I searched the callers in `checks.sh`, `CHECKS.md`, `cr.py` and the tools folder. An agent may still run some by hand.

## 6. What machines cannot hold

14 rules are taste. Numbers fail there: on 11-30 the judges caught 4 of 31 of his defects (`aimv-pass-bar-invalid.md`). 14 of his 38 p47 notes were design with no measurable part.

| Taste rule | Ids | Cheapest human instrument |
|---|---|---|
| Real objects, no placeholders | lesson 16, I-060 | look gate: one still per prop, a tap, before animation |
| Depth and 2.5D | U21, U68, U97, U107 | the same look gate |
| Words dance, no document layout | U13, U42, U43 | tap on a 3-frame skeleton of the beat |
| Repeats evolve | U14, U35, U76 | comparison: the three choruses side by side |
| One project, one style | U17, U69, U108, U114 | contact sheet of 40 stills, tap the odd ones out |
| Level of the anchor sections | U70, U71, U72, U88 | comparison: new beat beside the arcade or train beat |
| A borrowed effect becomes ours | U20, U24, U36, U90 | comparison with the source clip |
| Floor and median quality | U9, U18 | his eye on the 5 weakest frames a blind agent picks |
| Gags decode, highlights mean something | craft 6, 7, 8 | a fresh agent says what the frame means; he taps right or wrong |
| Camera as a character | U37, S64 | tap on a low-resolution camera preview |
| Clean render, one grade | bible:22, S64 | the contact sheet above |
| A growing number is a weak visual | U23 | plan review, no frame needed |
| Sound choices | idi-picks-by-ear | two audio buttons |
| Budgets are information only | U123 | none; it guides jep's wording |

At his measured 1.7 minutes a card with clips, one look card and one comparison card per beat cost him about 3.4 minutes. A still-only card should cost less; nobody has timed one.

## 7. Limits of this audit

- Rules were merged by hand. The 58 per-beat specs count as one row.
- Left out as one-time decisions: R1, R3 to R21, R23 to R27, U2, U5, U7, U10, U19, U30, U38, U46, U47, U51, U79, U94, U98, U100, U105, U116, U119, U120. Also left out: U41, U73, U78 (scene choices) and 11 rulings the register marks unclear (U6, U16, U32, U34, U39, U58, U77, U84, U109, R33, R35).
- Break counts come from agents' census rows. They over-count repeats across builds and under-count faults that nobody saw.
- Prototype numbers cover verse 1 only, 9.33 to 32.68 s. Every threshold above needs one run on another section before it blocks anything.
- `discarded.json` and builder lessons 1 to 11 were not read in full.
