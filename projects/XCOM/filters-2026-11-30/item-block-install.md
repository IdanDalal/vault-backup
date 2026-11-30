---
type: reference
created: 2026-11-30
author: jep
---
# Install: Idi's 2026-11-30 ticks (12 weapon mods, 20 PCS, 30 GEMs)

`J` = `C:\Program Files (x86)\Steam\steamapps\common\XCOM 2\XCom2-WarOfTheChosen\XComGame\Mods\jepFixes\Config`. All block files are ASCII with LF endings. The live `J` files are CRLF: convert each block to CRLF before appending, because the 11-15 replay lib asserts on mixed endings.

## Files
| Block file | Target | Action | Last section header in the live target |
|---|---|---|---|
| `XComGameCore.ini.replace` | `J\XComGameCore.ini` | REPLACE lines 49, 50, 75, 77 (jep's own 11-15 `PCSDropsRare`, `PCSDropsEpic`, `BlackMarketPCS_01`, `BlackMarketPCS_03`). OLD and NEW lines are both in the file. Check that each OLD matches byte for byte before you swap it. | n/a |
| `XComGameCore.ini.add` | `J\XComGameCore.ini` | append after the replacements. 13 `-`/`+` pairs | `[XComGame.X2LootTableManager]` (line 61). The block opens with its own copy of that header |
| `XComGame.ini.add` | `J\XComGame.ini` | append. 6 `-AddItemsToDecks` lines | `[RewardDeckBuilder.X2DownloadableContentInfo_RewardDeckBuilder]` (line 9). The block repeats it |
| `XComTemplateEditor.ini.add` | `J\XComTemplateEditor.ini` | NEW FILE: the block is the whole file | none (file absent) |
| `XComSparkArsenal.ini.add` | `J\XComSparkArsenal.ini` | NEW FILE. 2 `-ExperimentalMagazineLootEntry` lines (Speed Loader in Advanced/SuperiorWeaponUpgrades) | none (file absent) |
| `XComChosenSparkWeapon.ini.add` | `J\XComChosenSparkWeapon.ini` | NEW FILE. 1 `-CHOSENSPARKRIFLEUpgrades` line | none (file absent) |
| `XComjepCovertBlock.ini.add` | `...\Mods\jepCovertBlock\Config\XComjepCovertBlock.ini` | append. 5 probes | `[jepCovertBlock.UISL_jepCovertBlock]`. The block repeats it |

Nothing has to be deleted.

## Keys, checked against Src
- `LootTables`: SDK `XComGame\Classes\X2LootTable.uc:1-3,10`, `var private config array<LootTable> LootTables`, config(GameCore). Section `[XComGame.X2LootTableManager]` (`X2LootTableManager.uc:1` extends X2LootTable, config GameCore).
- `AddItemsToDecks`: `W\2830998888\Src\RewardDeckBuilder\Classes\X2DownloadableContentInfo_RewardDeckBuilder.uc:11,19`, default config (Game).
- `Edit_X2ItemTemplate`: `W\2363075446\Src\WOTCIridarTemplateMaster\Classes\X2DLCInfo_Last.uc:1,3`, config(TemplateEditor). `RewardDecks` at ItemTemplate.uc:96 (Remove op, Help.uc:816ff). `CanBeBuilt` at ItemTemplate.uc:71, parsed by GetBoolValueFromString at Help.uc:2010. TM Last runs RUN_LAST, after zzzWeaponSkinReplacer (`W\2363075446\Config\XComGame.ini`).
- `ExperimentalMagazineLootEntry`: `W\2127166233\Src\WOTCMoreSparkWeapons\Classes\X2Item_SparkArsenal.uc:1,3`, config(SparkArsenal). Injected by Highlander `AddEntryStatic` with recalculation (X2LootTable.uc doc :123-129 in W\1796402257), so the host roll group returns to 100 without the rows.
- `CHOSENSPARKRIFLEUpgrades`: `W\2341587817\Src\ChosenSparkWeapen\Classes\X2Item_ChosenSparkWeapon.uc:1,32`, config(ChosenSparkWeapon), applied when the rifle is acquired (:139-143).
- `ProbeCommands`: `Mods\jepCovertBlock\Src\jepCovertBlock\Classes\UISL_jepCovertBlock.uc:14,19`, config(jepCovertBlock).

## Replay receipt (`verify.txt`, live files with the blocks applied, Combine replay)
- 44 jepFixes loot events, 0 `-` lines without a match, 0 duplicate table names, 0 ticked names left in any final loot table.
- Every `-` line matches exactly one live `+` value: 13 tables, 6 deck rows.
- Group sums held: every rewritten table sums to 100; `BlackMarketPCS_01` 40/105/50 and `_03` 60/105/60, the same as before.
- `AddItemsToDecks` 111 -> 105. `EpicPCS` 13 -> 11 cards.
- `ExperimentalMagazineLootEntry` 4 -> 2 and `CHOSENSPARKRIFLEUpgrades` 4 -> 3: each `-` removed exactly one entry, 0 no-match, no Speed Loader left.
- Speed Loader routes covered: SPARK injection (2 rows), Build Random Upgrade (TM), Chosen SPARK rifle pre-install. A Chosen SPARK rifle already owned keeps its Speed Loader.

## Choices
- Decks never go empty. `RNGupgMEME` (Build Random Upgrade) loses 9 cards (8 ticked superiors + Speed Loader) and keeps 14: 7 vanilla, SPARK Experimental Magazine, Frame/Rapier/Pommel, Alloy/Bullseye/Fold. `Experimental_PexM_PCS` keeps 12 buildable PCS and `Experimental_PexM_GEM` keeps 57 buildable GEMs.
- No tech is locked. The 10 melee 3-to-1 recipes (`ThreeSheath_BscToSheath_Adv` and so on) stay, because they are starved of input: the save holds at most 2 of any ticked tier, a recipe needs 3 in the stash, and every route that adds more is closed.
- Owned, installed and equipped copies stay and keep working, because every template survives. Today that is 23 weapon-mod copies across 11 ticked lines (Scrambler 4, Speed Loader 5), Impact Fields x2, Target Definition, Spirit Thief, Trial By Fire, Dim Vision. The Black Market shelf already rolled keeps its stock until the next refresh. Decks rebuild on the first Avenger screen of each session.

## Correction to levers.md
`RNGupgMEME` also holds the 8 melee, 6 shield and 2 SPARK superiors (randomupgrade `XComWeaponSkinReplacer.ini:143-144,167-180`), on top of the 7 vanilla. levers.md listed only the vanilla 7.

## Proof after the next launch (Launch.log)
1. Probes (jepCovertBlock tag). Expected values are in the block comment: 105 deck rows, 51 TM rows, 2 SPARK loot rows, 3 Chosen SPARK rifle upgrades, and the shrunken tables.
2. `TEMPLATE_MASTER` lines for the 51 edits. Any `ERROR` line names a template TM could not find.
3. First Avenger screen: `RewardDecksRefresh: <card> not found in item templates, removing from deck` for the 9 RNGupgMEME, 14 PexM PCS and 27 PexM GEM cards (first session only). Then `Reward Deck Rebuilder: EpicPCS contains 11`.
4. A save scan a few missions later (`s16_owned.py`): ticked counts never rise.
