---
type: research
created: 2026-12-17
author: Agent research-C
parent: "[[projects/XCOM/new-mods-2026-12-17]]"
---

# Research C: mods 3849437704, 3850433133, 3851230736, 3852163171

Sources and access notes
- Workshop page text and dates: Steam public API `ISteamRemoteStorage/GetPublishedFileDetails` (anonymous POST), saved at `C:/Users/jep/.claude/jobs/dd8af2e8/tmp/rc/api.json`.
- Required items, author names: workshop pages fetched anonymously, saved as `rc/page_<ID>.html`.
- Comments: full threads via Steam's public comment render endpoint, saved as `rc/c_<ID>.json` (all comments read: 56 / 11 / 0 / 2).
- NOT READ: changelog pages and discussion tabs for all four mods. Steam returned HTTP 429 (rate limit) on every attempt, including a retry after 60 s and via WebFetch. Anything that would only appear there is unverified.
- Local checks: `modindex.tsv`, installed mod folders under `steamapps/workshop/content/268500/`, game `Binaries/Win64`. The user-profile XCOM config folder (`Documents/My Games/XCOM2 War of the Chosen`) is not visible from the `jep` account, so the live user XComEngine.ini/input bindings were not checked.
- Dates: page dates are PST, API dates UTC.

---

## 1. 3849437704 [WOTC] Universal Performance & Memory Patch (通用性能与内存优化补丁)

**1. Basics** (API + page, high)
- Author: Ludwig (profile 76561198083932850). Created 2026-12-02, updated 2026-12-07 (UTC). 1.08 MB, 628 subs. Version v1.1 per description.
- Workshop part (works on subscribe): runtime GC purge interval raised 15 s to 45 s, disables UE3 framerate smoothing, enables background streaming, runs cooldown-gated "safe GC" on Armory/Customize browsing (every 8 soldiers), leaving Armory/Squad Select/Character Pool, pre/post mission (with `ClearPerkContentCache()`). Optional timed tactical GC (MCM, default off). Console: `UPP_ForceGC`, `UPP_Status`, `UPP_ToggleDebug`.
- Optional "Native Boost" part: user runs `Install_NativeBoost.bat` from the mod folder. Replaces game `tbbmalloc.dll` with Microsoft mimalloc 2.1.7, adds a mod-directory file-lookup cache, pins the game to P-cores on Intel hybrid CPUs plus 1 ms timer, writes early-boot XComEngine.ini values (`MaxObjectsNotConsideredByGC=220000`, async texture defrag). `Uninstall_NativeBoost.bat` reverts. Author: does not touch dxgi.dll, compatible with ReShade/DXVK.

**2. Required items** (page `RequiredItems`, high)
- 667104300 [WotC] Mod Config Menu: INSTALLED (modindex). Description calls MCM a soft dependency; the page lists it as required. No blocker.

**3. Mid-campaign safety: SAFE (author claim), with crash reports in comments**
- Author (description): "零存档依赖（随时启停不坏档）" = zero save dependency, enable/disable anytime without breaking saves; "Zero ModClassOverrides". High confidence that this is what the author states; medium confidence it holds (no code inspected, mod not downloaded).
- Commenters, negative:
  - Zero, 2026-12-04: "I think this is making my game crash during missions". Same user 12-05 and 12-06: no crashes after manually installing the DLLs.
  - Oniwabanshu, 12-04: little perf gain, "a hang/crash that never had happened before".
  - jboweruk, 12-06: "more crashes than ever lately; don't know if it's this or something else".
  - Alexandr, 12-07: intermittent freeze on AAR to Avenger transition; Ludwig (author) 12-07: "its fixed now". The 12-07 update is the fix.
  - ZZGis229, 12-05 (Chinese): MCM settings revert to default after restart. No author reply; unknown whether fixed.
  - Ludwig, 12-08 (Chinese): automatic "clear Archetype cache" could evict in-use assets and crash when returning to base / photobooth; now default OFF.
- Commenters, positive: xf100t (12-02, 12-03) large FPS gain in heavy LWOTC; Alexandr (12-02) squad select 180 FPS; o EEK o (12-03) +30 FPS on 521 mods; Floof (12-05) fixed a GC error in the Chosen stronghold.
- Label: SAFE to add/remove per author (high that author says so). Stability: UNKNOWN, mixed reports on a 15-day-old mod with one fix already shipped for an AAR crash (medium).

**4. Redundancy / overlap** (local files, high unless noted)
- 1796402257 X2WOTCCommunityHighlander (BETA): its `Config/XComEngine.ini` already sets `bSmoothFrameRate = False` (Issue #817). The patch's "disable framerate smoothing" is a DUPLICATE, harmless.
- 3817729073 [WOTC] Debug Camera Redux: calls `ForceGarbageCollection` on corpse cleanup (`Src/DebugCameraRedux/.../X2DownloadableContentInfo_DebugCameraRedux.uc` line 714). COEXISTS; two GC callers, no shared state (medium).
- 3818382631 Black Market - Optimization, 3818382586 Fast Save/Load List (Darkness devil): unrelated UI optimizations, COEXIST (medium).
- 3151611447 Iridar's Memory Allocation DLL: NOT installed. Game `Binaries/Win64/tbbmalloc.dll` is 70,848 bytes dated Jul 27 (same date as `Version.txt`), so it looks stock (medium). No prior DLL swap to undo.
- No installed mod by Ludwig.

**5. Incompatibilities named**: none by the author. Commenter Oniwabanshu says Iridar's DLL crashes on load with AMD CPUs; not relevant (not installed, Intel CPU).

**6. Other**
- ModClassOverrides: author states zero. Not verified locally (mod not downloaded).
- Native Boost is a native DLL plus batch script from a 15-day-old mod, replacing a file in Program Files and changing CPU affinity. On this PC: 13900K is an Intel hybrid CPU, so P-core pinning would engage; vault memory `pc-instability-2026-09-21` lists 13900K degradation as the top BSOD suspect. ReShade `dxgi.dll` present in Binaries; author says Native Boost leaves it alone (author claim, unverified).
- 4 humor comments ("Claude make my game go faster", "Was this vibecoded?") suggest the mod is AI-assisted; no evidence of harm, noted as context only (low relevance).
- Changelog not read (429).

**Verdict: ADD WITH ACTION**: subscribe the workshop part only; do NOT run `Install_NativeBoost.bat` for now; keep MCM "Archetype cache clear" and timed tactical GC at their defaults (off); save before the first session and watch for AAR-to-Avenger freezes. Revisit Native Boost after the PC stability work.

---

## 2. 3850433133 [WOTC] Tactical Minimap

**1. Basics** (API + page, high)
- Author: Siyu. Created 2026-12-04, updated 2026-12-07 (UTC; 12-06 16:52 PST). 481 KB, 412 subs. No tags.
- Radar-style minimap in tactical missions: level terrain, fog of war, rotates with camera, markers for squad, visible enemies, Chosen, Lost, allies, objectives, evac, loot. No spoilers (enemies only while seen). Click to move camera; `U` toggles. MCM optional; else edit `XComTacticalMinimap.ini`.

**2. Required items**: none listed (page has no RequiredItems block, high). Works with or without CHL (description).

**3. Mid-campaign safety: SAFE** (high)
- Author (description): "UI-only: safe to add or remove mid-campaign."
- Commenters: no save problems reported.

**4. Redundancy / overlap**
- 3737566598 [WOTC] Tactical Map Projection (arch): projects the mission map on the Squad Select screen (its API description). Different screen, COEXISTS (high).
- 2797492518 Visibility Memory, 2285967646 Unit Flag Extended: unit-flag/visibility UI, COEXIST (medium).
- No other minimap/radar mod in modindex (grep: minimap, radar, map; high).

**5. Incompatibilities named**: none. Map compatibility: author (12-03) draws from the game's tile data, so map packs and custom plots work; commenter Gothyc (12-06) confirms it works with Map Inclines (3845616141, INSTALLED). High.

**6. Other**
- Known bug, fixed: xf100t (12-04) traced a crash on returning to the Avenger after opening MCM mid-mission (MCM handles held on `Default__TMM_MCMSettings` kept the tactical world alive). Author (12-05 22:39 PST): "I updated with the fix." Last update 12-06 16:52 PST post-dates that reply, so the current build should carry it (high on timing, medium that the fix is complete).
- Takes the `U` key. No installed mod config binds `U` (grep of all installed `Config/*.ini`, medium; user input ini not readable from this account).
- Mouse and keyboard only; off in multiplayer. Author-stated limitation: fog shows only "in sight / out of sight" because XCOM marks most of the map explored at start; roofs hide rooms.
- ModClassOverrides: none stated; `TMM_MCMSettings extends UIScreenListener` per xf100t's comment (listener, no override) (medium).
- Changelog not read (429).

**Verdict: ADD**

---

## 3. 3851230736 ADVENT Blue Magnetic Weapons Ghost Templates [REDUX]

**1. Basics** (API + page, high)
- Author: 1rb1s. Created and updated 2026-12-05 (UTC). 19.2 MB, 92 subs. Tags: WotC, Weapon, ghost templates, XSkin.
- Repackage, with permission, of Puma_The_Great's 2449788097. Assets cooked smaller; weapons become proper ghost templates (skins only, no stats) via Template Master config, for XSkin or WSR. Templates: AdvAssaultRifle_BlueMag, AdvSMG_BlueMag, AdvShotgun_BlueMag, AdvSniperLong_BlueMag, AdvSniperShort_BlueMag, AdvCannon_BlueMag, AdvPistol_BlueMag, AdvMecGun_BlueMag.

**2. Required items** (page, high)
- 2363075446 Iridar's Template Master - Core: INSTALLED. No blocker.
- Skin tools named: XSkin 2337161588 INSTALLED; WSR 1517938486 INSTALLED.

**3. Mid-campaign safety: UNKNOWN for the swap** (see 7)
- Author: no statement on campaign safety. Zero comments. Ghost templates by themselves carry no save state (medium, inference).

**4. Redundancy / overlap: THIS IS A REPLACEMENT, not an addition**
- 2449788097 Advent Blue Magnetic Weapons Ghost Templates [WSR] (Puma_The_Great): INSTALLED, active. Author of REDUX: "Since they share package and archetype names, this will be **incompatible** with PTG's original mod." CONFLICT; only one may be active (high).
- 2571352990 [WOTC][WSR] XCOM Blue Magnetic Weapons Ghost Templates (Veehementia): INSTALLED; lists 2449788097 as a dependency (modindex). REDUX author: tested that Veehementia's weapons work when the original is swapped for REDUX; AML will show a missing-dependency warning (expected, cosmetic per author; medium, single tester).

**5. Incompatibilities named**: 2449788097 only (installed, see above).

**6. Other**
- Template Master config defines templates; no ModClassOverrides expected (medium, mod not downloaded).
- SMG note (author): category `smg` needs XSkin category/equippable filters off if no mod adds SMGs. Whether an SMG category exists in this list was not checked (low relevance).
- Author untested: WSR configs that reference the original's weapons "should" still work.

**7. Replacement pair: REDUX (3851230736) vs original (2449788097)** (original's code read locally at `2449788097/Src/.../X2Item_DummyAdventBlueGuns_Weapon.uc`, `Config/XComGameData.ini`)
- Feature diff, what the original does that REDUX does not (high):
  - The original creates 10 REAL weapon templates with stats (`PTGAdventBlueAssaultRifle`, `...Shotgun`, `...Pistol`, `...Cannon`, `...SniperRifle`, `...SniperRifle2`, `...SMG`, `...Sectopod`, `...AdvTurret`, `...MECGUN`; in-game names "Advent Rifle (Blue)" etc.). 7 of them are `StartingItem = true`, `bInfiniteItem = true`, `CanBeBuilt = false`: they sit in HQ inventory as infinite equippable weapons.
  - It also adds 8 dummy ADVENT character templates and 9 loadouts.
  - REDUX has no Sectopod or Turret templates, and its templates have different names (`*_BlueMag`).
- Both together: NO (author, high).
- Settings to redo: no installed `Config/*.ini` references `PTGAdventBlue*` outside the original itself (grep of all installed configs, high). Any XSkin skin Idi applied using a `PTGAdventBlue*` source must be re-applied with the `_BlueMag` template (XSkin per-item state not inspectable without the save; medium).
- Swap mid-campaign: RISK. If the original was active at campaign start, the save holds item states for the 7 starting PTG weapons in HQ inventory, possibly equipped on soldiers. Removing the original orphans those items (missing item templates). Typical XCOM behavior ranges from harmless to Armory/loadout errors (medium, inference; not stated by either author).

**Verdict: HOLD**: it replaces installed 2449788097 (cannot coexist). Needs Idi's ruling on swapping a mod with in-save items mid-campaign. If he rules yes: in the Avenger, unequip every "Advent ... (Blue)" weapon from all soldiers, save, then disable 2449788097 and enable REDUX in the same step, ignore AML's missing-dependency warning on 2571352990, and re-apply any XSkin skins that used the PTG weapons. Lower-risk path: wait for the next campaign.

---

## 4. 3852163171 Dynamic Stats Development [WOTC]

**1. Basics** (API + page, high)
- Author: Rivva (also author of the 2016 original 627264819, which now links to this). Created and updated 2026-12-07 (UTC; 12-06 PST). 542 KB, 103 subs.
- Battlefield training: soldiers gain Aim (hits/misses incl. overwatch), Hacking and Psi Offense (success/fail), Mobility (walk/dash), Will (kills, by enemy rank), Dodge and Defense (each toggleable) during missions, on top of level-up stats.
- Temporary stat-loss debuffs when hit, configured separately for soldiers and enemies; stack, expire independently; default duration 3 turns both sides. Loss methods: % of stat, static, per damage point, % per damage point.
- Config `Config\XComDynamicStatsDevelopment.ini`; MCM optional (Options > Mod Settings > Dynamic Stats). CHL not required.

**2. Required items**: none listed (page, high).

**3. Mid-campaign safety: UNKNOWN** (high that it is unstated)
- Author: says nothing about adding mid-campaign. 2 comments, neither about saves.
- Inference (medium): stat gains are written to soldier unit state and persist; debuffs are timed effects. Adding mid-campaign should work; removing later keeps gains already earned; removing mid-mission could strand active debuffs.

**4. Redundancy / overlap**
- 627264819 original DSD: NOT installed (vanilla XCOM 2 mod anyway).
- No installed battlefield-training / stat-growth mod found (grep: stat, training, develop, growth, aim, will, mobility, dodge, defense, debuff; high for names). Commenter 葛格会飞哟~ asks about "Soldier Development" (a different mod): not installed.
- COEXIST, but stacks with stat systems already in play (medium): Not Created Equal (Second Wave, on), 3808564812 Equal XP, 3154253968 LWoTC Aim Rolls (the mod's Aim threshold uses final shot chance), 3163577003 Hack Fudge Rolls, Amalgamation class stat progression. Net effect: soldiers grow stronger faster; enemy debuffs (if enabled by default) make enemies weaker when hit. Balance shift, no technical conflict.
- 1137905049 Enhanced Status Penalties WOTC: separate status effects, COEXIST (medium).

**5. Incompatibilities named**: none for the WotC version. The 2016 original named Second Wave Reborn's Red Fog; no Red Fog mod is installed (modindex grep, high).

**6. Other**
- Default values for gains and debuffs not visible without downloading; whether enemy debuffs are ON by default is unknown (description says configurable per side, durations default 3).
- Commenter Jackie asks to add Psi Offense although the description lists it; no author reply.
- One upload, 10 days old, 2 comments: lightly tested.
- ModClassOverrides: not stated; the original used a UIScreenListener extension (627264819 description). Unknown for the WotC version (low).

**Verdict: ADD WITH ACTION**: open its MCM page (Options > Mod Settings > Dynamic Stats) before the first mission and set gain rates and the enemy/soldier debuff toggles to taste, since it changes campaign balance from the first shot and the defaults are unknown; save before enabling.
