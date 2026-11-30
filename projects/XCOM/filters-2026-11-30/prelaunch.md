---
type: audit
created: 2026-11-30
author: jep
---

# Pre-launch facts: 11 new subscriptions + 4 extra mods (2026-11-30 evening)

Read-only pass over the mods' actual files on disk. W = `C:\Program Files (x86)\Steam\steamapps\workshop\content\268500`, J = `C:\Program Files (x86)\Steam\steamapps\common\XCOM 2\XCom2-WarOfTheChosen\XComGame\Mods\jepFixes\Config` (the vault copies in `projects\XCOM\jepFixes\Config` are byte-identical for `XComELR_groups.ini` and `XCom_Sitrep_Categories_REDUX.ini`, checked with `cmp`). AML = `C:\XCOM2 AML 1.6.0-beta\settings.json` (last written 11:33, so it still lists Standalone as active and none of the new mods). [L] = verified in files, [I] = inference.

## Launcher actions (summary)

| # | action | why | who depends on it |
|---|---|---|---|
| A1 | Deactivate Colored Ammo Bar 1949300408 | REDUX 3838779535 ships its own `Script\WotC_UI_ColoredAmmoBar.u` and loads it (`W\3838779535\Config\XComEngine.ini` `+NonNativePackages=WotC_UI_ColoredAmmoBar`). Same package name twice = collision [L] | Community Configs 3574513142 (AML `Dependencies` = [1949300408]); it turns red, clear it like the CHL marks. Its ini still loads and REDUX reads it |
| A2 | Deactivate Remove All PCS Button 2782908294 | Remove Everything 3844617430 has the same PCS tile | nobody (AML scan: 0 mods list it) |
| A3 | Remove/deactivate the Standalone 3741725370 row | folder is gone from W (unsubscribed); AML still has `isActive: true` | nobody (0 mods list it) |
| A4 | Clear 2 new red marks on stable CHL 1134256495 | Steam "Required items" list 1134256495 for Loadout Manager 2810261755 and Class Roster Panel 3846462247 [L, pages fetched today]; beta 1796402257 is active | today 241 of 242 such marks are already ignored; the one not ignored is Flying Doesn't Pause Projects 3723604866 |
| A5 | none | Map Incline 3845616141 requires Map Expansion UPK 1637404109 and Missing Packages Fix 1140305914: both active. A Stronger ADVENT 1728797464 requires ABA 1126623381: active. The other 9 list no required items | |

## 1. The 4 extra mods

### 2810261755 [WOTC] Iridar's Loadout Manager (Steam: 19 May 2022, updated 21 May 2022)
- Does [L, `W\2810261755\ReadMe.txt`]: Save Loadout / Equip Loadout buttons on the Armory Loadout screen; an Equip Loadout button under each soldier and a Squad Items button top-middle on Squad Select. Loadouts save to user config `XComLoadoutManager.ini`. "Weapon upgrades are not supported", "PCS are not supported". "Safe to add or remove mid-campaign."
- Dependencies: CHL (beta active: y); MCM optional (667104300 active: y).
- Overrides: no ModClassOverrides. Hooks by cast: `UISL_MLM.uc:48` `UIArmory_Loadout(Screen) != none`, `:65` `UISquadSelect(Screen)`, `:99` detects RJSS; events `X2EventListener_MLM.uc:31-32` (`UISquadSelect_NavHelpUpdate`, `rjSquadSelect_UpdateData`). Casts survive the active overrides of `UIArmory_Loadout` (Tactical Armory UI REDUX 3742539603) and `UISquadSelect` (robojumper 1122974240) because both are subclasses [I].
- Its engine/game inis sit in `Config\Base\` (`XComEngine.ini` loads `LW_Tuple`, `robojumperSquadSelect`, `WOTCIridarManualLoadoutManager`). Top-level Config holds only `XComUI.ini` and the MCM defaults. Ships its own `ModConfigMenuAPI.u`, like about 40 active mods [L].
- vs Automated Loadout Manager - Fixed 3822286199 (active): ReadMe: "technically compatible, but they add new buttons into the same place on the Armory Loadout screen". Offsets: ALM `W\3822286199\Config\XComALS.ini:2-6` Save (140,56), Lock (310,56); MLM `Config\XComUI.ini` Save (140,90), Load (310,90). 34 px apart vertically, same X [L]; overlap not measured [I]. MLM's `Config\Base\XComGame.ini` has `;+IncompatibleMods="WOTCAutomatedLoadoutSaver"` commented out.
- vs Remove Everything 3844617430: no shared class or screen element. Remove Everything puts its button in the bottom NavHelp bar (`UISL_RemoveGearButtons.uc:62-70`, `HQPRES.m_kAvengerHUD.NavHelp`); MLM uses the soldier panels and top-middle. Function overlap: none (MLM swaps whole items, RE strips upgrades/PCS).
- vs Equipment Manager 3782636468 (active, "Manage weapon and armor upgrades from a single WOTC Arsenal screen"): different job. Note EM overlaps Remove Everything instead (both remove upgrades; `W\3782636468\Config\XComEquipmentManager.ini` `bRequireReuseUpgradesForRemoval=false`).
- New campaign: no.

### 3845616141 Map: Incline (24 to 30 Nov 2026)
- Adds 10 plots (`Config\XComPlots.ini`: 5 `CityCenter`, 5 `Abandoned`), PCPs (277-line `XComPCPs.ini`), a hidden "Incline secret" cinematic with its own state object `XComGameState_InclineSecret`.
- Dependencies: Map Expansion UPK 1637404109 (y), Missing Packages Fix 1140305914 (y).
- No ModClassOverrides; DLC info has no load hooks (`X2DLCInfo_X2_MapIncline.uc`). Shares 5 FX package names (`fx_animals_terrestrial*.upk`, `fx_billboards_env.upk`, `fx_exhaust_vapors_env.upk`, `fx_lens_flares_env.upk`) with already-active map packs 2913180727, 3720645826, 1139192059, 1136169275, 3584893219, which load together today [L]; treat as benign [I].
- New campaign: no [I] (plots are read when a map is generated).

### 3836474398 [WOTC] Nomad Squadmate (COD BO3) (8 to 14 Nov 2026)
- Cosmetic soldier parts: 29 `BodyPartTemplateConfig` entries, `CODBO3Nomad*` names (`Config\XComContent.ini`). Script is a stub DLC info. No overrides, no dependencies, no package collision [L]. Safe any time.

### 3797392193 [WOTC] More Gremlin Animations (Merist, 7 Sep 2026)
- `OnPostTemplatesCreated` sets `CustomSelfFireAnim` on 9 abilities (`Config\XComMeristMoreGremlinAnims.ini`: `MZAcidProtocol`, `MZNapalmProtocol`, `MZWinterProtocol`, `MZWhiteoutProtocol`, `BlindingProtocol_LW`, `MZFlameProtocol`, `MZFreezeProtocol`, `MZFrostProtocol`, `MZToxicProtocol`) and adds anim set `M31_Gremlin_ANIMS` to units that carry a Gremlin (`X2DLCInfo_MeristMoreGremlinAnims.uc`). The MZ abilities come from Mitzruti's Perk Pack 1561030099 (active). Missing abilities are skipped (`if (Template != none)`). No overrides. Safe any time.

### Collision scans over all 11 new folders vs every active mod [L]
- Package names: only `WotC_UI_ColoredAmmoBar.u` (A1) and the benign map FX packages above.
- ModClassOverrides: none of the 11 declare any (top-level `XComEngine.ini` of each checked).
- Trooper templates (`MagGrenade`, `LaserGrenade`, `RadGrenade`, `LeadVest`, `LeadHazmatVest`, `RadiationRounds`, `RadRounds`, `RadImmunity`, `LostRegenerate`, the shotguns, GLs, corpses, autopsies): no other active mod creates them.

## 2. 2552974509 (Claus, radiation) replacing Standalone 3741725370

- Template names match exactly [L]: `W\2552974509\Src\AssTroopers\Classes\X2Character_AdventAssaultTroopers.uc:21, 97, 173, 249` create `AssaultTrooperT1`, `AssaultTrooperT2`, `AssaultTrooperT3`, `AssaultTrooperCaptn` (same lines as the Standalone, recorded this morning before it was deleted). Character groups = template names (`:22, 98, 174, 250`).
- jepFixes references [L]: `J\XComELR_groups.ini:344-346` (group `AssaultLeaders`: T1, T2, Captn) and `:381-383` (group `AssaultFollowers`: T1, T2, T3). These are UECP's own lines (`W\3034030070\Config\XComELR_groups.ini:323-325, 359-361`), copied. Nothing else in jepFixes names the troopers. **No jepFixes change needed.**
- Other active configs keyed on the same names keep working unchanged: UECP `XComAGData.ini:117-119` (General buff, T1-T3), More Target Icons 2010827399 `XComNew2020Icons.ini:1207-1211`, Deadput's Reskinner 2696763989 `XComEnemyReskinnerRedux.ini:112-114`, ANCE 2861468985 `XComANCE_units.ini:289-292`, Muton Enemy Pack 1555120968 `XComMutonElite.ini:216-219`, and SupportedFollowers / character-stat sections in Alpha's Drones 2450561432, Frost Legion 2481645156, Spectrum 2796488626, Advent Hunter Revamp 3261433470, Purge Unit 2824985371 [L].
- Newly live because the original is present (they were dormant with the Standalone):
  - Let There Be POIs 2833889867 `XComGame.ini:102, 119, 140, 141`: `RadGrenade`, `RadiationRounds`, `LeadVest`, `LeadHazmatVest` join POI reward decks.
  - Stukov's War Gene Mods 2728408174 `XComTemplateEditor.ini:54`: gated `RDLC = ("AssTroopers")`, adds `SKV_AssaultTrooperItem` to `SKV_AdvancedGeneTherapy` rewards; gene mod cost uses `CorpseT1AssaultTrooper` (`GeneMods\XComGameData.ini:868`). [I] If Advanced Gene Therapy is already researched, that unlock item was never granted.
  - Colored-ammo colour for `RadiationRounds`: Community Configs `XComGameData.ini:103`.
  - Zelfana's Assorted Fixes Config 2798084598: `+FULL_KIT_ITEMS=RadGrenade` (3 files).
- Encounter lists: the mod ships `Config\XcomEncounterLists.ini` (19 list blocks). Encounter List Replacer rebuilds every list named in `J\XComELR_overrides.ini` and deletes the mod's entries for those lists (`W\2337729548\Src\...\X2DownloadableContentInfo_EncounterListReplacerWOTC.uc:271-275`). 16 of the 19 are overridden. 3 survive with the mod's own entries: `ChosenFollowers` (line 103), `CM_RiotControlLeaders` (126), `CM_RiotControlFollowers` (131) [L]. [I] Same behaviour the Standalone had; no double spawning from jepFixes.
- Save safety:
  - Strategy: `X2DownloadableContentInfo_AssTroopers.uc:20-23` `OnLoadedSavedGame` runs once on a save that lacks DLC `AssTroopers` and injects the 4 autopsy techs (`AutopsyT1/T2/T3/CaptnAssaultTrooper`). So autopsies, grenades, vests and ammo become reachable mid-campaign [L].
  - Template-level side effects: every Lost group (`TheLost`, `TheLostBrute`, `BioLost`) gains `LostRegenerate` + `LostRadBuffs`; `Spectre` and `AdventPurifier` groups gain `RadImmunity` (`:31-77`).
  - Tactical: units in a save mid-mission keep valid templates (same names). [I] Load from a strategy (Avenger) save anyway: the Standalone's own weapon objects on any in-mission trooper would point at missing templates.
  - [I] Any Standalone item in HQ storage with a name the original lacks is dropped; I could not list the Standalone's item names (folder deleted). The Standalone ReadMe said it removed "the extra items", so few or none exist.
- jep must change: nothing in jepFixes. Launcher: A3. Optional: none.

## 3. Launcher actions

See the summary table. Evidence: AML scan script `tmp\mods10\deps.py` (Dependencies field per entry).

## 4. "Autofill Squad"

- Source [L]: robojumper's Squad Select 1122974240, the only active mod with that string: `W\1122974240\Localization\robojumperSquadSelect.int:28` `strAutofillSquad=Autofill Squad` under `[robojumper_SquadSelect_UISL_MCM]`. Config var `bAutofillSquad` (`Src\...\robojumper_SquadSelectConfig.uc:5`, class config file `robojumperSquadSelect_NullConfig`), default true (`:142`), used at `robojumper_UISquadSelect.uc:462`.
- It is an MCM option, not a mod to deactivate (deactivating RJSS would remove the whole Squad Select UI).
- Idi's saved value already reads off: `C:\Users\Idi\Documents\My Games\XCOM2 War of the Chosen\XComGame\Config\XComrobojumperSquadSelect_NullConfig.ini:7` `bAutofillSquad=False` (file dated 2026-10-28 17:25).
- On-screen path: main menu or Avenger pause menu > Options > Mod Settings (MCM) > "robojumper's Squad Select" > group "General Settings" > untick "Autofill Squad" > Save and Exit.
- [I] Since it is already False, what Idi sees is likely the squad persisting from the last mission (the game keeps the previous squad in `XComHQ.Squad`; RJSS only drops units that are not Ready, `robojumper_UISquadSelect.uc:455-459`). Ask him which screen he sees it on before changing anything. Other autofill code in the load is a gate, not a filler: Open Squad Select at any time 1529472981 answers `rjSquadSelect_AllowAutoFilling` (`SSAAT_EventListener.uc:76, 187`), Covert Infiltration 2567230730 sets disallow for covert-action squads (`UISSManager_CovertAction.uc:117`).

## 5. Class Roster Panel: drop the GTS screen

- Declaring class: `class UISL_ClassRosterPanel extends UIScreenListener config(ClassRosterPanel);` (`W\3846462247\Src\ClassRosterPanel\Classes\UISL_ClassRosterPanel.uc:1`), `var config array<name> TargetScreens;` (`:16`), `var config array<name> PoolFromScreen;` (`:18`). Match is exact class name: `if (TargetScreens.Find(Screen.Class.Name) == INDEX_NONE) { return; }` (`:57`), so `UIChooseClass` hits only the stock GTS screen, and Choose My Class (`UIChooseClass_WOTC_ChooseMyClass`) and Stats On Soldier Conditioning (`UIChooseClass_ConditionSoldier`) are unaffected.
- Shipped entry: `W\3846462247\Config\XComClassRosterPanel.ini:11` `+TargetScreens=UIChooseClass` (comment line 10: "this is for the GTS screen").
- jepFixes lines, new file `jepFixes\Config\XComClassRosterPanel.ini` (jepFixes loads after workshop mods, so the removal applies after the add):

```
[ClassRosterPanel.UISL_ClassRosterPanel]
-TargetScreens=UIChooseClass
-PoolFromScreen=UIChooseClass
-ScreenLayouts=(ScreenName=UIChooseClass, X=860, Y=492, W=340, Rows=10, FontPt=26, RowH=34)
```

  Only the first line is required; the other two remove now-unused GTS data (shipped at `:39` and `:34`; the `-` line must match the shipped text exactly, spacing included).
- Why: the 29 Nov Workshop report that the GTS panel removed the class-select button, plus two GTS list rebuilders here (Amalgamation `UISL_AmalGTS`, jepGTSFilter `UISL_jepGTSFilter.uc:16, 24`).

## 6. REDUX updates today

- Multiple Sitreps REDUX 3739636065: files changed at 09:49 = `Script\MultipleSitreps_REDUX.u`, `Script\ModConfigMenuAPI.u`, `ModPreview.jpg`. `Config\*` and `Src\*` keep their 2026-07-27 timestamps [L], so the shipped defaults and source did not change.
  - Checked in the new `.u` name table (`tmp\mods10\ucheck.py`): `X2DownloadableContentInfo_MultipleSitreps_REDUX`, config file name `_Sitrep_Categories_REDUX`, `BlockedSitReps`, `SitrepAmount`, `SitrepChance`, `RandomAdditionalSitRepAmount`, `RandomAdditionalSitRepChance`, `bVerboseLogging`, class `MultipleSitreps_REDUX_MCM_Defaults` and its keys `GuaranteedSitRepAmount`, `ChangeSitRepIntelCost`, `RemoveSitRepIntelCost`, `SealSitRepIntelCost`: all present. Every class/var/config name in the shipped Src is present in the new `.u`; no new mod-specific identifiers appear (`tmp\mods10\unew.py`).
  - jepFixes reliance: `J\XCom_Sitrep_Categories_REDUX.ini:4` section `[MultipleSitreps_REDUX.X2DownloadableContentInfo_MultipleSitreps_REDUX]` (54 `+BlockedSitReps`, plus the 5 scalar keys) and `J\XComMultipleSitreps_REDUX_MCM_Defaults.ini:3` `[MultipleSitreps_REDUX.MultipleSitreps_REDUX_MCM_Defaults]` (6 keys). All still bind. [I] The logic change itself cannot be diffed (compiled only); the jepCovertBlock probe `get X2DownloadableContentInfo_MultipleSitreps_REDUX BlockedSitReps` (expects 54) confirms at runtime.
- CommanderHere REDUX 3733716741: `.u` and all 10 `Src` classes changed today; no Config file changed. Filter Menus REDUX 3757566963: `.u`, MCM `.u`, preview only. jepFixes references neither mod (grep of the local Mods folder: 0 hits).

## Not checked

- Nothing launched; button overlaps (ALM vs MLM, Tactical Armory UI REDUX layout) are offsets, not screenshots.
- Standalone item names (folder already deleted).
- Whether the game reads `Config\Base\` inis for Loadout Manager; the mod has worked publicly since 2022, so [I] yes.
