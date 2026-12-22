---
type: reference
created: 2026-12-22
author: jep
project: AIMV
---

# Web research: new gates, tests of the gates, and process changes

Scope: outside sources from 12-22, read against `CHECKS.md`, `checks-as-code-2026-12-20.md`, the 12-16 research and the regroup files. Ideas already in those files are left out.

Tags: [H] high, [M] medium, [L] low confidence. **Measured** = the source tested it. **Practitioner** = someone's own report. **Vendor** = a seller's claim. "Snippet" = known from a search summary, page not opened. Effort: S = one small script or rule, M = several scripts plus a calibration run, L = a rebuild.

## Verdict

1. **The gate has a hole today.** `cr.py` lets a film card through on any `report.json` that says GREEN and covers the range. The file holds six fields and none names the commit. A GREEN from an old build passes. Read in the code and in the newest report (12-22 00:52) [H].
2. **Most late census rounds measured noise.** After round 3, three of the four long windows show no detectable change in stop rows. That is 17 of the 37 censuses (my calculation, section 2) [M].
3. **AI judges cannot hear late sound.** In a 2026 benchmark of code-made videos, a judge named every broken picture (15 of 15 each) and none of 30 delayed soundtracks (0.5 s and 1.5 s late) [H for that judge, M for ours].
4. The best new work tests the tests: planted faults, renderer invariants, and a reader that covers the probe's blind spots.
5. One option would delete 12 of our rule IDs: lyric cards that only the engine may draw (section 4, option A).

## 1. Ranked ideas (value per effort)

| # | Idea | Fault class or waste | Effort | Evidence |
|---|---|---|---|---|
| 1 | Bind every report to its build | stale or wrong GREEN | S | measured (agents claim checks that fail), plus our code |
| 2 | Stop rule from counting noise | endless census rounds | S | our counts, one live experiment |
| 3 | Standing planted-fault suite, for scripts and judges | checks that silently stop working; judge misses | M | measured, strong |
| 4 | Renderer invariants | one-frame blinks, "looks different in the film" | S | measured on GPU compilers, plus our 12-16 test |
| 5 | Ruling-to-check map with fixed yes/no questions | told-before faults | S | measured, plus our own case |
| 6 | Approved-pixels ledger | fix A breaks B, approved work lost | S to M | practitioner (Chromium) |
| 7 | Text reader (OCR) for the twin probe's blind spots | lyrics no check sees | M | tool verified, transfer untested |
| 8 | Measure once, judge many times, report margins | check cost, near misses | M | measured at Facebook, transfer |

### 1. Bind every report to its build

- **What**: an attestation, meaning a result file that names the exact thing it judged.
- **On our stack**: `checks.sh` writes commit, dirty-tree flag, hash of the check scripts, hash of the allowlists, the film environment and the time. `cr.py card move` refuses when the commit differs from the build under review, or the tree was dirty.
- **Evidence**: the in-toto test-result format does this with four parts: subject (a `gitCommit` digest), result, configuration digests, list of passed tests ([SLSA blog](https://slsa.dev/blog/2023/05/in-toto-and-slsa), a specification). In VibeVideoBench, one system's final report claimed "verified" in 10 of its 14 videos that failed the delivery spec ([arXiv 2610.35864](https://arxiv.org/abs/2610.35864), measured) [H].
- **Could fail**: a commit that touches only notes voids a good report. Fix: hash the engine source folder and the data files, plus the commit for reference.

### 2. Stop rule from counting noise

- **What**: a control band, meaning the range a count moves in by chance alone. A change inside the band proves nothing.
- **Our numbers** (from `regroup-evidence`, my calculation, simple Poisson model):

| Window | Counts from round 4 on | Change per round | Reading |
|---|---|---|---|
| class+late | 8 7 12 7 9 8 | 0 % (95 % range -15 to +18) | flat |
| fact | 8 10 7 6 8 4 | -10 % (-25 to +7) | no detectable change |
| verse 1 | 3 4 7 5 5 | +11 % (-16 to +48) | no detectable change |
| games | 11 8 8 10 5 3 | -17 % (-30 to -1) | still falling, barely |

- **The useful fact**: from a count of 8, a single later census must fall to 1 to be beyond chance at the usual 5 % level. A fall to 2 misses it (p = 0.055).
- **On our stack**: the convergence log prints the band. Three rounds inside it with no falling trend: that loop ends. Then change the method: re-check the named rows one by one, add a check, or show Idi.
- **Evidence**: a live experiment at Lucent varied reviewers, teams, and repair between two inspections. None of it significantly changed detection. Some combinations stretched the calendar time a lot ([Porter et al. 1997](https://userweb.cs.txstate.edu/~rp31/papersSQ/PorterEtAl_TSE.pdf), measured, human reviewers, one company) [H]. Repair loops flatten after 3 to 4 rounds ([arXiv 2607.05197](https://arxiv.org/abs/2607.05197), short paper, code tasks) [M].
- **Could fail**: the test is weak with few rounds, so "no detectable change" can hide a slow gain. Builds and judges both changed between rounds. Textbook limits may suit software poorly ([Jalote and Saxena 2002](https://www.cse.iitk.ac.in/users/jalote/papers/ControlLimits.pdf)).

### 3. Standing planted-fault suite

- **What**: mutation testing, meaning small known faults put in on purpose to see whether a check catches them.
- **What we have**: planted failures run once on the 11-05 scans (6 of 6), and calibration on 25 real stop rows on 12-20. Missing: a suite that reruns whenever a check changes, and planted faults inside a census.
- **On our stack, scripts**: a list of fault makers applied to a throwaway copy: word cap 54 to 50 px, onset late by 2, 4 and 8 frames, exit 8 frames early, a prop slid over a word, a word unregistered, a 1-frame blink, song shifted 100 ms. Output: a table of caught or missed per check. A check that misses its own fault maker leaves the gate.
- **On our stack, judges**: three planted faults mixed into each census clip. Recall (share of planted faults found) sits beside the count. A census that misses two of three is void.
- **Which judge may rule on what**, from the stress test in [arXiv 2610.35864](https://arxiv.org/abs/2610.35864), appendix I.1 (30 videos, one judge, 4 frames per second, measured):

| Planted defect | Named by the judge |
|---|---|
| black frames, grey box, blur, freeze, mirror, wrong song, halves swapped | 15 of 15 each |
| a silent stretch | 7 of 15 |
| sound late by 0.5 s or 1.5 s | 0 of 30, often praised as in sync |

- So sync belongs to code only. A census line saying "sync clean" carries no weight [M].
- **More evidence**: mutants matched 1,043 of 1,502 high-priority bugs at Google, 70 % ([arXiv 2103.07189](https://arxiv.org/abs/2103.07189), measured) [H]. At Meta, 277 of 571 mutant-driven tests added no line coverage, so coverage alone would have thrown them out ([arXiv 2501.12862](https://arxiv.org/abs/2501.12862), measured by the authors). Netflix trained its pixel-error detector on synthetic errors first, then needed real footage to cut false alarms ([mirror of its tech blog](https://noise.getoto.net/2025/08/12/accelerating-video-quality-control-at-netflix-with-pixel-error-detection/), practitioner).
- **Could fail**: planted faults are easier than real ones. At Google 30 % of bugs matched no mutant, and for 23 of 50 sampled ones no obvious fault maker exists. A planted fault could leak into the film, so plant only in a copy that cannot be merged.

### 4. Renderer invariants

- **What**: metamorphic testing, meaning you compare two renders that must match, so nobody needs to know the right picture.
- **On our stack**, three relations with exact pixel equality:
  1. Frame t rendered first on a fresh page equals frame t after playing the 2 s before it.
  2. One render worker equals two workers.
  3. Render 10 to 24 s and 14 to 20 s: the shared frames are equal.
- **Why now**: relation 2 is known broken. On 12-16, 119 of 120 frames differed between two default renders, against 0 of 120 with one worker. A worker-dependent blink was seen on 12-07 (card P-07). Relations 1 and 3 have no record of ever being run in the files I read [M].
- **Evidence**: this method found compiler bugs in Intel and NVIDIA GPU drivers, even with a crude picture comparison ([Donaldson and Lascu 2016](https://www.doc.ic.ac.uk/~afd/papers/2016/MET.pdf), measured, small). We have an easier case, because one worker is bit-exact.
- **Could fail**: relation 2 may break on GPU rounding and never pass. Then one worker becomes the rule for anything Idi sees.

### 5. Ruling-to-check map with fixed yes/no questions

- **What**: every ruling row says what enforces it: a check ID, a census question, or nothing.
- **On our stack**: a new field `enforced_by` in the register. A script lists rows with nothing. A ruling told twice with nothing behind it blocks the next delivery. The census prompt becomes yes/no questions for the rulings in that window, then one free slot for anything else.
- **Evidence, ours**: seven games censuses missed all 10 screen-stuck lyrics until the checklist asked (`regroup-evidence`) [H].
- **Evidence, outside**: splitting a judgement into yes/no questions raised agreement between 12 judge models by 0.45 on average ([CheckEval, arXiv 2403.18771](https://arxiv.org/abs/2403.18771), measured on text) [M]. Developers with links from requirement to code were 24 % faster and 50 % more correct (71 people, Mäder and Egyed 2015, snippet) [M].
- **Limit on checklists for people**: the 2009 surgical checklist study saw deaths fall from 1.5 % to 0.8 % ([PubMed 19144931](https://pubmed.ncbi.nlm.nih.gov/19144931/)). The 101-hospital Ontario rollout found 0.71 % to 0.65 %, p = 0.13 ([PubMed 24620866](https://pubmed.ncbi.nlm.nih.gov/24620866/)). The large effect did not replicate when a policy pushed the form.
- **Could fail**: the list grows until nobody reads it. Cap it at the rulings that touch the window.

### 6. Approved-pixels ledger

- **What**: when Idi says done, the frames themselves become the reference.
- **On our stack**: his "done" stores a hash per frame plus small stills for that range. Any later build that changes an approved frame produces a before/after pair. The lead marks it intended, with a ruling number, or sends it back. `blast_radius.py` compares with the previous render, so slow drift can pass it. This compares with the last thing he approved.
- **Evidence**: Chromium runs this at scale. Exact hashes are the default, several approved versions per test are allowed, and an approval counts only for that change until it merges ([Chromium docs](https://chromium.googlesource.com/chromium/src/+/main/docs/gpu/gpu_pixel_testing_with_gold.md), practitioner) [H on the practice].
- **Aims at**: 6 or more builder regressions and 9 p46 items lost in pass 1a.
- **Could fail**: one palette change flags thousands of frames. Group them by cause and approve in bulk. Needs one-worker renders.

### 7. Text reader for the blind spots

- **What**: OCR (software that reads letters from pixels) checks that a machine can read each sung word.
- **On our stack**: three frames per sung line, scaled to phone height, read on the CPU and compared with the lyric. It does not care how letters were drawn. So it covers what the twin probe cannot see: voxel lyrics, film strip, infinity hatching, handwriting, vine, faint text.
- **Evidence**: PaddleOCR is Apache-2.0 and runs on Intel CPUs ([repo](https://github.com/PaddlePaddle/PaddleOCR); its speed figures are vendor claims). OCR scores tell whether text can be decoded and under-punish ugly strokes ([arXiv 2603.07119](https://arxiv.org/abs/2603.07119), measured on AI images) [M]. So it answers "can it be read" and says nothing about looks.
- **Could fail**: stylised type gives false alarms, and the reader may guess a cropped word right. Start as triage. Score it on labelled windows before any trust.

### 8. Measure once, judge many times, report margins

- **What**: store each word's size, contrast, box and visibility per frame. Verdict scripts read the store.
- **On our stack**: key the store by frame hash. An unchanged frame keeps its numbers. Between p45 and p46, 91 % of frames were identical. A whole-film check costs about 7 h at the measured 87 s per song second. With reuse I estimate about 2.4 h, because one render is still needed to know what changed [L, my arithmetic].
- **Rules as time logic**: "while a word is sung, cap is at least 54 px" becomes one line. [RTAMT](https://github.com/nickovic/rtamt/) (free, offline) returns how far each rule is from failing. A word at 54.2 px then shows as a near miss before the next edit drops it under.
- **Evidence**: Facebook halved test cost and still reported over 99.9 % of faulty changes by running only selected tests ([arXiv 1810.05286](https://arxiv.org/abs/1810.05286), measured by the authors) [H there, M here].
- **Could fail**: a stale store hides a fault. Include the check version in the key, and run one full pass before 4K.

## 2. Second tier

| # | Idea | How here | Evidence | Effort | Main risk |
|---|---|---|---|---|---|
| 9 | Second judge from another model family | same frames, no shared notes, lead merges | recall rose from 33.6 % to 57.1 % with a second provider; 87 of 154 faults were found by one model only ([Zenodo preprint](https://zenodo.org/records/20519585), one team, code) [M] | M | sends frames to another provider, so Idi's call |
| 10 | Estimate faults left from overlap | two blind censuses, same build: A × B ÷ both | below 4 inspectors it underestimates; at 3 the median error is still above 27 % ([Briand et al. 1997](https://ehealthinformation.ca/web/default/files/wp-files/isern-97-22.pdf), measured) [H] | S | read as a floor only |
| 11 | Same judge, same build, five runs, once | learn whether one-off rows are real here | in code audits 134 of 158 reference faults came back in all five runs, against 22 of 161 extra ones ([Snyk](https://snyk.io/blog/snyk-vulnbench-js-1-0-llm-security-review-repeatability/), vendor, measured) [M] | S | our log suggests one-off rows can be real |
| 12 | Hidden checks | lead keeps two checks builders never see | gap between visible and hidden tests grew 28 points per tenfold code size ([arXiv 2605.21384](https://arxiv.org/abs/2605.21384)); a second study saw little gain over a judge ([arXiv 2511.21654](https://arxiv.org/abs/2511.21654)) [M] | S | feels unfair to builders, slows fixes |
| 13 | Cap on sections waiting for Idi | two at most; when full, builders do checks | over 8,000 work items: fewer open items went with shorter lead times; quality unmeasured (Sjøberg 2018, snippet) [M] | S | idle builders |
| 14 | One session per beat | compliance falls as a session grows | odds of following a rule fell 5.6 % per extra function in 1,650 sessions; file size, position and splitting showed no effect ([arXiv 2605.10039](https://arxiv.org/abs/2605.10039), one trivial rule) [M] | S | more hand-offs |
| 15 | One report on the final MP4 | full decode, exact 17,520 frames, black, freeze, loudness, silence, audio equals master | all are free `ffmpeg` filters ([docs](https://ffmpeg.org/ffmpeg-filters.html)) [H] | S | some exist already; check the machinery report |
| 16 | Parallel for looks, repair for faults | look asks get three built variants at once; faults get a patch | parallel ads beat serial ones, 33 people; a mechanical task showed no difference ([Dow et al. 2009](https://www.cs.cmu.edu/~spdow/files/Prototyping-PSstudy-TechR09.pdf)) [M] | S | three times the build cost per ask |
| 17 | Gaze model on sung lines | does predicted attention land on the word | [UNISAL](https://github.com/rdroste/unisal), Apache-2.0, small; trained on natural video | M | no evidence on type-led film [L] |

**Rule files and hooks.** Context files raised agent cost by over 20 %. Machine-written ones slightly hurt success and human-written ones slightly helped, neither significantly ([arXiv 2602.11988](https://arxiv.org/abs/2602.11988), measured) [H]. So a shorter rules file saves money and may not raise compliance. Claude Code can load rules only when matching files are touched ([vendor post](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more)). One practitioner list from April cites an open issue where a hook's refusal is dropped inside spawned agents ([dev.to](https://dev.to/boucle2026/what-claude-code-hooks-can-and-cannot-enforce-148o)). Test ours with a planted violation. Refusals built into `kc.sh` and `cr.py` do not depend on hooks.

## 3. Motion, type and sync: what can carry a number

1. **Words per minute: no gate.** 60 people, four speeds from 40 to 120 words per minute: recall did not differ significantly (p = 0.095). 90 was liked most ([Dolić et al. 2024](https://www.grid.uns.ac.rs/symposium/download/2024/89.pdf), 15 per group, unreplicated) [M].
2. **Easing: a lint, as triage.** Same paper: hand-shaped curves gave 75 of 100 correct answers, preset easing 55 of 100. 20 people per group, answers from one person counted as separate, unreplicated [L to M]. Flag sung words that move on a straight line or a stock preset.
3. **Sync is lopsided.** People notice early sound at smaller offsets than late sound ([Eg and Behne 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4451240), 19 people) [M]. So a word that appears late is worse than one that appears early. The broadcast figures are 45 ms early sound and 125 ms late sound (ITU-R BT.1359, snippet). At 60 fps our one-frame rule is about 17 ms, well inside. I would keep it for late words and allow two frames early [L, transfer from speech, drums and chess].

## 4. Radically different options

| # | Option | What it deletes | Evidence | Price |
|---|---|---|---|---|
| A | **Engine-owned lyric cards** | S1, C1, W1, Y2, E1, L1, U0, U1, X1, K2, K3, Y1 | strong elsewhere | L, and less freedom for type |
| B | **Gate holiday** | the census and all triage, for one section | our flat curves | S, one section at risk |
| C | **Strangers as judges** | the ship-bar debate | thin | S to M, Idi's call |
| D | **A kit of approved moves** | most new-scene faults | medium | L, risk of sameness |

**A. Engine-owned lyric cards.** Scenes stop drawing sung words. They ask for a card at a place in the world. The engine solves its size from the camera so the cap stays at 54 px, draws it last so nothing covers it, darkens what is behind it when contrast is short, and takes on and off times from the timing table. The card stays in the room, because a flat overlay would break the 11-05 screen-stuck ruling. Lyrics that must be made of voxels or handwriting become listed exceptions, and today's gates run only on those.
- Aims at six families that hold 184 of the 366 stop rows: collision, text size, crop, contrast, early exit, sync. That is an upper bound, since those rows include unsung text.
- Evidence: Android's memory-safety faults fell below 20 % of vulnerabilities once new code used a language that rules them out. Medium and large changes in it also had about 4 times fewer rollbacks and 25 % less review time ([Google](https://blog.google/security/rust-in-android-move-fast-fix-things/), own data, adoption effects mixed in) [H there, L to M here].
- Could fail: type that belongs to the scene is part of the look he praises. Try it on one untouched section, such as a chorus.

**B. Gate holiday.** Build one section with three gates only (size, contrast, sync) and no census. Show Idi. Compare his stop rows per minute with a fully gated section. In VibeVideoBench, handing an agent a list of its errors showed no established advantage over "keep improving" (99 pairs, ranges include zero), and more self-inspection did not predict better videos. Could fail: one section proves little, and it spends his attention.

**C. Strangers as judges.** Release a finished excerpt and let the retention graph choose what matters. YouTube marks dips where viewers skip or leave, and spikes where they rewatch or did not understand ([YouTube Help](https://support.google.com/youtube/answer/9314415), snippet). Could fail: tiny audience, noisy graph, and it exposes an unfinished film. Publishing is Idi's decision [L].

**D. A kit of approved moves.** Scenes may use only moves he has passed; a new move enters through the look gate. At Ericsson, reused components had fewer defects per line than new ones across 13,000 reports, though more of the top-severity kind before delivery ([ERCIM summary](https://ercim.eu/publication/Ercim_News/enw60/mohagheghi.html), one company) [M].

## 5. Order I would take

1. Idea 1 today, before the next card moves.
2. Ideas 2 and 5 as rules, no engine work.
3. Idea 4, relations 1 and 3, on one window.
4. Idea 3 for the gate checks, then planted faults in the next census.
5. Option A as a trial on one chorus, decided with frames in front of Idi.

## 6. Looked at and rejected

| Idea | Why |
|---|---|
| Pixel tolerances and similarity scores for regression | one worker is bit-exact, and a tolerance hides a missing glyph |
| Snapshot testing alone | on a canvas game it reached 44.6 % accuracy on 24 planted bugs, against 100 % for comparing each object with its own clean asset ([arXiv 2208.02335](https://arxiv.org/abs/2208.02335)). Our twin probe already works per text object |
| Netflix-style learned pixel detector | made for camera sensors; its planted-error method is kept in idea 3 |
| `ffmpeg` photosensitivity filter as a verdict | it alters the picture; keep our flash script or IRIS |
| Bombadil, a browser tester with time rules | drives live pages, early release; the notation is borrowed in idea 8 |
| Full signing of reports | one machine, one account; the hash is what helps |
| More census rounds in series | no significant gain in the live inspection experiment |
| Averaging many runs of one judge | steadier scores, same bias: in essay grading, 12 judges stayed at 0.47 to 0.56 correlation with people, and repeats did not lift accuracy ([arXiv 2608.29517](https://arxiv.org/abs/2608.29517)) |
| Rebuilding scenes from scratch to clear faults | evidence is mixed and leans to patching for strong models (snippets) |
| Pre-mortem as a gate | it lowers overconfidence in one 2010 study of 178 people; no good evidence of fewer failures (snippet). Fine as two minutes before a lead ruling |
| Small batches to go faster | 845,316 pull requests: size was unrelated to merge time ([arXiv 2203.05045](https://arxiv.org/abs/2203.05045)). Splitting work cut false alarms and left defects found unchanged, 28 people ([di Biase et al. 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC7924728/)) |

## 7. Limits of this round

- No source tests gates on a type-led music video. VibeVideoBench is the closest, and only 3 of its 239 tasks carry the kinetic typography tag.
- Several sites refused automated reading. The Sjøberg and the Mäder and Egyed papers were among them, so both are marked snippet. An automated QC overview was dropped.
- Broadcast QC products were not compared. I read the free filters only.
- My calculations: the round-by-round trends, the 184 of 366, the 2.4 h. Inputs come from our own files.
