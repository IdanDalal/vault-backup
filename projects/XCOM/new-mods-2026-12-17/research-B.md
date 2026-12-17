---
type: research
created: 2026-12-17
author: Agent research-B
parent: "[[projects/XCOM/new-mods-2026-12-17]]"
---

---
type: research
created: 2026-12-17
author: jep
---

# Research B: 5 mods (3854034718, 3853211494, 3853211524, 3853482825, 3853484153)

Sources used
- Steam Web API `ISteamRemoteStorage/GetPublishedFileDetails` (anonymous): titles, dates, full descriptions. Raw: `tmp/resB/details.json`.
- Workshop pages (anonymous curl, after ~4 min of HTTP 429 rate limiting): required items, creator names, all visible comments. Raw: `tmp/resB/p_<id>.html`, `tmp/resB/c_3854034718.html`.
- Local: `tmp/modindex.tsv`, workshop folder `steamapps/workshop/content/268500/<id>/`, jepFixes `Config/`.
- Not read: change notes pages and discussions tabs (skipped to avoid more 429s; all four Darquan mods and the Viper mod are 7 to 9 days old with few comments). None of the five mods are downloaded, so their own Config/XComEngine.ini (ModClassOverrides) could not be inspected. Every "overrides" statement below about them is UNKNOWN.

---

## 1. 3854034718 [WOTC] Viper's Primary Secondaries

**Premise correction, first: this mod does NOT replace True Primary Secondaries 2133399183. It REQUIRES it.** (high confidence)
- Workshop page Required items: `2133399183 True Primary Secondaries`, `1134256495 X2WOTCCommunityHighlander`, `2133397762 Ability To Slot Reassignment`, `2569592723 [WOTC] Musashi's Mods Fixes`.
- Author description: "an in-depth patch up job of that old mod TPS"; "Viper's patch removes TPS's Armory locker-list handler so its Highlander listener can offer a weapon only when the soldier's class allows it". It hooks into TPS at runtime; it does not ship its own TPS.
- Consequence: TPS stays subscribed and enabled. Disabling TPS would break this mod AND the dependents listed in 7 below.

1. **Identity** (high): author Dęąth Viper (Steam). Created 2026-12-10, updated 2026-12-10 (no updates since). 327 KB. 573 subs. Tags: Item, Weapon, Bug, fix, Secondaries. What it does (author): primary pistols use the correct weapon for Fire and Overwatch; fitted upgrades stay on a pistol when moved between slots or to the locker; removes the extra Fire button with Dual Wielded Pistols; replaces TPS's global pistol model preload with on-demand socket loading; Armory offers primary-slot weapons only to classes that declare them.
2. **Required items**: all 4 present in modindex.tsv. 2133399183 TPS (active), 2133397762 ATSR (active), 2569592723 MMF (active), 1134256495 stable CHL is NOT subscribed: the known, handled red flag (BETA 1796402257 active). No blockers. (high)
3. **Mid-campaign**: UNKNOWN. Author states nothing about saves (full description read via API). Commenter wanara009 (2026-12-10/11) added it mid-campaign: Doomslayer (Project Parallel) lost its rocket launcher; "fixed just by cleaning config, adding a rocket launcher, then reselecting Doomslayer's inventory in the loadout. I think it's because I added this mid-campaign." Project Parallel is not installed (grep "parallel|doom", modindex). Inference (medium): TPS stays and its templates stay, so item and unit state in the save survives; the risk is loadouts that need a re-equip after the first load.
4. **Redundancy/overlap**:
   - 2569592723 Musashi's Mods Fixes: already wraps TPS's `CanAddItemToInventory_CH_Improved` (`Src/WOTCMusashiModFixes/Classes/X2DLCInfo_WOTCMusashiModFixes.uc:727` onward). Viper requires MMF, so it was built to sit on top of it: COEXISTS (medium).
   - 1494099360 Dual Wielded Pistols 2.0: the patch claims to fix its extra Fire button: COEXISTS, intended (author text, high).
   - 2060073001 Visual Attachments for Pistols (supports TPS): the patch changes how TPS loads pistol sockets ("on-demand attachment socket loading"). Possible visual interaction, untested: UNKNOWN (low).
   - Author's other installed mod: 3400189153 ADVENT Commando Captain (same author name). No overlap.
5. **Incompatibilities named**: none by author ("Should be compatible with LWOTC and any other mod out of the box"). Commenter ZZGis229 asks about [WOTC] Prototype Armoury 2567230602 (INSTALLED), but the request concerns the author's character-mod weapons, not this patch. No reply. (medium)
6. **Other**:
   - Behaviour change that matters here: Armory now follows each class's declared weapon slots. Amalgamation specs declare primary pistols explicitly, e.g. Pistoleer `AllowedWeapons[0]=(WeaponType="pistol", SlotType=eInvSlot_PrimaryWeapon)` (`2930707786/Config/XComAmalgamation.ini:10`). Inference (medium): pistol/sword-primary Amalgamation cards keep their weapons; a soldier currently holding a primary pistol or sword on a class that does NOT declare it may stop being offered it in the locker. Check the Armory on 2 or 3 soldiers after first load.
   - jepFixes Config: no TPS keys. grep `TruePrimary|PrimarySecondar|LoadoutApi|PrimaryPistol|PrimaryMelee|AllowedPrimary` over `Mods/jepFixes/Config` returned one hit, `XComAmalgamation.ini:2922`, a comment about Ballistic Shields' `AllowedPrimaryWeaponCategoriesWithShield`, unrelated to TPS. jepFixes' ATSR file adds only `NimbleHands` to `AllMainWeapons`. Nothing to redo. (high)
   - ModClassOverrides: unknown for the patch (not downloaded). TPS itself overrides `UITacticalQuickLaunch_UnitSlot`, `UITacticalQuickLaunch_UnitAbilities`, `UIDebugItems` (`2133399183/Config/XComEngine.ini`), debug screens only.
   - Age: 7 days, never updated, 8 comments. Effectively a fresh release.
7. **Replacement analysis (TPS 2133399183): does not apply, kept for the record of what removing TPS would break.**
   - Installed mods listing 2133399183 as a Steam dependency (modindex.tsv col 6): 1494099360 Dual Wielded Pistols 2.0, 1494158555 Iridar's Akimbo Class, 2810534574 Amalgamation: Fusilier and Ravager, 3080030743 Amalgamation Savage & Maniac Specs, 3324703791 Amalgamation: Harehnoth's Pirate Spec Pack, 1439279281 Dual Wield Melee. Indirect: 3337850713 Amalgamation: Akimbo Spec needs 1494158555; 2930707786 Pistoleer and 3317860162 Gunfighter need 1494099360.
   - Hard in-game CHL dependency (`+RequiredMods = "TruePrimarySecondaries"`): 3080030743 and 3324703791 (`Config/XComGame.ini`).
   - Configs that configure TPS's own class: 2405138536 Gauntlets Anim Patch (`WeaponCategoryBlacklist=replace_psiamp`), 3350314521 Five Tier Weapon Overhaul (pistol `ArchetypeReplacements` with 3 upgrade slots), 2060073001 Visual Attachments for Pistols.
   - Run-order references (harmless if absent): 1494099360, 2060073001, 2133397762, 2363075446 Template Master, 2569592723 MMF, plus comment-only lines in 8 SurferJay-template mods and EvilBob's Dejanker text exclusions.
   - TPS creates template `EmptySecondary` (`X2Item_PrimarySecondaries.uc:16`); soldiers with a primary pistol/sword carry it in the secondary slot. Removing TPS would orphan those items in the save. Another reason TPS must stay.

**Verdict: ADD WITH ACTION**: keep TPS 2133399183 enabled (this mod patches TPS and lists it as a Required item); after the first load, open the Armory on a pistol-primary and a sword-primary soldier and re-equip any slot that came up empty (commenter's mid-campaign fix).

---

## 2. 3853211494 Explosive Knockback

1. **Identity** (high): author Darquan. Created 2026-12-09, updated 2026-12-17. 599 KB, 139 subs. Explosions (grenades, rockets, mines, mortars, exploding cars/barrels) push units 1 to 3 tiles, out of cover, into fire, off roofs; slammed into a wall = lose an action. Big units resist; flyers and turrets never move. Triggers overwatch. Hits your soldiers too.
2. **Required items**: 1134256495 CHL only (stable not subscribed, BETA active: handled). No blockers. (high)
3. **Mid-campaign**: SAFE per author: "Can be added or removed from a running campaign." (page text, high that it is stated; medium that it holds in a 1,089-mod list).
4. **Overlap**:
   - 3456740985 Heavy Weapons Knockback Fix: adds "proper knockback" (death ragdoll impulse) to NullLance, PlasmaBlaster, Shredstorm, Shredder (`Config/XComKnockbackFix.ini`). Separate mechanic: COEXISTS (medium).
   - 2286909473 Superior Explosives: adds new grenade templates (Mk3 acid, EMP, etc.). Commenter McWulf (2026-12-17): on WOTC with Superior Explosives, "I haven't seen any knockback despite dozens of explosions". No author reply yet. POSSIBLE NON-FUNCTION (low to medium).
   - No other knockback mod found (grep "knock|push", modindex).
5. **Incompatibilities named**: none. "Made for LWOTC, should be compatible with WOTC" (author). LWOTC not installed.
6. **Other**: test command per author: console `XKBTest 100` (every explosion rolls knockback at 100%), `XKBTest 0` resets. Blast Padding does not resist (author reply). Overrides unknown. Stacks with Fall Damage below (roof falls).

**Verdict: ADD WITH ACTION**: after adding, run `XKBTest 100` on one tactical mission and throw a grenade to confirm it works in this WOTC + Superior Explosives setup, then `XKBTest 0`; if nothing moves, remove it (safe per author).

---

## 3. 3853211524 Fall Damage

1. **Identity** (high): author Darquan. Created 2026-12-09, updated 2026-12-17. 506 KB, 100 subs. Falls deal 4 damage a floor (author: instead of 2) and can disorient, stun or knock unconscious. Applies to enemies too. Author: "Early in a campaign, a fall of two floors will kill most soldiers."
2. **Required items**: 1134256495 CHL only (handled). No blockers. (high)
3. **Mid-campaign**: SAFE per author: "Can be added or removed from a running campaign." (page text). 0 comments, so no user reports either way.
4. **Overlap**: none found. grep of modindex for fall/gravity/height and of every installed .ini for `fall_?damage|FallingDamage|DamagePerFloor` returned nothing relevant (high that nothing installed tunes fall damage by config; medium overall).
5. **Incompatibilities named**: none. "Made for LWOTC, should be compatible with WOTC."
6. **Other**: difficulty change, not a conflict: combines with Explosive Knockback (roof throws) and Fire Spread (collapsing buildings) into more fall deaths, both directions. Overrides unknown.

**Verdict: ADD**: author-stated removable, no overlap, no conflicts found; it is a balance choice (more lethal falls for both sides).

---

## 4. 3853482825 Success Flyovers

1. **Identity** (high): author Darquan. Created 2026-12-09, updated 2026-12-17. 588 KB, 86 subs. When a skill decided a shot (yours or an enemy's), a flyover names it: purple if it decided the shot, grey in brackets if it helped but was not needed. 200+ skills, items, auras. English text only.
2. **Required items**: 667104300 Mod Config Menu (INSTALLED, active), 1134256495 CHL (handled). No blockers. (high)
3. **Mid-campaign**: SAFE per author: "Can be added or removed from a running campaign." UI/visual only by design.
4. **Overlap**:
   - 3706139879 [BETA] Extended Information Redux: shows hit-chance flyovers and overrides `X2Action_ApplyWeaponDamageToUnit`, `UITacticalHUD_ShotHUD`, `UITacticalHUD_ShotWings`, `UITacticalHUD_Tooltips`, `UITacticalHUD_Enemies` (`3706139879/Config/XComEngine.ini`). Author warns "Other mods that show why a shot hit or missed may show the same thing twice." Likely COEXISTS with some duplicate text (medium). If Success Flyovers also overrides `X2Action_ApplyWeaponDamageToUnit`, one of the two would lose: UNKNOWN until downloaded.
   - 3154253968 [WOTC] LWoTC Aim Rolls (Tedster): INSTALLED. It adds `OverrideFinalHitChance` to every StandardAim ability (`Src/LWAimRolls/Classes/X2DownloadableContentInfo_LWAimRolls.uc:83`), i.e. it rewrites the shot roll table (graze band). The author lists "[WOTC] EU Aim Rolls 1123516056 or other mods that replace the shot roll: their shots get no flyover." EU Aim Rolls is NOT installed. Inference (medium-low): LW Aim Rolls ports LWOTC's own roll, and the author says the mod "lets LWOTC work out the shot as normal and then rolls the dice itself", so it likely handles this case; failure mode per author is missing flyovers, not a crash.
5. **Incompatibilities named**: 1123516056 EU Aim Rolls (not installed). (high)
6. **Other**: author reply (2026-12-12) fixed Cool Under Pressure crit detection after a report by Teezy. Author says the mod "rolls the dice itself" to know the exact roll; whether that changes RNG sequence vs vanilla is not stated (UNKNOWN). English-only skill names.

**Verdict: ADD WITH ACTION**: on the first mission, check that shots show flyovers with LWoTC Aim Rolls active and that Extended Information Redux's hit-chance flyovers still appear; if either is missing, remove Success Flyovers (safe per author).

---

## 5. 3853484153 Fire Spread

1. **Identity** (high): author Darquan. Created 2026-12-09, updated 2026-12-17. 2.27 MB, 171 subs. Fires start small and grow, spread through burnable material (wood, paper, cloth, plants), damage buildings until parts collapse; explosions can start fires; rain and snow slow them.
2. **Required items**: 1134256495 CHL (handled), 667104300 MCM (INSTALLED). No blockers. (high)
3. **Mid-campaign**: SAFE per author: "Can be added or removed from a running campaign."
4. **Overlap**: no fire overhaul installed. grep modindex "fire|burn|flame" returned only weapons, specs and fixes (Flame Viper, SPARK Flamethrowers, Burner/Rocketeer, Firebug, Flamemancer, chemthrowers); configs with fire keys are per-weapon fire chances (e.g. `1918448514/Config/XComMZChemthrower.ini`). COEXISTS; these fire-based specs become stronger (inference, medium). 3326284263 Aquilio's Weather Pack is lighting maps; author says rain/snow slow fires (interaction unknown, low).
5. **Incompatibilities named**: "Not with other fire overhauls" (none found installed). Augmentations load-order bug: Taylem (2026-12-14) MCM missing when loaded before Augmentations; author: "Augmentations clears one of the lists the game uses to load mods... I've updated Fire Spread ... so the order shouldn't matter now." Installed: 2791417329 Augmentations - Cosmetics Only (Dice); likely related to that Augmentations mod (low), and the author's fix covers it either way (medium).
6. **Other**: PERFORMANCE. Skarsatai 2.0 (2026-12-10): "a real fps killer. Even with downtuning it does not help" with 50+ enemies, mortar strikes, many units. Author: frame cost scales with flames on the map; suggests ini `MaxBurningTiles 30` (default 60), `MaxNewTilesPerRound 6` (default 12), `ExplosionMaxFires` ~4, and lower spread speed in MCM. This setup (Covert Infiltration, big squads, mortar perks, 1,089 mods) is the heavy case. Also: fire damages buildings until collapse, so more falls (see Fall Damage) and more destroyed cover. Overrides unknown.

**Verdict: ADD WITH ACTION**: add with MCM spread speed lowered from the start; if a large mission stutters, set `MaxBurningTiles=30`, `MaxNewTilesPerRound=6`, `ExplosionMaxFires=4` (via jepFixes or the mod's ini); remove if fps stays bad (safe per author).

---

## Verdict lines
- 3854034718 Viper's Primary Secondaries: ADD WITH ACTION: keep TPS 2133399183 ON (this mod patches TPS and lists it as a Required item); re-check Armory loadouts on pistol/sword-primary soldiers after first load.
- 3853211494 Explosive Knockback: ADD WITH ACTION: verify with `XKBTest 100` (one WOTC + Superior Explosives user reports no knockback).
- 3853211524 Fall Damage: ADD.
- 3853482825 Success Flyovers: ADD WITH ACTION: confirm flyovers appear alongside LWoTC Aim Rolls 3154253968 and Extended Information Redux 3706139879.
- 3853484153 Fire Spread: ADD WITH ACTION: lower MCM spread speed at add; fps caps ready if needed.
