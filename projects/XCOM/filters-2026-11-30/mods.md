---
type: audit
created: 2026-11-30
author: jep
---

# Mod audit: 10 Workshop candidates vs Campaign 35 load (2026-11-30)

Scope: 10 Workshop pages (description, required items, change notes, comments) fetched anonymously 2026-11-30, plus read-only checks against the AML database (`C:\XCOM2 AML 1.6.0-beta\settings.json`: 1,081 entries, all `isActive: true`) and the active mods' files on disk. None of the 10 is subscribed, so their own source could not be read; every claim about their internals is either an author quote or marked as inference.

Tags: [A] = author states it on the Workshop page or in comments. [L] = verified in local files. [I] = my inference, not verified.

## Verdict table

| # | id | name | what it does | dependencies (active?) | overlaps / redundant with | conflicts / risks | new campaign? | verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | 2552974509 | [WoTC] ADVENT Assault Troopers | 4 shotgun/grenade-launcher ADVENT units, radiation status effects, 3 grenades, 2 vests, radiation ammo | none listed | DUPLICATE of active [WOTC] Assault Troopers Standalone 3741725370 (same 4 character templates) | duplicate template names AssaultTrooperT1/T2/T3/Captn; duplicate AI node names; likely duplicate content package names | "Theoretically no", author suggests new campaign to be safe | SKIP, high |
| 2 | 3838779535 | [WOTC] Extended WeaponHUD REDUX | tactical HUD panel showing secondary, sidearm, utility items, heavy weapon | Highlander (beta 1796402257 active: y) | partly overlaps active [WotC] UI - Colored Ammo Bar 1949300408 (author: incompatible); reads config of active Community Configs 3574513142 | must deactivate 1949300408, which leaves 3574513142 with a missing-dependency flag; 18 days old, 6 uploads; untested next to Tactical Squad HUD / CommanderHUD | no (UI only) [I] | SUBSCRIBE WITH NOTE, medium |
| 3 | 3830131708 | [WOTC] Fix AI hazard behaviour | enemies standing in a hazard cloud while exposed move to real cover, even through hazard | none (WOTC only) | Highlander 1.32 `bEnableAIHazardEscape` covers a different case (off in this load) | A Better ADVENT 1126623381 replaces `DoIfFlankedMove`, the node this mod's trigger depends on; interaction untested; 1 month old, 99 subs, 1 upload | no [I]; ini kill switch + console toggle | SUBSCRIBE WITH NOTE, low |
| 4 | 1728797464 | [WOTC] A Stronger ADVENT | ABA add-on: new stats, abilities, loadouts, Prime units, AI rework | A Better ADVENT 1126623381 (active: y) | recommends #5 and #6, both redundant here | redefines ~89 ABA AI nodes; unresolved Oct 2026 load-loop report (Perk_Horror asset); difficulty jump at mission 58 on Legend; Spectre Revamp coexistence per author | not stated | SUBSCRIBE WITH NOTE, medium |
| 5 | 1541012085 | Everyone Gets Hunker Down WOTC | gives Hunker Down to a listed set of units | none | REDUNDANT with active Tac's Hunker Patch 3154891362 (`GiveAllHunker = true`) | aliens can end up with two hunker abilities (HunkerDownNoAnim + TC_HunkerDownNoAnim), depending on run order [I] | no | SKIP, high |
| 6 | 1878647436 | Hunker Down Flanking Fix WOTC | gives attackers aim equal to Hunker defense when flanking a hunkered unit | none | SUPERSEDED by active Hunker Down Flanking Fix V2 3456742741 | stacking with V2 double-counts: V2 removes the defense, this one adds aim on top | no | SKIP, high |
| 7 | 1489268865 | [WOTC] More Psionic Units | flags Chosen, Spectral Lancers/Zombies, Psi Zombies, Templars, Templar Ghosts/Disciples as psionic | none | none active (Redefine Units 1816814581 is active but sets no psionic flags) | side effects through 3 active mods that key on `bIsPsionic` (see section 7); run-order dependent | no ("works mid-campaign and mid-tactical") | SUBSCRIBE WITH NOTE, medium |
| 8 | 1431740015 | [WOTC] Robotic Spectre | Spectre becomes robotic: hackable, extra damage from robot-killers, immune to psionic attacks | none | none | active [WOTC] Spectre Revamp 1750763930 has explicit code for this mod; known quirks: Shadowbind clone of a hacked Spectre counts against Flawless | no ("works mid-campaign and mid-tactical") | SUBSCRIBE WITH NOTE, medium |
| 9 | 3844617430 | [WOTC] Remove Everything from Everything | Squad Select button that strips PCS / weapon / melee / armor / psi upgrades from soldiers not in squad | none (WOTC only) | overlaps active [WOTC] Remove All PCS Button 2782908294 (absorbed into this mod) | 8 days old, 5 uploads; one unresolved report that weapon upgrades cannot be fully removed; button sits on robojumper's Squad Select | no ("Safe to add to an existing campaign") | SUBSCRIBE WITH NOTE, medium |
| 10 | 3846462247 | [WOTC] Class Roster Panel | panel on class-picker screens listing owned and missing classes | Highlander 1134256495 listed; beta 1796402257 active satisfies it: y | none (complements active Choose My Class 1467643380, Stats on New Promotion Screen 1716973380) | 29 Nov 2026 report: panel on the GTS screen broke GTS class selection; this load has two GTS list rebuilders (Amalgamation + jepGTSFilter) | no ("Safe to add or remove any time") | SUBSCRIBE WITH NOTE, medium |

Net: 3 SKIP (1, 5, 6), 7 SUBSCRIBE WITH NOTE (2, 3, 4, 7, 8, 9, 10).

## 1. 2552974509 [WoTC] ADVENT Assault Troopers (Claus, last update 29 Jul 2021)

- [A] "This mod adds four new Advent enemies, three new grenades, two new vests, one new ammo type, new status effects, and a new ability for the lost."
- [A] Author comment 29 Jul 2021: "Character templates are: AssaultTrooperT1 / AssaultTrooperT2 / AssaultTrooperT3 / AssaultTrooperCaptn".
- [L] Active 3741725370 "[WOTC] Assault Troopers Standalone" creates the same four names: `...\268500\3741725370\Src\AssaultTroopersStandalone\Classes\X2Character_AdventAssaultTroopers.uc:21, 97, 173, 249` (`CREATE_X2CHARACTER_TEMPLATE(CharTemplate, 'AssaultTrooperT1')` and so on). Its config also defines AI nodes `AssaultTrooperT1Root`, `AssaultTrooperT1RedFirstActionSelector` and the rest.
- [L] Standalone's `.XComMod`: "A reworked version of the Assault Troopers mod with removed radiation." Its ReadMe: "I thought I'd make a striped down version of the mod that removes the radiation elements".
- [L] Standalone ships `Content\WoTC_Advent_Assault_Trooper.upk`, `..._GL.upk`, `..._Grenades.upk`, `..._Shotguns.upk`, `..._UI.upk`.
- [I] The original almost certainly ships the same package names (Standalone is built from it). Two mods with the same package names is a known crash source; at best the template manager rejects the second set of four templates.
- [A] Comment 4 Jun 2023 (BlackDog): stray tab on line 96 of XComEncounterLists.ini "causes the config parser to miss some of the file and give a redscreen on start". No author fix in change notes since 2021.
- [A] Comment 17 Mar 2026: Lost "simply stood there" after the troopers appeared (AI report, unconfirmed).
- Verdict: SKIP, high. Standalone was presumably chosen on purpose to avoid radiation. Getting the radiation version means deactivating Standalone first, which removes units already placed in the campaign's encounter lists.

## 2. 3838779535 [WOTC] Extended WeaponHUD REDUX (Kei, 12 Nov to 22 Nov 2026, 608 subs)

- [A] "Requirements: X2WOTCCommunityHighlander". Steam's Required items box is empty. Beta Highlander 1796402257 is active.
- [A] "Not compatible with the original [WotC] UI - Colored Ammo Bar. However, it is fully compatible with [WotC] UI - Colored Ammo Bar: Community Configs, from which it reads configuration settings directly."
- [A] "Not compatible with [WotC] UI - Colored Weapon Tiers." [L] Not in the AML list. "Not compatible with the original Extended WeaponHUD." [L] Not in the AML list.
- [L] Both colored-ammo mods are active: 1949300408 (has `Script\WotC_UI_ColoredAmmoBar.u`) and 3574513142 (config only: `Config\XComGameData.ini` writes `[WotC_UI_ColoredAmmoBar.UITacticalHUD_Weapon_ColoredAmmo]`). 3574513142's ReadMe lists 1949300408 under "Requirements".
- Consequence [I]: subscribing means deactivating 1949300408. 3574513142 then shows a red missing dependency in AML, same handling as the 1134256495 case. Its ini still loads, which is what REDUX reads. Colored ammo bars then come from REDUX instead.
- [L] Active [WOTC] Custom Item Name Formats 2868237788 overrides `UITacticalHUD_Inventory` (`Config\XComEngine.ini:14`). [A] Author recommends Custom Item Name Formats, so that pairing is intended.
- [A] Comments 22 Nov 2026: a rocket-launcher ammo display bug with Iridar's launcher, fixed same day ("Fixed Iridar's Rocket Launcher so it no longer displays reload warnings"). No crash reports in 31 comments.
- [I] Screen-space overlap with active Tactical Squad HUD 3737250500 and CommanderHUD 3505513412 is untested; REDUX has HUD scaling options.
- Verdict: SUBSCRIBE WITH NOTE, medium. The note: deactivate 1949300408 in the same AML pass.

## 3. 3830131708 [WOTC] Fix AI hazard behaviour (zephyx, single upload 30 Oct 2026, 99 subs)

- [A] "an enemy that stands in a hazard cloud like poison and is exposed ... does not move ... With this mod such an enemy goes to a cover that really protects it ... Anywhere else the base game's AI is untouched."
- [A] "Needs War of the Chosen. No other dependency." "AI_HAZARD_FIX_ENABLED=false turns it off (restart the game)." "Console: AIFixHazard on | off".
- [A] Author comment 3 Nov 2026: triggers only when "the base game DoIfFlankedMove do nothing" and the unit is in a hazard, exposed, with no other reachable cover.
- [A] Author comment 7 Nov 2026, on whether Highlander 1.32 makes it obsolete: "CHL behaviour don't trigger" when the unit already has a cover tile; "CHL, if triggered, don't care about flanking".
- [L] Highlander flag is off: `...\1796402257\Config\XComGame.ini:334` `bEnableAIHazardEscape = false`. No active mod or user ini turns it on.
- [L] A Better ADVENT replaces the node: `...\1126623381\Config\XComAI.ini:368-369` `-Behaviors=(BehaviorName=DoIfFlankedMove ... FlankedMoveSelector)` then `+Behaviors=(BehaviorName=DoIfFlankedMove ... FlankedActionSelector_ABA)`. A Requiem For Man: Gameplay Mutators 2795578857 also overrides `CheckIfNeedToMove` (`Config\XComAI.ini:24`), adding `IsInDangerousArea`.
- [I] If this mod edits `DoIfFlankedMove` by name, it collides with ABA's replacement; if it inserts after it, ABA's version decides when it fires. Not verifiable without its files.
- Effect on play [I]: enemies get smarter in your poison and smoke-plus-hazard setups. It is a difficulty increase.
- Verdict: SUBSCRIBE WITH NOTE, low. The note: after subscribing, grep its `Config\XComAI.ini` for `DoIfFlankedMove`, and test one poisoned pod with `AIFixHazard on` / `off`.

## 4. 1728797464 [WOTC] A Stronger ADVENT (Boundir, last update 29 Mar 2026, 5,545 subs)

- [A] Required item: "A Better ADVENT: War of the Chosen" 1126623381. [L] Active.
- [A] "Recommanded mods: Everyone Gets Hunker Down WOTC ... Hunker Down Flanking Fix WOTC ... [WOTC] ADVENT Reinforcements". Those are #5 and #6 of this list, both redundant here (sections 5, 6).
- [L] Source on GitHub (boundir/AStrongerADVENT, pushed 2026-03-25). `XComEngine.ini` has no ModClassOverrides. Its AI inis redefine 93 behavior nodes; 89 of them are ABA nodes (e.g. `Advent_ABA_RedLastActionSelector`, `Archon_ABA_RedFirstAction`). That is its design.
- [L] Other active mods define some of the same node names: The MOCX Initiative 1129661000 (`RandOverwatchAtCTH*`, `ScoreFlankedEnemy_ABA`, `ScoreKillShotEnemy_ABA`, `ScoreSureShotEnemy_ABA`, `TryJustice`), [WOTC] Muton Enemy Pack 1555120968 (`TryWarCryOnFewTargets`, `TryWarCryOnMultipleTargets` and their conditions), A Better Chosen 1762615740 (the three `Score*_ABA`). [I] Most are copies of ABA's own nodes; if any differ, last loader wins.
- [A] Comment 21 Oct 2026 (Dantte): "Failed to load 'Object AStrongerADVENT_Content.Weapons.Perk_Horror' ... And then game foes in the loop of GettingNameData". Author 22 Oct: "Did you try unsub resub ... Let me know so I can try uploading a new build." No follow-up. The 29 Mar 2026 update touched exactly that area: "Fixes Spectre Horror M4 - Cook assets".
- [A] Spectre Revamp question (5 Mar 2026): author points to the Spectre AI folder. Earlier (2 Oct 2021): revamp mods "overwrite the base game AI used for those units so the AI from ABA or ASA should not affect them." [L] Active revamps: Spectre Revamp 1750763930, Advent Purifier Revamp 1958853933, Adv Priest Revamped 1759644155.
- [A] Change notes list buffs: "Purifiers can't miss (configurable) with their Flamethrower", "Blazing Pinions have a chance to cause Panic", "Adds mental immunity to Prime units".
- New campaign: not stated by the author.
- Verdict: SUBSCRIBE WITH NOTE, medium. The note: it is a deliberate late-game difficulty increase on Legend; after first launch, search `Launch.log` for `Perk_Horror` and confirm the game passes the loading screen.

## 5. 1541012085 Everyone Gets Hunker Down WOTC (Juravis / ADVENT Avenger, last update 5 Mar 2020)

- [A] "Gives the Hunker Down ability to all coverable units in game." Gives aliens a "HunkerDownNoAnim" version. "It only gives the ability itself, not how and when to use it to units. If you want units to use it, you need an AI mod."
- [L] Active Tac's Hunker Patch 3154891362 does this for every unit: `Config\XComHunkerPatch.ini:2` `GiveAllHunker = true`; `Src\HunkerPatch\Classes\X2OPTC_HunkerAbilityChanges.uc` header: "Adds an animationless hunker ability to all units that can take cover and don't have hunker". It also registers AI use: `Config\XComAI.ini` `+EquivalentAbilities=( KeyName=HunkerDown, ... EquivalentAbilityName[1]=TC_HunkerDownNoAnim)`.
- [L] Tac's patch only skips units that already have `HunkerDown` or `TC_HunkerDownNoAnim`. It does not know Juravis's `HunkerDownNoAnim`.
- [I] With both active, an alien can carry both no-anim abilities, depending on which mod's post-template pass runs first. Juravis's version is not in the AI equivalence list, so the AI would not use it.
- [A] Comment 9 Aug 2025: a user switching to "another mod that does a similar thing but automates adding hunker to enemies, and also adds some simple A.I."; author says removal mid-campaign works with "an annoying message".
- Verdict: SKIP, high.

## 6. 1878647436 Hunker Down Flanking Fix WOTC (Juravis, last update 3 Oct 2019)

- [A] "flanking a Hunker Downed unit still provides that unit the Defense bonus. This fixes it, it gives you a bonus equal to that Defense bonus to hit".
- [L] Active Hunker Down Flanking Fix V2 3456742741, `.XComMod` description: "I'm aware of the mod that tackles the same issue [links 1878647436] ... It negates Defense bonus by giving the attacker bonus Aim ... My mod ... should remove both modifiers".
- [A] Comment 31 Jan 2024 (MrMister): "I can confirm that this is no longer needed ... Using this results in the attacker getting +30 aim against flank hunkered units but not the -30 from hunker." Comment 5 Apr 2025: "There's new and improved version of this mod" linking 3456742741.
- [I] With V2 active, adding this gives a free +aim on top of V2's removal.
- Verdict: SKIP, high.

## 7. 1489268865 [WOTC] More Psionic Units (Udaya, last update 5 Apr 2021, 55,145 subs)

- [A] Makes the Assassin, Hunter, Warlock, Spectral Lancers, Spectral Zombies, Psi Zombies, Templars, Templar Ghosts, Templar Disciples (with Additional Mission Types Redux) psionic: "vulnerable to the Disruptor Rifle's guaranteed critical damage, take extra damage from Volt, and receive double damage when hit by the Ionic Storm." "This mod works both mid-campaign and mid-tactical." Config: `XComMorePsionicUnits.ini`.
- [L] Additional Mission Types Redux 1133287457 is active, so Templar Disciples are affected.
- [L] No active mod already sets these flags. [WOTC] Redefine Units 1816814581 can (`Src\RedefineUnits\Classes\RU_Helpers.uc:12`), but its only active config, Odd S9 3314720537 `Config\XComRedefineUnits.ini`, sets Gatekeeper and Chosen HP only.
- [L] Active mods that react to `bIsPsionic` when building templates:
  - [WOTC] Extra Abilities for Chosen Weapons 1662019265, `X2DownloadableContentInfo_MoreChosenWeaponAbilities.uc:105`: every psionic template gets `IRI_ExplodePsionic` (explodes when killed by the Disruptor Rifle).
  - A Requiem For Man: Gameplay Mutators 2795578857, `X2DownloadableContentInfo_ARFMDarkEvents.uc:480`: psionic, non-Chosen, non-soldier templates get PsyWar dark-event abilities (`ARFMDEAbility_BulwarkOfFaith`, `ARFMDEAbility_PsyWar` and others). That would cover Spectral Lancers, Spectral Zombies, Psi Zombies.
  - [I] Both depend on running after this mod. The run order is not set by any config I saw, so the result could differ between launches.
- [L] Ammo with split psionic/non-psionic damage: Null Rounds 1959228411 (`X2Item_Ammo.uc:33-40`), Additional Ammo Types 1757248681 (`MZ_Condition_AntiViolet.uc:14`). Newly flagged units take the psionic branch.
- Net effect [I]: mostly a player buff against the Chosen. Templars, being yours, gain little; the enemy side rarely targets psionic units.
- Verdict: SUBSCRIBE WITH NOTE, medium. The note: expect possible extra dark-event abilities on spectral and psi-zombie units if Requiem's PsyWar event fires.

## 8. 1431740015 [WOTC] Robotic Spectre (Udaya, last update 11 Nov 2018, 13,568 subs)

- [A] "makes the Spectre a fully robotic unit, making it susceptible to Haywire Protocol and take extra damage from Combat Protocol, Capacitor Discharge, and Whiplash ... It also makes the Spectre immune to psionic attacks." "works both mid-campaign and mid-tactical." "includes ABA support for the Spectre Prime."
- [A] Author comment 3 Aug 2019: "This mod doesn't override any classes (except for the slight change in X2Condition)". [L] No active mod has a ModClassOverride on any `X2Condition` class, so no override collision.
- [A] Comment 26 Feb 2021 (RustyDios): with CX Spectre Revamp, after a hack "the Spectre cannot be hacked due to mental immunity from the CX Spectre Immunity Ability". 27 Feb: "Team CX also replied to me, they have worked a 'fix' into the revamp mod".
- [L] The fix is in the active Revamp: `...\1750763930\Src\CXSpectreRevamp\Classes\X2Ability_CXSpectre.uc:160` `if (!IsModLoaded('RoboticSpectre'))` guards the Mental immunity.
- [L] Revamp builds `SpectreM1`/`SpectreM2` itself with `bIsRobotic = false` (`X2Character_CXSpectre.uc:71, 154`). [I] Robotic Spectre must flip it in a later pass; the Revamp's explicit check says the two were built to work together.
- [A] Known quirks: 14 Sep 2021 and 22 May 2024, the Shadowbind clone of a hacked Spectre "counts as a living soldier" and blocks Flawless; 26 Aug 2020, a successful hack gave no control (single report).
- Verdict: SUBSCRIBE WITH NOTE, medium. The note: Flawless quirk with Shadowbind clones.

## 9. 3844617430 [WOTC] Remove Everything from Everything (Drakten, 22 to 26 Nov 2026, 151 subs)

- [A] "A UPGRADES / PCS CENTER button appears on the Squad Select screen ... five tiles: Remove PCS, Ranged weapons, Melee weapons, Armor, Psi weapons / gems". Affects soldiers not in squad and not on Covert Actions; items return to HQ inventory. "Requires War of the Chosen. Safe to add to an existing campaign."
- [A] Built from bg's Remove Weapon Upgrades 1162274976, davidtriune's Remove All PCS Button 2782908294, Cyberdisc's Interchangeable Upgrades/PCS By Default 2245266651.
- [L] 2782908294 is active (redundant with the PCS tile). 1162274976 and 2245266651 are not in the AML list. [A] Author comment 23 Nov 2026 to "can I just safely remove the old mods in place of this one": "yep should be fine."
- [L] Local jepReusePCS (PCS reusable after Modular Weapons, `Mods\jepReusePCS\Config\XComjepReusePCS.ini`). [I] The mod's default `bRequirePCSBreakthrough` / `bRequireUpgradeBreakthrough` gating may not see jepReusePCS's unlock; setting both false (as the author does) avoids the question.
- [L] Squad Select is robojumper's (`...\1122974240\Config\XComEngine.ini:12` overrides `UISquadSelect`). [A] Author: removing whole weapons "is handled by rj's squad select", so the author tests against it.
- [A] Comment 24 Nov 2026 (goldmember), unresolved: "I can only replace weapon upgrades, not remove them completely."
- Verdict: SUBSCRIBE WITH NOTE, medium. The note: deactivate Remove All PCS Button 2782908294 (or set `bShowPCS=false`) so there are not two PCS buttons.

## 10. 3846462247 [WOTC] Class Roster Panel (Drakten, 26 to 30 Nov 2026, 285 subs)

- [A] Panel on Choose My Class, Commander's Choice, Rookie's Choice, the GTS class-training screen, and Rebuild Soldier. "This mod only draws a panel. It does not change soldiers, classes, templates or save data".
- [A] Required item: X2WOTCCommunityHighlander 1134256495. [L] Beta 1796402257 active; the red flag clears the same way as for other mods.
- [L] Active screen hosts: Choose My Class 1467643380. Not active: Commander's Choice, Rookie's Choice, Rebuild Soldier. Recommended companion Stats on New Promotion Screen 1716973380 is active, as is Stats On Soldier Conditioning 2875407898 (author tuned layout around it).
- [A] Comment 29 Nov 2026 (Arkenor): "This appears to have broken the ability to train rookies to a specific class at the GTS. The button to select the class no longer appears." Then: "Removing the GTS from your target screen list fixed the issue for me. Could easily be a weird interaction with some other GTS mod". The GTS panel was added 28 Nov.
- [L] This load has two mods rebuilding the GTS class list: Amalgamation's `UISL_AmalGTS` and local jepGTSFilter (`Mods\jepGTSFilter\Src\jepGTSFilter\Classes\UISL_jepGTSFilter.uc:16, 24`, listens on `UIChooseClass`, runs after Amalgamation's rebuild). That matches Arkenor's situation.
- [I] The "missing classes" view uses Choose My Class's pool rules, so it may list classes Amalgamation `DisableClass` hides; `+HiddenClasses=` fixes that.
- Verdict: SUBSCRIBE WITH NOTE, medium. The note: drop the GTS screen from `TargetScreens`, via a jepFixes ini override so Steam updates do not undo it, then check that GTS training still offers class buttons.

## What was not checked

- None of the 10 mods' own files: they are not subscribed and Steam blocks anonymous workshop downloads. The GitHub source for #4 is the exception.
- Runtime: nothing was launched. Run order between post-template passes (sections 5, 7, 8) is inferred, not observed.
- Steam Discussions tabs (bug-report threads) were not read; only the comments tabs.
