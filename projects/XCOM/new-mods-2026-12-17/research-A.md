---
type: research
created: 2026-12-17
author: Agent research-A
parent: "[[projects/XCOM/new-mods-2026-12-17]]"
---

# Research A: Darquan batch, 6 mods (2026-12-17)

## Sources and access notes
- Item metadata (title, creator SteamID, dates, full description, ban state): Steam Web API `ISteamRemoteStorage/GetPublishedFileDetails` (anonymous POST). Raw JSON: `C:/Users/jep/.claude/jobs/dd8af2e8/tmp/resA/details.json`, `all50.json`, `author_batch.json`.
- steamcommunity.com pages hit HTTP 429 (rate limit) repeatedly. Retrieved through WebFetch: comment pages for 3852863683, 3852863722, 3852863809, 3852863847, 3852864106, 3852864143 and profile pages 1 to 6. NOT retrieved: item main pages (Required Items box) and all change-note pages. Required Items comes from the comments-tab render of the same page ("None shown" on all six, medium confidence because the fetch went through a summarizing tool).
- WebFetch reported "removed from the community ... only visible to you" on two pages. The API gives `banned: 0`, `visibility: 0` (public) for all six, and "only visible to you" cannot apply to an anonymous visitor. Read: hidden Steam template boilerplate. Not a real takedown (high confidence).
- All six share creator SteamID 76561198023390092 = profile name **Darquan** (profile page 1, high).
- Every description says "Made for LWOTC, should be compatible with WOTC" (exception: Accurate LOS Preview says "Should work with everything"). Idi runs WOTC without LWOTC, so WOTC is the author's secondary target (author statement, high; real-world WOTC fit is inference).
- Every description ends "Can be added or removed from a running campaign." (author statement, high).

## Author's full release list (Darquan, XCOM 2 workshop, 50 items, profile pages 1-6 + API dates)
None of the 50 is installed (checked against modindex.tsv by ID).

| ID | Created | Title |
|---|---|---|
| 3849954758 | 12-03 | Sergeant Major Rank + Expanded Promotion Screen |
| 3850539704 | 12-04 | Five Row Promotion Screen |
| 3852143652 | 12-06 | Five Row Promotion Screen - RPGO |
| 3852863683 | 12-08 | Accurate LOS Preview (this batch) |
| 3852863722 | 12-08 | Complete Speed Control (this batch) |
| 3852863775 | 12-08 | [LWOTC] Auto Evac |
| 3852863809 | 12-08 | Camera & Next Soldier Control (this batch) |
| 3852863847 | 12-08 | Event Notice Control (this batch) |
| 3852863893 | 12-08 | Grenade & Rocket Scatter |
| 3852863932 | 12-08 | [LWOTC] Haven Staffing |
| 3852863965 | 12-08 | Insignia & Medals |
| 3852864033 | 12-08 | Item Transfer & Drop |
| 3852864070 | 12-08 | [LWOTC] MVP Awards |
| 3852864106 | 12-08 | Narrative Control Plus (this batch) |
| 3852864143 | 12-08 | Overwatch All Plus (this batch) |
| 3853211494 | 12-09 | Explosive Knockback |
| 3853211524 | 12-09 | Fall Damage |
| 3853211557 | 12-09 | Aimed Grapple |
| 3853211596 | 12-09 | Security Fences Work |
| 3853211623 | 12-09 | Wound Time |
| 3853211651 | 12-09 | [LWOTC] Quick Startup |
| 3853211677 | 12-09 | [LWOTC] Black Market Fair Value |
| 3853211704 | 12-09 | Barracks Class Choice |
| 3853211736 | 12-09 | Wounded Deployment |
| 3853211752 | 12-09 | [LWOTC] Night Sight |
| 3853211782 | 12-09 | [LWOTC] Mission Achievement Ability Points |
| 3853211812 | 12-09 | [LWOTC] Haven Vetting |
| 3853211850 | 12-09 | [LWOTC] Officer Skills Rework |
| 3853211882 | 12-09 | [LWOTC] Uncapped Kill XP |
| 3853482163 | 12-09 | [LWOTC] Recruit Adjustment |
| 3853482363 | 12-09 | Faction Heroes Promote Like Regular Soldiers |
| 3853482462 | 12-09 | [LWOTC] Flat Extra Ability Costs |
| 3853482585 | 12-09 | Faction Force Scaling |
| 3853482825 | 12-09 | Success Flyovers |
| 3853482928 | 12-09 | [LWOTC] Haven Attack Tuning |
| 3853483014 | 12-09 | Whole Surnames |
| 3853483119 | 12-09 | XCOM AP Ledger |
| 3853483239 | 12-09 | Climb Movement Cost |
| 3853483357 | 12-09 | Sound Range |
| 3853483487 | 12-09 | [LWOTC] Overflow Mission XP |
| 3853483624 | 12-09 | Death System |
| 3853483723 | 12-09 | [LWOTC] Insanity Mind Control and Psi Building Access |
| 3853483835 | 12-09 | [LWOTC] Bell Curve Stats |
| 3853483941 | 12-09 | Trauma Stat Loss |
| 3853484048 | 12-09 | [LWOTC] Breakable Map Walls |
| 3853484153 | 12-09 | Fire Spread |
| 3853484267 | 12-09 | [LWOTC] Endgame Battles |
| 3853484397 | 12-09 | Elite Hit Squads |
| 3855454353 | 12-13 | Smart Auto Reload |
| 3856998330 | 12-16 | [LWOTC] Officer Picker |

Profile age signal: 50 items in 14 days, all updated 12-15 to 12-17. Very new and churning (high). The author also says (comment on 3852863809) that an all-in-one "updated Gotcha Again" is in progress.

---

## 1. 3852863683 Accurate LOS Preview (replaces 1123163799 [WOTC] LOS Preview Ability, -bg-)

1. **What**: created 2026-12-08, updated 2026-12-16, 78 subs (API). Three mission buttons, all on by default: Preview Line of Sight (every floor, rooftops, interiors), Show Bodies (numbers each visible body and its tile), Enemy Movement Range (orange = one move, blue = dash; free action). Optional "enemy movement only after autopsy", off by default (description, high).
2. **Required items**: none shown (comments tab render, medium). No blockers.
3. **Mid-campaign**: author: "Can be added or removed from a running campaign." No commenter reports trouble (8 comments read). Label **SAFE** (author statement, medium; no independent reports either way).
4. **Overlap**:
   - 1123163799 LOS Preview Ability: the mod it replaces. Author: "having that as well would double up." DUPLICATE, remove old (high).
   - **3505515834 [WOTC] LOS Preview To CommanderHUD (Furu) depends on 1123163799** (modindex.tsv Dependencies column). Its only code moves the old mod's `PreviewLOS`, `PreviewMovement`, `PreviewBodyLocation` templates to the top-right CommanderHUD row (`.../3505515834/Src/.../X2DownloadableContentInfo_LOSPreviewCHUD.uc`, lines 21-42). With the old mod gone it does nothing and AML will flag a missing dependency. Remove it too (high). Replacement: author comment 9 Dec 5:57pm says the new mod has an MCM option to put the LOS buttons in the top-right row, off by default (comment, medium: WebFetch paraphrase).
5. **Incompatibilities named**: only 1123163799 (installed, being removed).
6. **Other**: class overrides of the new mod unknown (files not downloaded). Comment by Gothyc 9 Dec: "This mod broke the corpse on ground highlight that worked with the old mod." Later author reply says Show Bodies was added (now default on per the 12-16 description), so likely fixed (medium).
7. **Replacement diff**:
   - Old (`1123163799/Config/XComLOSPreview.ini`): SightRadius 27, LOS + movement + body preview, CheckEveryTile, CheckOnlySameLevel=true (same floor only). New: all floors, plus Enemy Movement Range, plus autopsy gate. Nothing the old one does is missing (medium; old body preview is covered by Show Bodies).
   - Both together: double buttons (author). Must not run both.
   - Settings to redo: old mod had no MCM, ini only. New mod's options are MCM; CommanderHUD placement option must be ticked to match Idi's current top-right layout.
   - Save state: old mod adds the ability to units at tactical start (`UISL_GiveSoldiersLOSPreview.uc` line 64, `NewUnitState.Abilities.AddItem`). Tactical ability states do not carry to strategy, so swap on the Avenger between missions (inference, medium). Author says removal from a running campaign is fine.

**Verdict: ADD WITH ACTION** (disable 1123163799 AND 3505515834 LOS Preview To CommanderHUD; swap on the Avenger, never mid-mission; in MCM tick the top-right button row option).

---

## 2. 3852863722 Complete Speed Control (replaces 1793418015 Still Stop Wasting My Time, Musashi)

1. **What**: created 12-08, updated 12-16, 113 subs. Speed sliders per category (own units, enemies, resistance, civilians/VIPs, movement, firing for own and enemy, abilities, reinforcements, hacking, reloading, Geoscape, flights); damaged-mech movement slider; "Reset to normal speed" button (description + author comments 12 Dec, 15 Dec, high).
2. **Required items**: none shown (medium).
3. **Mid-campaign**: author "Can be added or removed from a running campaign." 8 comments, none report breakage. **SAFE** (author, medium).
4. **Overlap**:
   - 1793418015 Still Stop Wasting My Time: author: "Not with ... (both set the speed too)". CONFLICT, remove old (high).
   - 620600092 Stop Wasting My Time - WotC (installed): author: "Works with ... its speed-ups add to this mod's." COEXISTS (author, high). Note the speeds stack.
   - 2777989123 Fast Forward My Game: NOT INSTALLED.
   - 1139866668 No Reveal Cinematics ("both replace the same part of the enemy reveal"): NOT INSTALLED. Installed reveal mods 3653166201 Manual Reveal+ and 871340811 Drone Reveal Animation have no ModClassOverrides; no conflict evidence (low-medium).
5. **Incompatibilities named**: 1793418015 (installed, being removed), 2777989123 and 1139866668 (not installed).
6. **Other**: Gerishnakov (12 Dec): sliders did not default to vanilla on first load, so he turned it off; the author answered by adding a Reset button. Expect to set sliders once after install (comment, medium). Localization English-only by default (not relevant). New mod's overrides unknown.
7. **Replacement diff**:
   - Old (`1793418015/Config/XComStillDontWasteMyTime.ini`): Geoscape `UPDATE_SPEED=3`, plus a per-ability list (`+CustomAbilities=(Ability=..., Speed=2)`, ~35 named abilities incl. LaunchGrenade 1.6, hacks, Gremlin protocols, Chosen abilities). New mod uses category sliders, not a per-ability ini list. Loss: per-ability tuning (e.g. grenades at 1.6 while other abilities at 2) unless the new mod has an equivalent; "abilities" + "hacking" sliders cover most of it (inference, medium).
   - Both together: must not (author).
   - Settings to redo: pick slider values in MCM to roughly match old (Geoscape 3x, abilities 2x).
   - Save state: old mod is screen listeners + a slomo action (`1793418015/Src` file list), no game-state classes. Swap is safe on the Avenger (inference, medium-high).

**Verdict: ADD WITH ACTION** (disable 1793418015; after first load set MCM sliders, Geoscape about 3x and abilities about 2x to match the old feel; keep 620600092 and remember its speed-ups stack on top).

---

## 3. 3852863809 Camera & Next Soldier Control (needs Gotcha Again Redux misclick protection off)

1. **What**: created 12-08, updated 12-16, 31 subs (lowest of the six). Camera trips can be cut short by pushing the mouse to the screen edge; auto-advance picks the nearest soldier who can still act (V toggles); Tab = nearest soldier, same floor first; H = no camera move on select; Z = sticky zoom-out (description, high).
2. **Required items**: none shown (medium).
3. **Mid-campaign**: author "Can be added or removed from a running campaign." **SAFE** per author, but see the launch-hang report in point 6.
4. **Overlap / conflicts from the description** (verbatim): "Not with mods that replace the mission camera or the mission controls: Missclick Protection, Misclick Confirm WOTC, WOTC Unit Selection Order, Free Camera Rotation, Gotcha Again Redux."
   - 3002469584 Gotcha Again Redux: INSTALLED. Listed as incompatible on the page.
   - 2480522533, 1267323416, 2129065433, 616359783: NOT INSTALLED.
   - 3817729073 [WOTC] Debug Camera Redux (Kei): INSTALLED, overrides `XComCamera` (`3817729073/Config/XComEngine.ini`). The new mod says it conflicts with mods that "replace the mission camera". Whether it overrides `XComCamera` or a tactical camera subclass is unknown without its files. Possible conflict (low-medium).
5. **Idi's instruction vs the page**: the page does NOT give a "turn Missclick Protection off" workaround; it lists Gotcha Again Redux as flatly incompatible (description, high). Change notes could not be fetched (429), so a workaround mentioned there is unverified. Comments (2 total):
   - Zero, 16 Dec 7:01am: "I can't make this work with gotcha again, I tried deactivating the missclick thing in-game and on the .ini ... but the game just loads forever during launch."
   - Darquan (author), about 18 h before fetch: "I think you mean Gotcha Again Redux, as this definitely works with the standard Gotcha Again. But I've looked at both alongside some of my upcoming mods, and there are too many incompatibilities. So I think it's best if I put everything into one updated Gotcha Again that works with the rest of my mods. I'm working on it now."
   So the one user who tried Idi's exact procedure (MCM off + ini edit) reports an endless load at launch, and the author himself now calls Redux too incompatible (comment, medium-high: the quotes came through WebFetch).
6. **The exact line** in `C:/Program Files (x86)/Steam/steamapps/workshop/content/268500/3002469584/Config/XComEngine.ini`, **line 22** (line 21 is its comment `;used for miss click protection settings - curtesy of Iridar`):
   ```
   +ModClassOverrides=(BaseGameClass="XComTacticalController", ModClass="WOTC_GotchaAgainRedux.XComTacticalController_MCP")
   ```
   Same file also overrides XComPathingPawn, X2MeleePathingPawn, UIUnitFlagManager, X2GrapplePuck, UISpecialMissionHUD_Arrows, XComGameState_IndicatorArrow (lines 8-19).
   - **Other installed overriders of XComTacticalController**: none. Searched every `XComEngine.ini` under the workshop folder (case-insensitive find) for `XComTacticalController`; only 3002469584 line 22 matches (high).
   - Code check: with the override commented out, `XComPathingPawn_GA.uc` `AllowClick`/`DisallowCLick` (lines 93-110) cast to `XComTacticalController_MCP` and write `bCanClick` on the result, which would be None. They run only when `!GETMCMVAR(DisableMCP)` (line 79). So the ini edit must be paired with the Gotcha MCM master toggle `DisableMCP=true` (default false, `XComWOTCGotchaAgainReduxDefaults.ini` line 78), else Accessed-None log spam (code, high).
   - Durability: an edit inside the workshop folder is overwritten when Steam updates or verifies 3002469584 (last update 2025-04-27). A durable alternative is a `-ModClassOverrides=` line with the identical string in jepFixes `XComEngine.ini` (jepFixes loads last per the 09-14 load-order proof; mod 3314720537 already uses this `-ModClassOverrides` pattern). Inference, medium; not tested.
7. **Other**: 3683264168 Show Me The AP [Bridge: Gotcha Again Redux] depends on Gotcha; does not reference the tactical controller (grep, high), so it is unaffected by the MCP change.

**Verdict: HOLD** (the page lists Gotcha Again Redux as incompatible with no workaround; the only user report of Idi's exact procedure is an endless launch hang; the author says he is rebuilding Gotcha Again for his mods; also possible camera conflict with Debug Camera Redux 3817729073. Recheck when the author's Gotcha replacement ships.)

---

## 4. 3852863847 Event Notice Control (replaces 3243294004 [WOTC] Notification Settings, muteZ)

1. **What**: created 12-08, updated 12-16, 53 subs. Bigger side notices on Geoscape and Avenger, choose how long they stay (default = game's normal time), size/opacity/position set separately for Geoscape and missions (description, high).
2. **Required items**: none shown (medium).
3. **Mid-campaign**: author "Can be added or removed from a running campaign." 0 comments. **SAFE** per author (medium; no reports at all).
4. **Overlap**:
   - 3243294004 Notification Settings: author: "Not with ... they change the same notices." CONFLICT, remove old. Old overrides `UIEventNotices` (`3243294004/Config/XComEngine.ini`). No other installed mod overrides UIEventNotices (grep of all XComEngine.ini, high).
   - 885278302 Customize UIEventNotice: NOT INSTALLED.
5. **Incompatibilities named**: both above; only 3243294004 installed.
6. **Other**: new mod's class overrides unknown. Zero comments, so untested by the public (low signal).
7. **Replacement diff** (old ReadMe, `3243294004/ReadMe.txt`): old has display time, disable-by-time-0, scale, transparency, **toggle soldier nicknames in notifications**. New description lists time, size, opacity, position (per Geoscape/missions). Not mentioned in new: nickname toggle, and "0 = disable notices entirely" (description, medium: absence in description is not proof of absence). Settings to redo: all, in MCM. Save state: UI override only, none (high). Both together: must not.

**Verdict: ADD WITH ACTION** (disable 3243294004; redo display time/size in MCM; if Idi used the nickname toggle, check the new MCM page has it before removing the old).

---

## 5. 3852864106 Narrative Control Plus (replaces 1334298434 Narrative Control, KongMD)

1. **What**: created 12-08, updated 12-17 (today), 100 subs. Choose which narrative voice lines and first-time scenes play, or kill all narrative with one switch for strategy and one for missions. Most chatter off from the start, including post-mission flight-home lines; useful lines (idle staff reminders, doom warnings, briefings) stay on (description, high). Author added "Block first faction introduction" (comment 8 Dec) and the post-mission spokesman lines (comment, about 20 h ago).
2. **Required items**: none shown (medium).
3. **Mid-campaign**: author "Can be added or removed from a running campaign." 10 comments, none report breakage. **SAFE** per author (medium).
4. **Overlap**:
   - 1334298434 Narrative Control: author: "No need to run ... as well"; comment 9 Dec: "They don't conflict directly, but there's no need to run both." "best to remove it." DUPLICATE (high). Old has no ModClassOverrides (event-listener + MCM, `1334298434/Src` list).
   - **3817769424 Quiet Command - Mute Bradford, Shen and Tygan (NEPTUNEXXI): INSTALLED, overrides `UINarrativeMgr`** (`3817769424/Config/XComEngine.ini`). Same job (muting HQ staff lines). Not named by the author. If Narrative Control Plus also overrides UINarrativeMgr, one loses; unknown (files not downloaded). Overlap, possible conflict (low-medium).
   - RambelZambel asked how it compares with Hush Little Chosen, No Reveal Cinematics, No Post Mission Propaganda, Disable More VO, Immersive Strategy Layer: none of these installed (modindex grep). Author: not tested with Immersive Strategy Layer.
5. **Incompatibilities named**: none.
6. **Other**: description edited today; actively changing (high).
7. **Replacement diff**: old = rule lists in MCM/ini (exclude Bradford events, Geoscape narratives, per-NPC events). New is a superset per the author ("builds a lot on it"; comment 9 Dec notes old one switched off narration but not cinematics). Settings to redo: all, new defaults are already "most chatter off". Save state: old uses a strategy event listener, no game-state class (src list) so removal is safe (inference, medium-high). Both together: harmless per author but pointless.

**Verdict: ADD WITH ACTION** (disable 1334298434; review MCM defaults once; consider whether 3817769424 Quiet Command is still needed, since both target the same lines and Quiet Command overrides UINarrativeMgr).

---

## 6. 3852864143 Overwatch All Plus ("might replace some overwatch mod")

1. **What**: created 12-08, updated 12-16, 174 subs (highest of the six). Two buttons: Overwatch All (O) and Overwatch Others, no camera tour. Soldiers with a spare action reload first; units that cannot overwatch use Hunker Down or similar; snipers can reload and steady; SPARKs included (description, high).
2. **Required items**: none shown (medium).
3. **Mid-campaign**: author "Can be added or removed from a running campaign." 0 comments. **SAFE** per author (medium).
4. **Overlap (what it replaces)**: modindex grep for "overwatch" gives 1276342555 [WOTC] Less Overwatch Lock Ups! (reaction-fire visualization fix, coexists) and 1468263798 [WotC] Overwatch Weapon Pack (weapons, unrelated). Neither is an overwatch-all mod. A source/localization search for `OverwatchAll|OverwatchOthers` across all installed mods found the real overlap:
   - **1610275625 [WOTC] Tactical Options (o_siyeza), INSTALLED and active.** Its ReadMe lists "Overwatch all/others abilities", "Hunker down all/others", "Reload All", plus Tactical Overwatch, Evac All, medikit and VIP features. It defines ability templates `'OverwatchAll'` and `'OverwatchOthers'` (`1610275625/Src/WOTC_Tactical_Options/Classes/X2Ability_OverwatchAll.uc` line 25, `X2Ability_OverwatchOthers.uc`) and ships `EnableOverwatchAll = true`, `EnableOverwatchOthers = true` (`1610275625/Config/XComGame.ini` lines 49-50, MCM-switchable). Its ReadMe credits 1133368143 Overwatch All/Others WotC as its source, which is exactly the mod Overwatch All Plus names as incompatible ("you would have two sets of buttons"). **This is the mod it replaces, partly** (high for overlap; Tactical Options as a whole stays).
   - 2166295671 Core Collection Meta Mod (Iridar) patches an OverwatchAll mod only if `UIScreenListener_TacticalHUD_OverwatchAllWotC` (from 1133368143) exists; not installed, so inert (code, high).
   - 3653166201 Manual Reveal+ patches overwatch reaction shots and adds overwatch toggles; operates on the underlying Overwatch abilities, so it should coexist (inference, medium).
   - Named incompatibles 1133368143 and 1123486456: NOT INSTALLED.
5. **Template-name risk**: if Overwatch All Plus also names its templates `OverwatchAll`/`OverwatchOthers`, two mods register the same template name and one silently wins. Unknown without its files (low). Disabling Tactical Options' two toggles avoids double buttons either way; a same-name clash would still exist as templates, so check Launch.log for duplicate-template warnings after install.
6. **Other**: unknown overrides; zero public comments.
7. Not a strict replacement pair; Tactical Options must stay for its other features.

**Verdict: ADD WITH ACTION** (keep 1610275625 Tactical Options, but in its MCM turn off Overwatch All and Overwatch Others (optionally Reload All and Hunker Down All/Others, which Overwatch All Plus partly covers); after first launch, check Launch.log for duplicate OverwatchAll/OverwatchOthers template warnings).

---

## Verdict lines
- 3852863683 Accurate LOS Preview: **ADD WITH ACTION** (disable 1123163799 and its dependent 3505515834; swap on the Avenger; tick the top-right row MCM option).
- 3852863722 Complete Speed Control: **ADD WITH ACTION** (disable 1793418015; set MCM sliders once; 620600092 stays and stacks).
- 3852863809 Camera & Next Soldier Control: **HOLD** (page lists Gotcha Again Redux as incompatible with no workaround; a user reports an endless launch hang after exactly Idi's MCP-off procedure; the author is building a Gotcha replacement; possible clash with Debug Camera Redux 3817729073).
- 3852863847 Event Notice Control: **ADD WITH ACTION** (disable 3243294004; redo settings; nickname toggle may be lost).
- 3852864106 Narrative Control Plus: **ADD WITH ACTION** (disable 1334298434; review overlap with 3817769424 Quiet Command, UINarrativeMgr override).
- 3852864143 Overwatch All Plus: **ADD WITH ACTION** (overlaps 1610275625 Tactical Options; turn off its Overwatch All/Others in MCM; check Launch.log for duplicate templates).
