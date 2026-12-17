---
type: research
created: 2026-12-17
author: Agent research-E
parent: "[[projects/XCOM/new-mods-2026-12-17]]"
---

---
type: research
created: 2026-12-17
author: Agent research-E
---

# Research E: 3855117878, 3855454353, 3856105799

Sources: Steam public API GetPublishedFileDetails (dates, descriptions), workshop page HTML via curl (required items), comments and changelog pages (curl). WebFetch got HTTP 429 on every Steam page; curl worked for most pages until Steam rate-limited again. Pages that failed are named per mod. Raw copies: C:/Users/jep/.claude/jobs/dd8af2e8/tmp/E/.

Dependency check against modindex.tsv. Local file checks under the workshop folder and the local Mods folder (C:/Program Files (x86)/Steam/steamapps/common/XCOM 2/XCom2-WarOfTheChosen/XComGame/Mods).

---

## 1. 3855117878 [WOTC]SquadMove (Zeberko_PL)

**1. Basics** (API, high)
- Created 2026-12-12, updated 2026-12-16 (2 change notes). 117 subs at fetch.
- Hold left mouse (or LB+RB on controller), point at a tile, release: every soldier who can move goes to its own free tile around the target (default 5x5 zone). Remembers the target across turns. Optional "move and overwatch" mode. Enemy safeguard blocks the move when an enemy is seen; 12-16 update added stealth protection (blocks moves that break concealment through doors, windows, detection zones), partial-squad option, wall-side grouping.
- Page credits "Co-creator: Claude (AI, Anthropic)".

**2. Required items** (page HTML, high)
| Required | In modindex.tsv | Note |
|---|---|---|
| 667104300 Mod Config Menu | yes, active | description calls MCM optional; page lists it as required |
| 1134256495 CHL stable | no | beta 1796402257 installed: normal, handled |
| 2534737016 Alien Hunters CHL stable | no | beta 2635921321 "[WOTC][BETA] Alien Hunters Community Highlander v1.32.1" installed, same version. Installed mods 2726953893 and 3208771302 already list 2534737016, so this red dependency already exists in the list. Same handling as CHL (medium-high) |

No blockers.

**3. Mid-campaign** SAFE (author, page text, high for the statement): "does not change the campaign state, so you can add it to an existing save and remove it. We recommend doing so outside a mission." No commenter reports of save problems (6 comments read, all 2026-12-13 to 12-16).

**4. Overlap**
- No other squad-move mod in modindex.tsv (grep: squad move, group, formation, follow, pickup; high).
- 1306820727 Evac Now: places an evac zone (one class, X2Actor_EvacZoneTarget_EN). Coexists (medium).
- Commenter Marcus suggests "[WOTC] Request Pickup" as an alternative: not installed (grep "pickup", high). Author replies SquadMove serves a wider purpose.
- 3002469584 Gotcha Again Redux overrides XComTacticalController (PerformPath) and XComPathingPawn (local XComEngine.ini, high). SquadMove claims no class replacement. If SquadMove issues moves through the controller's PerformPath, Gotcha's override runs on each soldier's path. Likely coexists; untested (inference, low).

**5. Incompatibilities named**
- Author: mods using the same buttons (LMB hold, Y, LB+RB, Esc/B during selection) or changing tactical movement controls; "use only one similar squad movement mod". No named mod. No installed mod overrides XComTacticalInput (the only hit, XComTacticalInput_LW, is commented out; high).

**6. Other**
- No ModClassOverrides (author, page text; not verified locally since not downloaded).
- Left-mouse hold 0.30 s is the default trigger: a slow click becomes a squad move. Changeable in MCM ("Left mouse button trigger", "Hold time to trigger").
- Commenter 8feet: "Little janky.. But promising". RambelZambel asked about concealment; the 12-16 update added stealth protection in response (author comment + changelog, high).
- Brand new (5 days old), 2 updates in 4 days: expect further changes.
- Discussions: no topics.

**Verdict: ADD WITH ACTION** (add between missions per author; in MCM check the LMB hold time so normal clicks do not trigger squad moves).

---

## 2. 3855454353 Smart Auto Reload (Darquan)

**1. Basics** (API, high)
- Created 2026-12-13, updated 2026-12-16 (6 change notes, all without text). 86 subs.
- When a soldier shoots, overwatches or hunkers down with an action to spare and a weapon below full, it reloads first, inside the same action. Fork of Iridar's [WOTC] Automatic Reload (2595660540) with case fixes: rockets, Steady Weapon, melee charge, Traverse Fire, Quick Zap, Rapid Deployment, Serial. Auto-Loader free reloads are never spent.

**2. Required items** (page HTML, high)
| Required | In modindex.tsv |
|---|---|
| 1134256495 CHL stable | no; beta 1796402257 installed, handled |
| 667104300 Mod Config Menu | yes, active |

No blockers.

**3. Mid-campaign** SAFE (author, page text, high for the statement): "Can be added or removed from a running campaign." No commenter reports either way (2 comments, neither about saves).

**4. Overlap**
- 2595660540 Iridar's [WOTC] Automatic Reload: NOT installed (modindex.tsv grep and workshop folder absent, high). This is the mod the author says to replace; nothing to disable.
- 1124843260 [WOTC] Free Reload Anytime (-bg-): adds a "Free Reload" ability using Auto-Loader charges, costs no action (local Src + Localization, high). Different mechanic. Smart Auto Reload says it never spends Auto-Loader free reloads, so the two should coexist (author statement high; interaction untested, medium).
- No other auto-reload mod found (grep "reload", "automatic", high). 1127491931 "Mod Everything Reloaded" and 1123865738 "Katana Pack Reloaded" match by name only.

**5. Incompatibilities named**
- Author: do not run with Iridar's Automatic Reload. Not installed.
- Commenter "Democracy's Inquisitor" asked how it differs from Iridar's; author answered with the case list. Nothing else.

**6. Other**
- "Made for LWOTC, should be compatible with WOTC" (author). This campaign is WOTC with Amalgamation, so vanilla-WOTC behaviour is the author's expectation, untested by him by the wording (medium).
- Class overrides: unknown (no local copy; page silent; low).
- Inference (low-medium): the exception list covers vanilla/LW perks that make an action free. This modlist has hundreds of perks from Mitzruti, Amalgamation specs and others that make shots or overwatch free or non-turn-ending. Any such perk outside the author's list may cost a reload action you meant to keep, the same class of bug the author fixed for Quick Zap and Rapid Deployment. Watch the first few missions.
- Discussion topic "Request" exists; its page returned 429, not read.

**Verdict: ADD** (author states save-safe; no installed duplicate; watch for perks that make a shot free being followed by an unwanted reload).

---

## 3. 3856105799 GTS Class Preview for Amalgamation (author SteamID 76561197965068094; page credits list shiremct, h4ilst0rm, TeP, FearTheBunnies, Stormblessedfox as sources, author name not in API output)

**1. Basics** (API, high)
- Created 2026-12-14, updated 2026-12-14 (7 change notes within ~3 hours). 39 subs.
- Replaces the GTS rookie class pick with Choose-My-Class-style cards for Amalgamation combos: spec icons, starting abilities, weapons. Own randomizer: up to 10 combos per rookie (NumberOfClasses), each Primary/Secondary/Tertiary at most twice (MaxSame*), deterministic per rookie. Config file Config/XComGTSPreview.ini.

**2. Required items**
| Required | Source | In modindex.tsv |
|---|---|---|
| 1467643380 Choose My Class | page list | yes, active |
| 3313946064 Amalgamation Promotion Assistant | page list | yes, active |
| 2428993550 Amalgamation Classes WOTC | description only | yes, active |

No blockers. APA setting the author requires, `bEnableGTSAlternative=true`: true in the shipped APA config (3313946064/Config/XComUI.ini line 4, high). No user-level override found (Documents config folder not present at the expected path; medium).

**3. Mid-campaign** UNKNOWN (author silent; no comments found). The page HTML has no comment thread markers (comments possibly disabled); the comments, changelog and discussions pages all returned 429. Inference (low-medium): selection is deterministic per rookie with no stated save state, so it reads as UI-only.

**4. Overlap and conflicts (the main issue)**
- 1964389954 Xylth's GTS (WotC): author says "It is recommended to disable this mod to avoid overlapping functionality and potential conflicts." Installed and active. Xylth's listener rebuilds the UIChooseClass list and stores per-unit choices in a save component, XComGameState_Unit_XylthGTSWotC (local Src, high). Disabling it leaves those components orphaned in the save; usually tolerated, and 3752172917 Remove Missing Mods Redux is installed (inference, low-medium).
- **jepGTSFilter (local mod, jep-built 2026-09-28)**: filters the GTS list one frame after APA builds it, swapping out Amalgamation combos switched off by jepFixes DisableClass (1,259 `+DisableClass` lines in jepFixes/Config/XComAmalgamation.ini, high). It hooks every UIChooseClass screen except named CMC/SPARK subclasses and rewrites m_arrClasses + arrItems (local Src, high). GTS Class Preview runs its own randomizer over "the available Amalgamation class combinations". Two unknowns (low, no local copy): whether that randomizer honours NumInDeck 0, and whether jepGTSFilter's rewrite runs on (and visually breaks or is overwritten by) the new card screen. Worst plausible case: GTS offers combos Idi deliberately disabled.
- jepClassWeights (local): weights CMC promotion draws only (its own header). APA's GTS list already ignored them, so no change from adding this mod (medium).
- 3599901557 GTS Categorizer (beta): hooks UIOfficerTrainingSchool (the unlock purchase list), a different screen. Coexists (high).
- 3614829302 GTS Expander + bridges: GTS unlocks, different screen. Coexists (medium).

**5. Incompatibilities named**: Xylth's GTS (installed, see above); "other mods that modify the GTS class selection screen or its randomization" (installed: APA GTS alternative, which the mod requires; jepGTSFilter; Xylth's GTS). Vanilla/LWOTC class systems unsupported (not relevant).

**6. Other**
- Author warns: without APA the game may crash opening the GTS class screen. APA present.
- Config edit possible: NumberOfClasses and MaxSame* in XComGTSPreview.ini (would go in jepFixes or a local override, per jep convention).
- Very new: 3 days old, 39 subs, 7 updates in one afternoon, no visible comment history. Class overrides unknown (no local copy).

**Verdict: HOLD** (author recommends disabling installed Xylth's GTS 1964389954, a save-state mod, mid-campaign; and it may bypass jepGTSFilter, re-offering the 1,259 combos disabled in jepFixes. Action before adding: download, read its Src for NumInDeck handling and screen class, then decide Xylth removal).

---

## Verdicts
- 3855117878 SquadMove: ADD WITH ACTION (add between missions; set or confirm LMB hold trigger in MCM).
- 3855454353 Smart Auto Reload: ADD (Iridar's original not installed; Free Reload Anytime coexists).
- 3856105799 GTS Class Preview: HOLD (Xylth's GTS must go per author; unknown interaction with jepGTSFilter and the 1,259 DisableClass combos).
