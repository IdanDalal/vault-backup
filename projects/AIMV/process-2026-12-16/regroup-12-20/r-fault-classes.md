---
type: research
created: 2026-12-20
author: jep
---

# What could have caught each fault: 37 blind checks of pass 1a

Data: `fault-classes.csv`, every fault row of the 37 census files (1,296 rows, 366 stop rows), classified by a fresh agent (12-20). The agent died on a connection error after writing the CSV; jep computed these counts from it by script. 170 rows (13 %) are marked borderline by the classifier.

Classes: **E1** engine data (text px, overlap, screen-fixed, on before onset / off before line end, frames on screen) · **E2** pixels or audio without AI (pop, blank frame, cut, flow, click) · **V** needs a model that sees motion · **S** one still frame · **T** taste or concept.

## By class

| Class | All rows | Stop rows |
|---|---|---|
| E1 engine data | 859 (66 %) | 243 (66 %) |
| E2 pixels/audio | 184 (14 %) | 47 (13 %) |
| S still frame | 57 (4 %) | 17 (5 %) |
| T taste/concept | 137 (11 %) | 52 (14 %) |
| V motion model | 59 (5 %) | 7 (2 %) |
| **E1 + E2** | **1,043 (80 %)** | **290 (79 %)** |

Repeats (same window, earlier census): 517 of all rows, 149 of stop rows.

## Top families

| Family | All | Stop | Repeats | Main class |
|---|---|---|---|---|
| collision | 270 | 74 | 126 | E1 |
| text-size | 121 | 30 | 77 | E1 |
| crop | 113 | 26 | 30 | E1 |
| early-exit | 102 | 22 | 66 | E1 |
| off-palette | 62 | 12 | 22 | E2 |
| sync | 59 | 13 | 22 | E1 |
| appear | 53 | 5 | 16 | V |
| gag-time | 51 | 25 | 13 | E1 |
| facts | 48 | 7 | 27 | T |
| contrast | 41 | 19 | 18 | E1 |
| whip | 41 | 4 | 8 | E2 |
| pop | 36 | 16 | 4 | E2 |
| placeholder | 33 | 20 | 15 | T |
| brief | 33 | 16 | 13 | T |

## Stop rows by window

| Window | Stop rows | E1 + E2 |
|---|---|---|
| class+late | 107 | 84 |
| fact | 90 | 63 |
| games | 84 | 67 |
| verse 1 | 60 | 54 |
| verse 4 | 15 | 14 |
| outro | 10 | 8 |

## Read (jep)

1. The checkers' faults are mostly measurable: 4 in 5 stop rows needed no eye, only a check that reads engine data or pixels (H that they are measurable in principle; today only text size has a working check, G4).
2. Collisions, text size, crops and early exits repeat most (126, 77, 30, 66 repeats): the builders kept re-breaking them because nothing measured them on every render (M).
3. A video model would add little here: V is 2 % of stop rows (H for this data; the classifier may have put motion judgements into E1 where a log exists).
4. Idi's own p47 notes split differently: 37 % pure design calls versus 14 % T here (`idi-p47-notes-sorted.md`). The checkers find the measurable faults; he finds the design faults. Two different gates.
5. Caveat: E1 means "the engine holds the numbers", which differs from "a check exists". Writing those checks is the work.
