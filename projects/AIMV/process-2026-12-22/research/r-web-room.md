---
type: reference
created: 2026-12-22
author: jep
project: AIMV
---

# Control room: a denser, livelier page

**Verdict: almost everything the page needs is already written to disk on this PC, for zero extra tokens.** Build five things first: content age on every panel, updates that leave the page intact, a "since you last looked" strip, the film timeline with stacked lanes, and a three-tier live feed.

How to read this: [H] high confidence, checked on this PC or read in the source. [M] medium. [L] low. "Snippet only" = seen in a search result, page not opened. Nothing in the control room was changed. No renders, no GPU use.

## 1. What is wrong with today's page (read 12-22, 14:03)

1. The label "page data 19 s old" is the age of the collector run. The collector is the loop in `server.py` that rebuilds all data every 15 s. No panel shows the age of its own content. [H]
2. Hand-fed content is old. `film.json` still describes film p46 at 292 s, while p47 (5:00) has been ready since 12-20 02:26. `budget.json` still says "pass 0 (setup)" from 12-16. The newest board card is from 12-19. The banner is from 12-20. [H]
3. Every 5 s the page throws away its whole content and writes it again (`innerHTML` in `render()`). Hover cards, open sections, text selection and scroll positions inside panels cannot survive that. **This must change before any interactive feature is added.** [H]
4. The board takes more than half the page: 48 cards in full text, 26 of them in one column. [H]
5. Dim text `#5d6877` has a contrast of 3.3 to 1 on the panel colour. The web accessibility minimum for normal text is 4.5 to 1 ([WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)). [H, computed]

## 2. Part A: what live data exists on this PC

Claude Code here is 2.1.355. The documented names I searched for all occur inside the installed program (`five_hour`, `used_percentage`, `SubagentStop`, `waitingFor`, `refreshInterval` and 20 others). [H] A name being present does not prove its behaviour.

| Source | What it carries | Freshness | Cost | Verdict |
|---|---|---|---|---|
| **Transcripts** (the log file each session and agent writes as it works): `~/.claude/projects/*/<session>.jsonl` and `<session>/subagents/agent-*.jsonl` | `timestamp`, `agentId`, `message.content[]` with `type: tool_use`, `name`, `input.description`, `input.file_path`; `message.usage` for tokens. Agent names and jobs sit in `agent-*.meta.json` | Seconds | Measured: 21 ms to read the tails of 10 active files and get 139 events | **Yes, best source.** 88 of 88 shell calls carried a plain description, such as "Read render, lock and checks scripts" [H] |
| **Job timeline**: `~/.claude/jobs/<id>/timeline.jsonl` and `state.json` | `at`, `state`, `detail`, `text`; in `state.json` also `fan[]` (running agents and shells: `kind`, `label`, `startedAt`, `doneAt`) and `inFlight.tasks` | Median gap 20 s | Tiny files | **Yes, with a fallback.** Already plain language: "Qf passes G4 with 0 flags; blind census G5q3 running". The docs say these files are "not a stable interface" ([agent view](https://code.claude.com/docs/en/agent-view.md)), so an update can break it [H] |
| `claude agents --json --all` | `id`, `name`, `state`, `status`, `pid`, `cwd`, `kind`, `startedAt`, `sessionId`; `waitingFor` when a session waits | At each call | 0.19 s a call | **Yes.** The supported way to read session state. The page calls it without `--all`, so finished sessions can drop out. It has no status sentence [H] |
| **Status line** (a small script Claude Code runs to draw its bottom line) | `rate_limits.five_hour` and `.seven_day`, each with `used_percentage` and `resets_at` | After each reply in that session; `refreshInterval` adds a timer | One tiny script run | **Yes for a session open in a terminal. Untested for background jobs.** I polled 40 times in 25 s during a background job and saw no status line process; a short run could slip between polls [M] |
| Plan percentages from anywhere else | Transcripts record only a limit that was hit: `quotaLimits` with `rateLimitType`, `resetsAt`, `status: rejected` (last: 12-19 07:50, `five_hour`) | At the hit | None | **No percentages.** Another tool's author says the same: plan limits go "only to its status line" ([pixel-agents](https://github.com/pablodelucca/pixel-agents)) [H for the files I searched] |
| **Hooks** (commands or web calls Claude Code fires on events) | All: `session_id`, `cwd`, `transcript_path`, `hook_event_name`; in agents also `agent_id`, `agent_type`; tools: `tool_name`, `tool_input`; `SubagentStop`: `last_assistant_message` | Instant | Runs on every matching event | **Yes, optional.** They fire in background jobs and their agents: our vault guard hook refused one of my own commands today [H]. The docs confirm it for agents ([hooks](https://code.claude.com/docs/en/hooks.md)) |
| Hooks by web call (`type: "http"`) to our own server | Same JSON, posted to `127.0.0.1:8777` | Instant | A dead server is a "non-blocking error" per the docs | **Untested.** Needs `settings.json`, which our guard closes to agents. Reading transcripts gives nearly the same data with no setting touched [M] |
| OpenTelemetry (a standard format for exporting program measurements) | `claude_code.token.usage`, `cost.usage`, `active_time.total` and more; can send `http/json` to a local address | Periodic | Needs environment settings and a receiver | **Possible, skip.** We already count tokens from transcripts. I found no plan percentage in it [M] |
| Git logs of the engine trees | hash, time, subject | At commit | One git call per tree | **Yes.** 7 trees read, all fine. Rate is high: 283 commits in 35.6 h [H] |
| `checks.sh` reports: `*/out/*/report.json` | `status` (GREEN or RED), `range` in song seconds, `gate[]`, `triage[]` with `t0`, `t1`, `check`; also `stills/` | At the end of a check | 23 files, up to 250 KB | **Yes.** Already placed in film time [H] |
| Census files (a census = a blind agent lists every fault it sees) `scratch/lead/v7/*/census/*.md` | Table rows with song time, fault text and "stop?" | At the end of a census | Small | **Yes.** I parsed 1,213 rows with times from 38 files. They cover the rebuilt sections; open, kitchen and chorus 3 have none [H] |
| His taps: `inbox.jsonl` | `t`, `kind`, `id`, `tap`, `text`, sometimes a time | Instant | None | **Yes.** 188 records. Only some map to film seconds [H] |
| Render progress | `written/total frames, fps, eta`, printed by `kc.sh` over one line | Live | None | **Partly.** It goes to the caller's output. A fixed progress file needs one line in the engine script. The render lock gives owner and age today [H] |
| File watching in standard Python | No built-in watcher; ask file sizes on a timer | 1 s | Tested: 30 files once a second, event in the client after about 0.64 s, CPU under what I could measure (below 0.2 % of one core) | **Yes** [H] |
| Server-Sent Events (one open connection on which the server pushes text) in standard Python | n/a | Under 1 s | One thread per open page | **Yes, tested** with `ThreadingHTTPServer`. Browsers allow 6 such connections per site over plain HTTP, all tabs together ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)), so only the main page should use it [H] |

Current cost: the server used 2,763 CPU seconds in 4 days, about 0.8 % of one core, helper programs not counted. The most expensive helper is `tasklist` at 0.59 s, started every 15 s. Lengthen that first when the light is red. [H]

**Two rules for using this data**
- Show only the `description` field. The `command` field can hold paths, keys and private text.
- Show AIMV sessions only, chosen by folder. Other projects run on this PC, some of them private.

## 3. Part B: what others do, and what the evidence says

### 3.1 Dashboards for coding agents (READMEs opened 12-22, stars from GitHub)

| Project | Method | Take | Leave |
|---|---|---|---|
| [claude-devtools](https://github.com/matt1398/claude-devtools), 4,096 stars | Reads the logs already on disk, no hooks | Same method as ours. Agent trees with time and tokens | Built to debug tool calls; too deep for Idi |
| [multi-agent-observability](https://github.com/disler/claude-code-hooks-multi-agent-observability), 1,602 | Hooks to a server, database, live page | Filters; auto-scroll that stops when you scroll | Its setup lists `ANTHROPIC_API_KEY`. **That breaks our billing rule.** A row and an emoji per tool call |
| [agents-observe](https://github.com/simple10/agents-observe), 749 | Plugin plus Docker | Replay of a session | Docker, and a plugin inside every session |
| [Claude-Code-Usage-Monitor](https://github.com/Maciek-roboblog/Claude-Code-Usage-Monitor), 8,836 | Captures the status line's plan percentages | Labels each number `official`, `local_estimate` or `unknown`; stale captures fall back to a labelled estimate | The rest |
| [agent-flow](https://github.com/patoles/agent-flow) | Moving node graph | File heat map idea | Constant motion; telemetry is on until you switch it off |
| [Claude-Code-Agent-Monitor](https://github.com/hoangsonww/Claude-Code-Agent-Monitor), 1,265 | Node, React, SQLite | Activity feed beside a board | A build chain we do not want |

None of them knows about a film, faults or a reviewer. I recommend borrowing ideas and installing none. [M, a judgement]

### 3.2 Other fields

- **Grafana** (server dashboards): give each dashboard a question, order from general to specific, drill down by links, and refresh only as often as the data changes ([best practices](https://grafana.com/docs/grafana/latest/visualizations/dashboards/build-dashboards/best-practices.md)). Practice advice, no measurements. [H that they say it]
- **NASA Open MCT** (mission control software): marks a value itself as stale. Its latest-value table gives the row an `is-stale` style ([source folder](https://github.com/nasa/openmct/tree/master/src/plugins/LADTable)). That is staleness per datum, which our page lacks. [H]
- **Google's reliability book**: alerts a human sees should be simple and show a clear failure; paging too often costs attention ([chapter 6](https://sre.google/sre-book/monitoring-distributed-systems/)). Experience, not a study. [H]
- **Bloomberg terminal**: very dense, with strong contrast to build a hierarchy, and small daily changes so users keep their habits. Snippet only, page refused my request. [M]
- **Production tracking**: Kitsu uses statuses, shots, playlists and a news feed ([Blender Studio guide](https://studio.blender.org/tools/user-guide/kitsu)). A contact sheet view (several frames per shot in a grid) is snippet only. ShotGrid: I found only marketing pages.
- **Frame.io** (video review): two versions side by side, linked zoom, a drag slider and a pixel difference view, the last two for still images ([help](https://help.frame.io/en/articles/9952618-comparison-viewer)). [H]
- **Game HUDs**: the "kill feed" is the nearest cousin of our live feed: short lines, newest first, gone in seconds, nothing important lives only there. General knowledge, no source opened. [L]

### 3.3 Evidence: measured versus claimed

| Topic | Measured | Limits | Use here |
|---|---|---|---|
| **"What changed" table** | St. John, Smallman and Manes 2005, 35 people watching a simulated air picture. An automatic change table linked back to the map was 57 % faster than no tool and had zero misses. High-speed replay was worse than nothing ([paper](https://www.interruptions.net/literature/St_John-HFES05b.pdf)) | By the tool's makers, one task. A later study found the same tool made detection worse and raised workload when people also had other tasks ([abstract](https://cognitiveresearchjournal.springeropen.com/articles/10.1186/s41235-016-0033-4)) | "Since you last looked": short, linked to the timeline, shown when he returns, silent otherwise [H] |
| **How a message appears** | McCrickard et al. 2003. A slow fade (9 s between items) was the best all-round choice for a side display; fades were noticed sooner than moving tickers. No display type changed browsing time ([paper](https://people.cs.vt.edu/mccricks/papers/mccs03.pdf)) | Tickers gave better recall in the first experiment. Old screens, web browsing task | Fade new lines in once. No scrolling ticker [M] |
| **Small charts** | Heer, Kong and Agrawala 2009. Line charts 24 px high were read about 1.1 s faster than larger ones with little loss; below 24 px errors grew ([paper](https://hci.stanford.edu/courses/cs448b/w09/Heer-Horizon.pdf)) | 6.8 mm on a 14 inch laptop, value comparison only | Sparklines (word-sized line charts) at least 24 px high, about 48 px in sofa mode [M] |
| **Change blindness** | People miss changes when the change itself is hidden by a cut, a blink or looking away | Well replicated in general; I read it through the 2005 paper | He will look away for hours, so a highlight that has faded cannot help him. The strip must hold the change [H] |
| **Alarm load** | Industry targets: under 1 alarm per 10 minutes in normal running, under 10 in the first 10 minutes of an upset, priorities about 5 % high, 15 % medium, 80 % low ([ABB on EEMUA 191](https://library.e.abb.com/public/72f20c70c7b44d889d463db81df5c38d/SCADA%20Alarm%20Management%20White%20Paper.pdf)) | A guideline from process plants, "rough estimates" in ABB's words | A budget for feed lines that ask for attention [M] |
| **Toasts** (pop-ups that vanish) | GitHub's design system says they are "not recommended": they go unread and cannot be reviewed ([Primer](https://primer.style/accessibility/toasts/)) | Guidance, not a study | Every vanishing line also lands in a log [H] |
| **Bullet graph, one screen** | Few: a bar with a target and shaded ranges replaces gauges ([spec](https://www.perceptualedge.com/articles/misc/Bullet_Graph_Design_Spec.pdf)); his first pitfall is a dashboard that spills over one screen ([paper](https://www.perceptualedge.com/articles/Whitepapers/Common_Pitfalls.pdf)) | Expert argument. I found no effect size | Use for drive and plan usage [M] |
| **Calm technology** | Weiser and Brown: information that moves easily between the edge of attention and the centre ([essay](https://calmtech.com/papers/designing-calm-technology)) | An essay with no test | The calm state should look calm [M] |
| **Situation awareness** | Endsley: see it, understand it, project it forward. Snippet only | A model, widely used and debated | Each panel answers: what is it, is that good, what comes next [M] |
| **Sparklines, data density** | Tufte's claim. His page refused my request, so uncited here | I know of no direct test of "more density is better" | The Heer numbers above carry the decision [M] |

## 4. The live feed

### 4.1 Real rates, from the 35.6 hours of pass 1a

| Event | Count | Per 10 min |
|---|---|---|
| Tool calls by 52 agents | 10,914 | 51 |
| Lead status sentences | 401 | 1.9 |
| Engine commits | 283 | 1.3 |
| Census files | 38 | 0.18 |
| Refused renders (light red or yellow) | 33 | 0.15, with up to 13 in one 10 minute burst over the whole log |
| His taps and notes | 7 | 0.03 |

**So a raw event stream, which most agent dashboards show, would be 51 lines every 10 minutes.** Milestones alone stay under the 1 per 10 minutes target. [H for the counts; borrowing the alarm target is my judgement]

### 4.2 Three tiers

| Tier | What enters | How it looks | How long | Expected share |
|---|---|---|---|---|
| **1. Needs you** | A film or review page is ready; a session is `blocked`; a question for him | Amber, fixed at the top, count in the browser tab title | Until he acts or it is resolved. Never fades | about 5 % |
| **2. Milestone or problem** | Check result, census done, new film file, section accepted, commit group, plan limit hit and its return time, drive under a floor, agent silent too long | One line, coloured mark by kind, thumbnail when it has a film time | Full brightness for 10 minutes, then normal text; leaves the panel after 24 h; in the log for good | about 15 % |
| **3. Now** | The latest description of each running agent | **One line per agent, replaced in place.** Never stacks | Turns grey after 3 minutes of silence; gone 10 minutes after the agent ends | about 80 % |

### 4.3 Rules

1. **Wording**: who, did what, where in the film, result. 90 characters at most. "Verse 1 passed all checks (0:09 to 0:33)". Code names become plain names through a small table (G4 → "layout check"). Unknown code names are shown as they are and logged, so the table can grow.
2. **Grouping**: same kind and same place within 10 minutes = one line with a count. "Render waited for you to finish playing, 13 times". Commits: one line per section per hour.
3. **No tokens**: lines come from templates and from descriptions the agents write anyway. No model is called to write the feed.
4. **Log**: tiers 1 and 2 go to `data/feed.jsonl` for good. Tier 3 is never stored; the transcripts hold it.
5. **Hover** pauses the fading and shows the source and exact time. Click opens the detail. New lines never move the line under the pointer; they wait behind a "3 new" button.
6. **Spoiler rule.** `film.json` has `faults_hidden: true` today: known faults are held back until he has watched. The feed and every lane must obey it. They may say "census finished: 48 rows" and must hold back time, text and thumbnail until he taps "I have watched it". Even a count tells him a little; whether that is acceptable is his ruling.

## 5. The film timeline as the page's spine

One shared time axis at full width, 0:00 to the end. Every lane uses it, so a vertical line means the same moment in all of them.

| Lane | Shows | Source today | Ready? |
|---|---|---|---|
| Frames | The film strip | `cr.py strip FILM` | Yes, run by hand; still p46. Should run when a new film file appears |
| Status | Built, checked, accepted, per section | `film.json` | Yes, hand-fed |
| Checks | Newest GREEN or RED per stretch | `report.json` `range`, `status` | Yes |
| Census | Heat strip (a row of cells, darker = more) of stop rows | Census tables | Yes, held back by the spoiler rule |
| His taps | Violet marks: notes, accepts | `inbox.jsonl`, `accepted[]` | Partly; new taps need a film time |
| Last render | Age of the newest picture for each stretch | Clip file names and times | Partly; names vary |
| Tokens | Output tokens per section | Agent description matched to a section | Estimate only [L]. Label it so |

- **Hover**: a line through all lanes, a 320 px thumbnail, and one row per lane in words. 300 frames at 320 px, one per second, should be about 5 MB [M, estimate]. Make them once per film, while the light is green.
- **Click** pins the card. **Double click** opens the section page. **Drag** starts a note with that time range.
- The section edges in `film.json` were set for the 292 s film. Check them against p47 first.

## 6. Ranked features

Effort: S = under 100 lines, M = 100 to 300, L = more. Plain HTML, CSS and JavaScript, no build step, standard Python server.

| # | Feature: what he sees | What it answers | Source, exists today? | Hover, collapse, feed | Effort | Risk |
|---|---|---|---|---|---|---|
| **1** | **Content age on every panel**: a small "2 min" or "3 days, by hand". Amber past its limit; past twice the limit the panel greys out and says so | Can I trust this? | File times and `updated` fields: yes | Hover: source, who feeds it, limit | S | Shows embarrassing ages on day one. That is its job |
| **2** | **Updates that leave the page intact**: only changed values are redrawn, pushed by the server | Why did my open card close? | Server, tested: yes | Makes every hover and collapse possible | M | A connection per tab; polling stays as fallback |
| **3** | **Since you last looked**: one strip on return, at most 7 rows in order of importance, each linked to its place | What happened while I was away? | Snapshot of `state.json` compared with now: yes | Row hover lights its panel; "seen" clears; empty = "nothing new since 13:36" | M | Must detect a real return: page visible and a mouse move after 10 idle minutes |
| **4** | **Film timeline with stacked lanes** (section 5) | Where does the film stand, by place? | Four of seven lanes: yes | Hover thumbnails, click to pin, lanes fold | L; first version M | Wrong section edges; spoilers |
| **5** | **Live feed in three tiers** (section 4) | What is happening now? | Transcripts, reports, census, taps, git: yes | As in 4.3 | M | Noise. Watch the count per hour in the first week |
| 6 | **Your move**: one panel, the things only he can do, each with its age and minutes needed | Do I owe anything? | `watch.json`, `blocked` sessions, open rulings: yes | Hover: why it waits. Empty = calm text | S | A wrong entry costs trust; every entry clears itself |
| 7 | **Board as a compact table**: one line per card, columns as counts, Done folded | What is queued? | `cards.json`: yes, hand-fed | Click unfolds a card; the page remembers what is open | S | Cards still need feeding; #1 shows it |
| 8 | **Plan usage burn**: two bullet bars (5 hours, week), a mark for "now" in the window, a forecast, and a label: official, estimate or stale | Will the work stop tonight? | Bars are already coded in the page; needs the status line script to save a copy: untested in background jobs | Hover: history and reset time | S to M | Old numbers look current without the label |
| 9 | **Storyboard view**: 13 sections as a grid of 3 frames each, status on the border | What does the film look like now? | `sec-*.jpg`, `cr.py strip`: yes | Hover steps through frames; key `B` | M | Stale frames; each shows its film number |
| 10 | **Section page**: frames, latest check, census rows, his notes and rulings, commits, for one section | Tell me everything about verse 4 | Files yes; rulings by `cr.py reg window` | Drill-down, back with `Esc` | M | Long text; two levels at most |
| 11 | **Agent lanes**: last 12 hours, one bar per agent, breaks where it was silent | Who worked, who is stuck? | Transcript times, `fan[]`: yes | Hover: job, tokens, last line | M | 52 agents in one job; fold the finished ones |
| 12 | **Silent agent alarm**: running, but nothing written for 15 minutes | Is something hanging? | Transcript age and `state`: yes | Goes to tier 2 | S | Long renders look silent; skip while the lock is held |
| 13 | **Sparklines, 24 px high**: drive, GPU, tokens per hour, stop rows per census round | Better or worse? | Drive history yes; the others must start recording | Hover: value at that time | S to M | Few points at first |
| 14 | **Are the fix rounds converging?** Small multiples (the same small chart repeated per section) of stop rows per round | Is the fixing working? | `convergence.md`, census files: yes | Hover: round and notes | M | Different checkers count differently. Label it "trend" |
| 15 | **Before and after on hover**: old frame, new frame at one moment | What did the fix change? | Two strips needed; the older film may be cleaned up | Hold a key to switch | M | Needs frames from both films, made while green |
| 16 | **Tab title and icon**: "(2) your move", dot in the state colour | Do I need to open it? | Same as #6 | n/a | S | None |
| 17 | **Sofa mode** (key `S`): 5 facts and the timeline, large | What is up, from the couch? | All of the above | No hover needed | S | Two layouts to keep working |
| 18 | **Game mode**: set by the red light. Slower updates, no thumbnails loaded, no fades | n/a | `light`: yes | One line: "quiet while you play" | S | None |
| 19 | **Shortcuts**: `?` list, `/` filter, `1` to `7` lanes, `J` `K` move through the feed, `Esc` closes | Faster hands | n/a | `?` shows them all | S | Must be off while he types a note |
| 20 | **Filter box** over feed, cards and rulings | Where was that? | Yes | Filters as he types | S | None |
| 21 | **Tokens by job**: bars per agent and per day | Where does the plan go? | `Tally` in `server.py`: yes | Hover: output against re-reads | S | Ruling of 12-20: budgets are for information. So no red and no target line |
| 22 | **Next PC job card**: what, minutes, "waits for green" on the 12 hour bar | When will it need my PC? | `heavy.json`: hand-fed, empty | Hover: what it uses | S | Wrong estimates; show the last real duration beside it |
| 23 | **Panels that fold and remember**, in this browser | Less of what I do not read | Browser storage | The title line keeps its key number | S | A folded alarm must still show its mark |

**Build first: 1, 2, 3, 4 (frames, status, checks, taps), 5.** Items 6, 7, 16 and 23 are small and fit the same round. 1 comes first because it makes every later panel honest. 2 comes second because 3, 4 and 5 depend on it.

**The bigger fix behind #1**: remove hand feeding where a file already knows the answer. A new `PA-v7-film-p*-1080p.mp4` can set film, length and watch list. A GREEN report can move the check lane. Then "by hand" remains only on banner and cards.

## 7. Look, sofa distance, cost

**Colour, dark** (contrast on panel `#141a22`, computed): text `#e9edf2` 14.9, second text `#a3aebd` 7.8, dim `#8390a1` 5.4, good `#45c480` 7.9, wait `#f0b23c` 9.3, problem `#ff6b63` 6.3, info `#5fb4ff` 7.9, his `#b49bff` 7.6, film `#3cc7bf` 8.4. All pass 4.5 to 1.

**Colour, if "light palette" meant a light theme** (on white): text `#1b222c` 16.0, second `#566274` 6.2, good `#1c7a47` 5.4, wait `#8f5a00` 5.8, problem `#c2302b` 5.6, info `#1d63b8` 6.0, his `#6a45c9` 6.3. Recommendation: dark by default, because the film is dark and the room may be too. Offer light as a switch later.

- One colour, one meaning. Violet is his, amber waits on him, red is a problem. Everything normal stays grey. A shape or a word goes with each colour, for viewers who confuse red and green.
- **Type**: Segoe UI, already installed. Three sizes: 24 for key numbers, 15 for text, 12.5 for labels. Digits of equal width (`font-variant-numeric: tabular-nums`) so numbers do not jitter.
- **Nicer for little work**: fewer borders, one panel shade, 8 px spacing steps, real frames as the only decoration.

**65 inch 4K at the sofa.** One screen pixel is 0.375 mm. I do not know his distance or Windows scaling, so these are sums. [H for the arithmetic]
- At 2.5 m, today's 14 px text is 5 arc minutes high at 100 % scaling (an arc minute is 1/60 of a degree of vision) and 10 at 200 %. A handbook chapter gives 20 to 22 as safely legible and 16 to 18 as acceptable (snippet only).
- 16 arc minutes at 2.5 m needs about 22 px at 200 % scaling, or 30 px at 150 %.
- Microsoft's TV guidance is lower: 15 effective pixels at 200 % for main text, 12 for minor text ([guide](https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv)).
- So one layout cannot serve both. Normal mode for a mouse within a metre. Sofa mode at 22 to 28 px, nothing hidden behind hover, content 5 % away from the edges.

**Hover rules** ([WCAG 1.4.13](https://www.w3.org/WAI/WCAG22/Understanding/content-on-hover-or-focus.html)): closes with `Esc`, the pointer can move onto the card, it stays until he leaves. Nothing he must know lives only in a hover ([NN/g](https://www.nngroup.com/articles/tooltip-guidelines/)). Built-in `title` tips are slow and tiny on a TV; replace them.

**Cheap while he plays**
1. No endless animations and no pulsing dots. One fade per new line, using `opacity` only.
2. No blur filters. Blur is costly GPU work that grows with its radius ([Chrome team](https://developer.chrome.com/blog/animated-blur/)). The current page has glow shadows on dots; drop them.
3. When the page is hidden, close the connection and stop timers. The browser reports hidden when a window fully covers the page ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)). On a second monitor beside the game it stays visible, which is why #18 follows the light.
4. Red light: collector every 60 s and `tasklist` every 60 s. The game's end is then noticed up to a minute late.
5. Draw the lanes once on a canvas (a plain drawing surface) and redraw only on change.
6. I did not measure the page's GPU use beside a game. Measure it before and after on a green evening. [open]

## 8. Popular features to refuse

| Refuse | Why |
|---|---|
| Raw tool-call stream | 51 lines per 10 minutes here |
| Moving node graph of agents | Constant motion, and it answers a developer's question |
| Sounds, voice, system pop-ups | They break into a game or a film. The tab title is enough |
| Toasts as the only carrier | Unread when he is away |
| Scrolling ticker | Always in motion, and slower to notice in the 2003 study |
| Round gauges | More space than a bullet bar for the same number |
| Replay of the last hours | Worse than no tool in the 2005 study |
| Summaries written by a model for the page | Costs tokens; the agents already write a line |
| Buttons or a box that steers jep | He ruled it out today. Existing inputs (light, taps, notes) stay |
| Scores, streaks, "productivity" | Intent file: counters are never shown to him as a score |
| Drag-and-drop layout | Much code for one user. Folding covers it |
| Installing a ready dashboard | API key, Docker, Node or hooks in every session |

## 9. Open points

1. **Does the status line run in a background job?** Test: let the script save `rate_limits` with a time, then watch the file during a background job. No setting changes, about 5 lines. If it does not run there, the number refreshes only while a terminal session is in use, and the label must say so.
2. The job timeline files may change with any update. If they vanish, the feed falls back to transcripts.
3. Tokens per film section is a guess until agent descriptions carry a section name. A naming rule would fix it for free.
4. My "stop row" count (346 of 1,213) comes from a simple text match. Use it as a rough figure.
5. For Idi to rule: may the feed show fault counts before he has watched? Recommendation: counts yes, places and text no.
