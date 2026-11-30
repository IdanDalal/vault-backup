# XCOM item bugs: Repeater flyover, shield slots, gremlin/sawed-off slots (2026-11-30)

Scope: Campaign 35, 1081 active mods (AML `settings.json`, all entries `isActive: true`). Sources read: mod Src/Config/Localization, Highlander 1.32 Src, SDK SrcOrig, live `Launch.log` (11-30 09:57 to 11:32), saves `save_Save 430`, `save_Operation Wobbling Cry`, `save_AUTOSAVE- Campaign 35, Mission 57, Turn 13` (decompressed with `savescan.load`, blobs in job tmp). Helper scripts: `C:\Users\jep\.claude\jobs\9975caa0\tmp\itembugs\`.
Workshop root below = `C:\Program Files (x86)\Steam\steamapps\workshop\content\268500\`.

---

## Issue 1: "Repeater Kill!" after kills on full-health enemies

### Verdict
The Repeater no longer kills anything. The flyover text is the game's generic free-kill message, renamed to "Repeater Kill!" by a localization mod. The kills Idi saw came from **Between the Eyes Extended** (`BTE_Extended`, the Reaper resistance order "Between the Eyes" extended to zombies and Rippers), whose ability has no flyover text of its own, so the generic "Repeater Kill!" string shows.

### Evidence (verified)
1. Repeater converted to crit damage, all 3 tiers. `[WOTC] Better Repeater Fixed` (2284170019), `Src\WOTC_BetterRepeaterFixed\Classes\X2DownloadableContentInfo_WOTC_BetterRepeaterFixed.uc:50-68`: for `FreeKillUpgrade_Bsc/_Adv/_Sup`, `FreeKillChance = 0`, `FreeKillFn = none`, `BonusAbilities = FixedRepeater_M1/M2/M3_Ability` (+1/+2/+3 crit damage, `Config\XComGame.ini` `REPEATER_M1..M3_CRIT_DMG`). Config also zeroes `X2Item_DefaultUpgrades` `FREE_KILL_BSC/ADV/SUP/EMPOWER_BONUS` (`Config\XComGameCore.ini:1-10`). Confidence: high.
2. The patch ran. `Launch.log` `[0164.64] ScriptLog: Found X2DownloadableContentInfo X2DownloadableContentInfo_WOTC_BetterRepeaterFixed`. Mission 57 save holds 450 `FixedRepeater_M*` records (units carrying the new crit abilities). Confidence: high.
3. No other repeater path. Vanilla free kill from upgrades runs only through `FreeKillFn` (Highlander `X2Effect_ApplyWeaponDamage.uc:115`). Binary + source scan of all active `.u`/`.uc`/`.ini` for `FreeKillFn`/`FreeKillChance`: only Better Repeater, Template Master (generic copier, no ini uses it on FreeKill), The Hive + Children of the King (decorators that skip when `FreeKillFn == none`, their own comment: "FreeKillFn can be none if using Better Repeater", `X2DownloadableContentInfo_TheHive.uc:325`). No mod pack defines a second repeater-like upgrade; Resistance Firearms / MW2019 melee / MGSV shields `FreeKillUpgradePresent` (`X2Item_Global_Upgrades.uc:177-195`) only pick attachment meshes. Weapon upgrade templates have no difficulty variants. Confidence: high.
4. Flyover text source. Vanilla `FreeKillMessage="Executed!!!"` (base `Localization\INT\XComGame.int:8646`). `Better Localized Text [WOTC]` (2101468124) `Localization\XComGame.int:22-27` sets `[XLocalizedData] FreeKillMessage="Repeater Kill!"`. Highlander `X2Action_ApplyWeaponDamageToUnit.uc:900-999` shows `FreeKillMessage` for every damage result with `bFreeKill`, replaced only when the killing ability has `LocFlyOverText`. Confidence: high.
5. The killer. Mission 57 save, damage results with `bFreeKill` set: `FreeKillAbilityName=BetweenTheEyes` 80 records, `BTE_Extended` 12 records (about 6 kills; each result is stored twice across history frames, medium confidence on the halving). `BTE_Extended` kills dealt 14 to 16 damage = the target's full HP+shield (free kill damage is `TotalToKill`, Highlander `X2Effect_ApplyWeaponDamage.uc` free-kill branch), sources `StandardShot`, `LaunchGrenade`, `LWFlamethrower`, `Rend`. Confidence: high.
   - `BTE_Extended` (2618451179): `X2DownloadableContentInfo_WOTC_BTE_Extended.uc:29-33` adds it to `BetweenTheEyes`; `X2Ability_BetweenTheEyesEx.uc:34` creates it with `X2Effect_LethalWeaponDamage`; `Config\XComGame.ini:13,16,30` targets `PsiZombie`, `NecromancerZombie`, `SpectralZombie`, `SpectralStunLancer`, `CXRipperM1/M2/1/2/XCom/Exploder` (plus TheLost, BioLost). Its `Localization\XComGame.int` gives `LocFlyOverText` only to `BetweenTheEyes`, none to `BTE_Extended`. So Lost kills say "Between the Eyes" and zombie/Ripper kills say "Repeater Kill!".
6. Other sources that print the same string (inferred risk, none seen in the Mission 57 save): Mitzruti `MZ_Effect_Decapitate.uc:113` prints `FreeKillMessage` directly for `MZIaiBlow`, `MZVenomBolt`, `MZRoninIssen`, `MZVitalsShot`; Chosen SPARK Arsenal `RedLine` (`X2Ability_ChosenSparkWeapon.uc:656`, lethal vs armor > 2) is defined but attached to nothing; LW2 `Kubikuri`/`Commissar` set `bFreeKill` (Kubikuri checks name `'Kubikuri'` while the template is `LW2WotC_Kubikuri`, so it likely never fires). 0 records of any of these in the Mission 57 save.

### Fix options
| Option | Lever | What it does | Mid-campaign |
|---|---|---|---|
| A (rec) | new file `jepFixes\Localization\XComGame.int`, section `[BTE_Extended X2AbilityTemplate]`, line `LocFlyOverText="Between the Eyes"` | zombie/Ripper kills read "Between the Eyes", same as Lost kills | safe, text only, next launch |
| B | same file, `[XLocalizedData]` `FreeKillMessage="Executed!"` | every other free-kill source (Mitzruti executes, future ones) stops claiming "Repeater" | safe; jepFixes loads last (`Launch.log` line 1084 of 1088 `Checking DLC installation`), so it overrides Better Localized Text; medium-high confidence on loc merge order |

Exact lines (A + B together, ASCII or UTF-16 LE with BOM, CRLF):
```
[BTE_Extended X2AbilityTemplate]
LocFlyOverText="Between the Eyes"

[XLocalizedData]
FreeKillMessage="Executed!"
```
Recommendation: A + B. A names the real cause; B keeps the word "Repeater" off any kill the Repeater cannot make any more. Verify: next zombie or Ripper kill under the Between the Eyes order shows "Between the Eyes".

---

## Issue 2: Alloy Shield shows no upgrade slots

### Verdict
`Odd S9: Season 9 Campaign Tweaks` (3314720537) sets all three Ballistic Shields to 0 slots through Weapon Skin Replacer. Shields from other mods keep their own slot counts, which is why they show squares.

### Evidence (verified)
1. "Alloy Shield" = `BallisticShield_MG`, `[WOTC] Ballistic Shields Redux` (3750594110), `Localization\XComGame.int` `[BallisticShield_MG X2WeaponTemplate] FriendlyName="Alloy Shield"`. Template: `Src\WotCBallisticShields\Classes\X2Item_Shield.uc:148` `NumUpgradeSlots = SHIELD_MG_NUM_UPGRADE_SLOTS`; `Config\XComShields.ini:14,27,40` CV 1, MG 2, BM 2. In the save: `BallisticShield_MG` and `_CV` present.
2. Two Weapon Skin Replacer (WSR) overrides on the same templates, section `[zzzWeaponSkinReplacer.X2DownloadableContentInfo_WeaponSkinReplacer]`:
   - `Build Random Upgrade` (2981314573) `Config\XComWeaponSkinReplacer.ini:35-37` `ballisticshield_CV/MG/BM NUM_UPGRADE_SLOTS=1`
   - `Odd S9` (3314720537) `Config\XComWeaponSkinReplacer.ini:39-41` `ballisticshield_CV/MG/BM NUM_UPGRADE_SLOTS=0`
3. Last line wins. WSR applies `CHANGE_TEMPLATE` entries in array order, all difficulties (`1517938486\Src\zzzWeaponSkinReplacer\Classes\X2DownloadableContentInfo_WeaponSkinReplacer.uc:935, 1010-1024, 1301-1304`). Array order = config load order: `Launch.log` `Checking DLC installation` lines 686 (2981314573) < 805 (3314720537) < 1084 (jepFixes). Odd S9's 0 lands last. Confidence: high.
4. Slot count read by the UI: Highlander `XComGameState_Item.uc:2494` `GetNumUpgradeSlots` = template `NumUpgradeSlots` (`X2ItemTemplate.uc:407`); the only `OverrideNumUpgradeSlots` listener is Psionics Ex Machina (psi amps). Confidence: high.
5. Shields with slots are outside Odd S9's list: MGSV riot shields (2931572010) and MW2019 riot shield (2929191105) `m_iNumUpgradeSlots` 1/2/2, Cerberus Guardian Shield (1954014166) 1/2/3, Paladin (2623093239) 1, `SparkBallisticShield_*` 1/2/2 (not touched by Odd S9).
6. Side effect: Shield Attachments (2197927839) upgrades gate on `AllowedTypes = shield` (`Config\XComShieldAttachmentsSetup.ini:12`, `X2Item_ShieldUpgrades.uc:251-259`). Save holds `DraktenAlloy_Adv`, `DraktenBigboom_Adv`, `DraktenSiphon_Sup`: usable today only on the other mods' shields.

### Fix
| Option | Lever | Effect | Mid-campaign |
|---|---|---|---|
| A (rec) | `jepFixes\Config\XComWeaponSkinReplacer.ini`, existing section `[zzzWeaponSkinReplacer.X2DownloadableContentInfo_WeaponSkinReplacer]` | restore Ballistic Shields Redux's own counts | safe: template value, read at launch; no shield carries upgrades now |
| B | do nothing | keep Odd's balance choice (secondaries slotless) | n/a |

Lines to add (A):
```
; jepFixes 2026-11-30: undo Odd S9 lines 39-41 (ballistic shields 0 slots); Ballistic Shields Redux defaults
+CHANGE_TEMPLATE=(TEMPLATE=BallisticShield_CV, NUM_UPGRADE_SLOTS=1)
+CHANGE_TEMPLATE=(TEMPLATE=BallisticShield_MG, NUM_UPGRADE_SLOTS=2)
+CHANGE_TEMPLATE=(TEMPLATE=BallisticShield_BM, NUM_UPGRADE_SLOTS=2)
```
What then fits a Ballistic Shield: the 6 Drakten shield attachments; also `IRI_SpeedLoader_Upgrade` and `IRI_ExperimentalMagazine_Upgrade` (no category gate, see issue 3); vanilla upgrades do not (Configure Upgrade Slots gate). Recommendation: A, a ruling for Idi since Odd S9 zeroed these on purpose. Verify: Armory, Alloy Shield shows 2 squares; a Drakten attachment equips.

---

## Issue 3: gremlins and sawed-offs have slots; only the speedloader fits

### Verdict
The slots come from the weapon mods themselves (Chimera Squad Gremlins; LW2 Secondary Weapons, reinforced by Build Random Upgrade). Configure Upgrade Slots locks the seven vanilla upgrade families to a hardcoded list of gun categories, so the only upgrades with no category gate, Iridar's Speed Loader and Experimental Magazine, are what fit. Block the Speed Loader and the slots are dead apart from a spare Experimental Magazine.

### Evidence (verified unless marked)
1. Gremlins in the roster (save): `Gremlin_CV`, `GremlinPatchwork_CV/MG`, `GremlinTerminal_CV`. Vanilla `Gremlin_CV/MG/BM` end at 0 slots (BRU `XComWeaponSkinReplacer.ini:43-45` =1, then Odd S9 `:47-49` =0). The Chimera ones carry hardcoded slots: `Chimera Squad Gremlins` (3199875321) `Src\ChimeraSquadGremlins\Classes\MZ_Weapon_Gremlins.uc:67,83,99` (Patchwork BM 2, MG 2, CV 1) and `:156,172,188` (Terminal, same). Class `X2GremlinTemplate`, category `gremlin`, `iRange = 2`. Confidence: high.
2. Sawed-offs in the roster: `SawedOffShotgun_CV/MG/LS` (LW2 family), `SawedOff_SA_Shotgun_CV` (Spart's). LW2: `[WOTC] LW2 Secondary Weapons` (1140434643) `X2Item_LWSawedOffShotgun.uc:139` `WeaponCat='SawedOffShotgun'`, `:155` `iRange = SawedOffShotgun_CONVENTIONAL_RANGE` (=9, `Config\XComGameData_WeaponData.ini:526`), `:156` `NumUpgradeSlots = 1`; BRU `XComWeaponSkinReplacer.ini:27-29` sets 1 again; Odd S9 `:31-33` (=0) is commented out. `_LS/_CG` are Template Master ghost templates (2391820069); slot count not traced (inferred: copied from the LW2 tier, medium confidence). Spart's SA: `WeaponCat='pistol'` (`X2Item_WOTC_SpartsSawedSA_Weapon.uc:76,144,206`), slots 1/2/2 (`XComWOTC_SpartsSawedSA.ini:45,52,59`), so vanilla upgrades DO fit Spart's sawed-off.
3. The gate. `Configure Upgrade Slots` (1171964288) `Src\ConfigureUpgradeSlots\Classes\X2DownloadableContentInfo_ConfigureUpgradeSlots.uc:61-69` replaces `CanApplyUpgradeToWeaponFn` on every template whose name contains `AimUpgrade`, `FreeFireUpgrade`, `MissDamageUpgrade`, `FreeKillUpgrade`, `CritUpgrade`, `ClipSizeUpgrade`, `ReloadUpgrade`; `:82-111` allows only (a) `RangeAccuracy` set and `iRange == -1`, or (b) category in a hardcoded list `pistol, rifle, shotgun, cannon, sniper_rifle, vektor_rifle, bullpup, sidearm`. Gremlin (`gremlin`, iRange 2) and LW2 sawed-off (`SawedOffShotgun`, iRange 9) fail both. `Launch.log [0164.48] ConfigureUpgradeSlots: Patch ... CanApplyUpgradeToWeaponFn` confirms it ran. The category list is code, with no config key. Confidence: high.
4. Other upgrade families gate on their own lists: Melee Attachments (2134785102) `AllowedTypes` sword/combatknife/glaive/Odachi/Wakizashi/throwingknife; Shield Attachments `shield`; Immolator chemthrower upgrades; Psionics Ex Machina GEMs psi amps only. None list `gremlin` or `SawedOffShotgun`.
5. The open ones. `[WOTC] Iridar's SPARK Arsenal 3.2` (2127166233) `X2Item_SparkArsenal.uc:56-96`: `IRI_ExperimentalMagazine_Upgrade` and `IRI_SpeedLoader_Upgrade` use vanilla `SetUpWeaponUpgrade` = `X2Item_DefaultUpgrades.CanApplyUpgradeToWeapon` (Highlander `X2Item_DefaultUpgrades.uc:1021-1046`: mutual-exclusion check only, no category). Iridar's `CanWeaponApplyUpgrade` hook only restricts its Artillery Cannons. Both fit any slot on any weapon. The save shows 3 Speed Loader and ~29 Experimental Magazine records, most magazines installed on guns. Inferred: Idi has no spare Experimental Magazine, so the Speed Loader is the only one he sees fit.

### Answer: does blocking the Speed Loader leave dead slots?
Yes. On Chimera gremlins and LW2 sawed-offs the only remaining fit is a spare Experimental Magazine (clip size; useless on a gremlin, which has infinite ammo). Vanilla gremlins already have 0 slots; Spart's sawed-off keeps all vanilla upgrades.

### Fix options
| Option | Lever | Effect | Mid-campaign |
|---|---|---|---|
| A (rec) | `jepFixes\Config\XComWeaponSkinReplacer.ini`, same WSR section, NUM_UPGRADE_SLOTS=0 | slot squares disappear on Chimera gremlins and LW2 sawed-offs | safe: no gremlin or sawed-off carries an upgrade in the latest saves (checked `m_arrWeaponUpgradeNames`); an installed upgrade would stay active, only hidden |
| B | small script mod (jep's 7th): in `OnPostTemplatesCreated`, after Configure Upgrade Slots, re-point the 7 vanilla families' `CanApplyUpgradeToWeaponFn` to a copy of `CanApplyUpgradeToWeaponPatched` with a config category list that adds `SawedOffShotgun` | vanilla scopes, crit, mags, autoloaders fit LW2 sawed-offs | safe; risk = run order against Configure Upgrade Slots (both patch in OnPostTemplatesCreated), verify by log line |
| C | Template Master / WSR: change LW2 sawed-off `WeaponCat` to `shotgun` or `iRange` to -1 | vanilla upgrades fit | rejected: LW2 sawed-off abilities gate on `SawedOffShotgun` (`X2Ability_SawedOffShotgunAbilitySet.uc:55` `VALID_WEAPON_CATEGORIES_FOR_SKILLS`); iRange -1 removes its range cap |

Lines to add (A):
```
; jepFixes 2026-11-30: gremlins and LW2 sawed-offs, no upgrade fits these slots once the Speed Loader is blocked (Configure Upgrade Slots category gate)
+CHANGE_TEMPLATE=(TEMPLATE=GremlinPatchwork_CV, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=GremlinPatchwork_MG, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=GremlinPatchwork_BM, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=GremlinTerminal_CV, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=GremlinTerminal_MG, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=GremlinTerminal_BM, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=SawedOffShotgun_CV, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=SawedOffShotgun_MG, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=SawedOffShotgun_BM, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=SawedOffShotgun_LS, NUM_UPGRADE_SLOTS=0)
+CHANGE_TEMPLATE=(TEMPLATE=SawedOffShotgun_CG, NUM_UPGRADE_SLOTS=0)
```
Recommendation: A for gremlins (no upgrade has any effect on them). For LW2 sawed-offs, A now; B only if Idi wants real upgrades on sawed-offs. Leave Spart's `SawedOff_SA_Shotgun_*` alone. Verify: Armory, Patchwork gremlin and sawed-off show no squares; `SawedOffShotgun_LS` is the medium-confidence line (ghost template; if squares remain, Template Master writes after WSR).

---

## Not done
- Did not write to jepFixes, game folders, Documents, AML or the vault.
- Did not trace `SawedOffShotgun_LS/CG` slot origin or every Speed Loader blocking route.
- Did not identify the target unit type of each Mission 57 free kill (unit template name sits outside the serialized damage result); the 14 to 16 HP figure points at zombies/Rippers, medium confidence.
- `Robo-Squad Size Enhanced` (2360829219) ships a stray `XComGame.u`; unrelated, flagged only.
