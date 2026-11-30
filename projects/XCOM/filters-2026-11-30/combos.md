---
type: report
created: 2026-11-30
author: jep
---
# Combo conflicts: Pistoleer x Swash, Survivalist x Alien Hunter x Sentinel (2026-11-30)

Method: live deck re-simulated from the current AML settings and every active `XComAmalgamation.ini` (`sim.py`): 695 cards, matches the pick sheet and the 11-30 `Launch.log` (`Disabled classes 1344`, `jepClassWeights ... missing 0 of 687`). Perks read in source and config; perk death re-checked with `audit2.py` (M1 slot reassignment, M2 AbilityRestrictions). Roster read from `save_AUTOSAVE- Campaign 35, Mission 58, Turn 1` (11-30 11:31), in memory. Nothing written to game, AML, Documents or vault. Not tested in game. W = workshop `...\steamapps\workshop\content\268500\`.

## 1. Pistoleer x Swash: one secondary slot, two owners

Card: Pistoleer - Swash - Assassin (`Pistoleer_HareSwash_SkvAssassin`).

| Fact | Source |
|---|---|
| Pistoleer lists a pistol in BOTH slots; requires Dual Wielded Pistols | W`2930707786\Config\XComAmalgamation.ini:9-11`; `XComGame.ini` RequiredMods `DualWieldedPistols` |
| Its kit is tuned for two pistols: Magnum "applied twice when dual-wielding", Shoot Out "works with duals", Big Forty-Five "more when dual-wielded" | same file `:96`, `:99`, `:119` |
| Its author bans melee-heavy specs, Assassin included, and autopistol specs ("they don't dual-wield") | same file `:41-56` |
| Dual wield is on only when primary AND secondary are both category `pistol` (same category); then every shot fires both guns | W`1494099360\Src\DualWieldedPistols\Classes\X2DownloadableContentInfo_DualWieldedPistols.uc:866-876`, `:69` |
| Pistol + autopistol never dual-wields | W`1494099360\ReadMe.txt:13` |
| Swash's whole tree is sword perks in the secondary slot; squaddie Buckle Your Swash binds to the primary pistol | W`3324703791\Config\XComAmalgamation.ini:830-832`; M1 sword sets (audit) |

Mechanism: equip a sword (Swash, Assassin live) and Pistoleer drops to one gun: every Pistoleer shot loses its off-hand second shot, Magnum applies once. Equip a second pistol (Pistoleer whole) and all Swash and Assassin sword perks die at mission start (slot reassignment, M1). No loadout feeds both. The perk audit cannot see this: the perks stay on the soldier and lose their effect.

How it got in: 11-09 release exempted Swash from W1/W2 under pistol primaries (jepFixes `:1512-1513`) and 11-12 K4 released Pistoleer x Assassin (`:1629-1631`). Both judged Pistoleer as "pistol primary"; its second pistol went unread. Own error. Same miss in W2 (10-29): it counts the autopistol (`sidearm`) as a pistol and released the authors' Corpsman bans (`:1144-1147`).

## 2. Survivalist x Alien Hunter x Sentinel: three turn plans, one action budget

Card: Survivalist - Alien Hunter - Sentinel (`Survivalist_AlienHunter2_Sentinel`); twin: Androctonus - Alien Hunter - Sentinel.

| Spec | What it needs | Source |
|---|---|---|
| Survivalist (sniper rifle start, vektor allowed) | stand still: Entrench "until you move", Fortify on overwatch, Watchful Eye free overwatch shot, Ready For Anything | W`2816371979\Config\XComAmalgamation.ini:4-6`, `:16-33`; W`1519841231\Localization\XComGame.int:101`, `:670`, `:808`, `:849` |
| Alien Hunter (sword) | move next to an enemy: squaddie Anger Strike is a free slash fired by your own move ending adjacent | W`1561030099\Src\MitzrutiPerkPack\Classes\MZMelee_AbilitySet.uc:3689-3730` (cost 0 `:3714`, `UnitMoveFinished` `:3719`) |
| Sentinel | be in overwatch: squaddie Sentinel and rank-7 Rapid Reaction work "when in overwatch"; deck perk Ready For Anything "does not work with sniper rifles" | W`1335226018\...\X2Ability_LW2WotC_PassiveAbilitySet.uc:655-687`; W`2428993550\Config\Tertiary\XComAmalgamation.ini:362-395`; W`2428993550\Localization\XComGame.int:2-3` |
| Sniper rifle | shot AND overwatch cost both actions | overwatch adds the weapon's typical cost and consumes all points: W`1796402257\Src\XComGame\Classes\X2Ability_DefaultAbilitySet.uc:1143-1165`; sniper typical cost 2: W`3350314521\Config\Sniper Rifle\XComTemplateEditor.ini:39-43` |

Mechanism: with the sniper rifle, a turn that moves (the only way Anger Strike fires) can neither shoot nor overwatch, so the sword turn switches off the Survivalist tree and the Sentinel tree; a rifle or overwatch turn leaves the sword idle. Squadsight range puts the soldier far from anything to slash. With the vektor rifle the action math works (move, free slash, 1-action overwatch), but Entrench and the stay-put perks still lose to the sword's run-in; the soldier also starts with the sniper rifle.

How it got in: R6 (09-28) banned Survivalist x Alien Hunter and Androctonus x Alien Hunter; the 11-08 X1 fix (drop R3 pairs for Alien Hunter, "listed primary weapons are permissions") deleted both lines with the R3 ones (present in `XComAmalgamation.ini.bak-1108`, lines 80 and 799; gone in `bak-1108c`). Own error.

## 3. General rules

| Rule | Statement | Live cards it kills |
|---|---|---|
| A | primary spec that needs its own weapon in the secondary slot + a secondary spec that puts a different weapon category there. Dual-pistol primaries (Pistoleer, Gunfighter, Akimbo) need category `pistol` exactly | 3 (+1 optional F) |
| B | sniper-rifle primary + melee secondary weapon (sword, knife, wrist blade, gauntlet). R6 already says so; this restores it | 2 |
| C (checked, no cut) | melee secondary + overwatch tertiary on a 1-action primary | 0: Maverick - Alien Hunter - Sentinel works (move, free Anger Strike, rifle overwatch for 1 action) |

Scan for A: all 17 dual-pistol cards and every primary listing a secondary weapon (Veteran, Alien Hunter primary, Savage, Farseer). Veteran, Alien Hunter primary, Savage: secondary listing is permission only (no perk needs it). Akimbo: all 4 cards hold a pistol secondary (its dual-only perks, `X2Ability_AkimboAbilitySet.uc:96,176,581,1616,1693`, stay live). Scan for B: all 695 cards; only these 2 pair a sniper primary with a melee weapon.

## 4. Cards to disable

| Rule | Class | In game |
|---|---|---|
| A | `Pistoleer_HareSwash_SkvAssassin` | Pistoleer - Swash - Assassin |
| A | `Pistoleer_Corpsman_CombatEngineer` | Pistoleer - Corpsman - Combat Engineer |
| A | `Gunfighter_Corpsman_KeeperTertiary` | Gunfighter - Corpsman - Keeper |
| B | `Androctonus_AlienHunter2_Sentinel` | Androctonus - Alien Hunter - Sentinel |
| B | `Survivalist_AlienHunter2_Sentinel` | Survivalist - Alien Hunter - Sentinel |
| A, optional F | `HareFarseer_Support_KeeperTertiary` | Farseer - Support - Keeper: grenade launcher displaces the psi amp, 5 of 6 rank-1 deck perks die (audit); jep recommends cut |

Rescue, optional R (jep recommends): delete jepFixes line 2029 `+DisableClass="HareQuartermaster_HareSwash_HareSootsman"`. Card: Quartermaster - Swash - Sootsman, 0 dead perks, real secondary (sword), no shared starting perk (Wild Pistol Strafe / Buckle Your Swash / Pocket Rocket). Repeats the Quartermaster + Swash pair.

## 5. Counts (simulated, `combos\after.py`)

| Variant | Deck | Spec changes | Under 3 | At 0 |
|---|---|---|---|---|
| core (A + B) | 695 -> 690 | Pistoleer 8->6, Gunfighter 5->4, Survivalist 10->9, Androctonus 8->7, Corpsman 7->5, Alien Hunter 10->8, Swash 3->2, Sentinel 8->6, Assassin 28->27, Combat Engineer 59->58, Keeper 35->34 | Swash | Commissar only (your ruling) |
| core + F | 689 | + Farseer 3->2, Support 29->28, Keeper ->33 | Swash, Farseer | Commissar only |
| core + F + R (jep rec) | 690 | + Quartermaster 14->15, Sootsman 1->2, Swash stays 3 | Farseer | Commissar only |

No spec reaches 0. DisableClass lines 1514 -> 1520 (core + F), 1519 with R. Probe after launch: `Disabled classes` rises by the same count as the in-deck cut (1344 + 5, + 6 with F, + 5 with F and R).

## 6. Roster (Campaign 35)

0 soldiers hold any of the 6 classes (86 `m_SoldierClassTemplateName` values read; class holders involving these specs: Akimbo - Rogue - Scout, Androctonus - Corpsman - Medic, Fusilier - Corpsman - Sentinel, Gunfighter - Grim Artist - Smoker, Quartermaster - Corpsman - Sootsman, Marathonist - Alien Hunter - Assassin). Confidence medium-high: string scan of the save, value parse checked on known names.

## 7. After the change

- Weights and pick sheet need a regenerate (`weights6.py`, `sheet4.py` logic); not done here.
- Inert leftovers, harmless: jepFixes `-IncompatibleSpecs` Pistoleer x Assassin (`:1631`) now builds only a disabled class.
- New campaigns: the clean fix is pairs (Pistoleer/Gunfighter/Akimbo x Swash, Corpsman, Trickshot; sniper x Alien Hunter); not safe mid-campaign.

## 8. Not verified

- No in-game test. Dual-wield effect loss is read from source, confidence high; Survivalist conflict is action-economy reasoning from source, confidence medium-high (vektor loadout softens it).
- Sniper typical cost 2 read from the Five Tier Weapon Overhaul config for tiers T1-T5; the vanilla template is not in the local sources.
