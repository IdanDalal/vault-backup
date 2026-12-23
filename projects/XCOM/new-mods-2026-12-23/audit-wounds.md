---
type: report
created: 2026-12-23
author: jep
project: XCOM
---

# Wounded and Damaged Visuals (3856889889): code audit for campaign 35

**Verdict: ON with settings.** Visual only: outside console commands, no code path submits a game state. No campaign save data, so it can be switched off between missions. Costs roughly 125 to 250 MB per mission.

Static read of shipped source, configs and packages; nothing was run in game. Assumes the compiled `.u` files match `Src`. READ = seen in code or data. INFERRED = reasoned from it. Paths are under `Src/` of the mod unless named. TWV = `Tactical_Wound_Visuals/Classes/TWV_WoundedLook.uc`, HB = `.../TWV_HitBlood.uc`, TWA = `WoundedAliens/Classes/TWA_Helper.uc`, SS = `ScorchedSteel/Classes/ScorchedSteel_Test.uc`.

## Settings

MCM page "Wounded and Damaged Visuals" (UISL_TWV_MCM.uc:20-37). Values are global across campaigns, live, no restart.

| Setting | Default | Set to | Effect |
|---|---|---|---|
| **Soldiers** | ON | ON | Limp, blood, breathing, slower actions |
| **Aliens and ADVENT** | ON | ON | Same for enemies; the Lost limp and bleed only |
| **Mechs** | ON | ON | Scorch, holes, sparks, smoke, lost parts, white support MECs |
| **Worst wound: actions slower by (%)** (0 to 60, step 5) | 40 | **20** (0 = no slowdown) | See slowdown table |

Complete Speed Control (3852863722), Idi's saved values today, read from `XComAnimationSpeedControl_Profile.ini`: "Our wounded units' movement (in combat)" 4.8, "(scouting)" 4.8, "Wounded enemies' movement (in combat)" 4.8, "(patrolling)" 2.0, movement at full health 2.0, shots 2.0.
- Keep 4.8 to start: it brings the worst limp back to about normal running pace (table below).
- Side effect: the same sliders cover lightly wounded units, which run about 2.4x the rate of healthy ones. That already happens today with this mod off. If it looks frantic, try 3.0.

Ini only (a workshop update overwrites edits to these files):

| Key | File, section | Default | When to change |
|---|---|---|---|
| `bSupportLook` | XComScorchedSteel.ini:1755, `[ScorchedSteel.ScorchedSteel_SupportLook]` | true | false = support MECs keep ABA's own look |
| `bHitBlood` | XComTactical_Wound_Visuals.ini:812, `[Tactical_Wound_Visuals.TWV_HitBlood]` | true | false = first thing to try after a renderer crash |
| `StockLoadMode`, `bWoundBodyBlood` | same file | 0, false | Leave alone: author marks them unproven and crashing |

Never type in this campaign: `TWVWoundMove`, `TWVWoundWalk`, `TWVStockLimp`, lineup or zoo commands. They move or remove real units.

## 1. Mechanism and cleanup

- **Limps** (READ): animation sets added through the Highlander `UpdateAnimations` hook, last, so they win by name (TWV:2793-2928). Swapped only while the unit stands still (TWV:2829-2842). A unit carrying a body keeps the carry run (TWV:2885).
- **Blood marks** (READ): decals, up to 16 per unit, kept on corpses, re-stamped when the engine drops them, at most 4 per frame (HB:2059-2135). Removed when the pawn is gone (HB:2306-2313). Bounded per unit; no cap across the map.
- **Ground blood** (READ): max 100 splats, gone after 2 rounds (TWV_GroundBlood.uc:258-372). Edits the stock bleeding effects in memory for the session (117-222).
- **Drips** (READ): max 90 emitters.
- **Mechs** (READ): particles, decals, hidden bones, cleared per mech (SS:1555-1615). Wrecks keep theirs.
- **Tick actors** (READ): one each per map: wound look, hit blood, ground blood, alien helper, mech damage plus its mark keeper and support look.
- **Mission exit** (READ): the HUD listener stops its timer, drops held assets, restores hands, walk and rate (UIScreenListener_TWV_TacticalHUD.uc:34-43; TWV:5912-5968). Unit references live on actors that die with the map. No pattern found that causes "World not cleaned up by garbage collection". Medium confidence: absence by reading, no mission exit was tested.
- **Per-frame cost** (READ mechanism, INFERRED cost): several sweeps walk every unit state in history 2 to 4 times a second, mechs up to 10 times while animations play. Late campaign has many unit states, so expect some CPU cost, size unknown. Console `TWVMarksTest` measures fps with and without marks.
- **Known renderer hazard** (READ): decals on meshes with morph targets crash the game. The mod checks every frame and skips them (HB:725-750, 2073-2078). Modded heads and bodies are the residual risk.

## 2. Gameplay neutrality

- READ: `SubmitGameState` appears only in console-command code (SS:3315; TWV_Lineup.uc:610, 632, 755; TWV_WoundMove.uc:110, 121; TWA:1205).
- READ: no change to mobility, aim or any stat. Hooks run at the visualization stage, after rules resolve (X2EventListener_Tactical_Wound_Visuals.uc:147-161).
- READ: the slowdown changes the animation rate of the unit's own non-move actions, then returns to 1.0 (TWV:3047-3146). Not applied to mechs or the Lost.

Time for 3 s of attack animation (INFERRED: the two mods' rates multiplied; actual clip lengths vary):

| MCM value | Worst wound, normal speed | Worst wound at Idi's 2.0 shots | Healthy at 2.0 |
|---|---|---|---|
| 40 (default) | 5.0 s | 2.5 s | 1.5 s |
| **20** | 3.75 s | 1.9 s | 1.5 s |
| 0 | 3.0 s | 1.5 s | 1.5 s |

Half the wound steps cost half the slowdown.

## 3. Movement risk

- READ: stock move code stops a run after 10 s, then the move-end action puts the pawn on its true tile (X2Action_MoveDirect.uc:666-672, 696; X2Action_MoveEnd.uc:158-167). Worst case is a visible pop, with the unit on the correct tile.
- READ: the mod raises that limit to 40 s (TWV:4924-4947; TWA:478-499).
- **Works with Less Overwatch Lock Ups.** That mod replaces the move action with a subclass (X2Action_MoveDirectFix.uc:3). Disassembly of the game's lookup shows every action filed under all its parent classes below `X2Action`, so the search finds the subclass. High confidence, static read. This also explains the author's comment that a base-class search returns nothing.
- READ, measured from the shipped rifle and pistol clips (one tile = 96 units):

| HP lost | Gait | Units per second | At 4.8 | 20 tiles at 4.8 |
|---|---|---|---|---|
| 1 to 49% | Lower, slower run, no limp | 545 falling to 406 | 2616 to 1949 | about 1 s |
| 50 to 79% | Limp | 149 falling to 128 | 715 to 614 | about 3 s |
| 80% and up, or 1 HP | Worst limp | 111 | 533 | 3.6 s |

- At speed 1.0 the worst limp would take 17 s for 20 tiles, past the stock 10 s limit. At 4.8 it stays well inside even that.
- **Unit Position Snap Fix** (both files READ): acts only when animations are idle and the unit has no pending actions, then snaps if off by more than 32 units. Compatible; acts as a backstop.
- **Squad Move, Explosive Knockback** (searched, not read in full): no replacement of the move action and no animation-rate writes found. Medium confidence.
- Slowed shots stay inside the firing action's limit of 10 s plus clip length (X2Action_Fire.uc:585, 664).
- Extended Information Redux replaces the damage action, also with cosmetic effect only: at worst the blood appears at a slightly different moment.

## 4. Doubled HP and odd units

- READ: ten steps by **percent of max HP lost** (1, 10, 20 ... 90%), so doubled HP gives the same looks (TWV:565-610; TWA:363-395).
- **1 HP**: always the worst step, whatever the max.
- **Shields and armor**: ignored.
- **Healed**: gait steps back up. Blood marks stay after a partial heal and clear at full health (HB:1364-1376). A repaired mech keeps its worst mark.
- **Mechs**: five levels at 8, 25, 45, 65, 82% lost (SS:1544-1553).
- **Raised zombies**: own unit, own HP, clean until hurt (INFERRED).
- **Disguised Faceless and civilians**: no blood marks, (HB:1222-1226), so the marks give nothing away (INFERRED).
- **Modded enemies**: limp chosen by the unit's own run set. Rows ship for Hive, Frost, Bio, Requiem muton, Omega, Valkyrie and Custodians. An unknown run set keeps its own movement.
- **Excluded from limps**: turrets, Gatekeeper, Codex, Avatar, Spectre.
- **Soldiers**: limp only if their run set is one of 17 known rows and passes bone checks (TWV:928-958). From 60% lost, rifle, shotgun and pistol shots use one-handed clips.

## 5. Memory

- READ: packages are uncompressed, 386 MB on disk in total. All loads are by name at run time; no large hard references found.
- **Every mission, about 125 MB**: seven soldier gait packages 73, blood decals 35, mech decals and effects 11, firing clips 2.5, the rest scripts and small files.
- **On demand**: alien packages only when that creature's run set is present, 0.1 to 18 MB each (viper types about 18). Support MEC textures 22 MB only when one is on the map.
- INFERRED: 125 to 250 MB, under 1% of the 54 GB at the 12-22 crash. No growth across missions seen in code. It neither caused nor fixes that crash. The gait packages load even with the MCM switches off.

## 6. Saved state and removal

- READ: no custom game-state classes; load and new-campaign hooks are empty. Only a small settings ini in My Games.
- Remove between missions, from the Avenger. Medium-high confidence; removal was not tested.

## 7. ABA support MECs

- READ: yes, repainted white with blue bands and crosses **whether damaged or not**, on by default (ScorchedSteel_SupportLook.uc).
- Only templates `AdvSupportMEC_M1`, `AdvSupportMEC_M2` and the two `CMV_ResistanceSupportMEC` versions, and only on ABA's expected texture. Painted per unit; the shared asset is untouched.
- Off: `bSupportLook=false` removes the paint only. MCM **Mechs** off removes the paint and all mech damage.

## After the first mission

- Switch it on in a separate launch from other new movement mods, so a fault has one suspect.
- Search `Launch.log` for `X2Action_MoveDirect timed out` (a run was cut short) and `[TWA] set NOT FOUND` (an alien gait did not load).

## Confidence

| Claim | Level |
|---|---|
| Visual only, no rules effect | High |
| Percent-based steps, MCM labels, support MEC switch | High |
| 40 s move limit works with Less Overwatch Lock Ups | High, static |
| Memory 125 to 250 MB | Medium |
| Clean mission exit | Medium |
| CPU cost late campaign | Low, unmeasured |
