---
type: research
created: 2026-12-17
author: Agent research-D
parent: "[[projects/XCOM/new-mods-2026-12-17]]"
---

---
type: research
created: 2026-12-17
author: jep (agent D)
---

# Research D: 4 new XCOM 2 WotC mods (3852212355, 3852223408, 3852352403, 3852375493)

## Sources and access log
- Workshop HTML pages (item, changelog, discussions): **HTTP 429 every attempt** (WebFetch x5, curl x8). Required-items sidebars, changelogs and discussion threads were NOT read.
- Item text, dates, tags, subs: anonymous Steam Web API `ISteamRemoteStorage/GetPublishedFileDetails/v1` (200 OK). Raw: `C:/Users/jep/.claude/jobs/dd8af2e8/tmp/D/details.json`.
- Comments: anonymous `steamcommunity.com/comment/PublishedFile_Public/render/<creator>/<id>/` (200 OK). Raw: `.../tmp/D/c_<id>.json`. 3852212355 = 0 comments, 3852223408 = 0, 3852352403 = 14, 3852375493 = 11.
- 3Ring source: public GitHub repo linked from the page, `github.com/3Ring/xcom2-3Ring-Fixes` (README + XComEngine.ini read raw).
- Local: `modindex.tsv`, workshop folders under `C:/Program Files (x86)/Steam/steamapps/workshop/content/268500/`. None of the 4 IDs is installed (folders absent, high).
- "Required items" below = the Requirements section of each description. The sidebar could not be read; it may differ (medium).

---

## 1. 3852212355: [WOTC] 3Ring's Bugfixes and Optimizations

**1. Identity.** Author 3Ring (SteamID 76561198028576016). Created 2026-12-07 02:39 UTC, updated 2026-12-07 03:17 UTC. 73 subs. Tags: UI, bugfix, UltraWide, performance (API, high).
Does (page text): a toggle pack, every fix OFF until enabled in MCM. Fixes: ultrawide HUD click-through, ultrawide view widening, Geoscape icon click hitting the wrong neighbour, fast soldier list sorting (25-row sort ~90 ms to 3 ms), MCM tooltip display/wrap.

**2. Requirements.**
| Required | ID | Installed? |
|---|---|---|
| X2WOTC Community Highlander (stable) | 1134256495 | No; BETA 1796402257 installed = handled per brief (high) |
| Mod Config Menu | 667104300 | Yes, active (high) |
No blockers.

**3. Mid-campaign.** Author: "Safe to add or remove mid-campaign." (page text, high that it says so). Zero comments, so zero user reports. Inference: it holds no gamestate classes in its file list (GitHub tree: UI/input/listener classes only), so the claim is plausible (medium). Label: **SAFE (author claim, unconfirmed by users)**.

**4. Redundancy/overlap.**
| Installed mod | ID | Relation |
|---|---|---|
| Instant tooltips (RemoveTooltipDelay) | 2809616244 | Coexist. Overrides `UITooltipMgr`; 3Ring's MCM tooltip fix uses a watcher, no shared override (local ini; medium) |
| Detailed Soldier Lists Redux | 2832773856 | Coexist with caveat. Overrides `UIPersonnel_SoldierListItem` (rows). 3Ring fast lists reuse rows; page Known issues: "another mod's marker can lag. Close and reopen the list." DSL rows are exactly such markers (inference, medium) |
| DSL Redux Sort Options Plugin | 2857715600 | Coexist. Uses `IsA()` checks, which still match 3Ring's subclasses (local Src `UISL_DSLDataSorting.uc`, high) |
| robojumper's Squad Select | 1122974240 | Coexist; no override of `UIPersonnel_SquadSelect` found (local grep, high) |
| No ultrawide or Geoscape click-fix mod installed | none | No duplicate (index grep, high) |
| Author's older mods | none in index | none |
No duplicate of anything installed.

**5. Incompatibilities named.** Author: any other mod overriding `XComTacticalInput`, `XComHeadquartersInput`, `UITacticalHUD_AbilityContainer`, `UITacticalHUD_MouseControls`, `UIPersonnel_Armory`, `UIPersonnel_SquadSelect`. LWOTC needs add-on 3852223279.
Local check (all `*.ini` ModClassOverrides across 1,089 folders + jep local mods):
- None of the 6 classes is actively overridden (high).
- `[WotC] Mod Config Menu` 667104300: `XComTacticalInput` override present but commented out (`;+ModClassOverrides`) (high).
- `[WOTC] CommanderHUD` 3505513412: `UITacticalHUD_MouseControls` override commented out; its subclass is never spawned in its Src (high).
- LWOTC 2683996590: not installed (high).
- Mods that cast or wrap `XComTacticalInput` at runtime (F1 Shortcut 3708752404, Ability Shortcuts 3710791132, Yet Another F1 934236622, Debug Camera Redux 3817729073, Commands UI 3820228421 bindings ini): they cast `PC.PlayerInput` or chain the `OnReceivedNativeInputKey` delegate; a subclass passes both (local Src, medium). LWOTC itself ships an `XComTacticalInput` subclass the same way, so this pattern is known to work (inference, medium).
- README warns: a UIScreenListener bound to exactly `UIPersonnel_Armory`/`UIPersonnel_SquadSelect` misses the overridden screen. Local Src grep found no such exact-class listener; SSAAT 1529472981, DSL, DSL Sort, Virtual Range 3734202351 and Standardised Resources Bar 2276175904 use casts, `IsA`, `Spawn`, or have the entry commented out (high for mods with Src; mods shipped without Src unchecked, low).

**6. Other.**
- 6 ModClassOverrides (GitHub `3RingFixes/Config/XComEngine.ini`): the 6 classes above. Two lines are written ModClass-first, on purpose, so AML does not flag LWOTC (README). Side effect: AML's conflict view will not show them (inference, medium).
- Overrides stay installed with toggles off; the overridden functions then pass straight to stock (README, high on the claim).
- Fit for Idi's setup: he plays at 4K on a 16:9 TV (memory, medium). The click fix and ultrawide view target non-16:9 only (README: "At non-16:9 wide resolutions"), so they do nothing useful here. Useful toggles: Fast lists, Geoscape icons, MCM tooltips.
- Brand new: 10 days old, one update, 0 comments, 0 user verification (high).
- Adds hook events (`OverrideConfirmAbility` etc.) other mods can listen to; nothing installed listens yet (inference, high).
- Repo also contains a DSL add-on (`3RingFixes_DSL`, faster DSL rows, replaces DSL's row override, must load after DSL). It is not linked on the Workshop page; Workshop ID unknown (GitHub README, medium that it is unpublished).

**Verdict: ADD WITH ACTION.** Action: after enabling, open MCM page "3Ring's Bugfixes and Optimizations" and turn on Fast lists, Geoscape icons, MCM tooltips; leave Click fix and Ultrawide off at 16:9. If DSL rows look stale after a sort, close and reopen the list (author's known issue).

---

## 2. 3852223408: [WOTC] 3Ring's Bugfixes and Optimizations - SSAAT

**1. Identity.** Author 3Ring. Created 2026-12-07 03:14 UTC, updated 03:23 UTC. 33 subs (API, high). Add-on: Squad Select At Any Time's soldier picker gets the core mod's fast lists; follows the core's Fast lists toggle.

**2. Requirements.**
| Required | ID | Installed? |
|---|---|---|
| 3Ring's Bugfixes and Optimizations | 3852212355 | No; it is mod 1 of this batch. Blocker unless added together (high) |
| Squad Select At Any Time | 1529472981 | Yes, active ("[WOTC] Open Squad Select at any time", Astral Descend) (high) |

**3. Mid-campaign.** Author: "Safe to add or remove mid-campaign." 0 comments. Label: **SAFE (author claim)**.

**4. Redundancy.** No installed mod overrides `SSAAT_UIPersonnel_Select` (local ini grep, high). No duplicate.

**5. Incompatibilities.** Author: another override of `SSAAT_UIPersonnel_Select`. None installed (high). SSAAT spawns the class with `Pres.Spawn(class'SSAAT_UIPersonnel_Select', Pres)` (local `SSAAT_Listener_UIPersonnel_SquadSelect.uc`), and Spawn honours ModClassOverrides, so the override will take effect (medium).

**6. Other.** 1 ModClassOverride: `SSAAT_UIPersonnel_Select` (page + GitHub ini, high). Does nothing unless core Fast lists is on.

**Verdict: ADD WITH ACTION.** Action: add only together with 3852212355 (hard requirement), and enable Fast lists in that mod's MCM page.

---

## 3. 3852352403: Ally Target Icon To Class

**1. Identity.** Author SteamID 76561198999325004; commenter "rojh" answers as author (comments, medium on name). Created 2026-12-07 11:32 UTC, updated 2026-12-10 07:37 UTC. 863 subs, 122 favs (API, high).
Does: when targeting an ally (Aid Protocol, Combat Presence...), each soldier's target-preview icon becomes their class icon instead of the generic XCOM icon. Supports modded classes, class icon packs, Amalgamation per-soldier icons, MECs, SHIVs, MEMEBOTS via ini.

**2. Requirements.**
| Required | ID | Installed? |
|---|---|---|
| X2WOTCCommunityHighlander | 1134256495 | BETA 1796402257 installed = handled (high) |
No blockers.

**3. Mid-campaign.** Author: "The mod saves nothing to your campaign and changes no game data, so you should be able to add or remove it at any time, even with a save in the middle of a mission." 14 comments, none report save problems (comments, medium). Label: **SAFE (author + no contrary reports)**.

**4. Redundancy/overlap.**
| Installed mod | ID | Relation (source) |
|---|---|---|
| [WOTC] More Target Icons 2024 | 2010827399 | Coexist; author names it "Works with" (page, high) |
| [WOTC] New Target Icons | 1384631824 | Coexist; named "Works with" (page, high). Hero icons from these get replaced unless `bKeepHeroIcons=true` |
| [WotC] Color Class Icons | 2986541763 | Coexist; named (page, high) |
| Color Class Icons: Amalgamation Classes | 2993787875 | Coexist (inference from above, medium) |
| Surplus Class Icons Pack | 2893087536 | Coexist; named (page, high) |
| Amalgamation Classes | 2428993550 | "should work" (author hedge, medium) |
| Soldier Info Redux | 2415446578 | Coexist; author borrowed its icon-override code (page credits) |
Nothing installed does the same job (index grep "target icon", high).

**5. Incompatibilities named (categories, not mods) and local check.**
- Mods replacing `UITacticalHUD_Enemies` with a version that refreshes differently: **[WOTC] [BETA] Extended Information Redux 3706139879** overrides it with `UITacticalHUD_Enemies_HitChance` (local ini, high). Its Src overrides only `GetHitChanceForObjectRef` and leaves refresh to the base class (local `UITacticalHUD_Enemies_HitChance.uc`, 109 lines, medium), so the author's failure condition likely does not apply. Also, **Odd S9 Season 9 Campaign Tweaks 3314720537** removes that exact override (`-ModClassOverrides`), so it may be inactive depending on load order (local ini, high on the line, low on which wins).
- Mods redrawing target icons during play: Loot Post Mover 2043070900 updates loot icons on `m_kEnemyTargets` (local Src). Enemy targets only; this mod redraws soldiers only. Low risk (inference, medium).
- Mods replacing the HUD Flash layout of target icons: none found; CommanderHUD 3505513412 ships icons and a shader cache, no tactical HUD gfx override seen (local file list, low-medium).
- Tactical Squad HUD 3737250500 and Saboteur 3749258141 only watch `CurrentTargetIndex` (local Src); coexist (medium).

**6. Other.**
- No ModClassOverrides (page text, high).
- Author disclaimer: "vibe coded ... still have not understood how everything works in depth"; logs a warning line per icon swap ("Failed to load 'Texture UIClassIcons_..._bg'"), log bloat only; ~0.5 ms of Flash calls per ally-targeting (page, high on claim).
- Bugs from comments: RakkoHug~<3 (2026-12-09) reported a semi-transparent "img" placeholder behind icons during ally-target animations, and off-centre MEMEBOT icons. rojh (2026-12-09) pushed fixes for both; RakkoHug~<3 (2026-12-11): "The fixes seems to be working!" (comments, medium). Note: rojh said he finished the fix by hand after running out of AI tokens.
- MEMEBOTS 2948411630 is supported out of the box per page; installed? not checked in index (not material).
- Config: `Config\XComAllyTargetIconToClass.ini` (bEnabled, bKeepHeroIcons, TargetIconScale 1.25, CharacterTemplates). Modded units outside its list need manual ini entries (page).

**Verdict: ADD.** Optional: set `bKeepHeroIcons=true` if Idi prefers New Target Icons' faction-hero icons to class icons.

---

## 4. 3852375493: [WOTC] DisableOTSTargeting

**1. Identity.** Author Zeberko_PL (SteamID 76561199169673578; answers comments as author). Created 2026-12-07 12:41 UTC, updated 2026-12-10 09:41 UTC. 64 subs. Tags: Gameplay, camera aiming (API, high).
Does: with the game's cinematic camera option ON, forces the vanilla isometric camera while aiming and keeps the cinematic camera for the shot itself. MCM extras: auto-rotate camera along shooter-target line (off by default), view shifting to keep distant targets and their panel on screen (on by default), game slowdown to 0.7 during shot push-in (default on). Co-created with Claude (page credits).

**2. Requirements.** None stated. MCM optional ("Without it the mod runs on default values"); MCM 667104300 installed (high). Bundles its own MCM API copy (page). No blockers.

**3. Mid-campaign.** Author: "doesn't change the campaign state, so you can add it to an ongoing game. It's safest to add or remove it outside of a mission." 11 comments, no save problems reported (comments, medium). Label: **SAFE (author; add outside a mission)**.

**4. Redundancy/overlap (camera mods installed).**
| Installed mod | ID | Relation (source, confidence) |
|---|---|---|
| Enhanced action camera | 1139448360 | Coexist likely. Ini-only edits to `X2Camera_Cinescript` shot cameras and RushCam FOV (local `XComCamera.ini`). Both touch shot presentation; author warns camera mods "that change the same elements may conflict" (low-medium) |
| [WOTC] Cinematic Rapid Fire | 1124794449 | Coexist likely; changes cinematic shots for multi-shot abilities (local Src names) (low) |
| Highlander Camera fixed White Screen | 3314853465 | **Overlap risk.** Sets CHL `CameraRotationAngle=45` (local `XComGame.ini`). Commenter Teezy (2026-12-11): camera angle thrown off after a shot with a CHL rotation-angle setup; author offered an unpublished Google Drive patch (comments, medium) |
| [WOTC] Debug Camera Redux | 3817729073 | **Overlap risk.** Overrides `XComCamera`, has its own tactical rotation and follow-mouse camera (local ini + Src class names). DisableOTS auto-rotate (off by default) would compete (inference, low-medium) |
| Zip Mode Combat Protocol Camera Fix | 1278585557 | Coexist likely (low) |
| Armory Camera Tweak | 1452844473 | Unrelated (Avenger maps) |
Nothing installed does the same job (index grep "OTS", "aim", "camera", high).

**5. Incompatibilities named.** Author: generic "Other camera mods" and "Interface mods" (target panel cut-off: raise panel width/height in MCM). Named by commenters:
- Zero (2026-12-09/10): shot-result popup sometimes an empty box during overwatch-heavy turns. Author reproduced it WITHOUT the mod (vanilla, video linked), added an in-mod safeguard to stay inactive during overwatch, and posted a separate unpublished flyover fix (comments, medium).
- Teezy: rotation angle drift with CHL 45-degree rotation (above). Teezy then attributes it to LWOTC's highlander hook, "not your mod per say" (comments, medium). Unresolved as of 2026-12-11.

**6. Other.**
- ModClassOverrides: not stated on the page; it says it "replaces the game's aiming camera and shot camera" without naming classes. No local files to check. **UNKNOWN** (high that it is unknown).
- No-op unless Idi plays with the cinematic camera option ON (page text, high). Whether his option is on is not recorded locally (unknown).
- 10 days old, 2 updates, author active in comments (API + comments, high).

**Verdict: HOLD.** Two unknowns decide it, both on Idi's side: (a) does he play with the cinematic camera ON (if off, the mod does nothing); (b) he runs two rotation-angle mods (3314853465 at 45 degrees, Debug Camera Redux), the exact setup a commenter reports drifting after shots, still unresolved. If he wants it anyway: add outside a mission, leave auto-rotate OFF, and drop it if the camera angle drifts after shots.

---

## Verdict lines
- 3852212355 3Ring's Bugfixes and Optimizations: **ADD WITH ACTION** (enable Fast lists, Geoscape icons, MCM tooltips in MCM; leave click/ultrawide fixes off at 16:9)
- 3852223408 3Ring's ... SSAAT add-on: **ADD WITH ACTION** (only together with 3852212355; follows its Fast lists toggle)
- 3852352403 Ally Target Icon To Class: **ADD**
- 3852375493 DisableOTSTargeting: **HOLD** (no-op unless cinematic camera is ON; a commenter reports post-shot angle drift with the CHL 45-degree rotation setup Idi runs via 3314853465 + Debug Camera Redux; overrides undisclosed)
- None of the four replaces or duplicates an installed mod.
