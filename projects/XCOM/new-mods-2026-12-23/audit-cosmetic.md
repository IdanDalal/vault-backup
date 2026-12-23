---
type: report
created: 2026-12-23
author: jep
project: XCOM
---

# Cosmetic System (3856889787): code audit for campaign 35

**Verdict: ON only with settings. Never load the campaign on its defaults.** Defaults restyle existing soldiers on campaign load, on armor change, at squad select and inside Appearance Manager's own screens. With the settings below, no code path found re-dresses an existing soldier without a click, except the gender-change rule (table 2).

Static read only: source as shipped with the mod (`Src/`), nothing run in game. The compiled `.u` was not decompiled, so "code does X" assumes `Src` matches it. File:line refs are under `Src/CosmeticCompatFilter/Classes/` unless a path is given. "Ini" = `Config/XComCosmeticCompatFilter.ini`. AM = Iridar's Appearance Manager (2664422411). CHL = Community Highlander source in 1796402257.

## Settings

Set A and B from the MAIN MENU, before loading the save: the load sweeps run at campaign load, and the profile starts with Match outfits = on.

| # | Setting | Where | Default | Set to | Effect |
|---|---|---|---|---|---|
| A | **Match outfits** | MCM, "Cosmetic System" page | ON | **OFF** | Stops load sweeps, squad-select arms rule, armor-change dressing, torso auto-dress, recruit tidying |
| B | **Lock outfit when armour changes** | MCM | OFF | **leave OFF** | ON keeps the old outfit on every armor swap and undoes AM's uniforms, even with Match off |
| C | `bKeepColorsOnArmorChange` | Ini line 196, no MCM entry | true | **false** | Otherwise colors are carried over and written into the new armor's stored look |
| D | `bKeepFaceOnArmorChange` | Ini line 199, no MCM entry | true | **false** | Same for head, race, skin, eyes, hair, beard, voice |
| E | Keep new outfit mods together | MCM | ON | OFF (optional) | Skips the one-time pack check |

- C and D: ship as bare keys in jepFixes, file `XComCosmeticCompatFilter.ini`, section `[CosmeticCompatFilter.CCF_BodyPartFilter]`. The mod saves its choices only to `XComCosmeticCompatFilter_Profile.ini` (`CCF_Settings.uc:6`; no other SaveConfig call exists in the mod), so the save hijack seen with Battle Chatter should not apply (inferred). Never ship a `_Profile` file.
- If C and D are not done: every armor swap still flattens per-armor colors and faces with Match off.
- Side panel has its own Match Outfits and Lock Outfit boxes. The Match box writes the same global setting (`CCF_RowHelper.uc:623-629`). One click there turns it all back on.
- Cost of Match off: the rules behind the lists and random picks go through `ShouldApply`, which answers false (`CCF_BodyPartFilter.uc:1744-1753`), so Random matches less well (inferred). MCM text says the buttons still work.

## 1. What runs without a button press

| Trigger | Default behavior | With Match OFF | Evidence |
|---|---|---|---|
| Templates created | Log lines only | Same | `X2DownloadableContentInfo_CosmeticCompatFilter.uc`, OnPostTemplatesCreated |
| Config | Adds 68 bare-arm part rows; some parts get names | Same | `Config/XComContent.ini`, `Localization/XComGame.int` |
| Campaign load | Pack check, then two sweeps over every living soldier: one-piece suits get invisible arms and legs; combined arms next to a left+right pair are cleared | Pack check only | Same class, OnLoadedSavedGameToStrategy; `CCF_Wave2.uc:1041-1092`, `1243-1278` |
| Any screen opens | Replaces the game's shared body-part filter with its own; stands down if another mod owns it | Filter installed, rules answer like the game | `CCF_ScreenListener.uc:353-379` |
| Squad select, armory | Arms that break the mod's rule for that torso are swapped, state submitted | Off | `CCF_ScreenListener.uc:328-351`; `CCF_SetMatcher.uc:1300-1346` |
| Armor equipped (strategy) | Re-dress, see 2 | Colors and face carried over unless C and D are false | `CCF_EventListener.uc:123-194`, `205-472` |
| New recruit | Face redrawn if neck or outfit clashes; beard, helmet, props tidied; tattoo color rerolled | Off | Mod info class, ModifyGeneratedUnitAppearance; `CCF_Wave3.uc:1153-1266`; `CCF_Wave5.uc:280-301` |
| Customization screen open | Per-frame actor: fixes suits and stray arms on sight, dresses around a new torso after 0.3 s | Actor runs, does not dress | `CCF_Watcher.uc:131-290` |
| Leaving customization | Submits a "curated" mark for the last soldier | Same | `CCF_Watcher.uc:385-413` |

- Weapon color following and color carry ship OFF (Ini 1226, 1234), so those load and squad-select sweeps return at once (`CCF_WeaponColor.uc:175`).
- Template edits: display names only, once per session (`CCF_Wave6.uc:431-483`, `CCF_Wave7.uc:470-518`). No body-part template is removed or re-tiered.
- Second package, Alien Body Recolor: only acts on units with a stored alien color. Its watcher actor ticks in the Avenger and in missions: actor scan every 0.05 s, crew every 0.5 s (`AlienBodyRecolor/Classes/ABR_StudioWatch.uc`).

## 2. Does it change soldiers Idi already customized?

**Yes, on defaults.** Read in code:

- **Armor change.** Stored look is honored if its torso belongs to that armor item, was worn a moment ago, or carries the curated mark (`CCF_EventListener.uc:256-300`). Otherwise the armor's standard look goes on and **overwrites the stored one** (`:352-365`, `:450`). Existing soldiers have no curated marks yet, so cross-tier looks for armor not currently worn are the exposed ones.
- **Even a valid stored look is merged:** torso, arms, legs come from it; head, hair, paint, tattoos and colors come from what the soldier wore a moment before (`:624-672`), and the merge is stored (`:450`). Exception: armors that ship their own helmet take the whole stored look, minus face and colors (`:615-622`).
- **Extras** (thighs, shins, forearms, gear, shoulders) that fail the mod's fit rules are swapped or dropped (`:639-654`, `:710-740`).
- **One-piece suits on load.** Applies to torsos on the mod's list: Resistance Warrior, alien-ruler suits, Requiem armors (Ini 1981-2011). Custom arms and legs on them become invisible parts. An invisible-parts pack the mod recognizes (`InvisibleLimbs`, 163 rows) is active, so this rule can act here.
- **Lock outfit ON** restores the previous look regardless of Match (`:162-193`).

Stays on with Match off, no MCM switch:

| Behavior | Off switch |
|---|---|
| Colors and face carried on armor change (`:228-233`, `:794-848`) | C and D |
| Gender change keeps the old colors and pattern (`CCF_Watcher.uc:1356-1380`) | `bGenderChangeKeepsColours=false` (Ini 167) |
| Color picker shown in the mod's own order; saved color index unchanged | `bSortArmorColors=false` (Ini 176) |

## 3. AppearanceStore, SetTAppearance, character pool, photobooth, Appearance Manager

- **AppearanceStore: yes.** Writes via StoreAppearance on armor change, dressing, buttons (`CCF_EventListener.uc:450`, `:842`; `CCF_Retry.uc:47`; `CCF_SetMatcher.uc:269`; `CCF_Randomizer.uc:4059`). Deletes entries of a sister armor (`CCF_EventListener.uc:496-531`). "Reset Armour Looks" wipes the soldier's whole store (`CCF_RowHelper.uc:2176-2183`): a button, do not press it on a soldier with saved looks.
- **SetTAppearance: never called.** It assigns `kAppearance` directly.
- **Character pool files: no write found.** Its panel does work on pool characters in the pool editor.
- **Photobooth:** no override. Alien Body Recolor repaints colored aliens in photo studios.
- **AM classes:** none referenced or overridden. The conflicts are behavioral:
  1. *Uniforms.* AM applies a uniform during the equip (`X2EventListener_AM.uc:29`, `:70-98`, immediate). This mod acts after the equip is submitted (`CCF_EventListener.uc:129`) and puts previous colors and face back. AM ships automatic uniforms ON (`XComAppearanceManager_DEFAULT.ini:4`); Idi's live value was not read.
  2. *AM screens.* AM's Manage Appearance and Appearance Store screens extend UICustomize and write each previewed look onto the live soldier (`UIManageAppearance.uc:1363`, `:1760`; `UIAppearanceStore.uc:291`). This mod's watcher sees a new torso and, with Match ON, re-dresses it 0.3 s later (`CCF_Watcher.uc:257-287`). Expect AM's chosen arms, legs and gear to be replaced. Match OFF removes this.
  3. The side panel also appears over AM's screens (`CCF_ScreenListener.uc:35-55`), so overlap is likely (inferred).

**The 12-19 crash path.** AM's CreateSoldier calls CreateTSoldier (`CharacterPoolManager_AM.uc:311`). CHL runs every mod's ModifyGeneratedUnitAppearance inside that call (`XGCharacterGenerator.uc:407`). So this mod's code would run on the exact stack that crashed twice. With Match OFF its hook does two cheap checks and returns, but the game's part rolls still go through its filter object. No defect found there that would cause the fault. It adds script work to a path already known to fail: exposure, unproven risk.

## 4. What it leaves in the save

- No new XComGameState classes (grep: none in either package).
- Unit values, permanent: `CCF_Curated_<armor>`, `CCF_KeepOutfit`, `CCF_WeaponOwnColor`, `CCF_ColoursLookedAt`, `ABR_*ColorIdx`, `ABR_ClothColourIdx`. Plain name and number pairs, inert once the mod is gone.
- **Removal: safe by design as far as the code shows (inferred, not tested).** Two leftovers: soldiers wearing its bare arms (`CCF_Arms_*`) would point at missing parts, so change those arms first; looks it already overwrote stay overwritten.

## 5. Cost: load time and memory

Active-mod part count, from the 1,097 active mods' config files: **22,685 unique parts, 5,284 torsos, 418 packs.** Base game parts not included.

| Item | Scale | When |
|---|---|---|
| Ini, 20,864 lines | 13,870 fixed-color rows (measured cloth color per part), 3,617 neck-fit rows, 347 head-fit rows; the rest are rules and UI positions. Only 2,582 fixed-color names match an installed part | Parsed at every game start |
| Pack check | 133 packs scored, about 116,000 part pairs, about 830,000 character comparisons (simulated from the code's rules) | Once per profile, at first campaign load or first soldier generated |
| Name cleanup | One pass over all parts; test-loads up to 261 distinct icon textures | Once per session, Match on or off |
| Hidden-part cache | Every name in a type looked up in the same list: about 28 million name compares for torsos, native lookup | Once per type per session, Match on only |
| List browsing, Match on | Dressing a settled torso loads several more part packages (author: 4 to 6, Ini 655-658); cache never flushed by default (`iScrollFlushEvery=0`) | While browsing torsos |
| Content folder | 195 packages, 302 MB, alien clothing recolors, loaded by path when a clothing color is applied | Only if used |

- No loop over all parts against all parts in script. Closest is the hidden-part cache.
- **Load time:** expect one slower first campaign load, then a small cost per session (inferred, not timed). The author's comments cite a 6,500-torso roster (`CCF_BodyPartFilter.uc:1816-1819`), larger than this one.
- **The 4.5 to 13 minute report:** I found no changelog and no line that identifies the cause or the fix. The installed files were downloaded 12-23, so after the fix. Time the first two loads.
- **Memory:** no startup preload found. Against the 54 GB crash the idle cost looks small (inferred). Browsing torsos with Match ON is the one pattern that grows memory; Match OFF avoids it.
- **One Million Colours:** handled. Palettes over 1,000 entries are cut to the game's 98 (`CCF_ColorOrder.uc:21-46`).

## 6. Bugs and crash risks

| Risk | Evidence | Severity |
|---|---|---|
| Overwrites stored armor looks; no undo outside the save | `CCF_EventListener.uc:450`, `:842` | High on defaults |
| Fights AM's screens and uniforms | Section 3 | High on defaults |
| Runs inside the CreateSoldier path that crashed 12-19 | Section 3 | Unproven |
| Submits game states from inside another submit; logs "NESTED" and continues; retries up to 30 times at 0.1 s | `CCF_EventListener.uc:49-63`; `CCF_Retry.uc` | Low to medium |
| Load sweeps add a state straight to history, bypassing the ruleset | `CCF_Wave2.uc:1080-1081`, `1271-1272` | Low; Match OFF removes it |
| Wraps the part list and color picker callbacks and remaps rows; another mod editing the same list could select the wrong row | `CCF_Watcher.uc:564-660`, `1077-1118` | Low, cosmetic |

Checked and clean: no actor, unit or screen reference kept across maps in its long-lived objects (`CCF_RowHelper`, settings and rule classes), which is the pattern behind "World not cleaned up by garbage collection" crashes.

## How to switch it on

1. Finish one clean session on the current list first, or a new crash cannot be attributed.
2. jep adds C and D to jepFixes and ticks the mod in AML.
3. Main menu, Mod Options, Cosmetic System: Match outfits OFF, Lock outfit OFF.
4. Load, then save under a NEW name. Keep the old save.
5. Test one soldier with different looks per armor: swap armor, swap back, compare. Then apply a look in Appearance Manager and wait two seconds.
6. In `Launch.log`: `installed shared cosmetic filter` = active; `another mod owns it, standing down` = its filter is not in use. Search `CCFDress` for any soldier it touched.

## Confidence

| Claim | Confidence | Basis |
|---|---|---|
| Defaults alter existing soldiers | High | Read in code |
| Match OFF stops load, squad-select and recruit changes | High | Read in code, every gate traced |
| C and D are needed for a hands-off armor swap | High | Read in code |
| Match ON re-dresses AM previews | High for the logic, not seen in game | Both mods' code |
| jepFixes override reaches the mod | Medium | Known load order, untested for this file |
| Load and memory cost small after the first load | Medium | Counts measured, time not |
| Safe to remove later | Medium | No state classes; removal not tested |
| Causes or worsens the 12-19 crash | Unknown | Shared path only |
