---
type: report
created: 2026-12-23
author: jep
project: XCOM
---

# Audit: Music Escalation System (3856351452) and Dynamic Loading Screens (3859382037)

Method: source, config and package headers read on disk. Nothing from a mod folder was run, neither mod was tested in game. READ = seen in code or files. INFER = my conclusion from it. Paths are relative to each mod's folder; `Src` classes sit in `Src/<package>/Classes/`. "SDK" = the game's shipped script source.

## Verdicts

| Mod | Verdict | Reason | Confidence |
|---|---|---|---|
| 3856351452 Music Escalation System | **ON with settings**, if Idi wants its music in place of the game's | Replaces the whole XCOM soundtrack. No photobooth code, loads on demand, no blocker for plain WOTC | High on what it replaces, medium on memory, medium on safe removal |
| 3859382037 Dynamic Loading Screens | **OFF** for this campaign | Takes a photobooth squad picture at every launch, seconds before the map change where the 12-19 12:05 crash happened. Also fights Campaign Notes for the pause menu | High on the captures and the clash, medium on added crash risk |

**Settings for Music Escalation**
1. Turn OFF 1137361817 Soundtrack Restoration (same two classes) and 2082726334 Greater Music Variety (does nothing without it).
2. 2803596986 Epic Leviathan Music can stay. It goes silent.
3. In-game options: leave the defaults.
4. Optional memory saving, ini only: `bPreloadCombatMusic=false` and `bPreloadStrategyMusic=false`, placed in jepFixes. Cost: a short hitch when a track first loads.

## Mod 1: Music Escalation System

### a. Installed music mods
- READ: it overrides `XComTacticalSoundManager`, `XComStrategySoundManager`, `X2Action_DropshipIntro` (`Config/XComEngine.ini`).
- READ: across every installed mod's Engine ini, the only other mod on those classes is 1137361817 (both sound managers). Nobody else touches DropshipIntro.

| Mod | Do | What is lost |
|---|---|---|
| 1137361817 Soundtrack Restoration | OFF | Holds no music files. It switches the game's own Wwise sound engine between sets already in the game: XCOM 2, EU/EW (`XCom1`) and Tactical Legacy (`XComUFO`) (`XComTacticalSoundManager_Override.uc:44-67`, strategy `:32-55`). Also reuses Tutorial, Lost Tower, Derelict Facility, Lost and Abandoned and Alien Fortress sets, and brings later Avenger music earlier (strategy `:71-112`) |
| 2082726334 Greater Music Variety | OFF | Only config lines for 1137361817 |
| 2803596986 Epic Leviathan Music | may stay, silent | Asks for Lost Tower music on the two Fortress missions through the game soundtrack, which this mod never starts |

- READ: the game soundtrack is off in missions (`WiseEsc_TacticalSoundManager.uc:208`, ambience started with soundtrack false) and on the Avenger (`WiseEsc_StrategySoundManager.uc:678-687`).
- So with this mod on, **XCOM 2, EU/EW and Tactical Legacy music are all gone**. Its own 182 tracks play (Uppbeat, Pixabay, some Stellaris and Solar 2; the author invites rights holders to object). Special cinematics keep their sound.
- 1137361817's page text says it can be removed from a save at any point (author's claim).

### b. Can it play the installed music mods' tracks?
- **No.** READ: it accepts packs written for Music Modding System config sections, or its own `+PackTracks` template (`MIE_Packs.uc:7-14, 125-178`). Both need SoundCue paths. None of the three installed music mods has any.
- "Play any random track, excluding this mod's existing tracks" therefore does nothing here. Its help text says the same.
- If Music Modding System is ever installed, it must be off beside this mod.

### c. How the music loads
- READ: on demand, by text path (`MIE_Preloader.uc:147`, `MIE_TrackPlayer.uc:161-171`). No hard reference pulls 380 MB in at startup.
- READ: files are Ogg Vorbis, 73 to 90 kbps, 182 tracks, 4 packages of 89 to 107 MB.
- READ: two flags, both on by default, then hold whole sets for the length of a map:

| Flag | Holds | Computed size, compressed |
|---|---|---|
| `bPreloadCombatMusic` (`WiseEsc_TacticalSoundManager.uc:1284-1317`) | 79 tracks per normal mission | about 125 to 135 MB |
| `bPreloadStrategyMusic` (`WiseEsc_StrategySoundManager.uc:101-148`) | 79 tracks on the Avenger | about 210 MB |

- INFER (medium): tracks sit compressed in memory and decode while playing; no disk streaming seen. Reading a package may briefly need about 100 MB more. Not measured in game.
- Scale: under 0.5% of the 54 GB seen on 12-22. It is not a cause of that crash, and it does add to the total.

### d. Plain WOTC
- READ: described as "Made for LWOTC", yet the config lists base mission families beside the Long War ones (`Config/XComMusicEscalation.ini`: AlienFacility, GoldenPath, AvengerDefense, ChosenAvengerDefense and more). Long War references in code are comments or fallbacks (`WiseEsc_TacticalSoundManager.uc:240-263`, `WiseEsc_UISL_StrategyEvents.uc:84-86`). No blocker found.
- READ: fight-size thresholds (6 and 12 engaged) are tuned for Long War pod counts. INFER: vanilla-size fights reach the top music tier less often.
- READ: ruler music knows only the Berserker Queen, Archon King, Viper King and Chryssalid Queen groups. Other modded rulers get normal combat music.
- Needs Mod Config Menu and the Community Highlander. Both installed.

### e. Options (Mod Config Menu, page "Music Escalation System", `WiseEsc_UISL_MCM.uc:568-660`)

| Option | Default | Suggest |
|---|---|---|
| Mute the mission-start sounds | ON | keep; OFF returns the game's text sting |
| Our music on the opening screen | ON | taste |
| Our music on the Skyranger ride to a mission | ON | taste |
| Vary track order (shuffle) | ON | keep |
| Play any random track | OFF | keep, it breaks the escalation idea |
| Play any random track, excluding this mod's existing tracks | OFF | keep, nothing to play |
| Own music for special missions | ON | keep |
| Diagnostic logging | OFF | keep |

- Track list: LISTEN, EXCLUDE, Move to, and a volume per list (0 to 1.5). Use EXCLUDE for tracks he dislikes.
- Volume follows the game's Music and Master sliders.

### f. DropshipIntro
- READ (`WiseEsc_DropshipIntro.uc:9-40`, against the SDK original): with mute on, the start is rebuilt without the text-scroll sting and its stop sound. Fog, mission text, camera fade and ambience calls are kept. With mute off it runs the original.
- READ: the same switch mutes the "concealed" sound at mission start (`X2EventListener_MusicIntensity.uc:205-253`).

### g. Save state and removal
- READ: one small own object, `XComGameState_MusicIntensity`, written only when soldiers die or are left behind (`X2EventListener_MusicIntensity.uc:385-423`). It stays in the campaign save. No units, items or templates changed.
- INFER (medium, untested): safe to remove. Remove from an Avenger save and keep a backup save.

## Mod 2: Dynamic Loading Screens

### a. The helper program
The `.cmd` starts the bundled Python (`Helper\python\python.exe`) minimised on `Helper\app\start.py`. Read in full: start, paths, png2bik, photobooth_db, game_pictures, game_fonts. `pictures.py`: key sections, plus a search of the whole file for network, process, write and delete calls.

| Question | Finding (READ) |
|---|---|
| Network | None in the author's code |
| Hidden code (eval, exec, pickle, base64) | None found |
| Processes | Starts the mod launcher it finds or is shown, or Steam's game link (`start.py:49-113`). Reads the process list every 3 s. Closes 60 s after the game does |
| Registry | Reads the Steam path only |
| Loads | The game's own `oo2core_4_win64.dll`, to unpack game pictures |
| Writes, mod folder | `Content\Movies\DGH_*.bik`; its own `XComEngine.ini` and `XComDontGetHurtPosters.ini`, rewritten as pictures are made; `Helper\made\` |
| Writes, Documents | Its folder under `My Games\XCOM2 War of the Chosen\XComGame\` (`Mods\DontGetHurt` or `DynamicLoadingScreens`): settings, log, caches, marker files |
| Deletes | Its own `DGH_*` files, and `.bmp` screenshots that its own log lines name, after a jpg copy (`pictures.py:1684-1723`) |
| Game files, saves, photobooth files | Read only, never changed |
| Undo | Unsubscribe, then delete its Documents folder |

- It looks for the launcher in Documents, Desktop and Downloads. INFER: AML at `C:\XCOM2 AML 1.6.0-beta` will need the file picker once.
- **Provenance check, passed.** The official Python 3.13.17 zip and the numpy 2.5.5, Pillow 13.0.0 and fonttools 4.69.1 wheels were downloaded and compared by hash. `Helper/lib`: 583 files identical, 0 different, 0 extra. `Helper/python`: identical except the 34-byte `python313._pth` search-path file, plus an added licence text. The only code that is not stock is `Helper/app/*.py`.

| Binary (bytes) | Signature |
|---|---|
| python.exe 105,696; python313.dll 6,142,688; python3.dll 72,416; _ctypes.pyd 134,368; _decimal.pyd 286,432; pyexpat.pyd 200,416; unicodedata.pyd 712,416; libffi-8.dll 39,696 | Valid, Python Software Foundation |
| vcruntime140.dll 178,616; vcruntime140_1.dll 50,112; msvcp140 (numpy.libs) 575,056 | Valid, Microsoft |
| libscipy_openblas64 20,589,568 | Unsigned, hash matches PyPI |
| numpy: _multiarray_umath 3,854,336; _simd 831,488; _pocketfft_umath 276,480; _umath_linalg 112,640; _multiarray_tests 66,048; _rational_tests 43,520; _umath_tests 34,304; lapack_lite 18,944; _struct_ufunc_tests 14,336; _operand_flag_tests 12,288 | Unsigned, hash matches PyPI |
| numpy random: _generator 623,104; mtrand 521,216; _bounded_integers 208,896; _common 176,640; bit_generator 172,544; _pcg64 103,936; _mt19937 92,672; _philox 92,672; _sfc64 62,976 | Unsigned, hash matches PyPI |
| Pillow: _imaging 2,662,400; _imagingft 2,250,752; _imagingmath 21,504; _imagingmorph 12,288 | Unsigned, hash matches PyPI |

Unsigned is normal for these Python packages.

### b. Pause menu clash with Campaign Notes (3735014625)
- READ: this mod overrides `Disconnect()` only, to show a picture on exit to menu (`DGH_UIPauseMenu.uc:3-7`).
- READ: Campaign Notes overrides `IronmanSaveAndExitDialogue()` and `ExitGameDialogue()` for its notes step on exit (`UIPauseMenu_CampaignNotes.uc:23-60`).
- One class can be active, so one feature is lost. **Which one wins is unproven.** Campaign Notes' source comment says the last registered wins; no local proof found. The current `Launch.log` shows Campaign Notes' menu active today, with this mod off.
- INFER: keep Campaign Notes; the loss is one exit picture. Fix, untested: a `-ModClassOverrides=` line with this mod's exact string in jepFixes `XComEngine.ini`. Editing this mod's own ini does not last, because the helper rewrites it.
- READ: its `UILoadGame` override has no rival.
- READ: it also replaces the tactical ruleset class from code at startup, unless another mod already did (`X2DownloadableContentInfo_DontGetHurt.uc:7-23`). Ini-based conflict checks will not show this.

### c. Squad pictures and the crash family

| Moment | Capture | Needs helper? | Runs in Idi's setup? |
|---|---|---|---|
| Squad select closes, every launch | Photobooth squad picture, up to 6 soldiers, up to 2 retries (`DGH_SquadPhoto.uc`; `bSquadSelectPhoto`, `bFreshPhotoAtLaunch` true) | No | **Yes** |
| 6 s later, if still on the Avenger | 512 px portraits for squad members without one (`:164-170, 237-278`) | No | **Yes** |
| Mission summary | Photobooth squad picture (`DGH_EarlyPhoto.uc:22-26`) | No | No, while 3524952737 is on |
| Mission summary | Close-ups of dead or downed soldiers, own camera (`DGH_CloseUp.uc`) | Yes | Only with helper |
| During missions | Up to 8 screenshots, 20 s apart | Yes | Only with helper |

- READ: 3524952737 Disable Automatic Posters works by setting four Highlander flags, including `bDisableAutomaticMissionPhoto=true`. The summary picture obeys that flag. The launch picture never checks it, so **this mod brings automatic photobooth captures back at launch**.
- READ: when the picture actor is destroyed, its cleanup reaches `EndPhotobooth` (`DGH_SquadPhoto.uc:196-220`; SDK `X2Photobooth_AutoGenBase.uc:57-73`). That is the call in the 12-19 12:05 stack. The author guards against leaving mid-capture, so the risk was thought about.
- Limits of the evidence: the game's own portrait actor uses the same cleanup, so the exposure exists without this mod. SDK `EndPhotobooth` holds no direct call to `CreateSoldier`, so how the stack got from one to the other is unexplained. The added risk is INFERRED (medium), not shown.
- READ: no in-game options page (no Mod Config Menu code in any class). Switches are in `Config/XComDontGetHurt.ini`: `bSquadSelectPhoto`, `bFreshPhotoAtLaunch`, `bSquadHeadshots`, `bCardPortraits`, `bEarlySquadPhoto`.

### d. Cost
- READ: 72 MB installed. Each picture is one uncompressed 1920x1080 frame, 3,647,812 bytes.
- Computed: 3 per poster, 10 newest posters per campaign, about 110 MB per campaign, plus up to about 117 MB of variety pictures. INFER: a few hundred MB in all, on C:, which has 84 GB free (92% full).
- INFER: helper memory 150 to 400 MB while composing, small when idle; tens of MB in game per picture. Not measured. Photobooth capture memory: unknown.
- READ: with the helper running, a launch can wait up to 5.5 s and a return up to 6 s for a picture.
- **Without the helper:** 5 stock pictures and text cards. No posters of his soldiers on loading screens, no mission details, no action shots, no waits. The launch squad picture and portraits are still taken.

### e. Save state and removal
- READ: career medical counters stored as permanent values on soldiers (`DGH_MedHP`, `DGH_MedStab`, `DGH_MedCured`, `DGH_MedBattle`, `DGH_MedFix`; `X2DownloadableContentInfo_DontGetHurt.uc:1631-1771`), only for soldiers with MVP Awards medical values. `bMedicalCounterOff=true` stops it. It has no save object class of its own.
- INFER (medium, untested): safe to remove from an Avenger save. The values stay behind as unused numbers.

### If Idi wants it later
1. Set the five picture switches above to false in jepFixes. It then uses posters he already has (13 entries, 273 MB in the Photobooth folder).
2. Remove its pause menu override through jepFixes (untested, see b).
3. Try it on a copy of a save, after the current crash family is closed.

## Not verified
- Neither mod was run. Load times, memory and hitching are computed or inferred.
- Pause menu winner. Removal of either mod from a live save.
- `pictures.py` was not read line by line.
