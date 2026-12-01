# Fair Hacking and Psi PCS numbers (2026-12-01)

Ruling in force: Idi B (11-30): Aim and Speed stay at top-of-vanilla (live in jepFixes); raise Hacking and Psi only, anchored to their mod scales, worth slotting, never a must-have, Legend challenge kept.
Saves read: `save_Operation Clockwork Gasp_1` (12-01 11:40, newest), `save_Operation Wobbling Cry` (11-30), `save_AUTOSAVE- Campaign 35, Mission 57, Turn 13`. Blobs and parsers: `C:\Users\jep\.claude\jobs\9975caa0\tmp\pcsfair\` (`pcsown.py`, `units.py`, `whois.py`, `calc.py`, `charstats.py`). savescan imported read-only, nothing written next to it.
Paths: SDK = `...\XCOM 2 War of the Chosen SDK\Development\SrcOrig\XComGame\Classes\`; HL = Highlander `268500\1796402257\Src\XComGame\Classes\`; WS = `...\workshop\content\268500\`.

## Verdict
Proposed rows, per tier Basic / Advanced / Superior:
| Stat | Live now (jepFixes) | Proposed | Anchor |
|---|---|---|---|
| Hacking (LW2 Hacking PCS) | 7 / 10 / 13 | **15 / 25 / 40** | Superior = a Mk3 gremlin's hack bonus (+40); tiers 0.375 / 0.625 / 1 |
| Psi offense (CCP Psi PCS) | 2 / 5 / 8 | **53 / 61 / 72** | Psionics Ex Machina PCS roll 42-69; Superior = PexM best + 3; steps 0.375 / 0.625 / 1 of the 30-point span above PexM's worst roll |
| Will (CCP Psi PCS) | 7 / 10 / 13 | **unchanged** | already above PexM's Will 1-11; row shared with Requiem PCS |

Pp added in his stacked case (Perception's +6/+10/+16 aim = +6/+10/+16 pp):
| PCS | Basic | Advanced | Superior |
|---|---|---|---|
| Hacking, typical hacker (125), Control Robot vs MEC-class 90 | +6 | +9 | **+14** |
| Hacking, top hacker (178), same | +6 | +9 | **+15** |
| Psi, vs the PexM PCS it replaces (avg 55 psi + an ability) | -2 | +6 | **+17** |
Hardest common targets stay well short of sure: Control vs hack defense 150 lands at 36% (typical) / 48% (top); psi vs Will 120 lands at 32%.

## 1. Evidence: what he slots (save, Clockwork Gasp 12-01)
Owner IDs from `OwnerStateObject` on each item; 1092 = XComHQ (storage), others = soldiers (`whois.py`).
- Equipped: `EpicPCSPerception` aim 16, `EpicPCSSpeed` mobility 3, PexM `PCSPsi_ABB_Parkour` (psi 53), `_ABB_TrialByFire` (45), `_BS_Unstable` (67), `_Fortress` (58), `_Solace` (52), `IronSkinPCS`.
- Storage: both `CommonPCSHacking` (6, 5), `CommonPCSPsi` (Will 7, Psi 2), `CommonPCSPerception` 5, `RarePCSPerception` 9, `HyperReactivePupilsPCS`, PexM `BattleMeditation`, `MindThief`, `IronSkinPCS`.
- Confirms Idi: Aim and Speed equipped; no Hacking or Psi stat PCS equipped. Psi users slot PexM PCS instead. Integrated Warfare still not bought (0 hits for `IntegratedWarfareUnlock`). Confidence: high.

## 2. Hacking
Formula (no active mod overrides the math):
- Chance per reward = `Clamp((100 - (MinHackSuccess + RollMod)) * HackOffense / HackDefense, 0, 100)`: HL `UIHackingScreen.uc:338` (SDK `UIHackingScreen.uc:271`). RollMod = ±`HackSuccessVariance` (SDK `X2Ability_DefaultAbilitySet.uc:1700`).
- HackOffense = unit Hacking + gremlin `HackingAttemptBonus` (+25 Skulljack after Skullmining): SDK `X2AbilityToHitCalc_Hacking.uc:36-61`. HackDefense = unit `eStat_HackDefense` or object `LockStrength`: `:63-80`.
- `[WotC] Hack Fudge Rolls` (3163577003) overrides `UIHackingScreen` (`Config\XComEngine.ini:5`) with both fudge counts 0 (`Config\XComHackFudge.ini:1-3`); no source shipped; treated as neutral (medium confidence).
- Ratio math means **no diminishing returns**: +1 hacking adds `(100 - MinHackSuccess) / HackDefense` pp at any offense, until the 100 cap.

Scales:
- Gremlins: Mk1 0, Mk2 +20, Mk3 +40 (`XComGame\Config\DefaultGameData_WeaponData.ini:781,785,789`); Chimera Patchwork 0 mod, Terminal -10 (`WS\3199875321\Config\XComGameData_WeaponData.ini:12,22`). Roster gremlins: Gremlin_CV, GremlinPatchwork_CV/MG, GremlinTerminal_CV (Mk3 not seen).
- Rewards: Shutdown Robot 35, Control Robot 67 (`DefaultGameCore.ini:2359-2369`); LW2 Full Override Control (mission) 65, Control Sectopod 85, Greater Shutdown 35, variance 5 (`WS\3315062646\Config\XcomGameCore.ini:1-29`); objectives T1 23 / T2 67 (`DefaultGameCore.ini:2323-2340`).
- Legend hack defense (`_Diff_3` rows, `DefaultGameData_CharacterStats.ini`): turrets 35/70/75, MEC M1 70, MEC M2 90, Andromedon shell 80, Sectopod 150, Gatekeeper 150. Met in his saves (mods): drones 40-80, MEC variants 60-90, Frost droids 80-90, PsiDrone 110, Mini Sectopod 130, XZ Codex 150, Black ICE Codex 200, Muton Magna 175, MecRuler 500 (boss). Mission 57 objective LockStrength 80.
- His hackers (save, unit Hacking stat): 79, 81, 85, 86, 127, 152, 156, 158 (dedicated), 51-66 (part-time). Typical stacked offense = ~106 + Mk2 20 = **125**; top = 158 + 20 = **178**.

Chance table (control / shutdown), `calc.py`:
| Offense | D80 | D90 | D130 | D150 |
|---|---|---|---|---|
| 125 (typical) | 52 / 100 | 46 / 90 | 32 / 62 | 28 / 54 |
| 125 + 40 (Superior proposed) | 68 / 100 | 60 / 100 | 42 / 82 | 36 / 72 |
| 178 (top) | 73 / 100 | 65 / 100 | 45 / 89 | 39 / 77 |
| 178 + 40 | 90 / 100 | 80 / 100 | 55 / 100 | 48 / 94 |
Marginal pp per +1 hacking: control 0.41 (D80), 0.37 (D90), 0.25 (D130), 0.22 (D150); shutdown double that. Vanilla-top 13 gives only +5 pp on control vs D90, which is why the PCS never gets slotted.

Hacking outside the hack screen (risk flag): Mitzruti `MZGremlinInsanity` / `MZGremlinBetrayal` roll `50 + (Hacking + gremlin) - target HackDefense`, linear (`WS\1561030099\Src\MitzrutiPerkPack\Classes\MZGremlin_AbilitySet.uc:1287-1300, 1397-1410`, `MZ_Aim_GremlinHackStatCheck.uc:5-40`); `MZCombatScanner` scales off Hacking too (`MZ_Effect_StatBasedToHitTarget.uc:25`). `MZGremlinInsanity` sits in 6 soldiers' ability trees in the newest save (purchase state not read). For such a soldier, +40 hacking = +40 pp on Gremlin Insanity: strong for that one build, comparable to a gremlin tier. If Idi wants that capped, the alternative row is 12 / 20 / 32 (control +12 pp typical).

## 3. Psi
- Psi stat check: `BaseValue + PsiOffense - Will`, linear, 1 pp per point, capped 0-100: HL `X2AbilityToHitCalc_StatCheck.uc:19-92, 110-126`; attacker/defender stats `eStat_PsiOffense` / `eStat_Will` (SDK `X2AbilityToHitCalc_StatCheck_UnitVsUnit.uc`). Vanilla psi abilities use `BaseValue = 50` (SDK `X2Ability_PsiOperativeAbilitySet.uc:495, 854, 1089, 1247`). Perk-pack psi abilities granted through PexM GEMs may set other bases (not audited per ability; medium confidence on 50 as typical).
- Psionics Ex Machina (2222545926): PCS rows level -1, Will 1-11, PsiOffense 42-69 (`Config\XComGameData.ini:15-16`); every PexM PCS carries both stats plus an ability (`Src\...\X2Item_PsionicsExMachina.uc:173-180`, `bUseBoostIncrement = false`, so Integrated Warfare adds 33%). PexM's stated design: "the majority of the PsiOffense to come from a Psi PCS and Amp combo" (`Config\XComPsionicsExMachina_Abilities.ini:651`); Clarity of Mind grades add 12/15/17/20/25 (`:653-660`). PexM lets a non-psi-operative equip a psi PCS (`X2EventListener_PCSStats_Fix_PexM.uc:101`).
- His psi users (save, PsiOffense incl. equipped PCS): 97, 88, 87, 85, 83, 79, 67, 63, 55; typical **85** = ~30 own + ~55 PexM PCS.
- Legend Will: ADVENT 60-75, Chryssalid/Faceless 70, Berserker 75, Sectoid/Andromedon/Archon/Codex 100, Gatekeeper 120, Avatar 200 (`DefaultGameData_CharacterStats.ini` `_Diff_3`); met in saves: Requiem Magna/Mechtoid 120, Puppeteer 120, Abductor 110, Seeker/Niven/Frost 100.
- The real comparison: one PCS slot (no extra-slot mod active), so a stat Psi PCS replaces a PexM PCS. The live CCP Psi PCS (2/5/8) drops a psi user from 75% to 28% vs Will 60. That is why it sits in storage.

Chance table, psi user with own psi 30, `50 + psi - Will`:
| PCS in slot | W60 | W70 | W100 | W120 |
|---|---|---|---|---|
| live Superior CCP (8) | 28 | 18 | 0 | 0 |
| PexM worst (42) | 62 | 52 | 22 | 2 |
| PexM average (55) | 75 | 65 | 35 | 15 |
| PexM best (69) | 89 | 79 | 49 | 29 |
| proposed Basic (53) | 73 | 63 | 33 | 13 |
| proposed Advanced (61) | 81 | 71 | 41 | 21 |
| proposed Superior (72) | 92 | 82 | 52 | 32 |
Read: Superior trades the PexM ability for +17 pp over an average PexM roll (the Perception anchor); Advanced trades it for +6; Basic only wins when no PexM PCS is free. No tier beats every PexM PCS by much, so the abilities stay the draw.

## 4. Will
- Will is the defender stat in every psi stat check (above) and in panic checks: `PanicEventValue - Will` (SDK `X2AbilityToHitCalc_PanicCheck.uc` GetAttackValue/GetDefendValue). +1 Will = -1 pp to enemy mind control/panic on that soldier; Will also feeds WotC tiredness/shaken via mission Will loss (not quantified here).
- Roster Will 40-65 (typical ~53).
- Live CCP Will 7/10/13 already beats PexM's 1-11 (avg 6). Leaving it also leaves Requiem's PCS alone (Will L3 row feeds `RequiemMechapedePCS` and `RequiemNavigatorPCS`, `WS\3010467224\Src\AHWRequiemArmory\Classes\ARFM_Resources_Requiem.uc:55-57, 103-105`). Recommendation: no change.

## 5. Side effects of the rows (levels 1-3)
| Row | Who rolls it | Effect of the change |
|---|---|---|
| Hacking L1-3 | only LW2 `Common/Rare/EpicPCSHacking` (`WS\1335226018\...\X2Item_LW2WotC_PCS.uc:299-338`) | intended |
| PsiOffense L1-3 | CCP `Common/Rare/EpicPCSPsi` (live; `WS\2164176007\...\X2Item_CutContentPsionics.uc:100-181`), same-named LW2 templates are overwritten by CCP | intended |
| PexM level -1 rows | PexM PCS + `StatBoost_PEXM` | untouched (different power level) |
| WotC covert-action stat boosts | level 4 (SDK `X2Item_XpackResources.uc:147-234`) | untouched |
| MOCX enemy PCS | `NormalPCSes` = Speed/Conditioning/Focus/Perception/Agility only (`WS\1129661000\Config\XComDarkXCom.ini:23-37`) | untouched |

Mid-campaign: rows apply to PCS created after the change; owned PCS keep their stored roll (HL `XComGameState_Item.uc:179`). Safe.
Integrated Warfare interplay (not bought): LW2 Hacking `bUseBoostIncrement = false` → +33% (40 → 53); CCP Psi `bUseBoostIncrement = true` → +1 only; PexM PCS +33% (69 → 92). If IW is bought, PexM PCS pull ahead of the stat Psi PCS again; the Psi row would then need ~92-95 at Superior to keep the same trade. Flag for that day.

## 6. Exact lines
File: `jepFixes\Config\XComGameData.ini`, section `[XComGame.X2ItemTemplateManager]` (class `XComGame.X2ItemTemplateManager`, `config(GameData)`, array `StatBoostTable`; first matching row wins). Live text (game copy `...\XComGame\Mods\jepFixes\Config\XComGameData.ini:165-189`) holds the base `-` rows and jep's `+` rows. Recommended: edit jep's six `+` lines in place (same file, same section, no extra `-` needed, base removals stay):

Replace (live lines 180, 181, 184, 185, 188, 189):
```
+StatBoostTable=(PowerLevel=1, StatType=eStat_PsiOffense, MinBoost=2, MaxBoost=2)
+StatBoostTable=(PowerLevel=1, StatType=eStat_Hacking, MinBoost=7, MaxBoost=7)
+StatBoostTable=(PowerLevel=2, StatType=eStat_PsiOffense, MinBoost=5, MaxBoost=5)
+StatBoostTable=(PowerLevel=2, StatType=eStat_Hacking, MinBoost=10, MaxBoost=10)
+StatBoostTable=(PowerLevel=3, StatType=eStat_PsiOffense, MinBoost=8, MaxBoost=8)
+StatBoostTable=(PowerLevel=3, StatType=eStat_Hacking, MinBoost=13, MaxBoost=13)
```
with:
```
+StatBoostTable=(PowerLevel=1, StatType=eStat_PsiOffense, MinBoost=53, MaxBoost=53)
+StatBoostTable=(PowerLevel=1, StatType=eStat_Hacking, MinBoost=15, MaxBoost=15)
+StatBoostTable=(PowerLevel=2, StatType=eStat_PsiOffense, MinBoost=61, MaxBoost=61)
+StatBoostTable=(PowerLevel=2, StatType=eStat_Hacking, MinBoost=25, MaxBoost=25)
+StatBoostTable=(PowerLevel=3, StatType=eStat_PsiOffense, MinBoost=72, MaxBoost=72)
+StatBoostTable=(PowerLevel=3, StatType=eStat_Hacking, MinBoost=40, MaxBoost=40)
```
Will, Offense rows: unchanged.
If the new rows must instead go in a later section or file, prepend `-` copies of the six live `+` lines above (byte-exact) before the new `+` lines.
Verify: `+ProbeCommands="get X2ItemTemplateManager StatBoostTable"` in jepCovertBlock, or the next Hacking/Psi PCS drop shows the new number.

## Challenge to the anchor
- Hacking: the +16 pp anchor holds, and ratio math makes it offense-independent; it needs ~40 points, not 16, because one hacking point is worth 0.37 pp on the reward that matters. 40 is also exactly the Mk3 gremlin bonus, so the PCS reads as "a gremlin tier in your PCS slot".
- Psi: "+16 pp over nothing" is the wrong baseline. The slot always holds a PexM PCS for a psi user, so the anchor must be +16 pp over the PexM PCS it displaces, which puts Superior at 72, not 16-30. A 16-point Psi PCS would still never be slotted.

## Not done
- Did not edit jepFixes.
- Did not read which soldiers purchased MZGremlinInsanity, nor per-ability BaseValue for every PexM GEM psi ability.
- Hack Fudge Rolls has no source; assumed neutral at 0/0.
