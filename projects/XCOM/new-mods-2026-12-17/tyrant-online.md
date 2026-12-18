---
type: research
created: 2026-12-18
author: Agent tyrant-online
parent: "[[projects/XCOM/tyrant-2026-12-18]]"
---

---
type: research
created: 2026-12-18
author: jep
---

# Requiem Legion Tyrant: online findings (2026-12-18)

Mod: A Requiem For Man: The Requiem Legion, ReshiKillim, workshop 2867288932, last updated 17 Dec 2026.

## Sources read (all anonymous, all HTTP 200)
- S1 Workshop API description: POST ISteamRemoteStorage/GetPublishedFileDetails. No Tyrant text in the description.
- S2 Patch Notes thread (author OP, 12 Jun 2026, Version Shabriri_1100): https://steamcommunity.com/workshop/filedetails/discussion/2867288932/562533390397739945/
- S3 Changelog pages 1 to 7: https://steamcommunity.com/sharedfiles/filedetails/changelog/2867288932 (and ?p=2 ... ?p=7)
- S4 All 986 comments via the comment render endpoint (same data as https://steamcommunity.com/sharedfiles/filedetails/comments/2867288932 ?ctp=N). Oldest returned: 2023-05-07 (earlier comments not served).
- S5 Discussions tab, 9 threads; "Difficulty is way through the roof": https://steamcommunity.com/workshop/filedetails/discussion/2867288932/4702412445072318715/
- S6 Requiem Armory (3010467224) first 100 comments: no Tyrant hit.
- Web search (2 general + 1 ability-name query): no Reddit, YouTube or Nexus hits for the Tyrant. Nothing found off Steam.

## Identity
- Tyrant = the former Titan (Berserker boss). Author, S2: "TYRANTS (FORMERLY TITANS)", "Titans: Removed and variants consolidated into a new boss enemy". High.
- Player RakkoHug 2026-07-07: "Sword from Tyrant (Titan) autopsy is missing." Medium (player).
- Internal name: NOT verified online. "Magna" in this mod is a tier suffix (AHWMutonMagna = Muton Fantassin, AHWAndromelidMagna, OutsiderMagna) and the name of the reaction mechanic "Magna's Supremacy". Autopsy tech for the old unit: AHWRequiemTitanAutopsy (author comment 2023-08-31). AHWTyrant not seen in any source.
- Pre-June-2026 comments about "Titan" describe an older kit (Endless Hate, Titanic Fortitude). Treat them as history, not current behavior.

## 1. What the Tyrant does (AUTHOR, S2, high confidence unless noted)
- Oppression: melee attack, ignores armor and shielding, deals reduced damage on a miss roll (a miss still hurts).
- Absolute Tyranny: while the Tyrant lives, its minions cannot die or be mentally impaired.
- Autarch's Might: near invincible; immune to most impairments; regenerates health slowly; vulnerable to sniper rifles; immune to melee and small arms; aim and mobility restored at turn start. No list of which impairments are exempt.
- Despot's Domain: when the Tyrant's movement ends, units within its domain are weakened, lose concealment, and roll panic. Domain radius not stated.
- Tyranny: once per turn, psionic intimidate on the first visible attacker, rolls panic.
- Arc Breath (Inviolable): small-cone psionic blast. Inviolable = not affected by armor or damage reduction.
- Arc Storm (Inviolable): psionic storm on units inside its domain, ignores armor and DR.
- Damage numbers, HP, regen per turn, domain size: not published in any source read.
- No phase or rage mechanic is listed for the Tyrant (the two-stance system is the Legate's, changelog 1 Oct 2026).
- Reaction attack: player RakkoHug 2026-11-06 says the Tyrant "has guaranteed reaction attack". Medium. Mod-wide reaction system is "Magna's Supremacy" (reaction on being attacked); author says Easy Mode config, Scamper Exhaustion second wave, or House Rules / REQUIEMLEGION_DISABLEFANCYMECHANICS tone these mechanics down (comments 2024-04-18, 2024-10-14, 2026-09-26). Whether these switches touch the Tyrant specifically: unverified.

## AUTHOR clarification of the immunity (comment 2026-11-07, high)
> "It's entirely killable with off-type primaries and a brute force approach, just difficult as you gotta chew through a lot of damage reduction. (sniper rifles deal full damage and a single reasonably well equipped sniper could probably wipe half of its health in one deadeye). It IS mostly immune to secondary weapons however."
- Reading: sniper rifles = full damage; other primaries = heavy damage reduction, still damage; secondaries (pistols etc.) and melee = near zero.
- Author 2026-11-05: players who dislike the design can use the Coarse Edition (old version): https://steamcommunity.com/sharedfiles/filedetails/?id=3555944655

## 2. Counters players report (PLAYER opinions)
- Sniper rifles. RakkoHug 2026-10-28: no damage mitigation vs snipers; tank it (Templar or Iridar's Stormrider) while one top-rank fully equipped sniper kills it in 1 to 2 turns; two snipers make it trivial. Medium (matches author note).
- Psionic Feedback works, because its guaranteed reaction attack triggers it. RakkoHug 2026-11-06. Low to medium (single player, no numbers).
- Pod mates still take crowd control. RakkoHug 2026-10-28. CONFLICT: author text says minions "cannot be mentally impaired" while Tyrant lives. Likely physical CC (stun, freeze) works and mental (panic, MC, disorient?) does not. Low, untested.
- Kill the Tyrant first: follows from Absolute Tyranny (minions cannot die while it lives). Inference from author text, not a player report.
- Scout before engaging, never let bosses act first, snipe from range, bring supports. Oniwabanshu 2026-10-28. Medium (general).
- Old Titan only (pre-June 2026, may not hold): "Titan vs Psi/Electric" weakness (Hyakkoudoggo 2026-04-22, S5). Low for the Tyrant.

## 3. Counters that do NOT work
- Melee and small arms: immune (author, S2). High.
- Secondary weapons: "mostly immune" (author, 2026-11-07). High.
- Most impairments: immune (author, S2); which ones are exempt is not stated anywhere read. Aim/mobility debuffs get wiped at its turn start (author). High for the wipe, unknown for specific statuses.
- Concealment near it: broken by Despot's Domain after it moves (author). High.
- Armor/shields vs its Oppression, Arc Breath, Arc Storm: ignored (author). High.
- Killing its minions first: they cannot die while it lives (author). High.
- Player complaint, lazyman 2026-10-27/11-05: "can be damaged only by 1 specific weapon type"; gear and skills "made useless". Author rebuts the first claim (off-type primaries work, just reduced).
- Not found anywhere: specific stun/disorient/freeze/bind/mind control/blind results on the Tyrant, status durations, kiting distance, overwatch traps, explosives, Chosen weapons. No source tested these.

## 4. Balance notes and changelog
- 12 Aug 2025: "reduced base Titan melee damage" (pre-Tyrant). Changelog p6.
- 21 Apr 2026: warning popup; switch to Coarse Edition to avoid the major update.
- 12 Jun 2026, Shabriri_1100: Titans removed, Tyrant introduced with the kit above. Enemy spawns moved to midgame onward.
- 1 Oct 2026 (Shabriri_1137): Legate rework only; no Tyrant line.
- 7 Nov 2026: "Fixing an oversight that was a bit extremely cruel to spark enjoyers" = Legate Inquisition one-shotting SPARKs (author comment 2026-11-07), not the Tyrant.
- 17 Dec 2026: minor QOL; scamper exhaustion code tweaked "to hopefully eliminate a tricky gamestate sequencing issue that could cause it to sometimes to fail to prevent reactions". Affects reactions mod-wide; Tyrant not named.
- No changelog entry names the Tyrant after 12 Jun 2026.

## Failures and gaps
- No page failed. No 429s.
- No Reddit, YouTube, or Nexus coverage of the Tyrant found by search.
- Author has said (2026-10-01) there is no wiki; a unit overview was floated, not found.
