---
type: report
created: 2026-11-30
author: Agent sitrepde
---
# Dark events and shield sitreps, Campaign 35 (2026-11-30)

Read-only audit. Nothing outside the job tmp folder was written. Scripts: `C:\Users\jep\.claude\jobs\9975caa0\tmp\sitrepde\` (`dehist.py`, `sitrepscan.py` -> `missions.tsv`, `freq.py`, `logfreq.py`, `flcheck.py`, `mklines.py` -> `proposed_lines.txt`, `mods.py`, `sitreploc.py`).

Short paths:
- `WS` = `C:\Program Files (x86)\Steam\steamapps\workshop\content\268500`
- `JEP` = `C:\Program Files (x86)\Steam\steamapps\common\XCOM 2\XCom2-WarOfTheChosen\XComGame\Mods\jepFixes\Config`
- `ARFM` = `WS\2795578857` (A Requiem For Man: Gameplay Mutators), `CI` = `WS\2567230730\Src\CovertInfiltration\Classes`, `CHL` = `WS\1796402257\Src\XComGame\Classes`, `MSR` = `WS\3739636065` (Multiple Sitreps REDUX), `DEM` = `WS\2823862548` ([WOTC] Dark Event Manager), `MOCX` = `WS\1129661000`
- `LOG` = `C:\Users\Idi\Documents\My Games\XCOM2 War of the Chosen\XComGame\Logs`
- Newest strategy save: `save_Operation Wobbling Cry` (11-30 11:28, game date 2035-07-30). Campaign 35 = saves from 11-09 on (autosave names; older saves 09-28 to 10-28 belong to the previous campaign).

## Bottom line

1. Dark events: **no offender against the written rulings** in the 16 cards Campaign 35 has drawn (7 monthly draws, every save since 11-09). Counts hold (1, 2, 1, 3, 3+1 Chosen, 3, 3), the four ARFM switches print `False` in `LOG\Launch.log:80335-80341`, none of the 16 is permanent, none of the Odd S9 or jepFixes switched-off events appeared. Two things can look wrong on screen and one is coming: (a) the Chosen-action 4th card (Mutated Glands, accepted 09-28); (b) Rural Checkpoints would be labelled "Permanent" by the Dark Event Duration mod; (c) **seven MOCX dark events (weights 10 to 15, one-shot permanent MOCX upgrades) unlocked at force level 8; force level is now 9.** Exact names from Idi (a screenshot of the dark event screen) are needed to name his offender; the lever for any name is below (A5).
2. The two shield sitreps: `ARFMDESitrep_AlienShields` "Shield Deployment" (enemies get a shield) and `ARFMDESitrep_XCOMShields` "Stolen Shields" (soldiers get one). Both from A Requiem For Man: Gameplay Mutators (`ARFM\Config\XComGameData.ini:110-113, 124-127`), both `MinimumForceLevel=6`.
3. Frequency: since force level 6 (11-20) **Shield Deployment is on 13 of 27 launched missions (48%; 13 of 23 Covert Infiltration missions), Stolen Shields on 5 (19%)**; before 11-20, 0 of 16. Previous campaign: 15 of 47. No other sitrep beats it; next are Robotic Uprising 8, The Lost 6, MOCX 6.
4. Cause: Covert Infiltration's assault missions roll 50% for "1 positive + 1 negative" sitrep from two tiny card decks. At force level 6 to 10 the negative deck holds exactly one eligible card, Shield Deployment (the other two need force level 11, the third has no template). The positive deck holds three cards (Comms Jamming, Advantageous Terrain, Stolen Shields). Every assault that passes the roll gets Shield Deployment; a third of them also get Stolen Shields.
5. Block: 2 `-` lines in `JEP\XComInfiltration.ini`, 2 `+BlockedSitReps` lines in `JEP\XCom_Sitrep_Categories_REDUX.ini`, 2 `+ENVIROMENTAL_SITREPS_EXCLUDE` lines in `JEP\XComGameData.ini` (required, because removing the risk and bonus rows moves both names into CI's environmental pool). Safe mid-campaign: the newest save holds neither the risk nor the bonus in any covert action or infiltration.
6. Weighting: no selector in this install has per-sitrep weights. Recommendation **A: set CI `ASSAULT_MISSION_SITREPS_CHANCE=0` and `ENVIROMENTAL_SITREP_CHANCE=100`** in jepFixes: moves CI's draws from 2-card decks to the environmental deck (every allowed strategy sitrep, cycled least-recently-used).

## Part A: dark events

### A1. Rulings found

| Ruling | Source |
|---|---|
| Count 1, 2, 2, 3, then 3; doom term off; cap 3 | `config-shortlist.md` item 8; `JEP\XComMoreDarkEvent.ini` |
| A Chosen Dark Event action may add a 4th card (accepted, ruled B 09-28) | `campaign-setup-2026-10-29.md` section 3; `block-audit-2026-11-12.md:70` |
| Never permanent: Grim Horizon stays off; More Dark Events stat and ability events 31 days, never permanent | `config-shortlist.md` items 7 and 9 |
| Four ARFM events off (Medical Embargo, Extra Ammo I, Fortress, Immortal Pursuit; Extra Ammo II follows) | `block-audit-2026-11-12\sitreps-fix.md` ruling 1; `JEP\XComARFM_DE_Config.ini` |
| No dark-event block list exists, counts only; a screenshot of an unwanted event -> template, mod, lever | `campaign-setup-2026-10-29.md:65` |

Also in force from mods (no jep ruling): Odd S9 Tweaks switches off ARFM Betrayal, Blood Tide, Immortal Pursuit, Waves, Transcendence (`WS\3314720537\Config\XComARFM_DE_Config.ini:3-13`).

### A2. Every card drawn in Campaign 35 (`dehist.py 2026-11-08`, all saves, AlienHQ `ChosenDarkEvents` = drawn/pending, `ActiveDarkEvents` = active)

| Draw (game date) | First save (real) | Card | Mod | Note |
|---|---|---|---|---|
| 03-22 | 11-10 12:18 | ARFMDE_SupremeArmor | ARFM | |
| 04-12 | 11-14 18:39 | DarkEvent_LightningReflexes | vanilla | |
| 04-12 | 11-14 18:39 | DarkEvent_RapidResponse | vanilla | hidden |
| 05-03 | 11-16 11:25 | DarkEvent_MaliciousInstincts | More Dark Events: Enemy Abilities 2001236323 | 1 card where 2 were due: the two April cards were still pending and count against the draw (`CHL\XComGameState_HeadquartersAlien.uc:1810`) |
| 05-24 | 11-17 20:10 | DarkEvent_DarkTower | vanilla | |
| 05-24 | 11-17 20:10 | DarkEvent_MajorBreakthrough | vanilla | |
| 05-24 | 11-17 20:10 | DarkEvent_Infiltrator | vanilla | hidden |
| 06-14 | 11-22 12:08 | DarkEvent_AlloyPadding | vanilla | |
| 06-14 | 11-22 12:08 | DarkEvent_LeftBehind | vanilla | Chosen-tied by DEM; legal (3 Chosen met, none defeated) |
| 06-14 | 11-22 12:08 | DarkEvent_AdvancedMechatronics | More Dark Events: Enemy Stat Boosts 1985831295 | hidden |
| 06-14 | 11-22 12:08 | DarkEvent_MutatedGlands | More Dark Events: Enemy Abilities | **4th card**, `bChosenActionEvent`, Assassin; active 06-30 to 07-31 (only card ever active, save 11-24 12:19) |
| 07-05 | 11-25 19:05 | ARFMDE_BulwarkOfFaith | ARFM | |
| 07-05 | 11-25 19:05 | DarkEvent_AlloyPadding (2nd play) | vanilla | |
| 07-05 | 11-25 19:05 | DarkEvent_SignalJamming | vanilla | hidden |
| 07-26 | 11-29 18:04 | DarkEvent_LoyaltyAmongThieves_Hunter | vanilla | Hunter-tied by DEM; legal |
| 07-26 | 11-29 18:04 | DarkEvent_TargetingUplink | More Dark Events: Enemy Abilities | |
| 07-26 | 11-29 18:04 | ARFMDE_LingeringDread | ARFM | hidden |

Draw dates fall every 21 game days.

### A3. Checks against the rulings

1. Count: HOLDING. Per draw 1, 2, 1, 3, 3 + 1 Chosen, 3, 3. Never above 3 from the monthly roll.
2. Four ARFM switches: HOLDING. Probe lines print `False` four times (`LOG\Launch.log:80335-80341` region, and every map load since 11-15). None of the five events was ever drawn (save: weight 5, no `TimesPlayed`).
3. Never permanent: HOLDING for all 16. Grim Horizon off (`LOG\Launch.log`: `Abizi_DEDuration: Grim Horizon active: False`, `Infinite duration: False` for all three cards it rendered). All 34 configurable ARFM `*_PERMANENCY` keys are `false` (`ARFM\Config\XComARFM_DE_Config.ini:28-59`); More Dark Events stat and ability `*_ARE_PERMANENT=false` (`WS\1985831295\Config\XComDarkEventSettings.ini:3`, `WS\2001236323\Config\XComDarkEventSettings.ini:3`).
4. Hard-coded permanent cards that exist but cannot be drawn: 12 ARFM "Breakthrough" events (`bInfiniteDuration = true`, `ARFM\Src\ARFMDarkEvents\Classes\ARFM_DE_DarkEvents.uc:235-565`), gated on second wave `ARFMPerilousYearning` (`:579-582`), which is off in this campaign (sitreps-fix save check). 27 `TPY*` legacy events (`ARFM_DE_LegacyDE.uc`) have no state objects in the save.

### A4. Candidates for "shouldn't be there"

| # | Card(s) | Mod | Why it can look wrong | State |
|---|---|---|---|---|
| 1 | DarkEvent_MutatedGlands | More Dark Events: Enemy Abilities | 4th card of the 06-14 draw, from the Assassin's Dark Event action | accepted 09-28 |
| 2 | MaliciousInstincts, AdvancedMechatronics, MutatedGlands, TargetingUplink | the two More Dark Events mods | 4 of 16 cards; enemy ability and stat buffs on top of vanilla | allowed by shortlist item 9 |
| 3 | DarkEvent_RuralCheckpoints | vanilla | `bInfiniteDuration = true` plus "until next supply drop" (SDK `X2StrategyElement_DefaultDarkEvents.uc:341, 347`); the Dark Event Duration mod prints "Permanent" for any `bInfiniteDuration` card (`WS\3752208749\Src\DarkEventDuration\Classes\Abizi_DarkEventDurationHelper.uc:59-61`) | drawable, not drawn yet |
| 4 | DarkEvent_HealthBoosters, ICU, CoilTier (gate: MOCX active and force level 8+); PlasmaTier, SquadSizeI, AdvancedMECs, GeneticPCS (gate: MOCX has coil); SquadSizeII (gate: MOCX has squad size I) | MOCX | one-shot MOCX upgrades that never revert (`bRepeatable=false`, no duration; `MOCX\Src\DarkXCOMRedux\Classes\X2StrategyElement_MOCXDarkEvents.uc:24-230, 290-310`); starting weights 15 and 10 against 3 to 5 for everything else; force level is 9 since the latest saves (`flcheck.py`: BattleData `m_iForceLevel` 9 on 11-30) | drawable now, not drawn yet |
| 5 | DarkEvent_SquadSizeI, HealthBoosters, CoilTier, PlasmaTier | MOCX | MOCX activates these directly when XCOM wins a MOCX offsite or training mission (`MOCX\...\X2StrategyElement_MOCXMissionSources.uc:133-136, 175-178`), past the deck and the count | path open, not seen |

### A5. Lever for any dark event by name (new finding: a block list does exist)

- Key: `DisabledDarkEvents`, `var config array<name>` (`DEM\Src\FTBDarkEventManager\Classes\X2DownloadableContentInfo_FTBDarkEventManager.uc:42`), class `X2DownloadableContentInfo_FTBDarkEventManager ... config (DarkEventManager)` (`:11`). File `XComDarkEventManager.ini`, section `[FTBDarkEventManager.X2DownloadableContentInfo_FTBDarkEventManager]` (same as `DEM\Config\XComDarkEventManager.ini`, whose own comments document `+DisabledDarkEvents=`, lines 30-41).
- Effect: at every game start `OnPostTemplatesCreated` replaces the card's `CanActivateFn` with `return false` (`:184-189`). The monthly deck and the Chosen action both draw only cards whose `CanActivate()` is true (`CHL\XComGameState_HeadquartersAlien.uc:1850`). Safe mid-campaign: nothing is deleted, the template stays, the save stores no switch. Limit: it does not stop a card already pending, and it does not stop MOCX's direct activations (row 5).
- Example lines for a new `JEP\XComDarkEventManager.ini` (plain `+` lines, no `-` needed: DEM's own file adds nothing to this array):

```
[FTBDarkEventManager.X2DownloadableContentInfo_FTBDarkEventManager]
+DisabledDarkEvents="DarkEvent_RuralCheckpoints"
```

- Runtime proof is thin: DEM's log lines are compiled out (zero `[Dark Event Manager]` lines in `LOG\Launch.log` though the mod loads at `:6374`). Probe for the config read: `+ProbeCommands="get X2DownloadableContentInfo_FTBDarkEventManager DisabledDarkEvents"` in `jepCovertBlock\Config\XComjepCovertBlock.ini`. Proof of effect: the card never appears in `dehist.py` output again.

## Part B: shield sitreps

### B1. The two templates

| Template | Name in game | Tag | Effect | Gate |
|---|---|---|---|---|
| `ARFMDESitrep_AlienShields` | Shield Deployment | `SITREP_ARFMAlienShields` | grants `ARFMDEAbility_XCOMShields` to team Alien (`ARFM\Src\ARFMDarkEvents\Classes\ARFM_DE_SitrepEffects.uc:200-211`) | `MinimumForceLevel=6`, `bNegativeEffect` (`ARFM\Config\XComGameData.ini:110-114`) |
| `ARFMDESitrep_XCOMShields` | Stolen Shields | `SITREP_ARFMXCOMShields` | same ability to soldiers (`:214-222`) | `MinimumForceLevel=6` (`XComGameData.ini:124-127`) |

Neither has `bExcludeFromStrategy`, so every random roller can pick them.

### B2. Every path that grants them

| # | Path | Shield Deployment | Stolen Shields | Consults | Open today? |
|---|---|---|---|---|---|
| 1 | CI assault mission, 50% roll, 1 positive + 1 negative (`CI\X2Helper_Infiltration.uc:727-797`; chance `CI\..\Config\XComInfiltration.ini:44-45`) | negative card from deck `FlatRisks` = `FlatRiskSitReps` rows (`ARFM\Config\XComInfiltration.ini:6`) | positive card from deck `OverInfiltrationBonuses`, milestone SitRep1 (`ARFM\Config\XComInfiltration.ini:14`) | the two arrays only | OPEN, the main source (12 of 13 Shield Deployment missions came paired with a positive) |
| 2 | CI infiltration: one flat risk per infiltration covert action, first eligible card of `FlatRisks` (`CI\X2ActivityTemplate_Infiltration.uc:118-174`), sitrep added if the risk occurs (`CI\XComGameState_MissionSiteInfiltration.uc:142-152, 216-232`); risk chance 25-75 (`ARFM\Config\XComGameBoard.ini:17-19`) | yes | no | `FlatRiskSitReps` | OPEN (Jiggling Snake 11-22 likely; medium confidence) |
| 3 | CI over-infiltration bonus, milestone SitRep1 (`CI\X2StrategyElement_DefaultOverInfiltrationBonuses.uc:22-49, 56-97`) | no | yes | `SitRepBonuses` | OPEN, not seen |
| 4 | CI environmental pick, 50% per CI mission (`CI\X2Helper_Infiltration.uc:822-956`) | no today: CI strips every risk and bonus sitrep from this pool (`:862-876`) | same | `ENVIROMENTAL_SITREPS_EXCLUDE` + the two arrays | CLOSED today; **opens the moment rows 1-3 are removed**, unless the names go into `ENVIROMENTAL_SITREPS_EXCLUDE` |
| 5 | MSR roller and repair on its 7 sources (`MSR\Src\MultipleSitreps_REDUX\Classes\X2DownloadableContentInfo_MultipleSitreps_REDUX.uc:424-570`) | yes (force level 6+) | yes | `+BlockedSitReps` | OPEN, not seen (only 4 MSR-source missions launched in C35) |
| 6 | More Mission SITREPs roller (Council, Resistance Op, Landed UFO, Retaliation, Alien Network), cleaned by MSR's post-creation pass | yes | yes | `+BlockedSitReps` (via MSR) | OPEN |
| 7 | MSR squad-select editor (change, randomize) | yes | yes | `+BlockedSitReps` | OPEN |
| 8 | Forced by mission def, plot type, dark event, other mod hook | grep of every `.ini`/`.uc`/`.int` in 1081 active mods: the names occur only in ARFM's own config and effect code | | | none |

### B3. Frequency with numbers

Saves (authoritative; `sitrepscan.py` over all 432 saves, one row per operation name; `battle` = `BattleData.ActiveSitReps` of launched missions):

| Period | Missions launched | Shield Deployment | Stolen Shields | Next most common |
|---|---|---|---|---|
| C35, force level 2-5 (11-09 to 11-20 morning) | 16 | 0 | 0 | Advantageous Terrain 5, The Lost 4, MOCX 2, Comms Jamming 2 |
| C35, force level 6-9 (11-20 to 11-30) | 27 | **13 (48%)** | **5 (19%)** | Robotic Uprising 8, The Lost 6, MOCX 6, Advantageous Terrain 5, Comms Jamming 3, Psionic Storm 2, Bio Purge 2 |
| C35 total | 43 | 13 | 5 | Advantageous Terrain 10, The Lost 10, Robotic Uprising 9, MOCX 8, Comms Jamming 5 |
| Previous campaign (saves 09-28 to 10-28) | 47 | 15 | 5 | Advantageous Terrain 11, Robotic Uprising 11, The Lost 10, MOCX 10, Comms Jamming 7 |

- Force level jump confirmed: `m_iForceLevel` 5 in `save_Operation Filth Brigade_1` (11-19) and 6 in `save_Operation Flayed Gaze_1` (11-20), the first mission with both shields.
- By source since 11-20: 13 of 23 Covert Infiltration missions, 0 of 2 retaliations, 0 of 2 Chosen ambushes.
- Missions offered on the map (`site` rows, C35): 52 distinct, Shield Deployment on 14 (any version), Stolen Shields on 5.
- All 5 Stolen Shields missions also carry Shield Deployment (paired by path 1): Flayed Gaze, Visionary Dance, Razor Walking, Reduced Star, Wobbling Cry (mission 58, in progress).

Logs (lower bound; the Beneath Suspicion tag dump misses some missions, e.g. Caustic Spark and Rocket Ballad print empty tags though their saves list sitreps): 11 Launch files in `LOG` (11-27 to 11-30), 10 launch dumps: Shield Deployment 4, Stolen Shields 2, Advantageous Terrain 2, The Lost 2, others 1 each. 94 strategy-side dumps: Shield Deployment 21 (top), MOCX 14, Explosives Gallery 13, Bio Purge 13, Stolen Shields 9. `D:\work\vault\projects\XCOM\Launch.log` (09-27) has none; `D:\work\XCOM-archive-2026-09-11.zip` holds no Launch logs.

### B4. Why the shields dominate

1. CI's assault pick takes the first card in each deck that passes `MeetsRequirements`; used cards go to the bottom (`X2CardManager.uc` header: "a cross between a shuffle bag and a card deck"). No weights.
2. Live `FlatRiskSitReps` (probe, `LOG\Launch.log:79916`): Congregation, MessyInsertion (`InfiltrationOnly`, skipped on assaults), ExperimentalRollout, ARFMAlienShields, ARFMOrbitalFortress (template `AHWSitrep_OrbitalDrop` missing, redscreen). Congregation and ExperimentalRollout need force level 11 (`CI\..\Config\XComGameData.ini`, `MinimumForceLevel=11`). Force level 6 to 10 leaves **one eligible negative card: Shield Deployment, 100% of assault rolls.** Below 6 none was eligible, so assaults got only a positive (Advantageous Terrain alone on 5 early missions).
3. Live SitRep1 bonuses after jepFixes removals: Comms Jamming (CI), ARFMExtraAction "Advantageous Terrain", ARFMXCOMShields (ARFM). Comms Jamming is blacklisted on SwarmDefense, SupplyExtraction, RecoverExpedition and three Emergency Defense types (`CI\..\Config\XComGameData.ini:212-226`, `WS\2371821987\Config\XcomGameData.ini:3-5` (SO Bridge: Additional Mission Types Redux)). Stolen Shields gets a third to a half of assault rolls.
4. Infiltrations draw their one flat risk from the same deck: at force level 6 to 10 the only cards are MessyInsertion and Shield Deployment, alternating.
5. The jepFixes block lists shrank both decks: 15 of 20 flat risks and 3 of 6 SitRep1 bonuses are removed (`JEP\XComInfiltration.ini` lines 7-33). Small decks repeat.
6. The other frequent names are forced by hooks, not rolled: Robotic Uprising (Alternative DLC Integration), MOCX (MOCX), The Lost (plot types and Capture Zone).

### B5. Exact lines to block both shields everywhere

1. `JEP\XComInfiltration.ini` (CRLF file), bytes generated by `mklines.py` from `ARFM\Config\XComInfiltration.ini:6` and `:14` (asserted: `+` prefix, no trailing whitespace; tabs kept; saved in `sitrepde\proposed_lines.txt`):
   - under `[CovertInfiltration.X2Helper_Infiltration]`, after the ARFMOverwatchWeakness line:
     `-FlatRiskSitReps=(FlatRiskName="CovertActionRisk_ARFMAlienShields",<10 tabs>SitRepName="ARFMDESitrep_AlienShields")`
   - under `[CovertInfiltration.X2StrategyElement_DefaultOverInfiltrationBonuses]`, after the ARFMExtraAmmoXCOM line:
     `-SitRepBonuses=(MilestoneName="SitRep1", BonusName="OverInfiltrationBonus_ARFMXCOMShields",<4 tabs>SitRepName="ARFMDESitrep_XCOMShields")`
   - Declarations: `var config array<ActionFlatRiskSitRep> FlatRiskSitReps` in `X2Helper_Infiltration ... config(Infiltration)` (`CI\X2Helper_Infiltration.uc:8, 49`); `var config array<SitRepBonusMapping> SitRepBonuses` in `X2StrategyElement_DefaultOverInfiltrationBonuses ... config(Infiltration)` (`CI\X2StrategyElement_DefaultOverInfiltrationBonuses.uc:1, 12`).
2. `JEP\XCom_Sitrep_Categories_REDUX.ini` (LF file), after `+BlockedSitReps = "AbiziOTS_Leadership3"`:
   ```
   +BlockedSitReps = "ARFMDESitrep_AlienShields"
   +BlockedSitReps = "ARFMDESitrep_XCOMShields"
   ```
   Class `X2DownloadableContentInfo_MultipleSitreps_REDUX ... config(_Sitrep_Categories_REDUX)`, array at `:33` (11-12 audit L1). The saved MCM file in Documents (`XComMultipleSitreps_REDUX_MCM.ini`) holds counts and costs only, no list, so this file is the live source for the block list. No `XCom_Sitrep_Categories_REDUX.ini` exists in Documents (no seal hijack).
3. `JEP\XComGameData.ini` (LF file), under `[CovertInfiltration.X2Helper_Infiltration]`, after `+ENVIROMENTAL_SITREPS_EXCLUDE=AbiziOTS_Leadership3`:
   ```
   +ENVIROMENTAL_SITREPS_EXCLUDE=ARFMDESitrep_AlienShields
   +ENVIROMENTAL_SITREPS_EXCLUDE=ARFMDESitrep_XCOMShields
   ```
   `var config(GameData) array<name> ENVIROMENTAL_SITREPS_EXCLUDE` (`CI\X2Helper_Infiltration.uc:55`). Note: this file was edited at 13:30 today by the recruit-price job; insert, do not regenerate it.
4. Probes for `jepCovertBlock\Config\XComjepCovertBlock.ini` (two existing probes already cover items 1a and 3):
   ```
   +ProbeCommands="get X2StrategyElement_DefaultOverInfiltrationBonuses SitRepBonuses"
   +ProbeCommands="get X2DownloadableContentInfo_MultipleSitreps_REDUX BlockedSitReps"
   ```
   HOLDING when: `FlatRiskSitReps` prints 4 rows without ARFMAlienShields; `SitRepBonuses` has no ARFMXCOMShields; `BlockedSitReps` has 54 names; `ENVIROMENTAL_SITREPS_EXCLUDE` has 55. Then `sitrepscan.py` + `freq.py` over the next 10 missions: zero shields.

Mid-campaign safety:
- `ctx.py` on the newest strategy save: 0 occurrences of `CovertActionRisk_ARFMAlienShields` and of `OverInfiltrationBonus_ARFMXCOMShields`, so no in-flight covert action or infiltration references either template.
- Removing the rows deletes the risk template (`CI\X2StrategyElement_InfiltrationCovertActionRisks.uc:18-28`) and the bonus template. Old cards left in the save's decks are skipped by name lookup (`X2Helper_Infiltration.uc:758, 783`; `X2ActivityTemplate_Infiltration.uc:160`); risk lookups in Highlander covert action code are null-checked (`CHL\XComGameState_CovertAction.uc:1319, 1367, 1411, 1489, 2316`).
- Precedent: the same `-FlatRiskSitReps` / `-SitRepBonuses` pattern has held since 09-17 (probe shows the 15 removed rows absent).
- Mission 58 (in tactical now) keeps its sitreps; the change applies at the next game start.
- Side effect: at force level 6 to 10 CI assaults get no negative sitrep (deck empty) and infiltrations always draw Messy Insertion as their flat risk. From force level 11 Congregation and Experimental Rollout enter. Positive side shrinks to Comms Jamming and Advantageous Terrain.

### B6. How the remaining sitreps are picked (weighting mechanics)

| Selector | Where | Pool | Pick rule | Weights? |
|---|---|---|---|---|
| Vanilla mission source (Guerrilla Op) | SDK `X2StrategyElement_DefaultMissionSources.uc:804-835` | every template without `bExcludeFromStrategy` | deck `SitReps`: first card passing `MeetsRequirements`, then to the bottom | none (`X2SitRepTemplate` has no weight field: `CHL\X2SitRepTemplate.uc:16-36`) |
| `MeetsRequirements` gates | `CHL\X2SitRepTemplate.uc:58-118` | force level min/max, tag already on XComHQ, `ValidMissionTypes`, `ValidMissionFamilies`, `ExcludeGameplayTags`, `StrategyReqs`, event `SitRepCheckAdditionalRequirements` (CI listener: squad-size ban on infiltrations, `SITREPS_MISSION_BLACKLIST`, `SITREPS_EXCLUSIVE_BUCKETS`, `CI\X2EventListener_Infiltration.uc:302-420`) | | |
| MSR (7 sources) | `MSR ...uc:424-570` | same pool minus `BlockedSitReps`, minus untitled | uniform random (`SYNC_RAND_STATIC`), count 1 + 1 at 50% | none; the "Categories" file holds counts, sources and the block list only |
| More Mission SITREPs | `WS\1365805339` | its own deck | chance 25 (Council, Resistance Op) / 20 (others) | none |
| CI assault | `CI\X2Helper_Infiltration.uc:727-797` | SitRep1 bonuses (positive), flat risks (negative) | 50% roll; first eligible card of each deck | none (bonus card weight exists, `BonusTemplate.Weight`, `XComGameState_MissionSiteInfiltration.uc:311-315`, not exposed in config) |
| CI environmental | `:822-956` | all non-excluded strategy sitreps minus risks, bonuses, `ENVIROMENTAL_SITREPS_EXCLUDE` | 50%, first eligible card of the shared `SitReps` deck | none |
| CI infiltration bonus tiers | `XComGameState_MissionSiteInfiltration.uc:240-295` | per milestone | first eligible card | none |

So the levers are pool size and roll chances, not weights.

### B7. Options for flattening what remains (one axis: where CI's sitreps come from)

| Option | Lines (in `JEP\XComInfiltration.ini`, section `[CovertInfiltration.X2Helper_Infiltration]`, keys at `CI\X2Helper_Infiltration.uc:52, 54`, CI values `CI\..\Config\XComInfiltration.ini:44, 48`) | What it does |
|---|---|---|
| **A (recommended)** | `ASSAULT_MISSION_SITREPS_CHANCE=0` and `ENVIROMENTAL_SITREP_CHANCE=100` | Assaults stop drawing from the 2- and 3-card decks; every CI mission gets one environmental sitrep from the big deck, cycled least-recently-used, so repeats need the whole deck to turn over. Over-infiltration bonuses and infiltration risks keep working. Loses the paired positive on assaults. |
| B | `ASSAULT_MISSION_POSITIVE_SITREP_MILESTONE="SitRep3"` | Assault positives draw from 9 live SitRep3 cards (Shadow Squad, Liberated Advent, Skirmisher Equipment Cache, Rehearsed Operation, Explosives Gallery, 4 Faction Hero incursions) in place of 2. Strongest bonuses on every rolled assault; negative side untouched. |
| C | Leave the chances; only block the shields (B5) | After the block, Advantageous Terrain and Comms Jamming alternate on rolled assaults: Advantageous Terrain becomes the new most-repeated sitrep (already 10 of 43). |

Recommendation A: it attacks the cause (decks of 1 to 3 cards) with two scalar keys, needs no `-` lines (bare scalar overrides, jepFixes loads last; same carrier as the dark-event counts in `JEP\XComMoreDarkEvent.ini`, HOLDING), and is safe mid-campaign (read at mission creation). Probe: `+ProbeCommands="get X2Helper_Infiltration ASSAULT_MISSION_SITREPS_CHANCE"` and `... ENVIROMENTAL_SITREP_CHANCE` (expect 0 and 100). Divergent alternative: shrink the hook-forced trio (Robotic Uprising, MOCX, The Lost: 23 of 43 missions), which no chance setting touches.

## Not done, confidence

- Game not launched. B5 and B7 are proven on paper (declaring class, config name, byte-exact lines, live probe of current arrays); runtime proof waits for the probes.
- Idi's exact "shouldn't be there" names are unknown: Part A lists everything drawn and finds no rule breach. Confidence high on the 16-card list (every C35 save scanned; only the latest state per object is saved, so a card drawn and redrawn between two saves would show once; AlloyPadding's two plays were both caught).
- Path 2 attribution for Jiggling Snake: medium.
- Force level 9 read from BattleData `m_iForceLevel` (tactical save) and the AlienHQ-adjacent `ForceLevel` in the strategy save: high.
- No jepFixes file was edited.
