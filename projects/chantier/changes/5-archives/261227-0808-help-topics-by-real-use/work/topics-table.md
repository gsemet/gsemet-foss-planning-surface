# Per-topic reads, 2026-12-04 to 2026-12-24

One row per topic of `topics.json` at the head studied (196). Bytes are LF, as `help` prints them on T3 Code (the second
figure: on Claude Code when it differs). A read is a `help` call that printed the page, whole or cut by the caller. The
three cells read `reads / sessions / batches`. "Test reads" are pages printed by a worker or a critic that the topic is not
listed for (nearly all on chantier's own CRs, checking a page they change): not counted in the cells. "Named by" says
which shipped text names the topic: a line of the CLI's source, a role's card, a host row, a skill, another help page. "Rules":
ids of `docs/protective-rules.md` whose home is one of the pages printed; `(test_card_homes)`: also pinned there.

| topic | bytes | on Claude Code | listed for | own batches | other projects | eval runs | reads by role | test reads | named by | rules | since |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `worker-shell` | 1186 |  | 11 roles: coder, conflict-resolver, debugger, investigator, inspector, verifier, demo-driver, spec-writer, spec-critic, retro-critic, study-reviewer | 160 / 156 / 4 | 289 / 289 / 10 | 53 / 53 / 5 | spec-writer 157, verifier 153, inspector 105, coder 44, conflict-resolver 25, investigator 9, retro-critic 5, debugger 2, spec-critic 2 |  | card |  |  |
| `ci` | 5781 | 4755 | 5 roles: cr-driver, pruning-driver, stack-driver, release-driver, study-driver | 148 / 142 / 5 | 247 / 246 / 7 | 31 / 31 / 5 | cr-driver 349, stack-driver 65, release-driver 10, study-driver 1, pruning-driver 1 | 34 | card, host row, page |  |  |
| `cr-path` | 10561 |  | cr-driver, pruning-driver, study-driver | 78 / 76 / 3 | 174 / 173 / 6 | 11 / 11 / 2 | cr-driver 258, study-driver 3, pruning-driver 2 | 12 | card, page | A21 (test_card_homes) | 2026-12-10 |
| `pr-audit` | 1242 |  | 4 roles: inspector, cr-driver, pruning-driver, study-driver | 78 / 76 / 3 | 156 / 152 / 5 | 13 / 13 / 2 | cr-driver 170, inspector 74, stack-driver 2, pruning-driver 1 | 12 | card, page |  | 2026-12-10 |
| `spec-writer-extras` | 2055 |  | spec-writer | 63 / 61 / 4 | 174 / 172 / 10 | 0 | spec-writer 235, chief-of-staff 1, griller 1 | 1 | card |  |  |
| `pr-template` | 5137 |  | 4 roles: cr-driver, pruning-driver, chief-of-staff, study-driver | 62 / 59 / 3 | 109 / 104 / 5 | 13 / 11 / 2 | cr-driver 178, study-driver 4, pruning-driver 1, stack-driver 1 | 6 | card, page |  | 2026-12-10 |
| `conflicts` | 4701 |  | 4 roles: cr-driver, pruning-driver, stack-driver, release-driver | 59 / 56 / 5 | 102 / 99 / 5 | 17 / 17 / 5 | cr-driver 141, stack-driver 37 | 7 | card, page |  |  |
| `steering-messages` | 1381 |  | 5 roles: cr-driver, pruning-driver, stack-driver, release-driver, study-driver | 46 / 46 / 5 | 118 / 118 / 6 | 14 / 14 / 5 | cr-driver 151, stack-driver 24, study-driver 2, release-driver 1 | 3 | card, page |  |  |
| `verifier-delta-matrix` | 1498 |  | verifier | 53 / 53 / 5 | 63 / 63 / 6 | 20 / 20 / 3 | verifier 136 |  | card |  |  |
| `verifier-before-after` | 1797 |  | verifier | 52 / 48 / 4 | 57 / 52 / 8 | 25 / 25 / 4 | verifier 134 | 1 | card |  |  |
| `session-shell` | 2677 |  | 9 roles: cr-driver, pruning-driver, release-driver, stack-driver, qa-driver, study-driver, chief-of-staff, foreman, griller | 47 / 46 / 6 | 56 / 55 / 7 | 21 / 21 / 5 | cr-driver 77, stack-driver 28, release-driver 12, foreman 4, study-driver 2, chief-of-staff 1 | 12 | card, page |  |  |
| `verifier-scratch` | 2646 |  | verifier | 86 / 82 / 5 | 20 / 20 / 6 | 7 / 7 / 3 | verifier 112, cr-driver 1 |  | card, page | A19 A20 |  |
| `stack-make` | 3523 | 3253 | stack-driver | 41 / 40 / 5 | 60 / 59 / 6 | 9 / 8 / 5 | stack-driver 104, cr-driver 6 | 3 | card, page |  |  |
| `stack-joins` | 1894 |  | stack-driver | 40 / 37 / 5 | 57 / 55 / 6 | 9 / 9 / 5 | stack-driver 99, foreman 7 | 3 | CLI, card, page |  |  |
| `stack-restack` | 3884 |  | stack-driver | 37 / 36 / 5 | 46 / 43 / 7 | 11 / 11 / 5 | stack-driver 86, foreman 7, chief-of-staff 1 | 7 | CLI, card, page | N2 (test_card_homes) |  |
| `handback-other` | 5000 |  | cr-driver, pruning-driver, release-driver | 29 / 29 / 4 | 54 / 52 / 6 | 3 / 3 / 2 | cr-driver 80, release-driver 5, griller 1 | 3 | card | A22 P14/A1/A2 (test_card_homes) |  |
| `trouble-gate` | 1748 | 1510 | 4 roles: cr-driver, pruning-driver, stack-driver, release-driver | 58 / 56 / 5 | 20 / 20 / 6 | 1 / 1 / 1 | cr-driver 51, stack-driver 27, release-driver 1 |  | card, page |  (test_card_homes) |  |
| `handback-gate-draft` | 1540 |  | cr-driver, pruning-driver, release-driver | 17 / 17 / 4 | 48 / 47 / 5 | 1 / 1 / 1 | cr-driver 66 | 2 | page |  |  |
| `lease` | 3017 |  | 8 roles: cr-driver, pruning-driver, stack-driver, qa-driver, study-driver, release-driver, foreman, chief-of-staff | 20 / 20 / 5 | 34 / 34 / 6 | 5 / 5 / 4 | stack-driver 27, cr-driver 26, foreman 3, study-driver 1, release-driver 1, griller 1 | 5 | CLI, card, page |  |  |
| `pr-extras` | 1615 |  | 4 roles: cr-driver, pruning-driver, stack-driver, release-driver | 21 / 20 / 5 | 30 / 30 / 7 | 6 / 6 / 3 | cr-driver 51, stack-driver 5, release-driver 1 | 7 | CLI, card | A18 (test_card_homes) |  |
| `grill-specify` | 1793 |  | chief-of-staff, griller | 14 / 10 / 4 | 35 / 19 / 11 | 0 | griller 27, chief-of-staff 22 | 2 | card, page |  |  |
| `stack` | 2582 |  | foreman, chief-of-staff | 14 / 7 / 4 | 27 / 11 / 8 | 6 / 5 / 5 | foreman 41, chief-of-staff 3, stack-driver 3 | 3 | CLI, card, page |  |  |
| `where-cr-goes` | 1711 |  | chief-of-staff, griller | 18 / 13 / 6 | 29 / 18 / 9 | 0 | griller 27, chief-of-staff 20 | 1 | card, page |  |  |
| `stack-hold` | 2252 |  | stack-driver | 9 / 9 / 4 | 29 / 29 / 6 | 4 / 4 / 4 | stack-driver 41, foreman 1 |  | card, page |  |  |
| `pr-images` | 2087 |  | 5 roles: cr-driver, pruning-driver, stack-driver, qa-driver, release-driver | 17 / 17 / 5 | 19 / 19 / 7 | 6 / 6 / 3 | cr-driver 37, release-driver 5 | 82 | card, page | A17 P8/A16/D3 |  |
| `stack-gate` | 1733 | 1463 | stack-driver | 16 / 14 / 5 | 19 / 19 / 6 | 3 / 3 / 3 | stack-driver 35, cr-driver 3 | 3 | card, page |  |  |
| `trouble-remote` | 1582 |  | 4 roles: cr-driver, pruning-driver, stack-driver, release-driver | 11 / 10 / 4 | 24 / 24 / 7 | 1 / 1 / 1 | cr-driver 29, stack-driver 5, foreman 2 | 1 | card, page | A7 A8 (test_card_homes) |  |
| `grill-series` | 1494 |  | chief-of-staff, griller | 8 / 6 / 5 | 28 / 23 / 7 | 0 | griller 21, chief-of-staff 15 |  | card |  |  |
| `stack-merge` | 1516 |  | foreman, chief-of-staff | 12 / 5 / 4 | 18 / 7 / 7 | 5 / 5 / 4 | foreman 33, chief-of-staff 1, stack-driver 1 | 1 | CLI, page |  |  |
| `retake` | 7427 |  | cr-driver, pruning-driver | 12 / 12 / 2 | 15 / 15 / 5 | 6 / 6 / 3 | cr-driver 33 | 3 | card, page | P14/A1/A2 (test_card_homes) |  |
| `refused-push` | 3043 |  | 7 roles: cr-driver, pruning-driver, stack-driver, release-driver, study-driver, foreman, chief-of-staff | 6 / 6 / 3 | 20 / 20 / 6 | 6 / 5 / 2 | cr-driver 17, stack-driver 11, chief-of-staff 1, foreman 1, pruning-driver 1, griller 1 |  | CLI, card, host row, page | A14 A15/D13 (test_card_homes) |  |
| `main-checkout` | 3077 |  | foreman, chief-of-staff | 10 / 4 / 4 | 14 / 8 / 8 | 5 / 5 / 5 | foreman 29 |  | CLI, card, page | B2 (test_card_homes) |  |
| `titles` | 1623 |  | chief-of-staff, griller | 11 / 7 / 3 | 13 / 11 / 8 | 4 / 4 / 4 | chief-of-staff 23, griller 4, cr-driver 1 | 2 | card |  |  |
| `long-gate` | 2684 |  | foreman, chief-of-staff | 15 / 14 / 5 | 11 / 11 / 5 | 1 / 1 / 1 | cr-driver 16, foreman 9, chief-of-staff 1, griller 1 | 3 | card, page | B14 B15 P15/C8 |  |
| `stack-changes` | 3178 |  | stack-driver | 12 / 11 / 5 | 11 / 11 / 4 | 3 / 3 / 3 | stack-driver 26 |  | CLI, card, page | A13/B13 R2 (test_card_homes) |  |
| `foreman-start` | 3035 |  | chief-of-staff | 6 / 5 / 3 | 14 / 9 / 10 | 6 / 5 / 5 | chief-of-staff 25, foreman 1 | 2 | card, page | N1 |  |
| `ask-lines` | 1351 |  | foreman, chief-of-staff | 5 / 5 / 5 | 13 / 7 / 7 | 6 / 6 / 5 | foreman 22, chief-of-staff 2 | 1 | card |  |  |
| `seat` | 2705 |  | chief-of-staff, griller | 7 / 5 / 2 | 10 / 10 / 6 | 6 / 5 / 5 | chief-of-staff 23 |  | CLI, card, skill, page | D16 (test_card_homes) |  |
| `trouble-worker` | 2693 |  | 4 roles: cr-driver, pruning-driver, stack-driver, release-driver | 7 / 7 / 4 | 16 / 16 / 5 | 0 | cr-driver 20, stack-driver 3 | 2 | card, page | A9 (test_card_homes) |  |
| `retake-stack` | 2052 |  | cr-driver, pruning-driver | 11 / 11 / 4 | 9 / 9 / 4 | 3 / 3 / 2 | cr-driver 23 | 3 | CLI, page |  |  |
| `grill-critic` | 1476 |  | chief-of-staff, griller | 9 / 7 / 3 | 14 / 12 / 6 | 0 | griller 12, chief-of-staff 11 |  | page | C13 |  |
| `release-end` | 1176 |  | release-driver | 15 / 15 / 4 | 8 / 8 / 3 | 0 | release-driver 20, foreman 3 | 5 | card, page |  |  |
| `stack-asks` | 2462 |  | foreman, chief-of-staff | 6 / 4 / 3 | 11 / 5 / 5 | 4 / 4 / 4 | foreman 20, chief-of-staff 1 | 2 | page |  |  |
| `batch-plan` | 1495 |  | chief-of-staff | 5 / 4 / 2 | 11 / 9 / 8 | 5 / 5 / 5 | chief-of-staff 21 |  | card, page | C9 N6 (test_card_homes) |  |
| `restart` | 1138 |  | 4 roles: cr-driver, pruning-driver, stack-driver, release-driver | 10 / 10 / 3 | 8 / 8 / 5 | 2 / 2 / 2 | cr-driver 14, stack-driver 4, foreman 1, griller 1 | 1 | card |  |  |
| `batch-close` | 2482 |  | chief-of-staff | 7 / 5 / 4 | 8 / 6 / 7 | 4 / 4 / 4 | chief-of-staff 18, foreman 1 |  | card, page | C25 |  |
| `wake-status` | 1882 |  | chief-of-staff | 8 / 4 / 2 | 7 / 4 / 4 | 4 / 4 / 3 | chief-of-staff 15, foreman 4 |  | card, host row, page |  |  |
| `session-start` | 1195 |  | chief-of-staff, griller | 5 / 5 / 2 | 10 / 9 / 6 | 4 / 4 / 4 | chief-of-staff 19 |  | card | D24 (test_card_homes) |  |
| `release-merged` | 2845 |  | release-driver | 10 / 10 / 3 | 8 / 7 / 3 | 0 | release-driver 17, foreman 1 | 4 | card | A6 P5/A5/D5/D6 (test_card_homes) |  |
| `first-turn` | 2141 |  | chief-of-staff, griller | 5 / 5 / 2 | 8 / 8 / 5 | 4 / 4 / 4 | chief-of-staff 17 |  | card |  |  |
| `board` | 1909 |  | chief-of-staff | 8 / 6 / 3 | 9 / 7 / 5 | 0 | chief-of-staff 17 | 2 | CLI, card, page | N9 (test_card_homes) |  |
| `take-back` | 1560 |  | foreman, chief-of-staff | 7 / 4 / 4 | 7 / 7 / 7 | 3 / 3 / 3 | foreman 17 |  | card, page |  |  |
| `retro` | 4483 |  | foreman, chief-of-staff | 6 / 5 / 4 | 5 / 5 / 5 | 5 / 5 / 5 | foreman 15, chief-of-staff 1 | 5 | card, page | B22 |  |
| `ci-beside-gate` | 2473 | 2071 | cr-driver, pruning-driver, release-driver | 11 / 11 / 5 | 5 / 5 / 4 | 0 | cr-driver 16 |  | page |  |  |
| `grill-backlog` | 2387 |  | chief-of-staff, griller | 6 / 6 / 4 | 9 / 7 / 5 | 0 | griller 11, chief-of-staff 4 | 3 | card | P19/C11/C12 (test_card_homes) |  |
| `batch-plan-show` | 2347 |  | chief-of-staff | 4 / 4 / 1 | 8 / 8 / 5 | 3 / 3 / 3 | chief-of-staff 15 | 1 | page | P15/C8 |  |
| `release-notes` | 2040 |  | release-driver | 13 / 13 / 4 | 2 / 2 / 2 | 0 | release-driver 15 | 2 | card, page |  |  |
| `lost-restart` | 1653 |  | foreman, chief-of-staff | 4 / 3 / 3 | 9 / 8 / 8 | 2 / 2 / 2 | foreman 15 |  | card, page |  |  |
| `grill-options` | 1554 |  | chief-of-staff, griller | 4 / 3 / 3 | 11 / 10 / 6 | 0 | chief-of-staff 9, griller 6 |  | page |  |  |
| `release-ship` | 2953 |  | release-driver | 10 / 10 / 4 | 4 / 3 / 3 | 0 | release-driver 12, foreman 2 | 2 | card | A3 A4 (test_card_homes) |  |
| `local-gate` | 1438 |  | foreman, chief-of-staff | 11 / 8 / 4 | 3 / 3 / 2 | 0 | foreman 9, griller 2, cr-driver 2, chief-of-staff 1 |  | CLI, card, page | B14 |  |
| `batch-plan-mode` | 4290 |  | chief-of-staff | 4 / 4 / 1 | 6 / 6 / 4 | 3 / 3 / 3 | chief-of-staff 13 | 1 | page | C10 (test_card_homes) |  |
| `retro-route` | 2373 |  | chief-of-staff | 5 / 3 / 3 | 5 / 4 / 4 | 3 / 3 / 3 | chief-of-staff 13 | 6 | card, page |  |  |
| `watcher` | 2363 |  | chief-of-staff | 2 / 2 / 1 | 7 / 6 / 7 | 3 / 3 / 3 | chief-of-staff 12 |  | CLI, card, page | D17 (test_card_homes) |  |
| `stack-checks` | 1673 |  | foreman, chief-of-staff | 3 / 3 / 3 | 5 / 4 / 4 | 4 / 4 / 4 | foreman 12 | 1 | card, page |  |  |
| `batch-pause` | 1596 |  | chief-of-staff | 6 / 3 / 3 | 5 / 5 / 5 | 1 / 1 / 1 | chief-of-staff 9, foreman 3 | 2 | card |  |  |
| `grill-critic-steps` | 1559 |  | chief-of-staff, griller | 4 / 3 / 3 | 8 / 6 / 4 | 0 | griller 7, chief-of-staff 5 |  | page | C14 |  |
| `factory` | 5240 |  | chief-of-staff | 2 / 2 / 1 | 9 / 5 / 7 | 0 | chief-of-staff 11 | 2 | card, skill, page |  | 2026-12-10 |
| `forge-permissions` | 2588 |  | chief-of-staff | 3 / 3 / 1 | 5 / 5 / 2 | 3 / 3 / 3 | chief-of-staff 11 |  | page |  |  |
| `merge` | 1537 |  | foreman, chief-of-staff | 4 / 3 / 3 | 5 / 5 / 3 | 2 / 2 / 2 | foreman 6, chief-of-staff 5 |  | CLI, page |  (test_card_homes) |  |
| `rounds-exception` | 953 |  | chief-of-staff | 3 / 3 / 3 | 8 / 7 / 6 | 0 | chief-of-staff 6, foreman 4, cr-driver 1 | 1 | card, page | D25 |  |
| `merge-words` | 2225 |  | chief-of-staff | 1 / 1 / 1 | 6 / 4 / 5 | 3 / 3 / 3 | chief-of-staff 10 | 1 | card | D2 P1/D1 R1 (test_card_homes) |  |
| `grill-visuals` | 2111 |  | chief-of-staff, griller | 3 / 3 / 1 | 7 / 5 / 2 | 0 | griller 9, chief-of-staff 1 | 1 | card, page |  | 2026-12-17 |
| `trials` | 1743 |  | chief-of-staff | 2 / 2 / 1 | 5 / 5 / 1 | 3 / 3 / 3 | chief-of-staff 10 |  | card, page | D22 (test_card_homes) |  |
| `allow-rules` | 2101 |  | chief-of-staff | 2 / 2 / 1 | 4 / 4 / 4 | 3 / 3 / 3 | chief-of-staff 9 |  | CLI, card, page | C2 |  |
| `merge-stack-ready` | 4351 |  | chief-of-staff | 4 / 3 / 3 | 1 / 1 / 1 | 3 / 3 / 3 | chief-of-staff 5, foreman 2, stack-driver 1 | 2 | page |  |  |
| `batch-plan-cut` | 2230 |  | chief-of-staff | 3 / 3 / 2 | 2 / 2 / 2 | 3 / 3 / 3 | chief-of-staff 8 |  | page |  |  |
| `wakes-forge` | 2049 |  | foreman, chief-of-staff | 2 / 2 / 2 | 2 / 2 / 2 | 4 / 4 / 4 | foreman 8 |  | CLI, card, page | B1 |  |
| `orders` | 1650 |  | foreman, chief-of-staff | 3 / 3 / 3 | 5 / 3 / 2 | 0 | foreman 7, chief-of-staff 1 |  | page |  |  |
| `stack-record` | 1588 |  | stack-driver | 4 / 4 / 2 | 4 / 4 / 3 | 0 | stack-driver 8 | 3 | page | N2 (test_card_homes) |  |
| `release-chief` | 3988 |  | chief-of-staff | 3 / 3 / 3 | 4 / 3 / 3 | 0 | chief-of-staff 7 |  | card, page | R1 |  |
| `merge-series-stack` | 3097 |  | chief-of-staff | 1 / 1 / 1 | 3 / 3 / 3 | 3 / 3 / 3 | chief-of-staff 7 | 2 | card, page | P6/D7 (test_card_homes) |  |
| `sync` | 7068 |  | foreman, chief-of-staff | 4 / 4 / 2 | 2 / 2 / 2 | 0 | chief-of-staff 4, foreman 2 | 1 | page | B2 |  |
| `griller-offline` | 3626 |  | griller | 2 / 2 / 1 | 4 / 4 / 4 | 0 | griller 5, chief-of-staff 1 | 3 | CLI, card, page |  | 2026-12-10 |
| `no-pr-handback` | 1459 |  | cr-driver, pruning-driver, release-driver | 2 / 2 / 2 | 4 / 4 / 2 | 0 | cr-driver 3, release-driver 2, griller 1 | 3 | card, page |  | 2026-12-09 |
| `grill-surface` | 1090 |  | chief-of-staff, griller | 2 / 2 / 2 | 4 / 3 / 3 | 0 | chief-of-staff 5, griller 1 | 1 | card, page | C17 P7/C16/D21 (test_card_homes) |  |
| `order-verbs` | 3010 |  | chief-of-staff | 0 | 5 / 2 / 1 | 0 | chief-of-staff 4, foreman 1 | 2 | page | R3 |  |
| `merge-gaps` | 2793 |  | chief-of-staff | 1 / 1 / 1 | 2 / 1 / 1 | 2 / 2 / 2 | chief-of-staff 5 |  | page | C24 D4 P8/A16/D3 (test_card_homes) |  |
| `retro-critic` | 2456 |  | foreman, chief-of-staff | 3 / 2 / 2 | 1 / 1 / 1 | 1 / 1 / 1 | foreman 3, chief-of-staff 2 | 1 | CLI, page | B22 (test_card_homes) |  |
| `release-tag` | 1943 |  | foreman, chief-of-staff | 4 / 3 / 3 | 1 / 1 / 1 | 0 | foreman 5 |  | nothing | B16 (test_card_homes) |  |
| `release-evidence` | 1735 |  | release-driver | 3 / 3 / 2 | 2 / 2 / 1 | 0 | release-driver 5 |  | card, page | A25 (test_card_homes) |  |
| `session-start-surface` | 1240 |  | chief-of-staff, griller | 3 / 3 / 2 | 2 / 2 / 2 | 0 | chief-of-staff 4, griller 1 |  | page |  |  |
| `escalation` | 1206 |  | foreman, chief-of-staff | 0 | 5 / 3 / 2 | 0 | foreman 4, chief-of-staff 1 |  | page |  |  |
| `conflicts-early-push` | 912 |  | cr-driver, pruning-driver | 0 | 4 / 4 / 3 | 1 / 1 / 1 | cr-driver 5 |  | page |  |  |
| `study-pr` | 2659 |  | study-driver | 0 | 4 / 4 / 1 | 0 | study-driver 4 | 2 | CLI, card |  | 2026-12-11 |
| `board-restart` | 2585 |  | chief-of-staff | 4 / 3 / 3 | 0 | 0 | chief-of-staff 4 | 1 | card, page | C22 (test_card_homes) |  |
| `release-chief-approve` | 1891 |  | chief-of-staff | 3 / 3 / 3 | 1 / 1 / 1 | 0 | chief-of-staff 3, foreman 1 |  | page |  |  |
| `handback-refused` | 1430 |  | cr-driver, pruning-driver, release-driver | 0 | 4 / 4 / 4 | 0 | cr-driver 2, chief-of-staff 1, study-driver 1 |  | page | P14/A1/A2 |  |
| `conflicts-local-gate` | 1346 |  | cr-driver, pruning-driver, stack-driver | 2 / 2 / 1 | 2 / 2 / 2 | 0 | cr-driver 4 |  | page |  |  |
| `stack-outside` | 1124 |  | foreman, chief-of-staff | 1 / 1 / 1 | 2 / 2 / 2 | 1 / 1 / 1 | foreman 4 | 1 | page | B11 (test_card_homes) |  |
| `stack-takes` | 982 |  | foreman, chief-of-staff | 3 / 3 / 2 | 1 / 1 / 1 | 0 | foreman 3, cr-driver 1 |  | page |  |  |
| `commits` | 469 |  | stack-driver, release-driver | 2 / 2 / 2 | 1 / 1 / 1 | 1 / 1 / 1 | cr-driver 2, release-driver 1, stack-driver 1 | 5 | card |  | 2026-12-10 |
| `config` | 3973 |  | chief-of-staff | 1 / 1 / 1 | 2 / 2 / 2 | 0 | chief-of-staff 3 |  | card, page | C26 |  |
| `wakes` | 3693 |  | foreman, chief-of-staff | 1 / 1 / 1 | 2 / 1 / 1 | 0 | foreman 3 |  | page | B1 |  |
| `watcher-events` | 3359 |  | chief-of-staff | 0 | 1 / 1 / 1 | 2 / 2 / 2 | chief-of-staff 3 |  | page | B1 N7 (test_card_homes) |  |
| `no-pr-accept` | 2908 |  | chief-of-staff, foreman | 2 / 1 / 1 | 1 / 1 / 1 | 0 | foreman 2, cr-driver 1 | 3 | CLI, card, page |  | 2026-12-09 |
| `chain` | 2888 |  | foreman, chief-of-staff | 0 | 3 / 2 / 2 | 0 | foreman 2, chief-of-staff 1 |  | page | B20 B21 |  |
| `merge-under-grant` | 2681 |  | foreman, chief-of-staff | 1 / 1 / 1 | 2 / 2 / 2 | 0 | chief-of-staff 2, foreman 1 | 1 | card, page | B10 P6/D7 (test_card_homes) |  |
| `delivery-time` | 2365 |  | chief-of-staff | 0 | 1 / 1 / 1 | 2 / 2 / 2 | chief-of-staff 3 |  | card, page | C23 (test_card_homes) |  |
| `steering-reports` | 2256 |  | chief-of-staff | 0 | 0 | 3 / 2 / 2 | chief-of-staff 3 |  | card |  |  |
| `release-take` | 2043 |  | foreman, chief-of-staff | 3 / 2 / 2 | 0 | 0 | foreman 3 | 1 | nothing |  |  |
| `seat-handover` | 1368 |  | chief-of-staff | 2 / 2 / 2 | 1 / 1 / 1 | 0 | chief-of-staff 3 |  | card, page | P17/D15 |  |
| `grill-restate` | 1173 |  | chief-of-staff, griller | 1 / 1 / 1 | 2 / 2 / 2 | 0 | chief-of-staff 2, griller 1 |  | nothing | P19/C11/C12 |  |
| `ci-no-check` | 1063 |  | 4 roles: cr-driver, pruning-driver, stack-driver, release-driver | 0 | 3 / 3 / 2 | 0 | cr-driver 3 |  | page |  |  |
| `host-heartbeat` | 1015 | 1368 | foreman, chief-of-staff | 1 / 1 / 1 | 2 / 2 / 2 | 0 | chief-of-staff 2, foreman 1 |  | page |  |  |
| `lost-driver` | 6981 |  | foreman, chief-of-staff | 1 / 1 / 1 | 1 / 1 / 1 | 0 | foreman 1, griller 1 |  | page | B6 B7 B8 N10 |  |
| `stack-grows` | 3926 |  | foreman, chief-of-staff | 1 / 1 / 1 | 1 / 1 / 1 | 0 | foreman 2 |  | nothing |  |  |
| `ticket-summary` | 2593 |  | chief-of-staff, griller, issue-griller | 1 / 1 / 1 | 1 / 1 / 1 | 0 | chief-of-staff 1, griller 1 | 41 | card, page | P12/D10 |  |
| `stack-changes-chief` | 2261 |  | chief-of-staff | 1 / 1 / 1 | 0 | 1 / 1 / 1 | chief-of-staff 2 |  | card, page |  |  |
| `release-chief-after` | 2226 |  | chief-of-staff | 1 / 1 / 1 | 1 / 1 / 1 | 0 | chief-of-staff 2 |  | page | P5/A5/D5/D6 |  |
| `refused-push-judgement` | 2225 |  | foreman, chief-of-staff | 0 | 0 | 2 / 2 / 1 | chief-of-staff 1, foreman 1 |  | host row, page |  |  |
| `project-rules` | 2212 |  | chief-of-staff | 1 / 1 / 1 | 0 | 1 / 1 / 1 | chief-of-staff 1, griller 1 |  | card, page | D23 (test_card_homes) |  |
| `order-drop` | 2133 |  | chief-of-staff | 2 / 2 / 1 | 0 | 0 | chief-of-staff 1, foreman 1 |  | page | D8 R2 R3 R4 (test_card_homes) |  |
| `hold` | 1568 |  | foreman, chief-of-staff | 1 / 1 / 1 | 1 / 1 / 1 | 0 | foreman 2 |  | page | B12 (test_card_homes) |  |
| `refusals-to-say-more` | 1549 |  | chief-of-staff | 0 | 2 / 2 / 2 | 0 | chief-of-staff 1, foreman 1 |  | page |  |  |
| `merge-recorded` | 1487 |  | chief-of-staff | 0 | 1 / 1 / 1 | 1 / 1 / 1 | chief-of-staff 2 |  | page |  |  |
| `driver-question` | 1333 |  | chief-of-staff | 0 | 1 / 1 / 1 | 1 / 1 / 1 | chief-of-staff 1, pruning-driver 1 | 1 | card |  |  |
| `ticket-summary-post` | 1317 |  | chief-of-staff | 2 / 1 / 1 | 0 | 0 | chief-of-staff 2 |  | page | D11 D12 |  |
| `refused-push-answer` | 1077 |  | 4 roles: cr-driver, pruning-driver, stack-driver, release-driver | 0 | 0 | 2 / 2 / 1 | chief-of-staff 1, foreman 1 |  | page |  |  |
| `remote-login` | 1038 |  | chief-of-staff | 1 / 1 / 1 | 1 / 1 / 1 | 0 | chief-of-staff 1, griller 1 |  | card | D18 |  |
| `release-stale` | 991 |  | foreman, chief-of-staff | 1 / 1 / 1 | 1 / 1 / 1 | 0 | foreman 2 |  | page |  |  |
| `direct-mode-epoch` | 979 |  | chief-of-staff | 1 / 1 / 1 | 0 | 1 / 1 / 1 | chief-of-staff 2 |  | page |  |  |
| `stack-ends` | 770 |  | foreman, chief-of-staff | 1 / 1 / 1 | 0 | 1 / 1 / 1 | foreman 2 |  | page |  |  |
| `direct-mode` | 7347 |  | chief-of-staff | 0 | 1 / 1 / 1 | 0 | chief-of-staff 1 |  | card, page | C6 C7 P13/B5/C5 |  |
| `demo` | 6788 |  | chief-of-staff | 0 | 0 | 1 / 1 / 1 | chief-of-staff 1 | 1 | card, page | C21 (test_card_homes) |  |
| `issues` | 5550 |  | chief-of-staff, issue-griller | 0 | 1 / 1 / 1 | 0 | chief-of-staff 1 | 5 | CLI, card, host row, page |  | 2026-12-10 |
| `status-notes` | 2785 |  | chief-of-staff | 1 / 1 / 1 | 0 | 0 | chief-of-staff 1 | 2 | card |  |  |
| `stack-drop` | 2409 |  | foreman, chief-of-staff | 0 | 0 | 1 / 1 / 1 | foreman 1 |  | page |  |  |
| `refused-push-route` | 2376 |  | foreman, chief-of-staff | 0 | 0 | 1 / 1 / 1 | foreman 1 |  | page | N8 |  |
| `refusals-to-say` | 2324 |  | chief-of-staff | 1 / 1 / 1 | 0 | 0 | chief-of-staff 1 | 1 | card, page |  |  |
| `release-chief-auto` | 2250 |  | chief-of-staff | 0 | 1 / 1 / 1 | 0 | chief-of-staff 1 |  | page | P5/A5/D5/D6 |  |
| `stack-final` | 2227 |  | foreman, chief-of-staff | 0 | 1 / 1 / 1 | 0 | chief-of-staff 1 | 2 | CLI, page |  | 2026-12-09 |
| `refused-push-chief` | 2028 |  | chief-of-staff | 0 | 0 | 1 / 1 / 1 | chief-of-staff 1 |  | card | A15/D13 (test_card_homes) |  |
| `batch-close-stopped` | 1977 |  | chief-of-staff | 1 / 1 / 1 | 0 | 0 | foreman 1 |  | page | C3 (test_card_homes) |  |
| `retro-route-chantier` | 1846 |  | chief-of-staff | 0 | 1 / 1 / 1 | 0 | chief-of-staff 1 |  | page | D9 P12/D10 (test_card_homes) |  |
| `park` | 1770 |  | foreman, chief-of-staff | 1 / 1 / 1 | 0 | 0 | foreman 1 |  | page |  |  |
| `cleanup` | 1550 |  | foreman, chief-of-staff | 1 / 1 / 1 | 0 | 0 | foreman 1 | 1 | page |  |  |
| `init-checks` | 1538 |  | chief-of-staff | 1 / 1 / 1 | 0 | 0 | griller 1 | 1 | card | C20 |  |
| `init-tools` | 1485 |  | chief-of-staff | 1 / 1 / 1 | 0 | 0 | griller 1 |  | page | C19 |  |
| `recovery` | 1462 |  | chief-of-staff | 1 / 1 / 1 | 0 | 0 | chief-of-staff 1 |  | card | D19 (test_card_homes) |  |
| `long-gate-waiver` | 1426 |  | foreman, chief-of-staff | 1 / 1 / 1 | 0 | 0 | chief-of-staff 1 |  | page | B14 P15/C8 |  |
| `watcher-board` | 1226 |  | chief-of-staff | 0 | 0 | 1 / 1 / 1 | chief-of-staff 1 |  | page | D20 (test_card_homes) |  |
| `refused-push-run` | 1173 |  | foreman, chief-of-staff | 0 | 0 | 1 / 1 / 1 | chief-of-staff 1 |  | page | N8 (test_card_homes) |  |
| `drop` | 1119 |  | foreman, chief-of-staff | 1 / 1 / 1 | 0 | 0 | foreman 1 |  | page | A13/B13 R2 |  |
| `lost-silent` | 1096 |  | foreman, chief-of-staff | 1 / 1 / 1 | 0 | 0 | foreman 1 |  | page | B6 |  |
| `reload` | 1053 |  | chief-of-staff, griller | 1 / 1 / 1 | 0 | 0 | chief-of-staff 1 |  | card, skill, page |  |  |
| `refused-answer` | 1004 |  | foreman, chief-of-staff | 0 | 0 | 1 / 1 / 1 | chief-of-staff 1 |  | page |  |  |
| `trouble-git` | 906 |  | 4 roles: cr-driver, pruning-driver, stack-driver, release-driver | 0 | 1 / 1 / 1 | 0 | cr-driver 1 |  | card | P3/A12 P4/A11 (test_card_homes) |  |
| `watcher-pull` | 887 |  | chief-of-staff | 0 | 0 | 1 / 1 / 1 | chief-of-staff 1 |  | page |  |  |
| `park-back` | 831 |  | foreman, chief-of-staff | 1 / 1 / 1 | 0 | 0 | foreman 1 |  | page |  |  |
| `merge-github` | 669 |  | foreman, chief-of-staff | 0 | 0 | 1 / 1 / 1 | chief-of-staff 1 |  | card, page | B10 |  |
| `retro-critic-write` | 607 |  | foreman, chief-of-staff | 1 / 1 / 1 | 0 | 0 | foreman 1 | 1 | page | B22 |  |
| `direct-mode-switch` | 5616 |  | chief-of-staff | 0 | 0 | 0 | - |  | page | C6 C7 P13/B5/C5 |  |
| `retake-notes` | 2590 |  | cr-driver, pruning-driver | 0 | 0 | 0 | - | 1 | page |  |  |
| `mode-switch` | 2353 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | page |  |  |
| `direct-mode-accept` | 2170 |  | chief-of-staff | 0 | 0 | 0 | - |  | page | N6 |  |
| `watcher-lines` | 2016 |  | chief-of-staff | 0 | 0 | 0 | - |  | nothing |  |  |
| `refused-rebase` | 1990 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | card, host row, page | B9 (test_card_homes) |  |
| `allow-rules-more` | 1825 |  | chief-of-staff | 0 | 0 | 0 | - |  | page | B17/C1 |  |
| `planning-sync` | 1627 |  | chief-of-staff, griller | 0 | 0 | 0 | - | 1 | card, page |  | 2026-12-16 |
| `lost-outside` | 1494 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | card, page | B7 B8 N10 |  |
| `conflict-check` | 1476 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | page |  |  |
| `grill-outside-pr` | 1437 |  | chief-of-staff, griller | 0 | 0 | 0 | - |  | page | C15 |  |
| `refused-push-chief-more` | 1418 |  | chief-of-staff | 0 | 0 | 0 | - |  | page | D14 (test_card_homes) |  |
| `lost-context` | 1337 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | page |  |  |
| `refused-rebase-chief` | 1256 |  | chief-of-staff | 0 | 0 | 0 | - |  | card | D14 |  |
| `griller-worktree` | 1246 |  | griller | 0 | 0 | 0 | - |  | card, page | C18 |  |
| `refused-push-gate` | 1192 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | page |  |  |
| `chain-conflict` | 1158 |  | chief-of-staff | 0 | 0 | 0 | - |  | card |  |  |
| `stack-deliver` | 1112 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | page |  |  |
| `qa-results` | 1004 |  | qa-driver | 0 | 0 | 0 | - | 1 | card |  |  |
| `handover` | 993 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | nothing |  |  |
| `refused-rebase-run` | 851 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | page | B9 |  |
| `forge-permissions-say` | 836 |  | chief-of-staff | 0 | 0 | 0 | - |  | page |  |  |
| `host-sessions` | 808 | 1441 | chief-of-staff | 0 | 0 | 0 | - |  | nothing |  |  |
| `planning-sync-off` | 448 |  | foreman, chief-of-staff | 0 | 0 | 0 | - |  | nothing |  | 2026-12-16 |
| `host-compact` | 333 | 1306 | foreman, chief-of-staff, griller | 0 | 0 | 0 | - |  | nothing |  |  |
| `host-allow-broad` | 194 | 1420 | chief-of-staff | 0 | 0 | 0 | - |  | host row |  |  |
| `host-allow-add` | 194 | 1360 | chief-of-staff | 0 | 0 | 0 | - |  | nothing |  |  |
| `host-allow-add-lines` | 194 | 1540 | chief-of-staff | 0 | 0 | 0 | - |  | page |  |  |
| `host-refused` | 194 | 1208 | foreman, chief-of-staff | 0 | 0 | 0 | - |  | host row |  |  |
| `host-remote` | 194 | 1445 | chief-of-staff | 0 | 0 | 0 | - |  | nothing |  |  |
| `host-subagent-signs` | 194 | 1327 | 6 roles: foreman, chief-of-staff, cr-driver, pruning-driver, stack-driver, release-driver | 0 | 0 | 0 | - |  | page |  |  |
| `host-auto-fix` | 194 | 1571 | foreman, chief-of-staff | 0 | 0 | 0 | - |  | nothing |  |  |
| `host-turn-end` | 194 | 1738 | foreman, chief-of-staff | 0 | 0 | 0 | - |  | card |  |  |
| `host-driver-silence` | 194 | 1310 | foreman, chief-of-staff | 0 | 0 | 0 | - |  | nothing |  |  |
