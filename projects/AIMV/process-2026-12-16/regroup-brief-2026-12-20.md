---
type: reference
created: 2026-12-20
author: jep
project: AIMV
status: active
---

# Regroup brief: "Pay Attention", after p47 (12-20)

Start here in the new session. Idi's ask, 12-20: find "a solution to our neverending stop-worthy fault problem, instead of (again) trying to fix current issues by regenerating scenes with new issues." His leads: a new step between prompts and visuals; models that see motion or hear audio. Nothing below is decided. Every proposal waits for his ruling.

## Inputs (all read by jep 12-20)

| File | What it holds |
|---|---|
| `regroup-evidence-2026-12-20.md` (this folder) | pass 1a by the numbers: rounds, fault sources, told-before items, cost |
| `regroup-12-20/idi-p47-notes-raw.md` | his 14 p47 notes, verbatim |
| `regroup-12-20/idi-p47-notes-sorted.md` | those notes split into 43 items, each tagged by what could have caught it |
| `regroup-12-20/r-fault-classes.md` (CSV in lab `pa-video/scratch/lead/v7/regroup-12-20/`) | all 1,296 fault rows of the 37 blind checks, by detectability |
| `regroup-12-20/r-middle-step.md` | film, software and agent research on a step before final pixels |
| `regroup-12-20/r-video-models.md` | video-seeing models, local and hosted; evidence on fine motion |
| `regroup-12-20/r-repos-gemini.md` | code2image, Unlimited-SVG, his Google AI Pro plan and Antigravity |

## Diagnosis: two fault populations, two missing gates

| Who finds it | Share measurable by code | Share pure design | Source |
|---|---|---|---|
| blind AI checkers, 366 stop rows | 79 % (engine data or pixels) | 14 % | `r-fault-classes.md` |
| Idi, 38 asks on p47 | 42 % (code or a rule he gave) | 37 % | `idi-p47-notes-sorted.md` |

1. **Measurable faults reach review because almost nothing measures them.** Collisions, text size, crops, early exits and contrast are 4 in 5 checker stop rows and the most repeated (collisions 126 repeats). Only text size (G4) and screen-lock (lock log) have checks today.
2. **Design faults reach review because no step shows him the execution before the film.** His most repeated phrase: a good concept that looks bad (rollers, receipt light, infinity, classroom text, handwriting). 14 asks are pure look calls.
3. **Fix rounds past 3 add little.** Research: repair loops converge only with outside feedback that points at a place, and flatten after 2 to 4 rounds (`r-middle-step.md` section 3, H). We ran 9.
4. **Video models are a poor fit for our faults.** They sample 1 to 2 fps; a 2-frame pop is caught 3 to 7 % of the time; the best model on the closest benchmark scored half of human (`r-video-models.md`, H for the arithmetic, M for the benchmark, unreplicated). Motion-only faults are 2 % of checker stop rows.

## The two repos and his Google plan (`r-repos-gemini.md`)

| Item | What it is | Verdict (agent, M) |
|---|---|---|
| code2image-master | a Claude/Codex skill: brief to still image via code (SVG, three.js); no model, no benchmark | borrow 2 rules: first revision changes the whole design; a separate fresh judge accepts the final image. Skip the install (stills only, its rules would fight our briefs) |
| Unlimited-SVG (Baidu, 12-15) | image to SVG tracer, 3B MoE, MIT, ungated | test: a real handwriting raster and one icon to SVG to three.js extrude. Its 68.6 score is the authors' own bench, unreplicated |
| Gemini app, AI Pro | video up to 1 h, 2 GB; fps and audio undocumented (API default 1 fps) | test as motion checker on a clip with 3 planted faults, at 1x and slowed 12x |
| `agy` (Antigravity CLI) | plan quota, no key; video paste in interactive mode | same test; keep the API key and "Use AI Credits" OFF (both bill per use) |

## jep's proposal for the regroup (to rule on, not built)

| Step | What happens | What Idi does | Catches |
|---|---|---|---|
| 0. Checks as code | every rule he gave becomes a script that reads engine logs and pixels on every render: collision, size, crop, early exit, screen-lock, contrast, gag time, pop, cut, layer order, off-palette | nothing | the 79 % class; builders cannot deliver a red |
| 1. Look gate | each hero element (heads, props, handwriting, receipt light, ghosts, loot box) gets a short turntable or motion clip first, judged against his keeps (gold star, vine, walls) | taps per element | the 14 pure design asks |
| 2. Timing sheet | per section: every line's on, off and camera move as a table plus a grey-box clip | taps per section | timing asks (clear earlier, both words at once, camera still or too fast) |
| 3. Build one beat to done | builder takes one beat, all checks green, then locks it; locked beats re-run every render | nothing until the section is green | A broken while fixing B (149 repeat stop rows) |
| 4. Section review | he sees only sections that passed 0 to 3 | the review page | what is left |

Rules that come with it: a 3-round cap per beat, then the brief is rewritten (code2image's rule: the first revision changes the whole design, never a patch); a separate fresh judge accepts each beat; the lead quotes his words before any ruling; no section reaches him with a red check.

## Rulings for the regroup (WHAT questions, jep's pick first)

1. Order of work: build checks (step 0) before any new scene work. jep: yes; cost about a day of scripts, no GPU time against his play.
2. Look gate: per hero element before it enters a scene. jep: yes; cost his taps, about 1.7 min per card (12-18 basis).
3. Timing sheet form: table plus grey-box, per section. jep: per section; a whole-film animatic hides look faults, his main complaint.
4. Scope: finish p47's sections first, or the untouched ones (kitchen, exam, choruses)? jep: open; his call on what matters most.
5. Video model test: the Gemini app or `agy` on his AI Pro plan (no new cost; sends a clip to Google) or a local Qwen3-VL-8B (Apache, no gate seen). jep: Gemini planted-fault test after step 0, on what checks miss.
6. Budget: a weekly cap for AIMV tokens. jep: needs his number.
7. Asset source for handwriting and icons: Unlimited-SVG traces of real strokes. jep: one small test before any scene uses it.

## His open asks with no answer yet (need options with frames)

- late: the instrumental ("still looks bad and I don't know what to do about it")
- games: the empty floor frames
- verse 4: the infinity visual versus readability
- outro: credits list over the floating ? (R34 bookends)
- new: brand fonts and colours for brand words (palette ruling)

## Known gaps

- `agy` (Antigravity CLI) is not signed in; the login needs a normal terminal window, `!` hangs (12-20).
- Agent-read sources in the research files were not re-verified by jep.
- Kitchen, exam and the three choruses were not reviewed in p47 (10 items I-037 to I-046 open).
