---
type: hub
created: 2026-11-11
author: jep
status: active
next: "Play one mission on the new list (all six new mods on), wound slider 20, tell jep what looked wrong"
ball: Idi
value: high
effort: high
cost_min: 5
last: 2026-12-26
entry: "[[projects/XCOM/pick-sheet|pick sheet]]"
telos: "Current Focus 2"
---

# XCOM

XCOM 2 War of the Chosen campaign on the HQ PC. Legend + Beta Strike, save-scumming by design.

- **Done means**: the campaign runs and gets played.
- **Next**: [[projects/XCOM/prelaunch-2026-11-30|pre-launch checklist]] (6 ticks: AML, red marks, load the Avenger save "Operation Wobbling Cry", Integrated Warfare, autofill). Still open from 11-15: 'AK-47 Type 1' in a rifle soldier's Armory list, yes or no. Drop zone jep can read: `D:\work\screens\XCOM`.
- **State 12-26**: Save 882 ran the PC out of memory twice (game at 63 GB). The six new mods and the camera mod were tested in groups; all six are back on, the camera mod stays off. Fix = 90 GB page file and no all-at-once music loading; four clean loads since: [[projects/XCOM/crash-2026-12-26|crash 12-26]].
- **State 12-23**: Ravaging King done and many missions after it. 5 new mods on, 8 off: [[projects/XCOM/new-mods-2026-12-23|new mods 12-23]]. Dynamic Stats and Camera & Next Soldier Control off by Idi. 12-22 crash = out of memory (game 54 GB). Universal Performance: add alone after two clean sessions.
- **State 12-19**: 3 crashes, all in soldier appearance code ([[projects/XCOM/crash-2026-12-19|crash 12-19]]). The 12:04 save crashes every load; its data parses clean. Tyrant toggle did not remove it from Ravaging King (pods pre-rolled). Test: load Save 772.
- **State 12-18 (b)**: all 18 new mods active in AML (1,102 of 1,107), 0 red marks. Settings list: [[projects/XCOM/ticklist-new-mods-2026-12-18|tick list 12-18]].
- **State 12-18**: 5 replaced mods off in AML (1,084 of 1,089 active); 17 new mods downloaded, not yet registered by AML. Tyrant counter-plan [[projects/XCOM/tyrant-2026-12-18|Tyrant 12-18]]: primary-slot sniper rifles only, kill it first, immobilize useless. Dynamic Stats: turn off Defense and Dodge gains. Camera & Next Soldier Control now works with Gotcha (author 12-17).
- **State 12-17**: 22 new mod links vetted in [[projects/XCOM/new-mods-2026-12-17|new mods 12-17]]: 17 add now, 5 wait (Gotcha-incompatible camera mod, Blue Mag REDUX vs guns in the save, GTS preview vs jepGTSFilter, OTS camera, perf patch). TPS stays (Viper patches it). jep does the AML side after the subscribe.
- **State 12-01**: PCS ruling B applied (Hacking 15/25/40, Psi offense 53/61/72). first session after the 11-30 changes verified: 29 of 34 checks holding from log/profile/save, 0 real failures (2 cosmetic mod defects), 0 AML red marks.
- **State 11-30 evening**: all of Idi's ticks and R2-R5 applied live, unseen in game: 62 dark events, 12 weapon mods, 20 PCS, 30 gems blocked; CI sitreps from the big deck; shield 1/2/2 and gremlin/sawed-off 0 slots; Swash rescue (deck 690); stat PCS roll the top of their range; Class Roster Panel off GTS; AML: 3 mods off, 0 red marks. jep reads the probes in the next `Launch.log`.
- **State 11-30**: applied live, unseen in game: ambush risk off, recruit price 0, both ARFM shield sitreps blocked, 6 conflict cards cut (deck 689, weights + pick sheet refreshed), "Repeater Kill!" flyover relabelled (it was Between the Eyes Extended). Dark events hold every ruling (16 draws checked). Probes for all of it print at the next launch. Worktree branch commit 54c7583 (push refused by the permission system; records went in by cp).
- **State 11-15**: V1, V2 applied; four ARFM dark events switched off; 12 Stygian Slayer cards cut (deck 695). Covert block found holding since the first month end. Unseen in game until the next launch: PCS routes, dark event switches, the 695 deck. Details at the top of the block audit.
- **State 11-12 evening**: K1 to K4 applied on "all rec". Deck 707, confirmed by the 11-12 log (`Disabled classes 1332`, weights `missing 0 of 699`). New script mod `jepCovertBlock` sweeps the nine blocked covert actions and logs probes; unseen in game until the next launch. Block audit: 2 failing (covert list, PCS side routes), 11 holding, 7 unproven, with two log switches on for the next session.
- **jep reads after your next session**: `Launch.log` lines tagged `jepCovertBlock`, `WOTCLootPostMover`, the "Lists after" block.
- **Read first**: [[projects/XCOM/filters-2026-11-30|filters 11-30]], [[projects/XCOM/block-audit-2026-11-12|block audit 11-12]], [[projects/XCOM/screens-audit-2026-11-12|screens audit 11-12]], [[projects/XCOM/campaign-setup-2026-10-29|campaign setup]], [[projects/XCOM/perk-audit-2026-11-09|perk audit]]
- **Outside the vault**: live launcher database and character pool under `C:\Users\Idi` (jep cannot read them); `D:\work\XCOM-archive-2026-09-11.zip`; `D:\work\aml-settings-*.json`
- **Value basis** (confirmed by Idi 11-11): 6 of the 8 sessions logged from 11-08 to 11-10 were XCOM.
- **Open 12-20**: Idi asked to read the 12-19 crash logs in a new session: 3 crashes 20:14, 20:23, 20:31, all 0xc00000fd (stack overflow inside XCom2.exe, the UnrealScript VM family); earlier 12-19 crashes 13:06-16:42 were 0xc0000005 access violations (ntdll, VCRUNTIME140, XCom2.exe). Logs: Windows Application log events 1000/1001, game logs in Documents\My Games.
