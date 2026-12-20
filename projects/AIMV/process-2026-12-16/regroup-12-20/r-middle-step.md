---
type: research
created: 2026-12-20
author: jep
---

# A middle step between prompts and pixels: research for the 12-20 regroup

Confidence tags: [H] high, [M] medium, [L] low. "Measured" = what the source tested. "Claimed" = how people repeat it.

## Verdict
- Yes, add a step. Every production pipeline found locks timing and staging on a cheap artifact in motion (story reel / animatic / previs) before any final-look work. We skip that step [H].
- Agent research agrees: repair loops pay off only when something outside the model gives the feedback, and most of the gain comes in the first 1 to 3 rounds. Regressions show up only when tests that already passed are re-run [H].
- Recommendation: a grey-box animatic of the whole film that Idi approves, then lock each beat with regression checks. Details in section 4.

## 1. Film and animation practice
- Order at Pixar: approved storyboards, then the story reel, then layout (staging, camera), then animation [M]. Source: trade write-ups, not a studio document ([Frame.io, Incredibles 2](https://blog.frame.io/2018/06/18/making-incredibles-2/)).
- "In animation, you edit first and shoot later." The animatic is the rough cut. "With a locked animatic and all designs complete, animation begins." [H] ([Frame.io, animation editing](https://blog.frame.io/2019/07/15/animation-editing/)).
- Cost of change, as practitioners describe it: "the further an animated show gets into the production process, the more changes ripple down into other departments" [H as a description of practice] (same source). Scale: 300 to 1,000 story drawings per sequence, against 4 to 6 weeks of animation per shot ([Slashfilm](https://www.slashfilm.com/557706/incredibles-2-animation-progression/)) [M].
- Pixar still makes story changes late, and calls it "painful" ([Pixar development process PDF](https://mes153stevenson.commons.gc.cuny.edu/wp-content/blogs.dir/4120/files/2018/08/153.Pixar-Development-Process.pdf)) [M]. The lock reduces late change. It does not forbid it.
- Previs (rough 3D blocking of shots before the real shoot) and techvis (measured camera and rig numbers taken from previs, so its decisions survive onto the set): The Third Floor made 7,300 previs shots for *Endgame* ([The Third Floor, techvis](https://thethirdfloorinc.com/?p=3879); [AWN](https://www.awn.com/vfxworld/visualize-exclusive-showcase-third-floors-work-18-marvel-films)) [M]. Claimed savings such as "25 to 40% on locations" are vendor figures with no source [L].
- Motion design flow: brief, then moodboard, then storyboard, then animatic (timing), then style frames (finished-look stills approved before any motion), then animation ([School of Motion, Making Giants](https://www.schoolofmotion.com/blog/making-giants-idea); [Milanote, style frames](https://milanote.com/templates/motion-design/style-frames)) [M]. Sources disagree on whether style frames come before or after the animatic.
- The general "cost of change rises 10x to 100x per phase" curve: Boehm's software figure. Bossavit traced it and found thin or misread evidence. Menzies et al. found no delayed-issue effect across 171 projects ([Leprechauns](https://leanpub.com/leprechauns); [Menzies et al.](https://ar5iv.arxiv.org/html/1609.04886)) [H that the multiplier is unproven]. For us the curve holds mechanically: a grey-box render costs minutes, a full builder round costs hours of budget. That is our own observation, not a cited one [M].
- Lyric-video and title-design practice: I found no primary source worth citing. Gap.

## 2. Software analogues that fit our engine
- Spec as code: each beat gets machine checks written before the scene exists (object X is in frame at t, text Y can be read at t, camera inside a set volume). They run on every render. This is the agent equivalent of techvis [M, inference].
- Golden-frame regression: three.js tests its own examples this way. Puppeteer screenshots are diffed with pixelmatch against stored expected frames ([summary of the three.js e2e setup](https://www.besthub.dev/articles/how-to-build-reliable-canvas-e2e-tests-with-puppeteer-and-pixelmatch-e19a198546d4)) [M]. Playwright `toHaveScreenshot` does the same, with pixel tolerances. Known weak point: GPU, font and antialiasing noise across machines [H]. We render on one machine, which removes most of that noise.
- SWE-bench splits tests into FAIL_TO_PASS (the fix) and PASS_TO_PASS (everything that must stay working). In our terms: the beat being fixed, plus every locked beat ([SWE-bench](https://arxiv.org/abs/2310.06770)) [H].
- Declarative timelines: Remotion composes by frame number. Theatre.js keeps keyframes as editable state with a studio GUI. Motion Canvas exposes time events in an editor ([Remotion vs Motion Canvas](https://www.remotion.dev/docs/compare/motion-canvas); [Theatre.js](https://github.com/theatre-js/theatre)) [M]. What carries over: beat times and camera keys live as data Idi can approve on a timeline before visuals exist. No engine swap is needed. A JSON beat table read by our scenes does the same job.

## 3. AI-agent evidence
- Self-Refine: about 20 points absolute average gain across 7 tasks ([Madaan et al. 2023](https://arxiv.org/abs/2303.17651)). Measured: mostly preference-style tasks, judged by GPT-4 or humans. Claimed: "LLMs improve themselves." Its gains on math were small [M].
- Huang et al.: with no outside feedback, self-correction on reasoning tasks fails to help and sometimes hurts. Earlier gains depended on oracle labels ([ICLR 2024](https://arxiv.org/abs/2310.01798)) [H].
- Kamoi et al. survey: no prior work shows self-correction from prompted LLMs working on general tasks. It works when feedback is reliable and external ([TACL](https://arxiv.org/abs/2406.01297)) [H].
- Tyen et al.: LLMs often cannot find their own reasoning errors, yet they fix them well once told where the error is ([arXiv 2311.08516](https://arxiv.org/abs/2311.08516)) [H]. Lesson: checkers must point to a frame and an object. "Looks off" is not enough.
- Olausson et al.: once its cost is counted, code self-repair gives small and inconsistent gains. The bottleneck is feedback quality, and a stronger feedback model helps ([ICLR 2024](https://arxiv.org/abs/2306.09896)) [H].
- Diminishing rounds: most gains arrive in the first 2 rounds ([Arimbur 2026](https://arxiv.org/abs/2604.10508)) and the first 3 to 4 ([Reichmann et al. 2026](https://huggingface.co/papers/2607.05197)) [M, recent and single studies]. Our 9 rounds sit far past the flat part of the curve.
- Regressions: a baseline agent broke 6.08% of previously passing tests. Giving the agent a source-to-test impact map cut that to 1.82%. Plain "do TDD" instructions made it worse, at 9.94% ([TDAD, arXiv 2603.17973](https://arxiv.org/abs/2603.17973)) [M, small sample of 100 + 25]. Lesson: tell the builder which beats its edit touches. A process instruction alone does not stop breakage.
- Wang et al.: 29.6% of patches that passed SWE-bench's own checks behaved differently from the reference fix once fuller tests ran ([ICSE 2026](https://arxiv.org/abs/2503.15223)) [H]. Checker passes overstate "done", which matches our blind stills missing motion faults.
- Decomposition: Anthropic's long-running harness uses a JSON list of 200+ features, all set to `passes: false`. One feature per session. Agents may only flip the `passes` field. End-to-end checks "as a human user would" come before new work. Observed failures: one-shotting, declaring done early ([Anthropic](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)) [M, one practitioner report, no controlled numbers].

## 4. Candidate middle steps for us

| | A. Grey-box animatic | B. Beat bible with signed checks | C. Lock and regress |
|---|---|---|---|
| What Idi approves | the whole 5:00 film, flat-shaded, with the song: timing, staging, camera, what moves | per beat: his words quoted, one style frame, 3 to 5 checks in plain language | nothing new; a beat locks when he passes it |
| What it catches | rulings guessed in text that fail in motion; pacing; one-space consistency | ambiguous briefs; checkers with no target; "done" claimed early | A broken while fixing B; old faults coming back (each fixed fault becomes a test) |
| Cost | 1 builder pass at low fidelity, cheap renders; Idi watches about 5 min plus notes | lead writes about 60 sheets; Idi about 1.7 min per card (12-18 basis), roughly 100 min | harness work once; diffs add seconds per render |
| Failure mode | grey-box hides style faults; placeholder geometry survives into the final film (his "placeholder" complaint) | checks measure what is easy to measure, not what he sees (Goodhart); sheet fatigue | pixel diffs flag harmless noise; a lock freezes a fault; real global changes need a re-baseline with him |

Recommended order: A first, because the largest fault class (rulings that fail in motion) is cheapest to catch there. Then B, written against the approved animatic, so checks describe motion he has already seen. C starts as each beat passes. Builders take one beat to done with an impact list, and cap repair at 3 rounds before the lead rethinks the brief. Motion checks run on frame strips and logged object positions, so the checkers judge motion rather than single stills.

Divergent option: drop the builder loop for one section. Have Idi rough-block it himself in a Theatre.js-style GUI, and agents only finish it. This costs his time and may break his 15-minute ratio. I list it so the option is on record.

Open gaps: no lyric-video primary source; no measured cost multiplier for animation; both 2026 repair-round studies are unreplicated.
