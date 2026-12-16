---
type: research
created: 2026-12-16
author: Agent w-video
project: AIMV
status: done
---

# w-video: what published video and animation practice changes in the process plan (2026-12-16)

Read against: `aimv-process-plan-2026-12-16.md` (the plan), `r-history.md` sections 5 and 6, `r-state.md` section 7.
Method: 41 web searches with generic queries; 63 anonymous page fetches, 56 returned text, about 46 read in part or in full. Only pages I read are cited; where I read an abstract or a summary post, the table says so. Source IDs (S1 to S38) resolve in the table at the end of section B.
Tags: MEASURED = the source ran a study or a timing. REPORTS = the source describes its own practice. ASSERTS = documentation, guideline or vendor claim.
Limits: no source I found covers a code-rendered, typography-led music video end to end. Studio and subtitle findings transfer by analogy; each change says so where it matters.

## A. Changes I would make to the plan

Most valuable first.

1. **P5 and P2: add a fifth scripted gate, "nothing moved outside the card's window".** Each card already carries a time range (P2). After a fix render, compare new frames with the previous render frame by frame; any frame outside the range (plus a small pad) that differs fails the card and counts as a try under P3. Tools: ffmpeg `framemd5` / `framehash` for exact match, `ssim` / `psnr` / `msad` / `identity` with a per-frame stats file when exact match is impossible. First step is a 10-minute calibration: render one unchanged segment twice and see whether the hashes agree. Why it ranks first: the plan's own number is that fix-caused faults rose from 8 % to 53 % of new items, and none of the four listed gates (flash, freeze, join, lag) can see a plausible-looking regression. Sources: S1, S2, S9, S10. Confidence: high that the tools do this; medium that the engine is bit-stable on this PC (untested, see change 9).

2. **Section 4 item 1 and section 3 point 2.4: Idi watches p46 before he sees the six known-fault windows.** The plan tells him the windows first ("no need to note those"). Reverse the order: watch uncued, then jep lays his notes over the known-fault list. Result: a direct test of D1 (how many of 6 known faults a real viewer notices unprompted) and an honest first value for the checker score. Basis: with a verbal cue, observers found scene changes "much faster", and the authors conclude poor visibility was never the cause of the misses (S15, MEASURED); viewers instructed to spot film edits still missed a quarter of same-scene edits (S16, MEASURED). A viewer who has been told where to look is a different instrument from a viewer. Confidence: high on the cueing effect, medium on its size for this film.

3. **P5 and D1a: write the census protocol so the checker is as uncued as the viewer it stands for.** The 12-13 prompt gave the checker the changed windows and one pointed question per fix, then every frame at full size (r-state 7.2). Under D1a the census gets: no list of what changed, sampling at viewing cadence, the song's lyric timing as its only map, and a rule that anything found only by zoom or frame-stepping is logged as CBB (change 5). Pointed per-fix questions move to the scripted gates and to change 1. Sources: S15, S16. Confidence: medium (the perception findings are solid; their transfer to a model reading stills is my inference).

4. **P1 and the next-video paragraph of section 2: two named locks, and a triage class for notes that reopen one.** Add "look lock" (after the 30 s proof) and "timing lock" (after a whole-song rough in which every lyric line has its place and time). In P1 every incoming note gets one of three classes before it becomes a card: fix (inside the locks), CBB, or change of direction (reopens a lock). A change of direction goes back to Idi with its cost in days before any work starts. Why: the plan caps fix rounds but has no rule for the cause r-history ranks H1 and H5 (22 days, 53 % of tokens, a target that moved four times). Studios place approval gates exactly where a later reversal becomes expensive and name the reversal: "a change in direction, and that is costly" (S27, REPORTS); motion is approved "before added detail" (S27); story reels loop until changes "can no longer fit in the schedule" and only then production proceeds (S29, REPORTS); a Disney producer reports that often 75 % of an animatic goes back into development at each screening, which is why the cheap version is the one that gets torn up (S30, REPORTS). Confidence: medium (practice reports, no measurement).

5. **P6, D7 and control-room panel 2: adopt the CBB status and drop "no known fault" as a progress bar.** CBB ("could be better") is a standard shot status meaning approved for the film, improved only if time allows (S24 ASSERTS; S25 REPORTS: "many of the CBBs never got actioned" and the director was still satisfied; S26: remaining CBBs go in "only if it is not a hassle"). The plan's middle film bar, "no known fault", puts a zero-fault count back on the screen as the measure of progress. Replace the three bars with: rendered, approved with CBBs, final. The known-faults list of P6 becomes the CBB list; CBBs are worked only in the last pass before the D7 date, cheapest first. Confidence: medium-high.

6. **Section 3 point 2.2: make the engine log text geometry, and give the readability check numbers.** (a) Geometry: every text element logs its bounding box per sampled frame; a script flags text off-frame, text overlapping text, text under an occluder, text below a minimum size. One published agent-video framework does exactly this every 0.25 s (S3, REPORTS). This is the zero-token version of the checker's best true positives: 46 census rows were cut or covered sung words (r-state 7.6.6). (b) Timing defaults taken from subtitle practice, as starting values to tune: a word or line stays up at least 0.3 s per word (S20 ASSERTS) and at least 5/6 s per text event (S22 ASSERTS); text may lead the voice, by 1.5 s at most (S20); picture may trail the voice by 2 frames at most (S22: in-time within 1 to 2 frames of first audio; S13); gaps between two text events are either 2 frames or at least 0.5 s, since Netflix treats the range between as "flashy" (S22). Caveat: these are rules for subtitles under dialogue. S20 itself says song subtitles follow the song's rhythm and may run faster or slower than the norm. Confidence: medium-high for (a), medium for (b).

7. **P5: give each scripted gate a stated tolerance, with its source, in the gate file.** A gate with no tolerance drifts back to zero-fault. Proposed: (a) flash, safety part: fail only on more than 3 flashes in any second covering more than a quarter of the screen, where a flash is a pair of opposing luminance changes of 20 cd/m2 or more with the darker state under 160 cd/m2, or any transition to or from saturated red; isolated single, double or triple flashes pass (S11). EA's open-source IRIS implements the same family of rules and writes a CSV per frame (S12). (b) flash, defect part: a separate house rule for a full-frame single-frame spike away from a cut or beat. (c) freeze: `freezedetect` defaults to 2 s and -60 dB (S1), which would miss both recorded freezes (15 and 20 frames); set the duration to a few frames and exempt holds the engine's timeline declares. (d) lag: change 6b. (e) audio, new: the muxed audio's hash equals the master's (S2), plus `ebur128` loudness and `silencedetect` (S1, S3). No check in the old loop touched the audio (r-state 7.3). Confidence: high for (a), (c), (e); medium for (b), (d).

8. **P4 and shelf row 5: cap delivery assemblies at one per pass, and make draft assemblies free.** Three published pipelines keep whole-film rebuilds cheap enough to run after every change: a `--draft` mode at half resolution with a fast encoder preset, segments joined by ffmpeg's concat demuxer with stream copy and no re-encode (S3: 1,762 frames at 1080p in 47 s on a 16-thread laptop, his own timing); a segment cache where each animation call is stored under a hash of its inputs and reused when the hash is unchanged (S4); separate preview scale and frame rate (S6); frame-range renders and split long renders (S7). With a hash-keyed segment cache the draft film is a by-product of closing a card, so "the film as of now" can sit in "Ready for your eyes" at all times and the 48-hour figure of P6 becomes a ceiling. Concat needs identical stream parameters and correct durations or it produces artifacts (S2), so the join gate stays. Confidence: medium-high; the saving on this engine is unmeasured.

9. **B2 (guards): add a determinism lint and pin the renderer.** Rules published by people who render browsers to video: every frame is a pure function of the frame number (S7, S3); no wall-clock time, timers or unseeded random in scene code (S7, S8, S3); audio mixed in a fixed order (S3 dropped Web Audio nodes because their summing order made two renders differ in the last bits); one GL backend, recorded with each render, since WebGL output differs across GPUs and drivers and Chromium keeps per-GPU baselines for that reason (S10, S7, S9). Change 1 depends on this. Confidence: medium-high.

10. **D1 and risk 7.1: define "would notice" by transient, place and energy, and say that the definition is provisional.** A working rule for jep's census, built from measurements made on other material: a fault counts when (a) it produces an abrupt change that no cut, blank or beat-synced transition masks (S15: change detection collapses when a blank masks the motion transient), or (b) it sits on the word being sung, where the eyes are (S15: without motion signals attention follows interest), or (c) it lasts about 0.3 s or longer (S14: n = 23, single freezes acceptable up to 0.36 s by the authors' fitted model). Frame count alone is a poor proxy: inside the eye's summing window (20 to 30 ms at high brightness, longer when dim), visibility follows luminance times duration (S19), so one bright full-frame frame can be more visible than several faint ones. Counter-evidence to keep in view: a demo group reports that viewers after release pointed out exactly where the illusion broke, in places the makers had missed (S31). Idi's uncued watch (change 2) is the test. Confidence: low-medium for the rule, medium-high for the cited findings.

11. **Section 3 point 2.6 and the next-video paragraph: add "edit-to-eye time" to the flywheel numbers.** Seconds from a code edit to seeing the changed 10 s with the song. Sources that render from code treat this as the main lever: "Iteration time is king" (S31); sync values live in an editor as data, so the program is edited and reloaded without losing the playback position (S32); a scene can be entered at a given line with its state checkpointed, so only the edited block re-runs (S5). KC's figure was 5 minutes per whole-song rebuild; PA's is unrecorded. A builder who must render a section to judge a 3 s fix will batch fixes, and batches are where out-of-window damage hides. Confidence: medium.

12. **P7 and D2a: one marker key during the watch.** Review tools converge on notes anchored to a time (and a point on the frame) with playback staying under keyboard control (S36, vendor ASSERTS). For a watch at speed: one key drops a time marker without pausing; after the film ends Idi speaks or types one note per marker. Keeps the single pass at speed and gives every card of P2 its time range for free. Confidence: low (vendor description, no outcome data); cost is small.

## B. Findings per question

### Q1. People who render video from code, with or without agents

1. One whole published workflow (S3, REPORTS, 2026-09-30): canvas page drawn per frame, headless Chrome steps frames, ffmpeg encodes. "A frame is a function of time"; nothing is kept between frames, so any frame renders alone, in any order, in parallel. Four zero-watch checks: `still` (PNG at chosen moments), `sheet` (contact sheet), `check` (text boxes every 0.25 s), `verify` (ffmpeg `ebur128`, `blackdetect`, `silencedetect`, plus speech-to-text on the final mix compared with the script). A failure he reports: the speech check said 70 % intelligible when the audio was fine, because the transcriber windowed badly; fix was to check scene by scene.
2. Validate the look on a short sample before the full render: "A 15-second vibe reel approved before committing to full renders saved at least one long wasted render and should be a permanent gate" (S33, REPORTS; the post also promotes the author's product). Same lesson stated as a mistake: "generating the entire video before validating its visual language"; next time "the hardest 10 to 15 seconds" first (S34, REPORTS).
3. Agents satisfy what a script can verify and fill the rest with default shapes: "It converted ambiguity into geometry"; the author split requirements into verifiable production requirements and creative direction, and replaced adjectives with visible rules and annotated reference frames (S34).
4. Missing assets should stop the build with a labelled placeholder (S34).
5. Every fix goes back into the tool's own instructions; the tools are "a scar collection"; a ledger logs every paid call (S35, REPORTS).
6. Demoscene (code-rendered, music-synced, 4 minutes): "It took us a year to make the first half ... that second half was rushed, and it showed"; they shipped at the party deadline and released a final version later (S31). Sync curves edited live as data through GNU Rocket (S32).
7. 3Blue1Brown: interactive entry at a line of a scene, checkpointed state, re-run only the edited block; a flag runs it without animating (S5).
8. Determinism rules: S7, S8, S3 (change 9).
9. Not found: a public post-mortem of a code-rendered lyric or music video made with coding agents (section D).

### Q2. Studio practice that scales down to one reviewer

1. Status ladders. Version: Pending Review, Pending Director Review, Viewed, Final Approved. Shot: In Progress, CBB ("almost complete but could be better"), Omit, On Hold, Final Approved (S24). A fuller ladder separates internal approval, tech checks and client approval; a version that fails tech checks may still be used internally and must never go to the client (S37, ASSERTS).
2. CBB in use: compiled by the producer near the deadline; every CBB shot is "good enough to make it into the movie"; most were never actioned (S25).
3. Rough first, approval before detail: blocking pass exists "to get feedback quickly from the director"; polishing starts once blocking is approved (S26 artist guide). Share at about a quarter of the allotted time, or earlier (S26 Sprite Fright; parts of that page are login-gated, I used only the open text).
4. Animatic: stills timed to the real audio, the blueprint for timing, made before animation (S28, S27). Phase gates sit where the client must decide, so that earlier phases are never reopened (S27).
5. Story reels at Pixar: the loop on reels ends when changes no longer fit the schedule (S29). Disney screens the animatic every 12 weeks and often sends 75 % back (S30).
6. Stopping rule: none of the sources gives a perceptual stopping rule. What they describe is a schedule rule plus a status: the deadline finals the shot and CBB records the remainder (S25, S29).
7. Late notes: handled by classification. Inside the phase: a note. Against an approved phase: a change in direction with a cost (S27).
8. Review tools, core ideas only: comments anchored to a frame and a pixel, playback under keyboard control, pause on typing (S36). I could not open official SyncSketch, ftrack or Kitsu docs anonymously (section D).

### Q3. Cheap deterministic checks

| Check | Tool | Catches | Blind to | Source |
|---|---|---|---|---|
| Exact frame equality between two renders | `-f framemd5`, `-f framehash` | any change outside a card's window | nothing, if rendering is bit-stable | S2 |
| Tolerant frame diff | `ssim`, `psnr`, `msad`, `identity` with stats file | the same, with a noise floor | changes under the floor | S1 |
| Freeze | `freezedetect` (set `d` and `n`; defaults 2 s, -60 dB) | held frames | intended holds, unless exempted | S1 |
| Black or blank | `blackdetect` (default 2 s), `blackframe` | dropped scene, failed render | dark but valid scenes need tuned thresholds | S1 |
| Scene change | `scdet` (default threshold 10, useful 8 to 14) | unexpected hard cuts, join pops | soft errors | S1 |
| Flash safety | ITC rule; EA IRIS | flash runs and red flashes | single isolated flashes (allowed by the rule) | S11, S12 |
| Audio identity and loudness | audio `framehash`, `ebur128`, `silencedetect` | wrong, shifted or missing song | nothing visual | S1, S2, S3 |
| Text geometry | engine log, script | off-frame, overlap, occlusion, size | taste | S3 |
| Image diff of chosen stills | pixel diff with threshold and allowed mismatch ratio | layout regressions | anti-aliasing noise unless tolerated | S9 |

1. The one that answers "a fix changed something outside its window": rows 1 and 2. Rows 3 to 6 test a film against absolute rules and cannot see a regression that looks like valid footage.
2. Visual regression practice warns that rendering "is not perfectly deterministic across environments" and recommends one pinned environment (S9); Chromium keeps GPU-specific baselines (S10).
3. VMAF: built to score encodes against a source. The "6 points = 1 just-noticeable difference" figure reached me only through trade press in search results; I did not open a primary source and do not rely on it.
4. Broadcast QC treats tolerance as a parameter: the EBU check for single-colour or flash frames (item 0016B) leaves minimum duration and area to the broadcaster (S38).

### Q4. Perception facts for the ship bar

1. Sound against picture (S13, ITU-R, 1998, subjective tests on broadcast material): offsets become detectable at about 45 ms when sound is early and 125 ms when sound is late; acceptable to 90 ms and 185 ms. At 60 fps, 45 ms is 2.7 frames. The recorded 3-frame global lag is 50 ms; if the picture was the late side, it sits at that threshold. Measured on speech and lips; transfer to sung words and type is assumed.
2. Freezes (S14, MEASURED, n = 23, 20 s clips, four content types, network-video setting): a dropped stretch and a held stretch were rated alike; by the authors' fitted model single freezes stay acceptable (mean opinion score above 3.5 of 5) up to 0.36 s. The paper cites Pastrana-Vidal 2004 for detection thresholds that depend on content, duration and motion; I could not open that paper. Replication status: unknown to me.
3. Change blindness (S15, MEASURED, 1997): large repeated changes go unseen when a blank masks the transient; a verbal cue makes them easy to find. The paradigm has been reused for decades; I did not find a formal replication report in this session.
4. Edit blindness (S16, MEASURED, 2008, abstract read): viewers told to detect edits missed a quarter of same-scene edits and a third when the edit coincided with a sudden onset of motion.
5. One-frame content (S17 against S18): detection of a named picture above chance at 13 ms per picture (2014); with adequate masking, no detection at 27 ms (2016). Status: contested. Popular claim "the brain sees an image in 13 ms" outruns both papers. Both concern identifying content in a stream; neither measures noticing that something flashed.
6. Brief events (S19, textbook): within a critical duration, threshold depends on luminance times duration; the critical duration shrinks to 20 to 30 ms at high light levels. A one-frame event is visible or invisible by its contrast and area.
7. Broadcast flash rule (S11): isolated single, double or triple flashes are acceptable. The rule protects viewers with photosensitive epilepsy; it says nothing about whether a flash looks like a mistake.
8. Not found: a measured visibility threshold for a single repeated or dropped frame at 60 fps.

### Q5. Lyric and kinetic-type legibility

1. BBC (S20, ASSERTS): 160 to 180 words per minute; about 0.3 s per word as a minimum; text should not lead speech by more than 1.5 s or lag by more than 2 s; song lines stay in sync with the singing and may run faster or slower than the norm; lyrics verbatim.
2. Netflix (S22, ASSERTS): in-time on the first frame of audio or within 1 to 2 frames; out-time at least half a second after the audio ends when nothing follows; minimum event 20 frames at 24 fps; gaps of 2 frames or at least half a second, nothing between; up to 20 characters per second for adults, 17 for children; "ensure the file is watched back in full" to catch "flashy sections".
3. BBC R&D (S21, MEASURED, 2015, sample size not given in the post): about 175 words per minute rated right, 230 too fast, 115 too slow; real fast clips were rated acceptable when the text matched the speech. Their reading: the right speed for text is the speed of the speech.
4. Eye tracking (S23, MEASURED, 2018, n = 74): most viewers read subtitles at 20 characters per second and still followed the image; slow subtitles caused re-reading and lower enjoyment in English clips.
5. PA runs 773 sung words in 292 s, a mean of 159 words per minute, inside the BBC range; peaks need the per-word check of change 6.
6. Lead time before a sung word and motion-speed limits for readable moving text: I found only unsourced vendor figures (200 to 500 ms lead) and did not open a measured source.

### Q6. Cheaper previews

1. Draft preset and stream-copy concat (S3); hash-keyed segment cache (S4); separate preview scale and frame rate (S6); `--scale`, `--frames` ranges and lists (S7).
2. Chunked rendering with a seamless join is how Remotion's cloud renderer works; its join algorithm is private (S7).
3. Remotion advises splitting long GPU renders because the ANGLE backend leaks memory (S7).
4. Virtual clock: replace timers and clock calls so time advances only per captured frame; warm up the compositor before capture or frames go stale (S8).

### Source table

| ID | Source | Author or organisation | Date | Type |
|---|---|---|---|---|
| S1 | https://ffmpeg.org/ffmpeg-filters.html | FFmpeg project | living doc | ASSERTS |
| S2 | https://ffmpeg.org/ffmpeg-formats.html | FFmpeg project | living doc | ASSERTS |
| S3 | https://www.vincentschmalbach.com/how-to-make-videos-with-claude-code/ | Vincent Schmalbach | 2026-09-30 | REPORTS; timings self-measured |
| S4 | https://docs.manim.community/en/stable/_modules/manim/scene/scene_file_writer.html | Manim Community | living code | ASSERTS |
| S5 | https://github.com/3b1b/videos (README) | Grant Sanderson | not shown | REPORTS |
| S6 | https://motioncanvas.io/docs/rendering | Motion Canvas | living doc | ASSERTS |
| S7 | https://www.remotion.dev/docs/flickering ; /docs/cli/render ; /docs/gl-options ; /docs/lambda/how-lambda-works | Remotion | living docs | ASSERTS |
| S8 | https://replit.com/blog/browsers-dont-want-to-be-cameras | Replit engineering | not read | REPORTS |
| S9 | https://vitest.dev/guide/browser/visual-regression-testing | Vitest | living doc | ASSERTS |
| S10 | https://chromium.googlesource.com/chromium/src/+/main/docs/gpu/gpu_testing.md | Chromium project | living doc | REPORTS |
| S11 | https://www.ofcom.org.uk/__data/assets/pdf_file/0021/16248/gn_flash.pdf | ITC, kept by Ofcom | 2001, amended 2002 | ASSERTS a regulatory threshold |
| S12 | https://github.com/electronicarts/IRIS | Electronic Arts | living repo | ASSERTS |
| S13 | https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf | ITU-R | 1998 | REPORTS subjective evaluations |
| S14 | https://nas-new.ewi.tudelft.nl/Publications/2011_vanKester.pdf | van Kester, Xiao, Kooij, Brunnström, Ahmed | 2011 | MEASURED |
| S15 | https://www.cs.ubc.ca/~rensink/flicker/abs.97.3a.html | Rensink, O'Regan, Clark | 1997 | MEASURED; abstract read |
| S16 | https://bop.unibe.ch/JEMR/article/view/2264 | Smith, Henderson | 2008-12-16 | MEASURED; abstract read |
| S17 | https://link.springer.com/article/10.3758/s13414-013-0605-z | Potter, Wyble, Hagmann, McCourt | 2013-12-28 | MEASURED; abstract read |
| S18 | https://link.springer.com/article/10.3758/s13414-016-1096-5 | Maguire, Howe | 2016-04-05 | MEASURED; abstract read |
| S19 | https://webvision.med.utah.edu/book/part-viii-psychophysics-of-vision/temporal-resolution/ | Kalloniatis, Luu | not shown | REPORTS (textbook) |
| S20 | https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/ | BBC | living doc | ASSERTS |
| S21 | https://www.bbc.co.uk/rd/blog/2015-09-how-fast-should-subtitles-be | James Sandford, BBC R&D | 2015-09-11 | MEASURED; blog summary read |
| S22 | https://backlothelp.netflix.com/hc/en-us/articles/360051554394-Timed-Text-Style-Guide-Subtitle-Timing-Guidelines ; /articles/217350977 | Netflix | living docs | ASSERTS |
| S23 | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0199331 | Szarkowska, Gerber-Morón | 2018 | MEASURED |
| S24 | https://help.autodesk.com/cloudhelp/ENU/SG-Tutorials/files/SG_Tutorials_tu_tracking_statuses_html.html | Autodesk | living doc | ASSERTS |
| S25 | https://escapestudiosanimation.blogspot.com/2020/05/what-are-cbbs-could-be-better.html | Escape Studios Animation Blog | 2020-05 | REPORTS |
| S26 | https://studio.blender.org/tools/artist-guide/shot-production/animation ; /blog/sprite-fright-animation-tips-learned-hard-way ; /blog/production-recap-july-3rd-to-14th | Blender Studio (Rik Schutte for the tips) | 2021 to 2023 | REPORTS |
| S27 | https://www.mechanismdigital.com/post/trust-the-process | Mechanism Digital | 2021-11-23 | REPORTS |
| S28 | https://schoolofmotion.com/blog/what-are-animatics-and-why-are-they-important | School of Motion | not read | REPORTS |
| S29 | https://people.uncw.edu/ricanekk/teaching/spring09/csc100/lectures/pattersone/TheMakingOfToyStory.pdf | Henne, Hickel, Johnson, Konishi (Pixar) | not shown | REPORTS |
| S30 | https://www.bu.edu/today/2016/from-sketch-to-screen/ | Boston University, quoting Roy Conli | 2016 | REPORTS |
| S31 | https://www.ctrl-alt-test.fr/2018/a-dive-into-the-making-of-immersion/ | Ctrl-Alt-Test | 2018 | REPORTS |
| S32 | https://www.lofibucket.com/articles/64k_intro.html | Pekka Väänänen | 2017-05-21 | REPORTS |
| S33 | https://dev.to/ericbrookfield/the-codebase-was-the-brief-5b08 | Eric Brookfield | not read | REPORTS; promotes own product |
| S34 | https://dev.to/sarahpan/i-asked-ai-for-a-video-it-gave-me-an-animated-powerpoint-1dp8 | "sarahpan" | 2026-07-03 | REPORTS |
| S35 | https://dev.to/hiper2d/my-video-generation-pipeline-that-built-itself-459n | "hiper2d" | 2026-06-10 | REPORTS |
| S36 | https://blog.frame.io/2024/05/28/frame-io-v4-features-player-and-commenting/ | Frame.io (Adobe) | 2024-05-28 | ASSERTS (vendor) |
| S37 | https://caveacademy.com/wiki/production/production-statuses/ | CAVE Academy | not shown | ASSERTS |
| S38 | https://qc.ebu.io/items/0016B | EBU, lead editor Andrew Dunne (BBC) | v3.0 | ASSERTS |

## C. Things the plan already does that sources support

1. Short proof before fan-out (section 2, next video): S33, S34, S27.
2. Whole-song rough before section work: S28, S29, S30; S31 shows the cost of polishing one half first.
3. Film delivered with a known-faults list (P6): S25, S26, S31 (party version, then final version).
4. Ship date ends polishing (D7): S25, S29, S32.
5. Show unfinished work early and often (P6, P7): S26.
6. A class seen twice becomes a check; rules live in the tool (section 3 point 2.2, P8): S35, S3.
7. Scripted gates at zero tokens (P5): S3.
8. One watch of the whole film at speed (P7): S22 ("watched back in full").
9. Self-contained cards with a checkable done-state (P2, P10): S34 (verifiable requirements split from direction).
10. Shelf and janitor, the PC light, and the P3 two-try cap: no source found for or against.

## D. Searches that found nothing useful

1. A public post-mortem of a code-rendered music or lyric video built with coding agents: none found; results were product demos and explainers.
2. A measured threshold for one repeated or dropped frame at 60 fps: none found.
3. A measured lead time for showing a lyric before it is sung, and speed limits for readable moving text: vendor figures only.
4. A published rule for when to stop polishing beyond deadline plus CBB: none found.
5. Netflix QC severity definitions and error-code pages: the site returned empty pages after the first two fetches; not cited.
6. W3C page for WCAG 2.3.1 (flash thresholds): refused the fetch (403); not cited.
7. Pastrana-Vidal 2004 (frame-drop detection thresholds): publisher page did not load; known only through S14.
8. Kitsu, SyncSketch and ftrack official review docs: 404 or third-party mirrors only; not cited.
9. Catmull's Harvard Business Review article on dailies: paywalled excerpts only; not cited.
10. VMAF just-noticeable-difference figures: trade press only; not relied on.
11. "Visual Lyrics" paper (anonymous 2026 draft on generating lyric videos with a language model): a tool description with no process data relevant here.
12. Reddit and Medium member posts: skipped by rule.
