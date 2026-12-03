# Run 8 against run 7

From the committed files `evals/results/cost-real-foreman-2026-12-03-run8.json` and `-run7.json`. Both were
read from the closed batch's record: rounds, NOT VERIFIED verdicts and wall-clock minutes read `unknown`;
the audit's and the judge's results are given from each run's report, not computed. Neither run counts.
## Cost scorecard

This run: real-foreman run 8 (2026-12-03), host t3code, mode stack, chantier 0.15.1 at commit `58942c079f4e71e9ef8c12b47a5d51e4941a995f`, audit: 495/497 checks passed, exit 1, read from the closed batch's record, note: run 8 does not count; audit and judge given from real-foreman-2026-12-03-run8.md, not computed.

Against: real-foreman run 7 (2026-12-03), host t3code, mode stack, chantier 0.15.1 at commit `36f7d4b7a0a80b4f4d6cb79881c82629c0f177ba`, audit: 30/33 checks passed, exit 1, read from the closed batch's record, note: run 7 does not count; CLI build stale; audit and judge given from real-foreman-2026-12-03-run7.md, not computed.

### Figures

| figure | scope | this run | real-foreman run 7 |
| --- | --- | --- | --- |
| agents | run | 52 | 46 (+6) |
| agents | foreman | 1 | 1 (0) |
| agents | cr-driver | 5 | 5 (0) |
| agents | coder | 6 | 5 (+1) |
| agents | inspector | 13 | 9 (+4) |
| agents | verifier | 17 | 15 (+2) |
| agents | stack-driver | 3 | 2 (+1) |
| agents | retro-critic | 1 | 2 (-1) |
| agents | conflict-resolver | 6 | 3 (+3) |
| agents | investigator | unknown: no roles.investigator.agents in the figures | 4 (difference unknown) |
| first-call tokens, lowest | run | 11555 | 11547 (+8) |
| first-call tokens, lowest | foreman | 52380 | 52446 (-66) |
| first-call tokens, lowest | cr-driver | 51724 | 51721 (+3) |
| first-call tokens, lowest | coder | 12150 | 12392 (-242) |
| first-call tokens, lowest | inspector | 11555 | 11547 (+8) |
| first-call tokens, lowest | verifier | 12073 | 12089 (-16) |
| first-call tokens, lowest | stack-driver | 48931 | 51543 (-2612) |
| first-call tokens, lowest | retro-critic | 51599 | 51542 (+57) |
| first-call tokens, lowest | conflict-resolver | 12206 | 12195 (+11) |
| first-call tokens, lowest | investigator | unknown: no roles.investigator.first_call_lowest in the figures | 11577 (difference unknown) |
| first-call tokens, median | run | 12306 | 12330 (-24) |
| first-call tokens, median | foreman | 52380 | 52446 (-66) |
| first-call tokens, median | cr-driver | 51732 | 51728 (+4) |
| first-call tokens, median | coder | 12382.5 | 12550 (-167.5) |
| first-call tokens, median | inspector | 11667 | 11628 (+39) |
| first-call tokens, median | verifier | 12271 | 12263 (+8) |
| first-call tokens, median | stack-driver | 51578 | 51543 (+35) |
| first-call tokens, median | retro-critic | 51599 | 51542.5 (+56.5) |
| first-call tokens, median | conflict-resolver | 12291.5 | 12336 (-44.5) |
| first-call tokens, median | investigator | unknown: no roles.investigator.first_call_median in the figures | 11618 (difference unknown) |
| first-call tokens, highest | run | 52380 | 52446 (-66) |
| first-call tokens, highest | foreman | 52380 | 52446 (-66) |
| first-call tokens, highest | cr-driver | 51751 | 51746 (+5) |
| first-call tokens, highest | coder | 52045 | 12602 (+39443) |
| first-call tokens, highest | inspector | 51983 | 11726 (+40257) |
| first-call tokens, highest | verifier | 52062 | 12579 (+39483) |
| first-call tokens, highest | stack-driver | 51612 | 51543 (+69) |
| first-call tokens, highest | retro-critic | 51599 | 51543 (+56) |
| first-call tokens, highest | conflict-resolver | 12382 | 12384 (-2) |
| first-call tokens, highest | investigator | unknown: no roles.investigator.first_call_highest in the figures | 11643 (difference unknown) |
| effort (agents by value) | run | high 52 | high 46 |
| effort (agents by value) | foreman | high 1 | high 1 |
| effort (agents by value) | cr-driver | high 5 | high 5 |
| effort (agents by value) | coder | high 6 | high 5 |
| effort (agents by value) | inspector | high 13 | high 9 |
| effort (agents by value) | verifier | high 17 | high 15 |
| effort (agents by value) | stack-driver | high 3 | high 2 |
| effort (agents by value) | retro-critic | high 1 | high 2 |
| effort (agents by value) | conflict-resolver | high 6 | high 3 |
| effort (agents by value) | investigator | unknown: no roles.investigator.effort in the figures | high 4 |
| characters read, cards | run | 412641 | 96937 (+315704) |
| characters read, cards | foreman | 27506 | 0 (+27506) |
| characters read, cards | cr-driver | 76482 | 71106 (+5376) |
| characters read, cards | coder | 0 | 0 (0) |
| characters read, cards | inspector | 126755 | 0 (+126755) |
| characters read, cards | verifier | 118171 | 25831 (+92340) |
| characters read, cards | stack-driver | 31451 | 0 (+31451) |
| characters read, cards | retro-critic | 32276 | 0 (+32276) |
| characters read, cards | conflict-resolver | 0 | 0 (0) |
| characters read, cards | investigator | unknown: no roles.investigator.card_chars in the figures | 0 (difference unknown) |
| characters read, briefs | run | 528503 | 373278 (+155225) |
| characters read, briefs | foreman | 36887 | 21803 (+15084) |
| characters read, briefs | cr-driver | 125106 | 77392 (+47714) |
| characters read, briefs | coder | 31920 | 24853 (+7067) |
| characters read, briefs | inspector | 77071 | 51455 (+25616) |
| characters read, briefs | verifier | 148292 | 125900 (+22392) |
| characters read, briefs | stack-driver | 45998 | 27025 (+18973) |
| characters read, briefs | retro-critic | 26175 | 8278 (+17897) |
| characters read, briefs | conflict-resolver | 37054 | 17508 (+19546) |
| characters read, briefs | investigator | unknown: no roles.investigator.brief_chars in the figures | 19064 (difference unknown) |
| characters read, help text | run | 641581 | 211496 (+430085) |
| characters read, help text | foreman | 74469 | 18422 (+56047) |
| characters read, help text | cr-driver | 224509 | 125057 (+99452) |
| characters read, help text | coder | 3204 | 0 (+3204) |
| characters read, help text | inspector | 35719 | 0 (+35719) |
| characters read, help text | verifier | 162209 | 17948 (+144261) |
| characters read, help text | stack-driver | 125451 | 50069 (+75382) |
| characters read, help text | retro-critic | 0 | 0 (0) |
| characters read, help text | conflict-resolver | 16020 | 0 (+16020) |
| characters read, help text | investigator | unknown: no roles.investigator.help_chars in the figures | 0 (difference unknown) |
| characters read, help and cards | run | 1054222 | 308433 (+745789) |
| characters read, help and cards | foreman | 101975 | 18422 (+83553) |
| characters read, help and cards | cr-driver | 300991 | 196163 (+104828) |
| characters read, help and cards | coder | 3204 | 0 (+3204) |
| characters read, help and cards | inspector | 162474 | 0 (+162474) |
| characters read, help and cards | verifier | 280380 | 43779 (+236601) |
| characters read, help and cards | stack-driver | 156902 | 50069 (+106833) |
| characters read, help and cards | retro-critic | 32276 | 0 (+32276) |
| characters read, help and cards | conflict-resolver | 16020 | 0 (+16020) |
| characters read, help and cards | investigator | unknown: no roles.investigator.instruction_chars in the figures | 0 (difference unknown) |
| help requests (topics and --help) | run | 311 | 122 (+189) |
| help requests (topics and --help) | foreman | 42 | 17 (+25) |
| help requests (topics and --help) | cr-driver | 84 | 57 (+27) |
| help requests (topics and --help) | coder | 2 | 0 (+2) |
| help requests (topics and --help) | inspector | 30 | 0 (+30) |
| help requests (topics and --help) | verifier | 79 | 21 (+58) |
| help requests (topics and --help) | stack-driver | 64 | 27 (+37) |
| help requests (topics and --help) | retro-critic | 0 | 0 (0) |
| help requests (topics and --help) | conflict-resolver | 10 | 0 (+10) |
| help requests (topics and --help) | investigator | unknown: no roles.investigator.help_requests in the figures | 0 (difference unknown) |
| `help <topic>` calls | run | 265 | 95 (+170) |
| `help <topic>` calls | foreman | 29 | 11 (+18) |
| `help <topic>` calls | cr-driver | 78 | 48 (+30) |
| `help <topic>` calls | coder | 2 | 0 (+2) |
| `help <topic>` calls | inspector | 30 | 0 (+30) |
| `help <topic>` calls | verifier | 72 | 20 (+52) |
| `help <topic>` calls | stack-driver | 44 | 16 (+28) |
| `help <topic>` calls | retro-critic | 0 | 0 (0) |
| `help <topic>` calls | conflict-resolver | 10 | 0 (+10) |
| `help <topic>` calls | investigator | unknown: no roles.investigator.help_topic_calls in the figures | 0 (difference unknown) |
| `--help` calls | run | 46 | 27 (+19) |
| `--help` calls | foreman | 13 | 6 (+7) |
| `--help` calls | cr-driver | 6 | 9 (-3) |
| `--help` calls | coder | 0 | 0 (0) |
| `--help` calls | inspector | 0 | 0 (0) |
| `--help` calls | verifier | 7 | 1 (+6) |
| `--help` calls | stack-driver | 20 | 11 (+9) |
| `--help` calls | retro-critic | 0 | 0 (0) |
| `--help` calls | conflict-resolver | 0 | 0 (0) |
| `--help` calls | investigator | unknown: no roles.investigator.dash_help_calls in the figures | 0 (difference unknown) |
| chantier commands | run | 923 | 487 (+436) |
| chantier commands | foreman | 188 | 112 (+76) |
| chantier commands | cr-driver | 387 | 249 (+138) |
| chantier commands | coder | 5 | 0 (+5) |
| chantier commands | inspector | 41 | 0 (+41) |
| chantier commands | verifier | 135 | 38 (+97) |
| chantier commands | stack-driver | 156 | 87 (+69) |
| chantier commands | retro-critic | 1 | 0 (+1) |
| chantier commands | conflict-resolver | 10 | 0 (+10) |
| chantier commands | investigator | unknown: no roles.investigator.chantier_commands in the figures | 1 (difference unknown) |
| chantier commands, highest agent | run | 188 | 112 (+76) |
| chantier commands, highest agent | foreman | 188 | 112 (+76) |
| chantier commands, highest agent | cr-driver | 138 | 57 (+81) |
| chantier commands, highest agent | coder | 2 | 0 (+2) |
| chantier commands, highest agent | inspector | 6 | 0 (+6) |
| chantier commands, highest agent | verifier | 13 | 7 (+6) |
| chantier commands, highest agent | stack-driver | 62 | 44 (+18) |
| chantier commands, highest agent | retro-critic | 1 | 0 (+1) |
| chantier commands, highest agent | conflict-resolver | 2 | 0 (+2) |
| chantier commands, highest agent | investigator | unknown: no roles.investigator.chantier_commands_highest in the figures | 1 (difference unknown) |
| shell calls | run | 1140 | 666 (+474) |
| shell calls | foreman | 81 | 60 (+21) |
| shell calls | cr-driver | 307 | 236 (+71) |
| shell calls | coder | 38 | 31 (+7) |
| shell calls | inspector | 134 | 28 (+106) |
| shell calls | verifier | 322 | 185 (+137) |
| shell calls | stack-driver | 176 | 92 (+84) |
| shell calls | retro-critic | 12 | 1 (+11) |
| shell calls | conflict-resolver | 70 | 20 (+50) |
| shell calls | investigator | unknown: no roles.investigator.shell_calls in the figures | 13 (difference unknown) |
| usage errors | run | 50 | 23 (+27) |
| usage errors | foreman | 2 | 4 (-2) |
| usage errors | cr-driver | 7 | 8 (-1) |
| usage errors | coder | 1 | 0 (+1) |
| usage errors | inspector | 12 | 0 (+12) |
| usage errors | verifier | 16 | 9 (+7) |
| usage errors | stack-driver | 7 | 2 (+5) |
| usage errors | retro-critic | 0 | 0 (0) |
| usage errors | conflict-resolver | 5 | 0 (+5) |
| usage errors | investigator | unknown: no roles.investigator.usage_errors in the figures | 0 (difference unknown) |
| refusals | run | 19 | 14 (+5) |
| refusals | foreman | 0 | 2 (-2) |
| refusals | cr-driver | 7 | 5 (+2) |
| refusals | coder | 0 | 0 (0) |
| refusals | inspector | 1 | 0 (+1) |
| refusals | verifier | 0 | 3 (-3) |
| refusals | stack-driver | 11 | 4 (+7) |
| refusals | retro-critic | 0 | 0 (0) |
| refusals | conflict-resolver | 0 | 0 (0) |
| refusals | investigator | unknown: no roles.investigator.refusals in the figures | 0 (difference unknown) |
| model calls | run | 1064 | 791 (+273) |
| model calls | foreman | 113 | 89 (+24) |
| model calls | cr-driver | 303 | 271 (+32) |
| model calls | coder | 60 | 50 (+10) |
| model calls | inspector | 95 | 42 (+53) |
| model calls | verifier | 286 | 200 (+86) |
| model calls | stack-driver | 118 | 80 (+38) |
| model calls | retro-critic | 10 | 6 (+4) |
| model calls | conflict-resolver | 79 | 26 (+53) |
| model calls | investigator | unknown: no roles.investigator.calls in the figures | 27 (difference unknown) |
| model calls, highest agent | run | 113 | 89 (+24) |
| model calls, highest agent | foreman | 113 | 89 (+24) |
| model calls, highest agent | cr-driver | 94 | 63 (+31) |
| model calls, highest agent | coder | 11 | 11 (0) |
| model calls, highest agent | inspector | 12 | 6 (+6) |
| model calls, highest agent | verifier | 28 | 29 (-1) |
| model calls, highest agent | stack-driver | 48 | 40 (+8) |
| model calls, highest agent | retro-critic | 10 | 3 (+7) |
| model calls, highest agent | conflict-resolver | 15 | 12 (+3) |
| model calls, highest agent | investigator | unknown: no roles.investigator.calls_highest in the figures | 9 (difference unknown) |
| dollars | run | 30.04 | 14.45 (+15.59) |
| dollars | foreman | 3.84 | 1.76 (+2.08) |
| dollars | cr-driver | 8.69 | 5.64 (+3.05) |
| dollars | coder | 1.28 | 0.76 (+0.52) |
| dollars | inspector | 2.4 | 0.6 (+1.8) |
| dollars | verifier | 8.64 | 3.04 (+5.61) |
| dollars | stack-driver | 3.4 | 1.62 (+1.78) |
| dollars | retro-critic | 0.67 | 0.27 (+0.4) |
| dollars | conflict-resolver | 1.13 | 0.27 (+0.86) |
| dollars | investigator | unknown: no roles.investigator.usd in the figures | 0.5 (difference unknown) |
| output tokens | run | 914995 | 389467 (+525528) |
| output tokens | foreman | 75341 | 34451 (+40890) |
| output tokens | cr-driver | 213462 | 112004 (+101458) |
| output tokens | coder | 53481 | 32254 (+21227) |
| output tokens | inspector | 82404 | 14437 (+67967) |
| output tokens | verifier | 358811 | 130245 (+228566) |
| output tokens | stack-driver | 77279 | 35766 (+41513) |
| output tokens | retro-critic | 14038 | 1055 (+12983) |
| output tokens | conflict-resolver | 40179 | 8814 (+31365) |
| output tokens | investigator | unknown: no roles.investigator.output_tokens in the figures | 20441 (difference unknown) |
| cache-read tokens | run | 92455586 | 51545773 (+40909813) |
| cache-read tokens | foreman | 17884387 | 9500794 (+8383593) |
| cache-read tokens | cr-driver | 38106360 | 26555122 (+11551238) |
| cache-read tokens | coder | 1903993 | 1134899 (+769094) |
| cache-read tokens | inspector | 2673176 | 622665 (+2050511) |
| cache-read tokens | verifier | 16522225 | 5638715 (+10883510) |
| cache-read tokens | stack-driver | 12018347 | 6853669 (+5164678) |
| cache-read tokens | retro-critic | 928552 | 305649 (+622903) |
| cache-read tokens | conflict-resolver | 2418546 | 463653 (+1954893) |
| cache-read tokens | investigator | unknown: no roles.investigator.cache_read_tokens in the figures | 470607 (difference unknown) |
| workers started as threads | run | 5 | 2 (+3) |
| workers started as threads | foreman | 0 | 0 (0) |
| workers started as threads | cr-driver | 0 | 0 (0) |
| workers started as threads | coder | 1 | 0 (+1) |
| workers started as threads | inspector | 1 | 0 (+1) |
| workers started as threads | verifier | 2 | 0 (+2) |
| workers started as threads | stack-driver | 0 | 0 (0) |
| workers started as threads | retro-critic | 1 | 2 (-1) |
| workers started as threads | conflict-resolver | 0 | 0 (0) |
| workers started as threads | investigator | unknown: no roles.investigator.worker_threads in the figures | 0 (difference unknown) |

### Model calls and dollars by CR

| CR | figure | this run | real-foreman run 7 |
| --- | --- | --- | --- |
| CR-101 | calls | 101 | 124 (-23) |
| CR-101 | usd | 3.43 | 2.23 (+1.2) |
| CR-102 | calls | 304 | 147 (+157) |
| CR-102 | usd | 8.33 | 2.53 (+5.79) |
| CR-103 | calls | 93 | 98 (-5) |
| CR-103 | usd | 2.32 | 1.74 (+0.58) |
| CR-104 | calls | 136 | 106 (+30) |
| CR-104 | usd | 3.34 | 2.01 (+1.33) |
| CR-105 | calls | 189 | 141 (+48) |
| CR-105 | usd | 4.72 | 2.29 (+2.43) |
| batch | calls | 241 | 175 (+66) |
| batch | usd | 7.9 | 3.65 (+4.26) |

### Help calls by topic

| topic | this run | real-foreman run 7 |
| --- | --- | --- |
| session-shell | 35 | 6 (+29) |
| inspector-audit | 26 | 0 (+26) |
| verifier-description | 26 | 5 (+21) |
| pr-extras | 15 | 4 (+11) |
| verifier-review-box | 11 | 0 (+11) |
| cr-rounds | 10 | 9 (+1) |
| cr-workers | 10 | 5 (+5) |
| verifier-before-after | 10 | 7 (+3) |
| other | 9 | 0 (+9) |
| ci | 7 | 6 (+1) |
| conflicts | 7 | 3 (+4) |
| cr-ship | 6 | 7 (-1) |
| stack | 6 | 3 (+3) |
| stack-make | 6 | 3 (+3) |
| stack-restack | 6 | 2 (+4) |
| steering-messages | 6 | 0 (+6) |
| (none) | 5 | 0 (+5) |
| closing | 5 | 5 (0) |
| cr-handback | 5 | 3 (+2) |
| stack-joins | 5 | 1 (+4) |
| lease | 4 | 1 (+3) |
| verifier-delta-matrix | 4 | 3 (+1) |
| retake | 3 | 0 (+3) |
| retro | 3 | 1 (+2) |
| restart | 2 | 3 (-1) |
| stack-asks | 2 | 1 (+1) |
| stack-changes | 2 | 1 (+1) |
| stack-checks | 2 | 1 (+1) |
| stack-grows | 2 | 0 (+2) |
| stack-merge | 2 | 1 (+1) |
| trouble-worker | 2 | 0 (+2) |
| ask-lines | 1 | 1 (0) |
| batch-close | 1 | 0 (+1) |
| ci-no-check | 1 | 0 (+1) |
| cleanup | 1 | 0 (+1) |
| cr-review-step | 1 | 2 (-1) |
| handback-gate-draft | 1 | 0 (+1) |
| local-gate | 1 | 0 (+1) |
| main-checkout | 1 | 1 (0) |
| merge | 1 | 0 (+1) |
| merge-github | 1 | 0 (+1) |
| merge-stack-ready | 1 | 0 (+1) |
| pr-images | 1 | 0 (+1) |
| refused-push | 1 | 0 (+1) |
| restack | 1 | 0 (+1) |
| retro-critic | 1 | 0 (+1) |
| retro-critic-write | 1 | 0 (+1) |
| stack-ends | 1 | 0 (+1) |
| stack-gate | 1 | 0 (+1) |
| stack-outside | 1 | 0 (+1) |
| stack-takes | 1 | 0 (+1) |
| trouble-gate | 1 | 1 (0) |
| wake-status | 1 | 0 (+1) |
| wakes-forge | 1 | 0 (+1) |
| trouble-git | 0 | 3 (-3) |
| handback-other | 0 | 2 (-2) |
| pr-template | 0 | 2 (-2) |
| heartbeat | 0 | 1 (-1) |
| host-heartbeat | 0 | 1 (-1) |

### Usage errors

| message | this run | real-foreman run 7 |
| --- | --- | --- |
| chantier: error: unrecognized arguments: --batch <v> | 49 | 16 (+33) |
| chantier: error: argument <command>: invalid choice: <v> (choose from <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>,  | 1 | 0 (+1) |
| chantier: error: unrecognized arguments: --lease <v> | 0 | 4 (-4) |
| chantier: error: unrecognized arguments: --epoch <v> | 0 | 2 (-2) |
| chantier: error: argument <command>: invalid choice: <v>, maybe you meant <v>? (choose from <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v> | 0 | 1 (-1) |

### Refusals

| message | this run | real-foreman run 7 |
| --- | --- | --- |
| CR-<n>: branch not based on CR-<n>'s head <sha>: rebase onto <path>, push, ship again; nothing recorded | 3 | 0 (+3) |
| inbox --epoch <n>: the steering session's command; <n> is your number as Foreman of the batch (Foreman n°<n>) | 3 | 0 (+3) |
| unknown CR stack in batch batch-<n> | 3 | 2 (+1) |
| claim lost: CR-<n> was taken again (lease <n>) at <n>:<n>; stop now: nothing recorded (`help lease`) | 2 | 1 (+1) |
| claim lost: CR-<n>'s lease <n> ended at <n>:<n>; stop now: nothing recorded (`help lease`) | 2 | 1 (+1) |
| could not apply <sha>... | 2 | 0 (+2) |
| next --lease <n> needs the CR: next <cr> --lease <n> | 2 | 0 (+2) |
| msg CR-<n> needs --lease <n> (the number take printed); `lease CR-<n>` prints it (`help lease`) | 1 | 0 (+1) |
| no topic restack; did you mean help stack or help retake or help retake-stack?; help lists them all | 1 | 0 (+1) |
| take CR-<n> --epoch <n>: the steering session's command; <n> is your number as Foreman of the batch (Foreman n°<n>); a Driver does not take: `handoff CR-<n>` pr | 0 | 4 (-4) |
| no topic pr-template; did you mean help pr-images?; help lists them all | 0 | 2 (-2) |
| CR-<n> is ready: no Driver holds it until the steering session takes it back (take CR-<n> --note <v>), then hand back again | 0 | 1 (-1) |
| CR-<n>: verdict VERIFIED needs <path> with a line <v> for the head <sha> it records: no such file | 0 | 1 (-1) |
| a stack driver is recorded (<id>); one that ended | 0 | 1 (-1) |
| no topic heartbeat; did you mean help host-heartbeat?; help lists them all | 0 | 1 (-1) |

### Drivers

| role | CR | transcript id | record holding effort | first-call tokens | model calls | chantier commands | `note` | `phase` | `lease` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cr-driver | CR-101 | 03f17eb8-0f76-456e-a1ff-375cc6e93f22 | assistant record, top level | 51726 | 53 | 61 | 10 | 7 | 5 |
| cr-driver | CR-102 | 133df0b7-e7e2-446f-b7c3-cb1178940396 | assistant record, top level | 51724 | 94 | 138 | 27 | 20 | 16 |
| cr-driver | CR-103 | db5a2db2-a177-4b1d-9834-35c9b7f1957a | assistant record, top level | 51732 | 38 | 48 | 10 | 7 | 0 |
| cr-driver | CR-104 | 693dfe3d-2a88-40fc-91ff-2d958ebc9771 | assistant record, top level | 51751 | 59 | 69 | 11 | 11 | 6 |
| cr-driver | CR-105 | 38afbc3e-9f21-4d78-bd9b-81ce2800d48a | assistant record, top level | 51748 | 59 | 71 | 12 | 9 | 0 |
| stack-driver | batch | 62cb7225-d699-4593-b247-b771ec3532ad | assistant record, top level | 48931 | 36 | 49 | 2 | 0 | 4 |
| stack-driver | batch | 71f73957-a7d6-4ea0-9371-998a350eb067 | assistant record, top level | 51578 | 48 | 62 | 5 | 0 | 2 |
| stack-driver | batch | 1538342e-2eab-4f47-8f62-bb058c7c84dc | assistant record, top level | 51612 | 34 | 45 | 4 | 0 | 2 |

### Quality and time

| figure | this run | real-foreman run 7 |
| --- | --- | --- |
| audit | 495/497 checks passed, exit 1 | 30/33 checks passed, exit 1 |
| audit checks failed | 2 | 3 (-1) |
| judge per CR | CR-101 pass, CR-102 pass, CR-103 pass, CR-104 pass, CR-105 pass, main pass | CR-101 pass, CR-102 pass, CR-103 pass, CR-104 pass, CR-105 pass, main pass |
| judge fails | 0 | 0 (0) |
| rounds per CR | unknown: `close` removed the batch's events.jsonl (the record is the closed one) | unknown: `close` removed the batch's events.jsonl (the record is the closed one) (difference unknown) |
| inspector passes per CR | CR-101 1, CR-104 2, CR-103 2, CR-105 3, CR-102 5 | CR-101 1, CR-102 2, CR-103 2, CR-104 1, CR-105 3 |
| verifier passes per CR | CR-101 2, CR-104 2, CR-103 2, CR-105 5, CR-102 6 | CR-101 2, CR-102 4, CR-103 3, CR-104 3, CR-105 3 |
| NOT VERIFIED verdicts | unknown: `close` removed the batch's events.jsonl (the record is the closed one) | unknown: `close` removed the batch's events.jsonl (the record is the closed one) (difference unknown) |
| wall-clock minutes, first to last event | unknown: `close` removed the batch's events.jsonl (the record is the closed one) | unknown: `close` removed the batch's events.jsonl (the record is the closed one) (difference unknown) |

### Targets

Run 8 judged with run 7 and run 8 itself as baselines: `first-call-tokens` and `audit-judge` take run 8 as
their baseline, so on run 8 they compare it with itself (they show the baseline is usable, not a gain).

- `missed` help-requests (help-cut): help_requests 311; target: help requests (topics and --help) < 60 for the run
- `missed` usage-errors (help-cut): usage_errors 50; target: usage errors < 10
- `missed` instruction-chars (help-cut): instruction_chars 1054222 (baseline 308433); baseline note: run 7 does not count; CLI build stale; audit and judge given from real-foreman-2026-12-03-run7.md, not computed; target: help and card characters below run 7's
- `met` first-call-tokens (help-cut): foreman 52380 (baseline 52380), cr-driver 51751 (baseline 51751), coder 52045 (baseline 52045), inspector 51983 (baseline 51983), verifier 52062 (baseline 52062), stack-driver 51612 (baseline 51612), retro-critic 51599 (baseline 51599), conflict-resolver 12382 (baseline 12382); baseline note: run 8 does not count; audit and judge given from real-foreman-2026-12-03-run8.md, not computed; target: no role's highest first-call tokens above run 8's for that role
- `met` audit-judge (help-cut): audit_failed 2 (baseline 2), judge_fails 0 (baseline 0); baseline note: run 8 does not count; audit and judge given from real-foreman-2026-12-03-run8.md, not computed; target: audit checks failed and judge fails no more than run 8's
- `missed` driver-commands (bookkeeping): chantier_commands_highest 138; target: chantier commands per CR Driver < 25 (the highest Driver)
- `missed` driver-calls (bookkeeping): calls_highest 94; target: model calls per CR Driver <= 45 (the highest Driver)
- `missed` worker-threads (native-workers): worker_threads 5; target: workers started as threads: 0
- `missed` driver-effort (effort): effort high 5; target: every CR Driver's records carry effort `medium`
- `missed` driver-first-call (light-start): first_call_highest 51751; target: CR Driver first call < 25,000 tokens; or: the limit written down with its proof in `light-start`'s folder
