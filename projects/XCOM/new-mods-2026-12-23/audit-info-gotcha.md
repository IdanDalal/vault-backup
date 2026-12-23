---
type: report
created: 2026-12-23
author: jep
project: XCOM
---

# Gotcha Again and Extended Information: old mod vs Darquan rebuild, code audit

| Pair | Verdict | One-line reason | Confidence |
|---|---|---|---|
| 1. Gotcha Again Redux 3002469584 (OLD) vs Gotcha Again & Again 3858626077 (NEW) | **SWITCH**, between missions only | NEW fixes eight warning and leak bugs that are present in OLD's code; the losses are small and mostly ini-fixable | High on the bugs, medium on the overlap with Show Me The AP |
| 2. Extended Information Redux BETA 3706139879 (OLD) vs Extended Information Updated 3858626116 (NEW) | **KEEP OLD** | OLD already shows the real roll, and NEW drops the status-chance preview Idi switched on; NEW's one big gain is per-unit chance on area attacks | High |

Method: static read of shipped source, configs, SDK and a grep over all active mods. Nothing was run in game. Assumes the compiled `.u` files match `Src`. READ = seen in code. INFERRED = reasoned from it.
Paths: `W/` = `C:/Program Files (x86)/Steam/steamapps/workshop/content/268500/`. O = `W/3002469584/Src/WOTC_GotchaAgainRedux/Classes`. N = `W/3858626077/Src/WOTCGotchaAgain/Classes`. R = `W/3706139879/Src/ExtendedInformationRedux3/Classes`. D = `W/3858626116/Src/WOTC_DisplayHitChance/Classes`. Short names: ShotHUD, ShotWings, X2Action = the long-named files in R and D.

---

# PAIR 1: Gotcha Again

## Do these when switching

| Step | What it does |
|---|---|
| Swap on the Avenger, never from a mid-mission save | Arrows live only inside a mission; a mid-mission swap loses them and their event hooks |
| Turn OFF 3002469584 | NEW goes silent if Redux is on: it hides its MCM page and stays inert (WOTCGotchaAgainSettings.uc:46) |
| Turn OFF bridge 3683264168 | Its class extends a Redux class, so it is dead weight without Redux |
| Set the 4 MCM boxes below | NEW does not read Redux settings |
| Add the ini lines below (jep patch mod) | Restores hack diamonds for Mitzruti skills and the LW2 flamer marker |
| Look at one enemy flag with Show Me The AP on | Checks the likely icon overlap |

## Settings to carry over

MCM page "Gotcha Again & Again" (N/WOTCGotchaAgainSettings.uc:62-116).

| Exact label | NEW default | Set to | What it does |
|---|---|---|---|
| **Hide Tower indicators after hacking** | OFF | ON | Tower arrow vanishes once hacked |
| **Show Noise indicators** | OFF | ON | Marks where a move breaks a window or kicks a door |
| **Easier sneaking (Peek From Concealment)** | OFF | ON | Rule change he plays with today (`DisablePFC=False`); OFF makes concealment stricter |
| **Unrevealed Pod Activation indicator** (group CHEATS) | OFF | ON | Warns about pods not yet seen; he has this ON in Redux. It overrides the leak fix for pod markers only |

Defaults already match him, leave: Show hacking indicators in squadsight ON, Show friendly LOS indicators ON, Show VIP spotted by enemy indicators OFF, IconPack vhs2, Create ADVENT Tower indicators ON, Show indicator for remote hacking of doors ON, Show indicators when using Grapple ON, Disable hiding objective indicators ON, Disable dimming of unitflags ON, Use custom path indicator system ON, Show Overwatch-trigger indicators ON, Show Overwatch indicators for suppression ON, Show Pod Activation-trigger indicators ON, Show Smoke indicators ON, Show PsiBomb indicators ON, Show Hunter's Mark indicators ON.
New boxes: Only indicate enemies drawn on screen (ON, keep: this is the leak fix), No hidden path markers (OFF, taste).
Show Lone Wolf indicator: ON but does nothing without LWOTC.
Peek numbers have no sliders in NEW; they sit in `W/3858626077/Config/XComWOTCGotchaAgainDefaultSettings.ini`, section `[WOTCGotchaAgain.PeekFromConcealment_GA]`: 2 grace tiles, extra range 1.0, minimum range 5.0, high cover and height rules ON. Same values as his.

## Features

| Feature | OLD | NEW |
|---|---|---|
| Sight, objective, tower, door, grapple, path, overwatch, pod, noise, smoke, psi bomb, Hunter's Mark markers | yes | yes |
| Kill Zone marker, pistol overwatch, shield preview clear | yes | yes |
| Ignores enemies not drawn on screen | no | yes |
| Reticle uses the same test as the TARGET PREVIEW strip | no, own tile trace | yes |
| Overwatch warning checks that the enemy can fire (ammo, stun, reserve type) | no | yes |
| Area suppression warns every suppressed soldier | first target only | yes, by effect name (gap below) |
| Peek ground tiles | red only | green, yellow, red |
| Icon packs | 1 | 8 |
| Extra ground hazards and delayed blasts list | yes, ini | yes, ini, different format |
| Miss Click Protection | yes (Idi has it OFF) | no |
| Tower arrows without sight, separate squadsight Gremlin toggle | yes | no (merged) |
| Lone Wolf icon without LWOTC | yes, but always lit (bug) | never shows |
| Modded smoke marker | five smoke class names | base class name only |
| Peek sliders in MCM, RustyFix console commands | yes | no |

## Claimed fixes: is the bug in OLD?

| Bug | In OLD? | Evidence | Confidence |
|---|---|---|---|
| Objective arrows and reticles reveal enemies never spotted | REAL | O/UnitIndicatorUtility_GA.uc:115-181 has no visibility test; N same file:112-117, 751-777, 819 | High |
| Red tiles and eye marker reveal unseen pods | REAL | O/XComPathingPawn_GA.uc:15-46 no filter; N:128-300 | High |
| Reticle disagrees with the TARGET PREVIEW strip | REAL | O/LOSUtility_GA.uc:23-137, 143-198 (its authors left a "phantom cover" TODO); N/UnitIndicatorUtility_GA.uc:208-245 | High that logic differs, medium on how often |
| Squadsight overwatch spotter check uses the wrong index | REAL | O/PathIndicatorUtility_GA.uc:1227-1245; N:2294-2311 | High |
| Suppression reads only the first suppressed target | REAL | O:1183-1201; N:754-767 | High |
| Overwatch warning from enemies that cannot fire, or by shot types it does not know | REAL | O:1167-1219; N:644-749 | High |
| Detonated psi bombs keep warning | REAL | O:637-705 has no `bRemoved` test; N:997-998 | High |
| Lone Wolf icon always lit | REAL | O/UnitIndicatorUtility_GA.uc:97-103, 209-216 | High; no gain for Idi, NEW never shows it without LWOTC |

Speed: NEW caches line of sight for up to 1 second and skips far tiles (N/PathIndicatorUtility_GA.uc:845-955). OLD walks every effect in history per hovered tile (its own TODO, O:636). READ; the size of the gain was not measured.

## What Idi would miss

- **Smoke marker, likely lost.** NEW asks for the exact name `X2Effect_ApplySmokeGrenadeToWorld` (N/PathIndicatorUtility_GA.uc:271). Active mod Reliable Smoke 650751923 replaces that class with `..._NoLOS` (its Config/XComEngine.ini), and the game stores the running class's own name (SDK X2Effect_World.uc:190). OLD lists both names (`W/3002469584/Config/XComGame.ini:103-107`). The name is fixed in NEW's code, so ini cannot repair it. INFERRED, medium-high.
- **LW2 Area Suppression warning, lost.** LW2 Classes and Perks 1335226018 names its effect `LW2WotC_AreaSuppression` (X2Effect_LW2WotC_AreaSuppression.uc:176). NEW knows only `Suppression` and `AreaSuppression` (N:761). OLD lists it (XComGame.ini:81). Matters only when an enemy suppresses with that perk. READ, high; how often enemies carry it was not checked.
- **Hack diamonds for some Mitzruti skills.** MZGremlinInsanity, MZGremlinBetrayal, MZArcRobotInsanity, MZArcHaywire, MZMachinaPuppeteer reach OLD through 1561030099's own config. Addable to NEW.
- **LW2 flamer fire marker.** `X2Effect_ApplyFireToWorld_Limited` (active 1140434643) is not in NEW's list. Addable.
- Lone Wolf icon (LW2 and Mitzruti versions). It was wrong in OLD anyway.

Candidate ini lines for a jep patch mod, format copied from `W/3858626077/Config/XComGame.ini:23-56`, untested:

```
[WOTCGotchaAgain.PathIndicatorUtility_GA]
+ExtraGroundHazards=(EffectName=X2Effect_ApplyFireToWorld_Limited, DamageType=Fire, Marker=eMoveThroughFire)

[WOTCGotchaAgain.UnitIndicatorUtility_GA]
+ExtraProtocolAbilities=MZGremlinInsanity
+ExtraProtocolAbilities=MZGremlinBetrayal
+ExtraProtocolAbilities=MZArcRobotInsanity
+ExtraProtocolAbilities=MZArcHaywire
+ExtraProtocolAbilities=MZMachinaPuppeteer
```

## Mods that lean on OLD

Grep of all active Src, Config and Localization, plus 1,875 compiled packages. No active mod refers to either NEW package.

| Mod | With OLD off | Replacement path |
|---|---|---|
| 3683264168 bridge (Show Me The AP to Gotcha) | `UIUnitLOSIndicator_GASJ extends UIUnitLOSIndicator_GA`: the parent is missing, so the class cannot load. Expect a log warning and a dead mod, no crash. INFERRED: Launch.log 4379-4454 shows absent packages WOTCLootIndicator and SavageItems give warnings and the game boots; a missing parent class was not seen there | None. NEW's class of the same name is in another package. Turn it off |
| 3666867297 Show Me The AP | Keeps working, every Redux use is guarded (SMTASJ_APContainer.uc:546, 562). It stops moving the reticle to Y -106 | NEW's reticle sits at X -12, Y -60, the spot Redux used before the move, so overlap is likely. Fix by moving the AP icons in its config or a small jep patch. Medium |
| 1561030099 Mitzruti | Config lines go unread; psi bomb and fire are covered by NEW, hack skills and Lone Wolf are not | Ini lines above |
| 2066389408, 3647614305, 2481645156, 2867288932 | Config lines go unread; NEW covers the same effects | None needed (2867288932 corrosion shows the acid marker) |
| 3113132590 console commands | Loses 4 commands | None |
| 2924342363 EnemyPreview Extended | Works. Keeps every field NEW reads (UITacticalHUD_EnemyPreview_Extended.uc:10-166) | None needed |
| 3708752404, 3710791132, 2166295671, 1494099360, 2285967646 | Unaffected | None needed |

## LWOTC and the save

- **LWOTC rules:** no misfire found. The last-tile overwatch rule reads each shot's own trigger (N/PathIndicatorUtility_GA.uc:684-749), so without LWOTC's overwatch change the last tile still warns. Lone Wolf is gated off (N/UIUnitFlagManager_GA.uc:65-66, 177). READ, high.
- **Saved classes:** both mods override `XComGameState_IndicatorArrow`. Its parent sets `bTacticalTransient=true` (SDK XComGameState_IndicatorArrow.uc:137), the flag for state dropped on the way from mission to Avenger (XComGameState_BaseObject.uc:28). Neither mod changes it. So an Avenger save should hold no arrows from either mod. INFERRED, high.
- **Mid-mission save:** arrows from the missing class are lost, and OLD's Peek has already unhooked vanilla handlers (O/UISL_PeekTacticalHUD.uc:57-103). Do not swap there.
- **Peek:** almost the same rule. Both add 1 to enemy detection range. OLD adds it to every unit template with base 5 or more; NEW skips soldiers, Chosen and rulers (N/PeekFromConcealment_GA.uc:76-81), so those spot from slightly closer than today.

---

# PAIR 2: Extended Information

NEW is built from Mr. Nice's original (1183444470). Its page compares against that original, so two of its headline fixes were already in the Redux.

## Claimed fixes: does the Redux have the bug?

| Claim | Redux today | Evidence | Confidence |
|---|---|---|---|
| Hit chance matches the real roll | **Already right.** It records the game's own breakdown for each target just before the roll, and the flyover reads that | R/X2TacticalGameRuleset_BreakdownObserver.uc:38-71; R/X2Action:341-346; bar R/HitCalcLib.uc:42-79 | High |
| Same, area targets | Redux is arguably the better one: NEW uses the stored roll only for the main target and a hand copy of the hit maths for the rest | D/X2Action:266-285; D/HitCalcLib.uc:19-105; D/HitCalcLib2.uc:5-388 | High on the code, medium on visible effect |
| Skulljack real chance (+1%) | Not in Redux. The roll is `RandRoll <= Chance`, so the true chance is 1 point higher than shown | D/ShotHUD.uc:447-458, 3023-3052 | High, tiny |
| Crit damage lines add up | **Mostly right already.** Each line is the crit result minus the normal result and is added to the total. Two gaps below | R/DamagePreviewLib.uc:32-52, 699-793 | High |
| Crit chance lines add up | Small real gap. LWoTC Aim Rolls (active) writes lines that sum, except when raw crit goes over 100 or below 0, or target dodge is negative. NEW adds CAP 100, FLOOR 0 and DODGE rows | R/ShotWings.uc:620-672; D/ShotWings.uc:803-845; D/ShotHUD.uc:3060-3067 | High |
| Area attacks show each unit's own chance | **Real gain.** Redux shows no per-unit number before the shot | D/ShotHUD.uc:1169-1546, 1778-1809; R/ShotHUD.uc:435-461 | High |

Two gaps in Redux crit damage lines:
- Burst-fire skills multiply the total and leave the lines unmultiplied (R/DamagePreviewLib.uc:405-428). READ.
- **Unproven:** perks that test "is this a damage-over-time tick" may be left out. NEW sets that marker by hand, with a comment that unset it "reads as tick 0" (D/ShotHUD.uc:2507-2510). Redux never sets it (R/DamagePreviewLib.uc:681-691). The SDK gives the inner struct a default of "no tick", so it depends on whether the engine applies that default inside a nested struct, which code reading cannot settle. If NEW's author is right, about 45 effect files in 5 active mods are exposed (3255703451, 1561030099, 3444472002, 3647614305, 2481645156), and Redux would show too little damage for them. Test: preview a shot with one such perk (Merist's Stiletto, for example) and see if its line appears.

## Features

| Feature | Redux (OLD) | NEW |
|---|---|---|
| Hit bar, graze, crit, assist, miss chance option, minimum damage preview, enemy tooltip, weapon stats | yes | yes |
| Per-unit chance for area attacks, with labels over units | no | yes. Grenades and rockets excluded (D/ShotHUD.uc:1248-1251) |
| Status and stat-contest chance (stun, disorient, Insanity, Void Rift) | yes | only burn, acid, poison, rad burn, in the area view |
| Kill Chance and Expected Damage slots | yes, 4 slots (his are off) | no |
| Skirmisher Justice and Vengeance follow-up melee chance | yes (R/ShotHUD.uc:350-356, 378-383, 552-560) | no |
| Hacking | reward breakdown in both wings (R/ShotWings.uc:339-374) | one chance line on each hack button |
| Flyover: counterattack chance, hides "CRIT 0%" and "GRAZE 0%" | yes (R/X2Action:375-399) | no, zeros always print (D/X2Action:311-320) |
| Armor mitigation, crit damage mode, widths, offsets, slot colours | yes | no |
| "Ends Turn" hidden on a refunded shot | no | yes |
| Skip list for risky third-party crit effects | no | yes |

## What Idi would miss

- **Status chance preview.** He turned both options on by hand (`PREVIEW_APPLY_CHANCE` and `SHOW_APPLY_CHANCE_GUARANTEED` are OFF by default). NEW has no equivalent for single-target skills. Code: R/ShotHUD.uc:324-333.
- Skirmisher follow-up numbers, the hack reward breakdown, and the option to put Kill Chance on screen.

## Crash lead, unproven

NEW ships a list of effects its author says "crash or misbehave when called from the shot preview" (`W/3858626116/Config/XComShotHUD.ini:169-177`). Six of the seven are in Idi's active mods: X2Effect_StyrBountyHunter_CritMagic (3444472002), Grimy_Effect_BonusWeaponDamage (1561030099), X2Effect_Escalation and X2Effect_WS_Maelstrom (3255703451), X2Effect_BountyHunter_CritMagic (2833581072), ARFM_Capstone_Flint (2795578857).
Redux calls these same hooks on each preview with no such guard (R/DamagePreviewLib.uc:729-754). Two visible hazards: the two CritMagic effects recompute the shot's crit chance from inside the preview, and Flint reads the target's HP with no check that a unit is targeted.
No crash dump was matched to this. Use it only if a crash lands while aiming. The cost in NEW: those perks' crit damage is missing from its lines.

## Dependents, LWOTC, save

- No active mod depends on the Redux. Turning it off breaks nothing.
- 3314720537 Odd S9 Tweaks removes one enemy-strip override (XComEngine.ini:5); the effect is the same for either mod.
- Never run both: they override the same 5 classes and NEW has no step-back.
- LWOTC: no misfire found. The LWOTC text lookup falls back to "To Hit", which matches LWoTC Aim Rolls. Aim assist turns off only on the Highlander flag, as in Redux.
- Neither mod has a saved state class (no `extends XComGameState` in either), so a swap is safe for the campaign. High.

## Settings, only if he switches anyway

MCM page "Extended Information" (D/WOTC_DisplayHitChance_MCMScreen.uc:274-337).

| Exact label | NEW default | Set to |
|---|---|---|
| **Bar Height** | 10 | 9 |
| **Graze Chance and Crit Damage Display Layout** | Graze and Crit D. to the right | Graze and Crit D. on each side |

Defaults already match him: Show Aim Assist, Show Hit Chance in Flyovers, Verbose Text in Flyovers, Show Hit Chance within special Parry/Deflect/Reflect Templar's Messages Flyovers, Show 'Guaranteed Hit' String, Show Grazed in ShotHUD, Show Crit in ShotHUD, Preview Minimum Damage, Preview Hacking, Aim Left Of Crit, Aim Assist Beside Hit, Show Enemy ToolTip (from the next mission), Enable/Disable Weaponstats: all ON. Display Miss Chance instead of Hit Chance OFF. Bar Alpha 35. ToolTip Background Transparency (from the next mission) 85. Colours: Hit Red, Crit Yellow, Dodge Resources Green, Miss Gray, Assist Purple.
No equivalent: "Preview Status Effects for Static Chance Abilities (e.g. Void Rift)" and "Show Guaranteed Status Effects for Static Chance Abilities ...", all slot, width and offset options.

---

# Not verified

- Nothing was run in game: icon overlap, smoke marker loss, the bridge's log warning and all speed claims are open.
- The tick-marker gap and the crash lead are open; each needs an in-game check.
- What would change the pair 2 verdict: Idi values per-unit area chances above the status-chance preview, or a crash is traced to the listed effects.
