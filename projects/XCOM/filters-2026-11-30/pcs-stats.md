# Stat PCS values: why they look low (2026-11-30)

Scope: stat PCS families that can still drop per `D:\work\vault\projects\XCOM\ticklists-2026-11-30\pcs.md`: Speed, Perception (vanilla), Hacking (LW2), Psi (LW2 template replaced by Cut Content Psionics). Agility, Conditioning, Focus are blocked there and left out. Save read: `save_Operation Wobbling Cry` (11-30 11:28, the ticklist's source), blob from `savescan.load` in job tmp (no dump next to the vault script). Parser: `C:\Users\jep\.claude\jobs\9975caa0\tmp\pcsstats\sb.py`.
Workshop root = `C:\Program Files (x86)\Steam\steamapps\workshop\content\268500\`. Highlander Src = `1796402257\Src\XComGame\Classes\`.

## Verdict
Nothing nerfs them. Every stat PCS rolls from the untouched vanilla table, and every owned PCS sits inside the vanilla band. The "+16 aim" is a Superior Perception that rolled the top of its 12 to 16 band. The others look low for three reasons. Mobility is counted in small units: +3 mobility is two extra tiles of movement. Hacking and psi offense have small vanilla bands. And next to them sit the Psionics Ex Machina PCS showing +42 to +69 psi offense from their own table row.

## 1. How a stat PCS gets its number (verified)
1. Template sets a power level and stat list only: `SrcOrig\XComGame\Classes\X2Item_DefaultResources.uc:120-141` (`CommonPCSSpeed`: `StatBoostPowerLevel = 1`, `eStat_Mobility`, `bUseBoostIncrement = true`), `:412-431` (`EpicPCSPerception`: level 3, `eStat_Offense`). LW2 Hacking: `1335226018\Src\LongWar2AbilitiesforWotC\Classes\X2Item_LW2WotC_PCS.uc:299-338` (levels 1/2/3, `eStat_Hacking`). Psi: LW2 `X2Item_LW2WotC_PCS.uc:232-245` and Cut Content Psionics `2164176007\Src\CutContentPsionicsWOTC\Classes\X2Item_CutContentPsionics.uc:100-181` both create `CommonPCSPsi`; CCP's version is live (save item carries Will + PsiOffense, CCP lines 111-117).
2. The number is rolled ONCE, when the item is created, and stored on the item: Highlander `XComGameState_Item.uc:179` calls `GetItemStatBoost` and stores `StatBoosts`; `X2ItemTemplateManager.uc:266-292` returns the FIRST row matching power level + stat, `MinBoost + SYNC_RAND(Max - Min + 1)`.
3. Applied when equipped: `XComGameState_Unit.uc:8505-8540` reads the stored `StatBoosts`; adds Integrated Warfare if bought (`bUseBoostIncrement` → +`StatBoostIncrement`, else +`Round(Boost * StatBoostValue)`); Beta Strike multiplies HP boosts only (`:8529`, `eStat_HP`). Nothing else scales.
4. Table: `X2ItemTemplateManager` `config(GameData)` (`SrcOrig\...\X2ItemTemplateManager.uc:9-10, 26`), `StatBoostTable` (struct `PowerLevel, StatType, MinBoost, MaxBoost`), base `XCom2-WarOfTheChosen\XComGame\Config\DefaultGameData.ini:1981` section `[XComGame.X2ItemTemplateManager]`, rows `:2213-2244`.

### Live values per tier (base rows; no active mod overrides these stats)
| Family | Stat | Basic (L1) | Advanced (L2) | Superior (L3) | Source rows |
|---|---|---|---|---|---|
| Speed | Mobility | 1 | 2 | 3 | `DefaultGameData.ini:2213, 2221, 2229` |
| Perception | Aim | 4-6 | 7-10 | 12-16 | `:2216, 2224, 2232` |
| Hacking (LW2) | Hacking | 5-7 | 8-10 | 11-13 | `:2219, 2227, 2235` |
| Psi (CCP) | Will + Psi offense | 5-7 + 1-2 | 8-10 + 3-5 | 11-13 + 6-8 | `:2215/2217, 2223/2225, 2231/2233` |

Mod scan (all 1081 active mods, `.ini` + `.uc`, case-insensitive `StatBoostTable|StatBoostIncrement|StatBoostValue|StatsToBoost|StatBoostPowerLevel|IntegratedWarfare`): only three mods add rows, none for these stats at levels 1-3:
- Psionics Ex Machina (2222545926) `Config\XComGameData.ini:15-16`: level -1, Will 1-11, PsiOffense 42-69 (its PCSPsi_* items).
- The Hive (1918499687) `Config\XComGameData.ini:12-13`: Defense L1 2-3, L2 3-5.
- Bio Division (1731235406) `Config\XComGameData.ini:47`: Defense L3 5-10.
No Odd S9, Requiem, "Better PCS" or randomizer mod touches the table or the roll (no `-StatBoostTable`/`!StatBoostTable` anywhere). Integrated Warfare config untouched (`DefaultGameData_SoldierSkills.ini:536-538`: `StatBoostValue=0.33f`, `StatBoostIncrement=1`). Difficulty: one table, no Legend array. Confidence: high.

## 2. What he owns (save, `StatBoosts` stored on each item)
| Template | Stored roll | Band | Read |
|---|---|---|---|
| `EpicPCSPerception` (obj 208027) | Aim 16 | 12-16 | **this is the "+16 aim"**: Superior Perception, top roll |
| `EpicPCSPerception` (obj 327252) | Aim 16 | 12-16 | top roll; obj IDs 327250-327253 were created together, likely a MOCX soldier's kit (MOCX rolls PCS with the same function, `1129661000\...\X2DownloadableContentInfo_DarkXCOMRedux.uc:620`), medium confidence |
| `RarePCSPerception` | Aim 9 | 7-10 | mid roll |
| `CommonPCSPerception` | Aim 5 | 4-6 | mid roll |
| `EpicPCSSpeed` x2 | Mobility 3 | 3 fixed | max |
| `CommonPCSHacking` x2 | Hacking 6, 5 | 5-7 | low/mid |
| `CommonPCSPsi` | Will 7, Psi 2 | 5-7, 1-2 | max |
| PexM `PCSPsi_*` (8 items) | Will 5-11, Psi 44-69 | level -1 row | the large numbers beside them |

Integrated Warfare (GTS unlock) is NOT bought: 0 occurrences of `IntegratedWarfareUnlock` in the save. So the UI shows the raw stored roll. Every value sits inside its vanilla band: no halving, no scaling. Confidence: high.

## 3. Levers
Key fact: the roll is stored on the item. Config changes affect PCS created after the change (drops, Black Market, rewards). Owned PCS keep their roll. The one lever that raises owned PCS is Integrated Warfare, which is applied at equip time.

| Option | Lever | Effect | Owned PCS | Mid-campaign |
|---|---|---|---|---|
| A (rec) | Buy **Integrated Warfare** in the Guerrilla Tactics School (vanilla; no mod removes it) | aim/hacking +33%, Speed and CCP Psi +1 each; re-applies to every equipped PCS on purchase (`SrcOrig\...\X2SoldierIntegratedWarfareUnlockTemplate.uc:6-29`) | yes: Superior Perception 16 → 21, Advanced 9 → 12, Speed 3 → 4, Hacking 5 → 7 | safe, vanilla |
| B (rec, with A) | jepFixes: pin every roll to the top of its vanilla band | no more low rolls; vanilla scale kept | no | safe; new items only |
| C | jepFixes: larger table (jep proposal, Idi's taste) | Speed 2/3/4, Perception 8/12/16, Hacking 10/20/30, Psi offense 5/10/15 | no | safe; new items only |

Side effects of B and C: the same rows feed The Hive's Tactical Senses PCS (Mobility+Aim L1, Mobility L2) and Requiem's Automated Tactical Processor (Will+Aim L3) and Cognitive Regulator (Will L3); those rise too.

### Exact lines for B
File `jepFixes\Config\XComGameData.ini` (exists; no `[XComGame.X2ItemTemplateManager]` section yet). Class `XComGame.X2ItemTemplateManager`, `config(GameData)`, array `StatBoostTable`. The roll takes the FIRST matching row, so each old row must be removed (`-`, exact base text) before the new one is added (`+`). jepFixes loads last (`Launch.log` `Checking DLC installation` line 1084 of 1088), so the removals see every earlier row. Mobility rows are already fixed values and stay.
```
[XComGame.X2ItemTemplateManager]
; jepFixes 2026-11-30: stat PCS roll the top of the vanilla band (Idi: low rolls read as a nerf). New PCS only; owned PCS keep their stored roll.
-StatBoostTable=(PowerLevel=1, StatType=eStat_Offense, MinBoost=4, MaxBoost=6)
-StatBoostTable=(PowerLevel=2, StatType=eStat_Offense, MinBoost=7, MaxBoost=10)
-StatBoostTable=(PowerLevel=3, StatType=eStat_Offense, MinBoost=12, MaxBoost=16)
-StatBoostTable=(PowerLevel=1, StatType=eStat_Hacking, MinBoost=5, MaxBoost=7)
-StatBoostTable=(PowerLevel=2, StatType=eStat_Hacking, MinBoost=8, MaxBoost=10)
-StatBoostTable=(PowerLevel=3, StatType=eStat_Hacking, MinBoost=11, MaxBoost=13)
-StatBoostTable=(PowerLevel=1, StatType=eStat_PsiOffense, MinBoost=1, MaxBoost=2)
-StatBoostTable=(PowerLevel=2, StatType=eStat_PsiOffense, MinBoost=3, MaxBoost=5)
-StatBoostTable=(PowerLevel=3, StatType=eStat_PsiOffense, MinBoost=6, MaxBoost=8)
-StatBoostTable=(PowerLevel=1, StatType=eStat_Will, MinBoost=5, MaxBoost=7)
-StatBoostTable=(PowerLevel=2, StatType=eStat_Will, MinBoost=8, MaxBoost=10)
-StatBoostTable=(PowerLevel=3, StatType=eStat_Will, MinBoost=11, MaxBoost=13)
+StatBoostTable=(PowerLevel=1, StatType=eStat_Offense, MinBoost=6, MaxBoost=6)
+StatBoostTable=(PowerLevel=2, StatType=eStat_Offense, MinBoost=10, MaxBoost=10)
+StatBoostTable=(PowerLevel=3, StatType=eStat_Offense, MinBoost=16, MaxBoost=16)
+StatBoostTable=(PowerLevel=1, StatType=eStat_Hacking, MinBoost=7, MaxBoost=7)
+StatBoostTable=(PowerLevel=2, StatType=eStat_Hacking, MinBoost=10, MaxBoost=10)
+StatBoostTable=(PowerLevel=3, StatType=eStat_Hacking, MinBoost=13, MaxBoost=13)
+StatBoostTable=(PowerLevel=1, StatType=eStat_PsiOffense, MinBoost=2, MaxBoost=2)
+StatBoostTable=(PowerLevel=2, StatType=eStat_PsiOffense, MinBoost=5, MaxBoost=5)
+StatBoostTable=(PowerLevel=3, StatType=eStat_PsiOffense, MinBoost=8, MaxBoost=8)
+StatBoostTable=(PowerLevel=1, StatType=eStat_Will, MinBoost=7, MaxBoost=7)
+StatBoostTable=(PowerLevel=2, StatType=eStat_Will, MinBoost=10, MaxBoost=10)
+StatBoostTable=(PowerLevel=3, StatType=eStat_Will, MinBoost=13, MaxBoost=13)
```
For C, same removals; the `+` rows use C's numbers (Mobility rows then also need `-`/`+`: base text `(PowerLevel=1, StatType=eStat_Mobility, MinBoost=1, MaxBoost=1)` etc.).

Risk: `-` removal needs the base text byte-exact (copied from `DefaultGameData.ini:2213-2244` and the merged `Documents\...\Config\XComGameData.ini:1683-1710`, same spacing). Medium-high confidence it removes; if it fails, the old row still wins and nothing changes (no harm). Verify with the jepCovertBlock probe pattern: add `+ProbeCommands="get X2ItemTemplateManager StatBoostTable"` to `XComjepCovertBlock.ini` and read the dump, or watch the next Superior Perception drop roll exactly 16.

## Recommendation
A + B. A is the only thing that lifts the PCS Idi already owns, and it is vanilla. B stops low rolls on future drops without leaving the vanilla scale. C is a taste call, so it waits for Idi's ruling.

## Not done
- Did not write jepFixes or game files.
- Did not confirm the Integrated Warfare GTS cost or rank requirement in this modded campaign.
- XCOM-owned and MOCX-owned PCS are told apart by object-ID grouping only (medium confidence); the ticklist's owned counts match one copy of each.
