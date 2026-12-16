---
type: research
created: 2026-12-16
author: Agent w-agentic
scope: outside practice checked against aimv-process-plan-2026-12-16.md
---

# w-agentic: outside practice against the process plan of 2026-12-16

Read first: 29 pages opened anonymously on 2026-12-16 (list in section E). Evidence labels on every finding: MEASURED (the source counted or ran an experiment), REPORTS (the source describes its own experience), ASSERTS (stated without evidence), DOCUMENTED (official product documentation; describes intended behaviour, untested on this PC).

Limits of this file:
1. No source measured anything on video work. Every transfer from code to film is my inference, marked "transfer".
2. No source compared fresh sessions with one long conversation by experiment inside Claude Code. The mechanism is documented and one study measured quality against input length on simple tasks (B2.6, B2.7).
3. Vendor numbers stay labelled as the vendor's.
4. Nothing was run. Hook and setting behaviour comes from the docs and still needs the plan's first-hour test.

## A. Changes I would make to the plan

Ordered by value. Each names the plan line it changes.

A1. **P5 and D1: test the census on a film Idi already accepted before it judges anything.**
   1. Change: before pass 1, run the D1-bar census on the shipped KC film and on the p46 windows Idi has notes for. If it lists ship-bar faults on the film Idi shipped, the prompt is at fault and gets fixed; the film stays untouched. Put 6 to 10 of Idi's own past notes into the prompt as pass/fail examples with one line of reasoning each.
   2. Why: the old exit test passed 0 of 59 times. Anthropic's eval guide reads that pattern as a broken grader: "a 0% pass rate across many trials ... is most often a signal of a broken task" and "create a reference solution: a known working output that passes all graders". The harness author calibrated his evaluator "using few-shot examples with detailed score breakdowns". Hamel Husain builds the judge prompt from the one domain expert's pass/fail critiques.
   3. Sources: B1.4, B1.2, B1.9. Labels: REPORTS (all three). Transfer.
   4. Confidence: medium-high that the practice is right; unknown how many examples a frame-reading census needs.

A2. **P5: the census returns classes, a verify step runs before any card is written, and an empty list is a valid answer.**
   1. Change: every census item carries one class: BLOCKER (clears D1), NIT (logged, no card), PRE-EXISTING (present in the last film Idi watched and absent from his notes; logged, no card). A second cheap step re-opens each BLOCKER at full size and drops what it cannot confirm. The prompt says "zero items is a valid report" and "cannot tell from frames" is a valid verdict.
   2. Why: Claude Code's review product runs find, then "a verification step checks the candidate findings ... and filters out false positives", then ranks as Important, Nit, Pre-existing. The Claude Code best-practice page: "A reviewer that's asked to find problems will always find something. If you fix every finding, you end up with extra abstraction layers." The eval guide: "give the LLM a way out, like providing an instruction to return Unknown". PRE-EXISTING also retires rule 16 of r-state section 8 (new or older than this round).
   3. Sources: B1.6, B1.7, B1.4. Labels: DOCUMENTED, ASSERTS, REPORTS. Transfer.
   4. Confidence: high on the structure; the under-1 % wrong-finding figure for the review product is Anthropic's own and is left out of the argument.

A3. **P5 gates: add a blast-radius gate, so a fix cannot change frames outside its card.**
   1. Change: every card already has a time range (P2). After a fix renders, a script diffs the new segment against the previous film outside that range. Any difference above the grain floor rejects the fix before assembly, with the frame numbers in the message. Zero tokens.
   2. Why: fixes caused 53 % of new faults by 12-13. Carlini hit the same thing ("Claude started to frequently break existing functionality each time it implemented a new feature") and fixed it with a pipeline that blocks commits which break earlier tests. Spotify added a judge for agents that changed things "outside the scope of the prompt"; it vetoes about a quarter of sessions. Playwright's snapshot test is the standard form: reference image, pixel threshold, explicit update command.
   3. Sources: B3.5, B1.10, B3.7. Labels: REPORTS, MEASURED (Spotify's internal count; Spotify says it has no eval of that judge), DOCUMENTED. Transfer.
   4. Confidence: high. This is the one change aimed at the largest measured cause in period 2.

A4. **Section 3.2 point 2 and B2: name the hook for each repeated rule; process rules go first.**
   1. Change: rules 1 to 9 of r-state section 8 (30 to 35+ repeats each) become hooks in B2, before any content rule. Mapping:
      1. Builder goes idle with cards queued (7 nudges): `TeammateIdle` or `SubagentStop` hook reads the card list and exits 2 with "card X is yours". Agent stays working.
      2. "Commit after each fix", "flash gate PASS", "segment ends match" (30+ each): `TaskCompleted` or `SubagentStop` hook refuses to close a card whose receipt fields are empty (commit hash, gate result file).
      3. "Never overwrite a delivered file", "never delete the render lock", "no background waits": `PreToolUse` deny with the reason, same mechanism as the PC light.
      4. Rules restated in every brief: `SubagentStart` hook injects a rules map of about 100 lines as `additionalContext`; briefs stop carrying rules.
      5. Every refusal message states the fix, since the message is what the agent reads next.
   2. Why: the hooks reference states "Hooks from settings files ... also run inside subagents", and documents each event above with block semantics. OpenAI's team: "Because the lints are custom, we write the error messages to inject remediation instructions into agent context" and "When documentation falls short, we promote the rule into code". Their single large instruction file "failed in predictable ways"; they replaced it with a map of about 100 lines.
   3. Sources: B3.1, B3.2. Labels: DOCUMENTED, REPORTS.
   4. Confidence: high that the events exist as written; medium that all fire in this team's session type (plan risk 2 stands). The Stop-type hooks carry a documented cap of 8 consecutive blocks, which bounds a bad hook.

A5. **D6: use the documented auto-continue for 5-hour limits; weekly limits need an outside start.**
   1. Change: D6 a splits in two.
      1. 5-hour limit: run the pass lead as an interactive terminal session. Claude Code then "waits in the open session and continues the task on its own after the limit resets", default on for subscription sessions, capped at 3 continuations.
      2. Weekly limit, or a lead that runs as a background session: the docs say the wait is absent ("Background sessions and `-p` runs: the menu row isn't available") and never starts for "a reset more than 24 hours away". Here a Windows scheduled start at `rate_limits.seven_day.resets_at` opens a new session from the handoff file. Until that start is proven, D6 b applies to weekly stops only.
      3. A `StopFailure` hook (fires with `error: rate_limit`) writes the stop and the reset time to a file for the STOPPED banner. Zero tokens.
   2. Why: the 66.8-hour gap followed a limit stop with no resume. The plan lists the scheduled start as untested; the docs already name where the built-in path works and where it does not.
   3. Sources: B5.3, B3.1. Label: DOCUMENTED.
   4. Confidence: high on the doc text; untested on this PC under psmux.

A6. **Section 3.2 point 4: score the checker in both directions, and put the census itself on trial.**
   1. Change: keep the planned score (of Idi's notes, how many the census listed) and add its mirror (of the census BLOCKERs, how many Idi noticed). Cost to Idi: at most 5 known-fault pins per pass, one tap each, "saw it" or "did not". After 2 passes, a census with no BLOCKER that Idi confirmed gets deleted under P8 and the scripted gates plus Idi's watch remain.
   2. Why: a recall-only score rewards longer lists, which is the 320-STOP failure again. Eval guide: "One-sided evals create one-sided optimization." Husain: "report the judge's True Positive Rate and True Negative Rate separately"; with rare failures a judge that always says pass reaches 95 % agreement. Harness author on evaluators: worth the cost only "when the task sits beyond what the current model does reliably solo". Cursor removed a quality-control role that "created more bottlenecks than it solved".
   3. Sources: B1.4, B1.9, B1.2, B1.11. Label: REPORTS. Transfer.
   4. Confidence: medium. The plan's section 4.1 tells Idi to skip known faults; this change asks for 5 taps instead. That is a ruling for Idi (D2).

A7. **P2 and section 3.2 point 3: the card list is JSON, agents may change two fields, and the done-state is agreed before work.**
   1. Change: one JSON file (or JSON lines), written only through the tool. A builder may set `status` and `receipt`. Time range, done-state and the check that proves it are fixed when the card is created; the builder confirms it can run that check before starting.
   2. Why: Anthropic's harness: agents "edit this file only by changing the status of a passes field"; "the model is less likely to inappropriately change or overwrite JSON files compared to Markdown files"; all items start as failing so nobody can "declare the job done". The later harness added a "sprint contract: agreeing on what done looked like ... before any code was written".
   3. Sources: B2.1, B1.2. Label: REPORTS.
   4. Confidence: medium-high. The JSON-over-Markdown claim is one team's observation, with no count published.

A8. **P9, P10 and risk 3: three token leaks the plan does not name.**
   1. Subagent cache lifetime. DOCUMENTED: subagents "get five minutes even on a subscription"; the main conversation gets one hour. A builder or checker that waits longer than 5 minutes on a render rebuilds its whole context on return. Change: set `subagentPromptCacheTtl` to `1h` (or `experimental.cacheTtl: 1h` in the agent file) and compare one checker run before and after. How cache writes weigh against plan limits is undocumented, so the saving is unknown until measured.
   2. Images. DOCUMENTED: a 1920x1080 frame costs 2,691 tokens on current models; a 1920x1080 contact sheet of 16 tiles costs the same 2,691 by the docs' formula, which is 168 per frame (my arithmetic). Past the request's image limits Claude Code "removes a batch of the oldest images", and "the next request reprocesses the conversation from the earliest of those messages onward". Change: census reads contact sheets first, full-size frames only for suspects, with an image budget per checker and a new checker per window group. Last loop: 233 images and 19 M cache-read tokens per run.
   3. Wake-ups of a large lead. DOCUMENTED: each cross-session message, scheduled task and background check-in is "a new turn" that sends the full context. Change: builders report by writing the card file; the collector watches it; the lead reads the list at set points. The 15-second collector stays a script. A `/loop` in the lead would send the lead's full context on every fire.
   4. Sources: B5.1, B5.2, B5.4. Confidence: high on mechanics, unmeasured on size.

A9. **Section 3.1 points 1, 2 and 7: three supported data feeds, plus labels and a forecast on the page.**
   1. Usage: the status line receives `rate_limits.five_hour` and `rate_limits.seven_day` with `used_percentage` and `resets_at` (subscribers, after the first response), plus `prompt_cache` and context percentage. A status line script that copies its input JSON to a file on `refreshInterval` is a zero-token official usage feed. It needs one interactive session open; the docs are silent on background sessions, so the plan's fallback stays.
   2. Session state: `claude agents --json --all` is "the supported way to read session state from outside Claude Code" (`state`, `status`, `waitingFor`). The same page calls the files under `~/.claude/jobs/` "not a stable interface".
   3. Tokens per agent: local OpenTelemetry export (`OTEL_METRICS_EXPORTER=console` or a collector on localhost) reports `claude_code.token.usage` with `agent_id`. Optional; the transcripts already hold it.
   4. Panels worth copying from community tools (B4): a provenance word beside every usage number (official, estimate, stale); a forecast line ("at this pace the 5-hour window fills at HH:MM, the week on DAY"); a "near limit" state that blocks new heavy cards.
   5. Ledger: the collector appends daily token totals to its own file. Transcripts are swept on a schedule (`cleanupPeriodDays`); that sweep erased the KC totals (plan risk 6).
   6. Sources: B4.1 to B4.7. Label: DOCUMENTED for 1 to 3 and 5; tool READMEs for 4.
   7. Confidence: high on fields; medium on what a background-only setup can see.

A10. **B2 guards: the render lock carries an owner and a heartbeat.**
   1. Change: the lock file holds the owner's process id and a timestamp renewed every minute. The collector clears a lock whose owner is dead or silent for 3 minutes and shows the lock on the page. The 3-hour expiry goes.
   2. Why: stale locks idled builders on 12-10 and 12-12. Cursor reports the same failure with agent-held locks: "Agents would hold locks for too long, or forget to release them entirely"; "agents could fail while holding locks". Carlini's lock files worked because git arbitrated them.
   3. Sources: B1.11, B3.5. Label: REPORTS.
   4. Confidence: high.

A11. **P2 and P3: a try has a size.**
   1. Change: a card carries a budget (turns or tokens) beside its 2 tries, and builder agent files set `maxTurns`. At the cap the builder returns partial work and the card goes to P3.
   2. Why: "Agents struggle to judge appropriate effort for different tasks, so we embedded scaling rules in the prompts" (Anthropic research system). "Claude can't tell time and, left alone, will happily spend hours" (Carlini). Cursor: "Agents occasionally run for far too long." The docs: at `maxTurns` "Claude Code returns its output marked as partial". `/goal` docs give the same advice: "include a turn or time clause".
   3. Sources: B1.3, B3.5, B1.11, B3.3. Labels: REPORTS, DOCUMENTED.
   4. Confidence: medium; the right number is unknown and should come from pass 1's per-card token counts.

A12. **P6 and P7: the delivery asks Idi at most 3 time-coded questions.**
   1. Change: beside the known-faults list, the delivery names up to 3 places where jep wants Idi's judgment, each with a time code and one question.
   2. Why: a production-tracking vendor's guide to studio dailies (review sessions of unfinished shots): "The quality of feedback an animator receives reflects the quality of their question"; flag known issues upfront; tie each note to "a timecode and screenshot"; "treating a note as unresolved until someone marks it done"; "feedback comes from a single clear authority". One studio's note history showed "the exact same note three or four times".
   3. Source: B6.1. Label: ASSERTS, with anecdotes from the vendor's customers. Vendor blog.
   4. Confidence: low-medium. Smallest change on the list.

## B. Findings per question

### B1. How harnesses decide done, bound loops, and stop endless findings

B1.1 Anthropic, Justin Young, "Effective harnesses for long-running agents", 2025-11-26. https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents . REPORTS.
   1. Two failures named: the agent tries to do everything at once; a later agent "would look around, see that progress had been made, and declare the job done".
   2. Fix: a feature list of 200+ items, all marked failing at the start; one feature per session; a feature flips to passing only after an end-to-end test "as a human user would".
   3. "Done" is therefore a count over a fixed list written before the work. No reviewer opinion formed after the work can reopen it.

B1.2 Anthropic, Prithvi Rajasekaran, "Harness design for long-running application development", 2026-03-24. https://www.anthropic.com/engineering/harness-design-long-running-apps . REPORTS; cost tables are MEASURED on single runs (n=1 each).
   1. Builder and evaluator agree on a contract per chunk before work. "Each criterion had a hard threshold, and if any one fell below it, the sprint failed."
   2. Out of the box "Claude is a poor QA agent": it found real issues then "talk[ed] itself into deciding they weren't a big deal". Tuning method: read the evaluator's logs, find where its judgment differs from the author's, edit the prompt; "several rounds".
   3. Later version: one evaluator pass at the end of each build round; the published run shows 3 build and QA rounds. The post states no cap rule. QA rounds cost $3.09 to $4.06 against builds of $5.88 to $71.08.
   4. "I regularly saw cases where I preferred a middle iteration over the last one." More rounds did not always give a better result.
   5. The evaluator "is not a fixed yes-or-no decision. It is worth the cost when the task sits beyond what the current model does reliably solo."
   6. "Claude can't actually hear, which made the QA feedback loop less effective with respect to musical taste." Applies directly to a frame-reading checker of a music video.
   7. Method for pruning a harness: "removing one component at a time and reviewing what impact it had".

B1.3 Anthropic, "How we built our multi-agent research system", 2025-06-13. https://www.anthropic.com/engineering/multi-agent-research-system . Mixed.
   1. MEASURED on their data: multi-agent systems use about 15x the tokens of chat, single agents about 4x. Token use alone explained 80 % of performance variance on one browsing benchmark (their analysis; I found no replication).
   2. REPORTS: effort rules written into prompts (1 agent with 3 to 10 tool calls for a simple lookup, up to 10+ subagents for complex work) because agents misjudge effort.
   3. REPORTS: one judge call returning a 0.0 to 1.0 score and a pass/fail grade "was the most consistent and aligned with human judgements"; several judges were tried and dropped.
   4. REPORTS: judge "the correct final state" and a few checkpoints; do not validate every step.
   5. REPORTS: subagents write results to files and pass "lightweight references" back.

B1.4 Anthropic, "Demystifying evals for AI agents", 2026-01-09. https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents . REPORTS.
   1. A 0 % pass rate over many trials "is most often a signal of a broken task, not an incapable agent".
   2. "A good task is one where two domain experts would independently reach the same pass/fail verdict."
   3. A reference solution proves that the graders can be passed.
   4. "Test both the cases where a behavior should occur and where it shouldn't. One-sided evals create one-sided optimization."
   5. Order of preference: "deterministic graders where possible, LLM graders where necessary", humans to calibrate.
   6. LLM judges need "a way out" ("Unknown") and regular calibration against the human expert.
   7. "It's often better to grade what the agent produced, not the path it took."
   8. "You won't know if your graders are working well unless you read the transcripts."

B1.5 Anthropic, "Building effective agents", 2024-12-19. https://www.anthropic.com/engineering/building-effective-agents . ASSERTS.
   1. Evaluator-optimizer loops fit "when we have clear evaluation criteria, and when iterative refinement provides measurable value".
   2. Period 2 had the second condition fail: visible faults fell while rounds rose.

B1.6 Claude Code docs, Code Review. https://code.claude.com/docs/en/code-review.md and https://code.claude.com/docs/en/code-review-pull-requests.md . DOCUMENTED.
   1. Stages: several agents search, "a verification step drops false positives", the rest are deduplicated and ranked.
   2. Three classes: Important ("should be fixed before merging"), Nit, Pre-existing.
   3. A new review is skipped when "no Important finding from the earlier review is still open".

B1.7 Claude Code docs, best practices. https://code.claude.com/docs/en/best-practices.md . ASSERTS (vendor guidance).
   1. Review prompt example ends "report gaps that affect correctness and skip style", with the warning quoted in A2.
   2. A reviewer agent restricted to read tools "can't edit anything, and that limit is enforced by Claude Code rather than requested in a prompt".

B1.8 Claude Code docs, `/goal`. https://code.claude.com/docs/en/goal.md . DOCUMENTED.
   1. A separate model checks the completion condition after every turn, "so completion is decided by a fresh model rather than the one doing the work".
   2. Bounding: "include a turn or time clause in the condition, such as `or stop after 20 turns`".
   3. The evaluator reads only the conversation; it runs no commands.

B1.9 Hamel Husain, "Using LLM-as-a-Judge For Evaluation: A Complete Guide", 2024-10-29. https://hamel.dev/blog/posts/llm-judge/ . REPORTS (consulting cases).
   1. One "principal domain expert" defines quality. For this team that is Idi.
   2. Binary pass/fail plus a written critique; 1 to 5 scales are called "a sign of a bad eval process".
   3. The expert's critiques become few-shot examples in the judge prompt.
   4. One case (Honeycomb): over 90 % agreement with the expert after 3 prompt iterations. Single case, no replication claimed.
   5. "Criteria drift" (cited from Shankar et al.): people define their criteria by grading outputs, so criteria cannot be fully fixed in advance. Supports P7's watch-then-note loop.

B1.10 Spotify Engineering, "Background Coding Agents: Predictable Results Through Strong Feedback Loops (Honk, Part 3)", 2025-12 (date from the URL). https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3 . REPORTS, one MEASURED count.
   1. Deterministic verifiers first; they run "with the stop hook" in Claude Code before a result may leave.
   2. Verifiers "abstract away much of the noise" and return short parsed output.
   3. An LLM judge compares the change with the original prompt to catch scope creep. "Out of thousands of agent sessions, the judge vetoes about a quarter of them. When that happens, the agent is able to course correct half the time." Spotify adds: "We have yet to invest in evals for our judge."

B1.11 Cursor, Wilson Lin, "Scaling long-running autonomous coding", 2026-01-14. https://cursor.com/blog/scaling-agents . REPORTS.
   1. Flat self-coordination through a shared file with locks failed: "Twenty agents would slow down to the effective throughput of two or three."
   2. Without ownership "work churn[ed] for long periods of time without progress".
   3. Working shape: planners write tasks, workers own one task to completion, "a judge agent determined whether to continue, then the next iteration would start fresh".
   4. "Many of our improvements came from removing complexity rather than adding it."
   5. Open problems they still list: agents that "run for far too long"; "periodic fresh starts to combat drift and tunnel vision".

B1.12 OpenAI, Ryan Lopopolo, "Harness engineering: leveraging Codex in an agent-first world", 2026-02-11. https://openai.com/index/harness-engineering/ . REPORTS; throughput numbers are self-reported (about 1,500 merged changes, 3.5 per engineer per day).
   1. "Minimal blocking merge gates ... corrections are cheap, and waiting is expensive." They add that this "would be irresponsible in a low-throughput environment".
   2. "Our bottleneck became human QA capacity"; the scarce resource is "human time and attention".
   3. When an agent struggles: "what capability is missing, and how do we make it both legible and enforceable for the agent?" The fix was "almost never try harder".

### B2. State that survives restarts

B2.1 Anthropic (B1.1). REPORTS.
   1. Files: `feature_list.json` (pass flags), `claude-progress.txt` (log), `init.sh` (how to start and smoke-test), git history.
   2. Session-start ritual: print the working directory, read the progress file and the last 20 commits, read the list, run a basic end-to-end test before new work. The test catches a broken state left by the last session.
   3. Session-end ritual: commit with a descriptive message, update the progress file, leave a state "appropriate for merging".
   4. JSON chosen over Markdown for the list (A7).

B2.2 Anthropic (B1.2). REPORTS.
   1. Context reset with "a structured handoff that carries the previous agent's state and the next steps" beat in-place summarising for Sonnet 4.5.
   2. With Opus 4.5 the author dropped resets and ran "one continuous session across the whole build" with automatic compaction. So the case for resets depends on the model.
   3. Agents talked through files: "one agent would write a file, another agent would read it".

B2.3 Nicholas Carlini (Anthropic), "Building a C compiler with a team of parallel Claudes", 2026-02-05. https://www.anthropic.com/engineering/building-c-compiler . REPORTS; totals MEASURED (about 2,000 sessions, about $20,000).
   1. New session per task in a loop; each agent "will spend significant time orienting itself", so READMEs and progress files are "updated frequently with the current status".
   2. Task claims are text files in `current_tasks/`, arbitrated by git.
   3. Stuck agents "maintain a running doc of failed approaches".

B2.4 OpenAI (B1.12). REPORTS.
   1. "Anything it can't access in-context while running effectively doesn't exist." Rulings made in chat must land in the repository.
   2. Layout: a map file of about 100 lines, `exec-plans/active` and `exec-plans/completed` with "progress and decision logs", a debt tracker.
   3. A recurring agent checks docs for staleness; linters check cross-links and freshness.

B2.5 Geoffrey Huntley, "Ralph Wiggum as a software engineer", 2025-07-14. https://ghuntley.com/ralph/ . REPORTS (one practitioner, strong opinions, no counts).
   1. A shell loop feeds the same prompt to a new session each time. "One item per loop."
   2. The same two things load every loop: the plan file (`fix_plan.md`) and the specs.
   3. The main context works "as a scheduler"; expensive reading goes to subagents; only one subagent runs build and tests, to avoid "bad form back pressure".
   4. His claim that output quality "clips" near 147k to 152k tokens is his own observation on an older model.

B2.6 Chroma, "Context Rot: How Increasing Input Tokens Impacts LLM Performance", July 2025. https://research.trychroma.com/context-rot . MEASURED.
   1. 18 models; task difficulty held constant while input length grew; "model performance degrades as input length increases, often in surprising and non-uniform ways".
   2. Tasks were simple retrieval and text-replication tasks. No coding or agent task was measured. Chroma sells a retrieval database. I found no independent replication.

B2.7 Claude Code docs, costs. https://code.claude.com/docs/en/costs.md . DOCUMENTED.
   1. "Claude Code sends your full conversation with every request, and each time Claude uses tools it sends another request carrying that batch of tool results." A one-line question late in a day-long session "still draws usage for the whole conversation".
   2. "`/compact` reads the conversation it summarizes, so compacting a large context is itself a large request. When you want a fresh start instead of continuity, `/clear` costs nothing."
   3. This is the documented mechanism behind the plan's 97 % figure. Evidence type for "fresh sessions cost less": mechanism plus this team's own count; no outside experiment found.

B2.8 Dex Horthy (HumanLayer), "Advanced Context Engineering for Coding Agents". https://www.humanlayer.dev/blog/advanced-context-engineering . Date not shown in the text I extracted. REPORTS (two anecdotes, one admitted failure).
   1. Keep context use at 40 to 60 % and restart from a written progress file: goal, approach, steps done, current failure.
   2. "Subagents are about context control."
   3. Claimed result: 35k lines in 7 hours by two engaged people; a second 7-hour attempt on another codebase "did not go well". The author's numbers, two cases.

### B3. Repeated instructions into mechanical checks

B3.1 Claude Code docs, hooks reference. https://code.claude.com/docs/en/hooks.md . DOCUMENTED.
   1. Scope: "Hooks from settings files, managed policy settings, and plugins also run inside subagents"; inputs carry `agent_id` and `agent_type`.
   2. `PreToolUse`: can block a tool call with a reason.
   3. `SubagentStart`: cannot block; can add `additionalContext` "before its first prompt".
   4. `SubagentStop`: `decision: "block"` with `reason` keeps the subagent working; receives `last_assistant_message` and the transcript path.
   5. `TaskCompleted`: exit 2 means "the task is not marked as completed and the stderr message is fed back". Fires only where the Task tools exist.
   6. `TeammateIdle`: exit 2 means "the teammate receives the stderr message as feedback and continues working". Agent teams only; teams are experimental.
   7. `Stop`: receives `background_tasks`, which separates "session is done" from "paused waiting for background work". Cap: after 8 consecutive blocked stops Claude Code "overrides the next block and ends the turn".
   8. `StopFailure`: fires on API errors with `error` values including `rate_limit` and `server_error`; output ignored; made for logging and alerts.
   9. `SessionStart` on resume reports `context_tokens`, `prompt_cache_likely_expired` and `estimated_cache_write_usd`: the cost of resuming a stale conversation, before the first request.
   10. `asyncRewake`: a background hook that exits 2 "wakes an idle session immediately".
   11. `Notification` type `idle_prompt` fires in terminal and background sessions about 60 seconds after Claude finishes with no input.
   12. Prompt and agent hook types exist (an LLM decides); agent hooks are marked experimental and the docs say to prefer command hooks.
   13. Hooks may live in a subagent's own frontmatter and then run only while that subagent runs.

B3.2 OpenAI (B1.12). REPORTS.
   1. Custom linters and structural tests enforce a small set of invariants; error text carries the fix.
   2. "Human taste is captured once, then enforced continuously."
   3. Their weekly cleanup day ("every Friday (20 % of the week) cleaning up AI slop") "didn't scale" and was replaced by recurring background cleanup tasks with small reviews "in under a minute".
   4. "Enforce boundaries centrally, allow autonomy locally."

B3.3 Claude Code docs, sub-agents. https://code.claude.com/docs/en/sub-agents.md . DOCUMENTED.
   1. An agent file can fix `model`, `tools`, `maxTurns`, `hooks`, `skills` (preloaded in full), `omitClaudeMd`, `effort`, `experimental.cacheTtl`.
   2. Builders and checkers defined as files carry their rules and limits without a brief restating them.

B3.4 Claude Code docs, costs (B2.7). DOCUMENTED.
   1. A `PreToolUse` hook may rewrite a command (`updatedInput`), for example to trim output to the last 100 lines.

B3.5 Carlini (B2.3). REPORTS.
   1. "The task verifier [must be] nearly perfect, otherwise Claude will solve the wrong problem."
   2. Test output: "at most ... a few lines"; details to a log; "write ERROR and put the reason on the same line so grep will find it"; precompute summary statistics.
   3. A fast mode samples 1 % or 10 % of tests, fixed per agent, so runs stay short and regressions stay detectable.
   4. Regressions from new work were stopped by a pipeline that blocks them.

B3.6 Spotify (B1.10). REPORTS. Verifiers run from the stop hook; a failed verifier blocks the hand-off.

B3.7 Playwright docs, visual comparisons. https://playwright.dev/docs/test-snapshots . DOCUMENTED. Reference screenshots are stored; later runs compare with a pixel threshold (`maxDiffPixels`, `threshold`); references change only by an explicit update command.

### B4. Observability on one machine

B4.1 Claude Code docs, status line. https://code.claude.com/docs/en/statusline.md . DOCUMENTED.
   1. Fields: `rate_limits.five_hour` and `seven_day` (`used_percentage`, `resets_at`), `context_window.used_percentage`, `prompt_cache`, cost, model.
   2. `rate_limits` "appears only for claude.ai Pro, Max, and Ultra subscribers ... only after the first API response in the session".
   3. `refreshInterval` re-runs the script on a timer, useful "while a coordinator waits on background subagents".

B4.2 Claude Code docs, agent view. https://code.claude.com/docs/en/agent-view.md . DOCUMENTED.
   1. `claude agents --json --all`: `state` is one of `working`, `blocked`, `done`, `failed`, `stopped`; `blocked` "always means the session needs something from you".
   2. "Background sessions consume your subscription usage the same as interactive sessions, so running ten agents in parallel uses quota roughly ten times as fast."
   3. For a session's own progress words: "have it write a file of its own".

B4.3 Claude Code docs, monitoring. https://code.claude.com/docs/en/monitoring-usage.md . DOCUMENTED.
   1. `CLAUDE_CODE_ENABLE_TELEMETRY=1`; exporters `otlp`, `prometheus`, `console`. A localhost collector needs no account.
   2. Metrics include `claude_code.token.usage`, `claude_code.cost.usage`, `claude_code.active_time.total`; events carry `agent_id` and `parent_agent_id`.

B4.4 disler, claude-code-hooks-multi-agent-observability. https://raw.githubusercontent.com/disler/claude-code-hooks-multi-agent-observability/main/README.md . README read.
   1. Shows: live event timeline per agent and session, a "live pulse" activity chart, filters by app, session and event type, a transcript viewer.
   2. Data path: hook scripts, HTTP POST, Bun server, SQLite, WebSocket, Vue page.
   3. Licence: no LICENSE file at the repository root (404) and none stated in the README.
   4. Needs: `ANTHROPIC_API_KEY` listed as required. That breaks this PC's billing rule. Ideas only; do not install.

B4.5 simple10, agents-observe. https://raw.githubusercontent.com/simple10/agents-observe/main/README.md . README and LICENSE read.
   1. Shows: every hook event, agent parentage, search, session replay, token and cost per session.
   2. Data path: hooks, a small CLI, API server with SQLite, React page on localhost:4981.
   3. Licence: MIT. No account. Requires Docker and Node.

B4.6 hoangsonww, Claude-Code-Agent-Monitor. https://raw.githubusercontent.com/hoangsonww/Claude-Code-Agent-Monitor/master/README.md . README read.
   1. Shows: fleet dashboard, sessions, activity feed, Kanban, parent-child agent trees, tool-flow graphs, compaction analysis, cost estimates, alerts.
   2. Data path: native hooks plus transcript discovery; SQLite; binds to 127.0.0.1; "does not require cloud credentials".
   3. Licence: MIT badge in the README. Large dependency set (Node 22, Express, React).

B4.7 Usage and pacing tools.
   1. Maciek-roboblog, Claude-Code-Usage-Monitor. https://raw.githubusercontent.com/Maciek-roboblog/Claude-Code-Usage-Monitor/main/README.md . MIT; `pip install`; local files only. Takes official `rate_limits` from the status line and falls back to labelled local estimates; labels every number `official`, `local_estimate`, `experimental` or `unknown`; `--once` exits 0 ok, 10 near limit, 11 limit hit; writes a state JSON; keeps an opt-in local history "so history can outlive Claude's 30-day cleanup".
   2. sirmalloc, ccstatusline. https://raw.githubusercontent.com/sirmalloc/ccstatusline/main/README.md . MIT. Widgets: block (5-hour) usage and reset timer, block forecast, weekly limit timer, cache timer, cache misses and miss causes. Some widgets read usage with the account's stored credentials, so check before use.
   3. ryoppippi, ccusage. https://raw.githubusercontent.com/ryoppippi/ccusage/main/apps/ccusage/README.md . MIT. Daily, weekly, monthly and per-session token reports "from local data".
   4. yunusemrgrl, claudedash. https://raw.githubusercontent.com/yunusemrgrl/claudedash/main/README.md . MIT; marked deprecated by its author. Idea worth keeping: context-health warnings at 65 % and 75 % per agent.

### B5. Usage limits on a subscription

B5.1 Claude Code docs, prompt caching. https://code.claude.com/docs/en/prompt-caching.md . DOCUMENTED.
   1. Cache lifetime by request type on a subscription inside plan usage: main conversation one hour; "everything else" (subagents, workflows, teammates, forks, compaction) five minutes. Settings `promptCacheTtl` and `subagentPromptCacheTtl` take `5m` or `1h`.
   2. Each model has its own cache. A model switch mid-session "recomputes the entire request". So model mixing belongs at the agent boundary: one model per agent for its whole life.
   3. A subagent starts its own cache; a fork reads the parent's.
   4. "Sessions you run in parallel in the same directory build matching prefixes and can read each other's cache."
   5. Image accumulation triggers batch removal and a reprocess (quoted in A8).
   6. A new Claude Code version rebuilds the cache on the first turn; `DISABLE_AUTOUPDATER=1` controls when.

B5.2 Claude Code docs, costs (B2.7) and best practices (B1.7). DOCUMENTED and ASSERTS.
   1. Model choice: "specify `model: haiku`" for simple subagent tasks; "Use Sonnet for teammates."
   2. "Agent teams use approximately 7x more tokens than standard sessions when teammates run in plan mode." Vendor figure, method not given.
   3. Keep the always-loaded instruction file "under 200 lines"; move workflow detail to skills that load on demand.
   4. `/usage` attributes plan usage to subagents, skills and plugins and flags long context and cache misses once they pass 10 % of usage.
   5. A subagent "first has to gather context your conversation already had, so it can end up slower".
   6. On judge models Husain says the choice must rest on agreement with the expert (B1.9). So a cheaper checker model is a test to run on the A1 examples, with the result deciding.

B5.3 Claude Code docs, usage-limit wait. https://code.claude.com/docs/en/interactive-mode.md (section "Wait for a usage limit to reset") and https://code.claude.com/docs/en/errors.md . DOCUMENTED.
   1. Session and weekly allowances drain together: "A single burst of heavy activity, such as a large workflow fanout, can exhaust the weekly allowance before the session window resets."
   2. Automatic continue: on by default in interactive subscription sessions; setting `autoContinueAtUsageLimit`; stops after three continuations; after a sleep longer than about 30 minutes it waits for Enter.
   3. Never starts for a reset more than 24 hours away, in Remote Control or teammate sessions.
   4. Absent in background sessions and `-p` runs. The wait also ends when a session moves to the background or exits.
   5. In the continued task permission prompts still stop it.

B5.4 Claude platform docs, vision. https://platform.claude.com/docs/en/build-with-claude/vision.md . DOCUMENTED.
   1. Cost is `ceil(width/28) x ceil(height/28)` visual tokens. Current models: long edge up to 2,576 px, at most 4,784 tokens per image; older tier 1,568.
   2. Table values: 1920x1080 costs 2,691; 3840x2160 costs 4,784; 1000x1000 costs 1,296.
   3. "Downsample images before sending to control token costs."
   4. More than 20 images in one request brings a stricter size limit per image; the docs advise staying at or under 3,000 px per side.

B5.5 Claude Code docs, scheduled tasks. https://code.claude.com/docs/en/scheduled-tasks.md . DOCUMENTED.
   1. Session-scoped tasks "only fire while Claude Code is running and idle"; no catch-up for missed fires.
   2. Each fire is a turn in that session and sends its full context (B2.7).
   3. For unattended runs the docs point to cloud or Desktop scheduled tasks. The cloud kind cannot reach this PC's files or GPU.

### B6. Human-in-the-loop cadence

B6.1 CGWire (maker of the Kitsu production tracker), Basile Samel, "Animation Dailies Best Practices". https://blog.cg-wire.com/manage-dailies . Date not shown. ASSERTS with customer anecdotes; vendor blog.
   1. Unfinished work is reviewed on a fixed rhythm; the artist marks known issues and asks one specific question.
   2. Order and time budget are published before the session; biggest problems first.
   3. One voice gives notes. Notes carry a time code and a screenshot. A note stays open until someone marks it done.
   4. Reported cost of skipping these: the same note given three or four times on one production.

B6.2 OpenAI (B1.12). REPORTS. Humans "prioritize work, translate user feedback into acceptance criteria, and validate outcomes". Agents record a video before and after a fix as proof. Most cleanup reviews take under a minute.

B6.3 HumanLayer (B2.8). REPORTS. "A bad line of a plan could lead to hundreds of bad lines of code"; human attention goes to research and plans first. Transfer: Idi's verdict on the rough, the 30 s proof and the 90 s preview outweighs any later frame check.

B6.4 Cursor, "Expanding our long-running agents research preview", 2026-02-12. https://cursor.com/blog/long-running-agents . ASSERTS. Long-running agents "propose a plan and wait for approval", because "a slightly wrong assumption can turn into a completely incorrect solution by the end".

B6.5 Anthropic (B1.3, B1.4). REPORTS. "Human evaluation catches what automation misses." "Once the system is robust, it's sufficient to use human review only occasionally."

B6.6 Gap: I found no source that measured how often a human should see whole output against fragments. The plan's own KC and PA record (7 whole-film views in 14 days against 2 in 45) is stronger evidence than anything published that I could open.

## C. Things the plan already does that sources support

1. P1, finite list set before the work: Anthropic feature list (B1.1).
2. P2, done-state checkable by frame or script: sprint contract with testable criteria (B1.2); "verification targets" (B5.2).
3. P3, stop after two failed tries: the harness author had the builder "refine the current direction ... or pivot" after each evaluation (B1.2).
4. P5, scripted gates before any model check: "deterministic graders where possible" (B1.4); Spotify's verifier order (B1.10).
5. P5, one check with no fix loop after it: single end-of-round evaluator pass (B1.2); "skip style" warning (B1.7).
6. P6, ship with a known-faults list inside 48 hours: "corrections are cheap, and waiting is expensive" (B1.12); dailies practice of flagged known issues (B6.1).
7. P7, Idi as the single judge: "principal domain expert" (B1.9); "single clear authority" (B6.1).
8. P8, each retro deletes a rule: "removing one component at a time" (B1.2); "removing complexity rather than adding it" (B1.11); the failed giant instruction file (B1.12).
9. P9, new conversation per pass from a handoff file: B2.1, B2.2, B2.5, B2.7; Cursor's "periodic fresh starts" (B1.11).
10. P10, self-contained cards for 2 builders: workers that own one task and do not coordinate (B1.11); "each teammate owns a different set of files" (agent teams doc).
11. Section 3.2 point 2, a fault class seen twice becomes a check: "we promote the rule into code" (B3.2).
12. Section 3.2 point 3, one channel through files: agents communicating through files (B2.2); references passed in place of content (B1.3).
13. Section 3.2 point 4, checker scored against Idi: "calibrated with human experts" (B1.4, B1.9).
14. Section 3.3, the light enforced by a hook: `PreToolUse` deny (B3.1).
15. Section 3.4, janitor on a schedule with small batches: OpenAI's recurring cleanup tasks (B3.2).
16. Section 2, next video starts with rough, proof and preview verdicts: plan review as the highest-value human step (B6.3, B6.4).
17. D3, 20 % to process work: OpenAI spent the same 20 % by hand and then automated it (B3.2). The source supports the share only while the work removes work.
18. B1 capped at one session: "find the simplest solution possible" (B1.5).

## D. Searches that found nothing useful

1. Max plan usage rules from the help centre: the article address returned by search answered 404 to an anonymous fetch. Left uncited. Third-party pages on limits gave conflicting claims about peak-hour throttling; unused.
2. Reddit: skipped by rule.
3. Fresh sessions against one long conversation, measured for cost or quality in coding agents: no experiment found. Only the mechanism (B2.7) and a simple-task study (B2.6).
4. Film or animation review cadence from a primary studio source: search returned book summaries and secondary blogs about Pixar; none was a primary account, so none is cited. One vendor guide used (B6.1).
5. How plan limits weigh cache reads, cache writes and images: undocumented in every page opened.
6. Whether hooks, the status line and `rate_limits` work inside background sessions: the hooks page mentions background sessions only for the `idle_prompt` notification and the worktree hook. Plan risk 2 stays open.
7. Cursor's long-running agents post: product announcement, no mechanism beyond "plan first, agents check each other".
8. A published harness with a stated round cap for evaluator and fixer loops: none found. Caps appear as a documented Stop-hook limit (8), a `/goal` turn clause, and `maxTurns`; no post gives a tested number of review rounds.

## E. Pages opened (all HTTP 200, no login)

1. anthropic.com/engineering: effective-harnesses-for-long-running-agents; harness-design-long-running-apps; multi-agent-research-system; effective-context-engineering-for-ai-agents (2025-09-29; "context rot", compaction, note-taking, subagents returning condensed summaries); demystifying-evals-for-ai-agents; building-c-compiler; building-effective-agents.
2. code.claude.com/docs/en: hooks; costs; prompt-caching; statusline; monitoring-usage; sub-agents; agent-teams; agent-view; scheduled-tasks; interactive-mode; errors; goal; best-practices; code-review; code-review-pull-requests.
3. platform.claude.com/docs/en/build-with-claude/vision.
4. openai.com/index/harness-engineering.
5. cursor.com/blog/scaling-agents; cursor.com/blog/long-running-agents.
6. engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3.
7. ghuntley.com/ralph; hamel.dev/blog/posts/llm-judge; humanlayer.dev/blog/advanced-context-engineering; research.trychroma.com/context-rot; blog.cg-wire.com/manage-dailies; playwright.dev/docs/test-snapshots.
8. raw.githubusercontent.com READMEs: disler/claude-code-hooks-multi-agent-observability; simple10/agents-observe (plus LICENSE); hoangsonww/Claude-Code-Agent-Monitor; Maciek-roboblog/Claude-Code-Usage-Monitor; sirmalloc/ccstatusline; ryoppippi/ccusage; yunusemrgrl/claudedash.
