## Cost scorecard

This run: real-foreman run 13 (2026-12-17), host t3code, mode stack, chantier 0.18.0 at commit `72eccda5b363715b910020cd86322eb0c4fea9dc`, audit: unknown: not given (the audit cannot run on a closed batch), read from the closed batch's record.

Against: real-foreman run 8 (2026-12-03), host t3code, mode stack, chantier 0.15.1 at commit `58942c079f4e71e9ef8c12b47a5d51e4941a995f`, audit: 495/497 checks passed, exit 1, read from the closed batch's record, note: run 8 does not count; audit and judge given from real-foreman-2026-12-03-run8.md, not computed.

This eval does not show what a real CR costs: run 13 cost $2.19 per CR, batch-37 $8.82 as measured on 2026-12-24 while it was running. The eval has no long wait, a small `AGENTS.md` and no spec-writer.

### Figures

| figure | scope | this run | real-foreman run 8 |
| --- | --- | --- | --- |
| agents | run | 44 | 52 (-8) |
| agents | foreman | 1 | 1 (0) |
| agents | cr-driver | 5 | 5 (0) |
| agents | stack-driver | 1 | 3 (-2) |
| agents | retro-critic | 1 | 1 (0) |
| agents | inspector | 10 | 13 (-3) |
| agents | verifier | 15 | 17 (-2) |
| agents | investigator | 2 | unknown: no roles.investigator.agents in the figures (difference unknown) |
| agents | coder | 5 | 6 (-1) |
| agents | conflict-resolver | 4 | 6 (-2) |
| first-call tokens, lowest | run | 11104 | 11555 (-451) |
| first-call tokens, lowest | foreman | 54249 | 52380 (+1869) |
| first-call tokens, lowest | cr-driver | 48354 | 51724 (-3370) |
| first-call tokens, lowest | stack-driver | 49816 | 48931 (+885) |
| first-call tokens, lowest | retro-critic | 11104 | 51599 (-40495) |
| first-call tokens, lowest | inspector | 11763 | 11555 (+208) |
| first-call tokens, lowest | verifier | 12265 | 12073 (+192) |
| first-call tokens, lowest | investigator | 11905 | unknown: no roles.investigator.first_call_lowest in the figures (difference unknown) |
| first-call tokens, lowest | coder | 12489 | 12150 (+339) |
| first-call tokens, lowest | conflict-resolver | 12528 | 12206 (+322) |
| first-call tokens, median | run | 12429.5 | 12306 (+123.5) |
| first-call tokens, median | foreman | 54249 | 52380 (+1869) |
| first-call tokens, median | cr-driver | 50009 | 51732 (-1723) |
| first-call tokens, median | stack-driver | 49816 | 51578 (-1762) |
| first-call tokens, median | retro-critic | 11104 | 51599 (-40495) |
| first-call tokens, median | inspector | 11838 | 11667 (+171) |
| first-call tokens, median | verifier | 12405 | 12271 (+134) |
| first-call tokens, median | investigator | 11909.5 | unknown: no roles.investigator.first_call_median in the figures (difference unknown) |
| first-call tokens, median | coder | 12555 | 12382.5 (+172.5) |
| first-call tokens, median | conflict-resolver | 12592 | 12291.5 (+300.5) |
| first-call tokens, highest | run | 54249 | 52380 (+1869) |
| first-call tokens, highest | foreman | 54249 | 52380 (+1869) |
| first-call tokens, highest | cr-driver | 53659 | 51751 (+1908) |
| first-call tokens, highest | stack-driver | 49816 | 51612 (-1796) |
| first-call tokens, highest | retro-critic | 11104 | 51599 (-40495) |
| first-call tokens, highest | inspector | 11955 | 51983 (-40028) |
| first-call tokens, highest | verifier | 12647 | 52062 (-39415) |
| first-call tokens, highest | investigator | 11914 | unknown: no roles.investigator.first_call_highest in the figures (difference unknown) |
| first-call tokens, highest | coder | 12699 | 52045 (-39346) |
| first-call tokens, highest | conflict-resolver | 12606 | 12382 (+224) |
| effort (agents by value) | run | high 26, medium 18 | high 52 |
| effort (agents by value) | foreman | medium 1 | high 1 |
| effort (agents by value) | cr-driver | medium 5 | high 5 |
| effort (agents by value) | stack-driver | medium 1 | high 3 |
| effort (agents by value) | retro-critic | medium 1 | high 1 |
| effort (agents by value) | inspector | high 8, medium 2 | high 13 |
| effort (agents by value) | verifier | high 10, medium 5 | high 17 |
| effort (agents by value) | investigator | high 1, medium 1 | unknown: no roles.investigator.effort in the figures (difference unknown) |
| effort (agents by value) | coder | high 3, medium 2 | high 6 |
| effort (agents by value) | conflict-resolver | high 4 | high 6 |
| characters read, cards | run | 0 | 412641 (-412641) |
| characters read, cards | foreman | 0 | 27506 (-27506) |
| characters read, cards | cr-driver | 0 | 76482 (-76482) |
| characters read, cards | stack-driver | 0 | 31451 (-31451) |
| characters read, cards | retro-critic | 0 | 32276 (-32276) |
| characters read, cards | inspector | 0 | 126755 (-126755) |
| characters read, cards | verifier | 0 | 118171 (-118171) |
| characters read, cards | investigator | 0 | unknown: no roles.investigator.card_chars in the figures (difference unknown) |
| characters read, cards | coder | 0 | 0 (0) |
| characters read, cards | conflict-resolver | 0 | 0 (0) |
| characters read, briefs | run | 433527 | 528503 (-94976) |
| characters read, briefs | foreman | 19309 | 36887 (-17578) |
| characters read, briefs | cr-driver | 87815 | 125106 (-37291) |
| characters read, briefs | stack-driver | 11406 | 45998 (-34592) |
| characters read, briefs | retro-critic | 12814 | 26175 (-13361) |
| characters read, briefs | inspector | 72617 | 77071 (-4454) |
| characters read, briefs | verifier | 170195 | 148292 (+21903) |
| characters read, briefs | investigator | 9986 | unknown: no roles.investigator.brief_chars in the figures (difference unknown) |
| characters read, briefs | coder | 26090 | 31920 (-5830) |
| characters read, briefs | conflict-resolver | 23295 | 37054 (-13759) |
| characters read, help text | run | 199377 | 641581 (-442204) |
| characters read, help text | foreman | 26874 | 74469 (-47595) |
| characters read, help text | cr-driver | 136842 | 224509 (-87667) |
| characters read, help text | stack-driver | 29537 | 125451 (-95914) |
| characters read, help text | retro-critic | 3013 | 0 (+3013) |
| characters read, help text | inspector | 0 | 35719 (-35719) |
| characters read, help text | verifier | 3111 | 162209 (-159098) |
| characters read, help text | investigator | 0 | unknown: no roles.investigator.help_chars in the figures (difference unknown) |
| characters read, help text | coder | 0 | 3204 (-3204) |
| characters read, help text | conflict-resolver | 0 | 16020 (-16020) |
| characters read, help and cards | run | 199377 | 1054222 (-854845) |
| characters read, help and cards | foreman | 26874 | 101975 (-75101) |
| characters read, help and cards | cr-driver | 136842 | 300991 (-164149) |
| characters read, help and cards | stack-driver | 29537 | 156902 (-127365) |
| characters read, help and cards | retro-critic | 3013 | 32276 (-29263) |
| characters read, help and cards | inspector | 0 | 162474 (-162474) |
| characters read, help and cards | verifier | 3111 | 280380 (-277269) |
| characters read, help and cards | investigator | 0 | unknown: no roles.investigator.instruction_chars in the figures (difference unknown) |
| characters read, help and cards | coder | 0 | 3204 (-3204) |
| characters read, help and cards | conflict-resolver | 0 | 16020 (-16020) |
| characters read, briefs, help and cards, highest agent | run | 52321 | unknown: no run.text_read_highest in the figures (difference unknown) |
| characters read, briefs, help and cards, highest agent | foreman | 46183 | unknown: no roles.foreman.text_read_highest in the figures (difference unknown) |
| characters read, briefs, help and cards, highest agent | cr-driver | 52321 | unknown: no roles.cr-driver.text_read_highest in the figures (difference unknown) |
| characters read, briefs, help and cards, highest agent | stack-driver | 40943 | unknown: no roles.stack-driver.text_read_highest in the figures (difference unknown) |
| characters read, briefs, help and cards, highest agent | retro-critic | 15827 | unknown: no roles.retro-critic.text_read_highest in the figures (difference unknown) |
| characters read, briefs, help and cards, highest agent | inspector | 8504 | unknown: no roles.inspector.text_read_highest in the figures (difference unknown) |
| characters read, briefs, help and cards, highest agent | verifier | 13533 | unknown: no roles.verifier.text_read_highest in the figures (difference unknown) |
| characters read, briefs, help and cards, highest agent | investigator | 5009 | unknown: no roles.investigator.text_read_highest in the figures (difference unknown) |
| characters read, briefs, help and cards, highest agent | coder | 5283 | unknown: no roles.coder.text_read_highest in the figures (difference unknown) |
| characters read, briefs, help and cards, highest agent | conflict-resolver | 5961 | unknown: no roles.conflict-resolver.text_read_highest in the figures (difference unknown) |
| help requests (topics and --help) | run | 49 | 311 (-262) |
| help requests (topics and --help) | foreman | 12 | 42 (-30) |
| help requests (topics and --help) | cr-driver | 25 | 84 (-59) |
| help requests (topics and --help) | stack-driver | 9 | 64 (-55) |
| help requests (topics and --help) | retro-critic | 1 | 0 (+1) |
| help requests (topics and --help) | inspector | 0 | 30 (-30) |
| help requests (topics and --help) | verifier | 2 | 79 (-77) |
| help requests (topics and --help) | investigator | 0 | unknown: no roles.investigator.help_requests in the figures (difference unknown) |
| help requests (topics and --help) | coder | 0 | 2 (-2) |
| help requests (topics and --help) | conflict-resolver | 0 | 10 (-10) |
| `help <topic>` calls | run | 45 | 265 (-220) |
| `help <topic>` calls | foreman | 10 | 29 (-19) |
| `help <topic>` calls | cr-driver | 25 | 78 (-53) |
| `help <topic>` calls | stack-driver | 7 | 44 (-37) |
| `help <topic>` calls | retro-critic | 1 | 0 (+1) |
| `help <topic>` calls | inspector | 0 | 30 (-30) |
| `help <topic>` calls | verifier | 2 | 72 (-70) |
| `help <topic>` calls | investigator | 0 | unknown: no roles.investigator.help_topic_calls in the figures (difference unknown) |
| `help <topic>` calls | coder | 0 | 2 (-2) |
| `help <topic>` calls | conflict-resolver | 0 | 10 (-10) |
| `--help` calls | run | 4 | 46 (-42) |
| `--help` calls | foreman | 2 | 13 (-11) |
| `--help` calls | cr-driver | 0 | 6 (-6) |
| `--help` calls | stack-driver | 2 | 20 (-18) |
| `--help` calls | retro-critic | 0 | 0 (0) |
| `--help` calls | inspector | 0 | 0 (0) |
| `--help` calls | verifier | 0 | 7 (-7) |
| `--help` calls | investigator | 0 | unknown: no roles.investigator.dash_help_calls in the figures (difference unknown) |
| `--help` calls | coder | 0 | 0 (0) |
| `--help` calls | conflict-resolver | 0 | 0 (0) |
| chantier commands | run | 386 | 923 (-537) |
| chantier commands | foreman | 88 | 188 (-100) |
| chantier commands | cr-driver | 205 | 387 (-182) |
| chantier commands | stack-driver | 57 | 156 (-99) |
| chantier commands | retro-critic | 1 | 1 (0) |
| chantier commands | inspector | 0 | 41 (-41) |
| chantier commands | verifier | 35 | 135 (-100) |
| chantier commands | investigator | 0 | unknown: no roles.investigator.chantier_commands in the figures (difference unknown) |
| chantier commands | coder | 0 | 5 (-5) |
| chantier commands | conflict-resolver | 0 | 10 (-10) |
| chantier commands, highest agent | run | 88 | 188 (-100) |
| chantier commands, highest agent | foreman | 88 | 188 (-100) |
| chantier commands, highest agent | cr-driver | 58 | 138 (-80) |
| chantier commands, highest agent | stack-driver | 57 | 62 (-5) |
| chantier commands, highest agent | retro-critic | 1 | 1 (0) |
| chantier commands, highest agent | inspector | 0 | 6 (-6) |
| chantier commands, highest agent | verifier | 4 | 13 (-9) |
| chantier commands, highest agent | investigator | 0 | unknown: no roles.investigator.chantier_commands_highest in the figures (difference unknown) |
| chantier commands, highest agent | coder | 0 | 2 (-2) |
| chantier commands, highest agent | conflict-resolver | 0 | 2 (-2) |
| shell calls | run | 481 | 1140 (-659) |
| shell calls | foreman | 43 | 81 (-38) |
| shell calls | cr-driver | 131 | 307 (-176) |
| shell calls | stack-driver | 44 | 176 (-132) |
| shell calls | retro-critic | 14 | 12 (+2) |
| shell calls | inspector | 37 | 134 (-97) |
| shell calls | verifier | 163 | 322 (-159) |
| shell calls | investigator | 2 | unknown: no roles.investigator.shell_calls in the figures (difference unknown) |
| shell calls | coder | 19 | 38 (-19) |
| shell calls | conflict-resolver | 28 | 70 (-42) |
| usage errors | run | 7 | 50 (-43) |
| usage errors | foreman | 1 | 2 (-1) |
| usage errors | cr-driver | 5 | 7 (-2) |
| usage errors | stack-driver | 1 | 7 (-6) |
| usage errors | retro-critic | 0 | 0 (0) |
| usage errors | inspector | 0 | 12 (-12) |
| usage errors | verifier | 0 | 16 (-16) |
| usage errors | investigator | 0 | unknown: no roles.investigator.usage_errors in the figures (difference unknown) |
| usage errors | coder | 0 | 1 (-1) |
| usage errors | conflict-resolver | 0 | 5 (-5) |
| refusals | run | 9 | 19 (-10) |
| refusals | foreman | 3 | 0 (+3) |
| refusals | cr-driver | 3 | 7 (-4) |
| refusals | stack-driver | 3 | 11 (-8) |
| refusals | retro-critic | 0 | 0 (0) |
| refusals | inspector | 0 | 1 (-1) |
| refusals | verifier | 0 | 0 (0) |
| refusals | investigator | 0 | unknown: no roles.investigator.refusals in the figures (difference unknown) |
| refusals | coder | 0 | 0 (0) |
| refusals | conflict-resolver | 0 | 0 (0) |
| model calls | run | 643 | 1064 (-421) |
| model calls | foreman | 67 | 113 (-46) |
| model calls | cr-driver | 173 | 303 (-130) |
| model calls | stack-driver | 62 | 118 (-56) |
| model calls | retro-critic | 9 | 10 (-1) |
| model calls | inspector | 50 | 95 (-45) |
| model calls | verifier | 184 | 286 (-102) |
| model calls | investigator | 14 | unknown: no roles.investigator.calls in the figures (difference unknown) |
| model calls | coder | 46 | 60 (-14) |
| model calls | conflict-resolver | 38 | 79 (-41) |
| model calls, highest agent | run | 67 | 113 (-46) |
| model calls, highest agent | foreman | 67 | 113 (-46) |
| model calls, highest agent | cr-driver | 51 | 94 (-43) |
| model calls, highest agent | stack-driver | 62 | 48 (+14) |
| model calls, highest agent | retro-critic | 9 | 10 (-1) |
| model calls, highest agent | inspector | 7 | 12 (-5) |
| model calls, highest agent | verifier | 26 | 28 (-2) |
| model calls, highest agent | investigator | 8 | unknown: no roles.investigator.calls_highest in the figures (difference unknown) |
| model calls, highest agent | coder | 11 | 11 (0) |
| model calls, highest agent | conflict-resolver | 14 | 15 (-1) |
| dollars | run | 10.96 | 30.04 (-19.08) |
| dollars | foreman | 1.38 | 3.84 (-2.46) |
| dollars | cr-driver | 3.39 | 8.69 (-5.3) |
| dollars | stack-driver | 1.05 | 3.4 (-2.34) |
| dollars | retro-critic | 0.74 | 0.67 (+0.08) |
| dollars | inspector | 0.66 | 2.4 (-1.74) |
| dollars | verifier | 2.48 | 8.64 (-6.16) |
| dollars | investigator | 0.23 | unknown: no roles.investigator.usd in the figures (difference unknown) |
| dollars | coder | 0.66 | 1.28 (-0.62) |
| dollars | conflict-resolver | 0.36 | 1.13 (-0.77) |
| output tokens | run | 285876 | 914995 (-629119) |
| output tokens | foreman | 25097 | 75341 (-50244) |
| output tokens | cr-driver | 71173 | 213462 (-142289) |
| output tokens | stack-driver | 21741 | 77279 (-55538) |
| output tokens | retro-critic | 5372 | 14038 (-8666) |
| output tokens | inspector | 17107 | 82404 (-65297) |
| output tokens | verifier | 96986 | 358811 (-261825) |
| output tokens | investigator | 8759 | unknown: no roles.investigator.output_tokens in the figures (difference unknown) |
| output tokens | coder | 27205 | 53481 (-26276) |
| output tokens | conflict-resolver | 12436 | 40179 (-27743) |
| cache-read tokens | run | 33963054 | 92455586 (-58492532) |
| cache-read tokens | foreman | 7153797 | 17884387 (-10730590) |
| cache-read tokens | cr-driver | 13615415 | 38106360 (-24490945) |
| cache-read tokens | stack-driver | 5124343 | 12018347 (-6894004) |
| cache-read tokens | retro-critic | 230100 | 928552 (-698452) |
| cache-read tokens | inspector | 830356 | 2673176 (-1842820) |
| cache-read tokens | verifier | 4965177 | 16522225 (-11557048) |
| cache-read tokens | investigator | 253542 | unknown: no roles.investigator.cache_read_tokens in the figures (difference unknown) |
| cache-read tokens | coder | 1025383 | 1903993 (-878610) |
| cache-read tokens | conflict-resolver | 764941 | 2418546 (-1653605) |
| workers started as threads | run | 0 | 5 (-5) |
| workers started as threads | foreman | 0 | 0 (0) |
| workers started as threads | cr-driver | 0 | 0 (0) |
| workers started as threads | stack-driver | 0 | 0 (0) |
| workers started as threads | retro-critic | 0 | 1 (-1) |
| workers started as threads | inspector | 0 | 1 (-1) |
| workers started as threads | verifier | 0 | 2 (-2) |
| workers started as threads | investigator | 0 | unknown: no roles.investigator.worker_threads in the figures (difference unknown) |
| workers started as threads | coder | 0 | 1 (-1) |
| workers started as threads | conflict-resolver | 0 | 0 (0) |

### Model calls and dollars by CR

| CR | figure | this run | real-foreman run 8 |
| --- | --- | --- | --- |
| CR-101 | calls | 117 | 101 (+16) |
| CR-101 | usd | 1.96 | 3.43 (-1.46) |
| CR-102 | calls | 101 | 304 (-203) |
| CR-102 | usd | 1.51 | 8.33 (-6.81) |
| CR-103 | calls | 73 | 93 (-20) |
| CR-103 | usd | 1.22 | 2.32 (-1.1) |
| CR-104 | calls | 117 | 136 (-19) |
| CR-104 | usd | 1.78 | 3.34 (-1.57) |
| CR-105 | calls | 97 | 189 (-92) |
| CR-105 | usd | 1.31 | 4.72 (-3.42) |
| batch | calls | 138 | 241 (-103) |
| batch | usd | 3.18 | 7.9 (-4.72) |

### Help calls by topic

| topic | this run | real-foreman run 8 |
| --- | --- | --- |
| pr-template | 7 | 0 (+7) |
| ci | 6 | 7 (-1) |
| cr-path | 5 | 0 (+5) |
| pr-audit | 4 | 0 (+4) |
| steering-messages | 3 | 6 (-3) |
| worker-shell | 3 | 0 (+3) |
| ask-lines | 2 | 1 (+1) |
| conflicts | 2 | 7 (-5) |
| retake-stack | 2 | 0 (+2) |
| session-shell | 2 | 35 (-33) |
| stack-restack | 2 | 6 (-4) |
| commits | 1 | 0 (+1) |
| host | 1 | 0 (+1) |
| main-checkout | 1 | 1 (0) |
| note | 1 | 0 (+1) |
| retro | 1 | 3 (-2) |
| stack | 1 | 6 (-5) |
| stack-asks | 1 | 2 (-1) |
| stack-changes | 1 | 2 (-1) |
| stack-checks | 1 | 2 (-1) |
| stack-end | 1 | 0 (+1) |
| stack-ends | 1 | 1 (0) |
| stack-gate | 1 | 1 (0) |
| stack-hold | 1 | 0 (+1) |
| stack-joins | 1 | 5 (-4) |
| stack-make | 1 | 6 (-5) |
| wakes-forge | 1 | 1 (0) |
| inspector-audit | 0 | 26 (-26) |
| verifier-description | 0 | 26 (-26) |
| pr-extras | 0 | 15 (-15) |
| verifier-review-box | 0 | 11 (-11) |
| cr-rounds | 0 | 10 (-10) |
| cr-workers | 0 | 10 (-10) |
| verifier-before-after | 0 | 10 (-10) |
| other | 0 | 9 (-9) |
| cr-ship | 0 | 6 (-6) |
| (none) | 0 | 5 (-5) |
| closing | 0 | 5 (-5) |
| cr-handback | 0 | 5 (-5) |
| lease | 0 | 4 (-4) |
| verifier-delta-matrix | 0 | 4 (-4) |
| retake | 0 | 3 (-3) |
| restart | 0 | 2 (-2) |
| stack-grows | 0 | 2 (-2) |
| stack-merge | 0 | 2 (-2) |
| trouble-worker | 0 | 2 (-2) |
| batch-close | 0 | 1 (-1) |
| ci-no-check | 0 | 1 (-1) |
| cleanup | 0 | 1 (-1) |
| cr-review-step | 0 | 1 (-1) |
| handback-gate-draft | 0 | 1 (-1) |
| local-gate | 0 | 1 (-1) |
| merge | 0 | 1 (-1) |
| merge-github | 0 | 1 (-1) |
| merge-stack-ready | 0 | 1 (-1) |
| pr-images | 0 | 1 (-1) |
| refused-push | 0 | 1 (-1) |
| restack | 0 | 1 (-1) |
| retro-critic | 0 | 1 (-1) |
| retro-critic-write | 0 | 1 (-1) |
| stack-outside | 0 | 1 (-1) |
| stack-takes | 0 | 1 (-1) |
| trouble-gate | 0 | 1 (-1) |
| wake-status | 0 | 1 (-1) |

### Usage errors

| message | this run | real-foreman run 8 |
| --- | --- | --- |
| chantier brief: error: argument --offered: expected one argument | 4 | 0 (+4) |
| chantier ship: error: the following arguments are required: pr | 1 | 0 (+1) |
| chantier: error: unrecognized arguments: --record | 1 | 0 (+1) |
| chantier: error: unrecognized arguments: <v>...  | 1 | 0 (+1) |
| chantier: error: unrecognized arguments: --batch <v> | 0 | 49 (-49) |
| chantier: error: argument <command>: invalid choice: <v> (choose from <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>,  | 0 | 1 (-1) |

### Refusals

| message | this run | real-foreman run 8 |
| --- | --- | --- |
| CR-<n>'s lease <n> ended: if it was yours, stop at once, nothing recorded; lease <n> is the stack's: `next CR-<n>` is CR-<n>'s Driver's; the stack's number goes | 1 | 0 (+1) |
| cannot pause batch-<n>: live -, queued -, not merged -, orders pending - (the Foreman ends each with `order done <O-k> --epoch <n>`), stack driver thread:delega | 1 | 0 (+1) |
| handback CR-<n> needs --lease <n> (the number take printed); `lease CR-<n>` prints it (`help lease`) | 1 | 0 (+1) |
| judge CR-<n> --record: no ask to record (in the stack); `asks <v>` records your own | 1 | 0 (+1) |
| no topic note; nothing printed; help lists them all | 1 | 0 (+1) |
| no topic stack-end (did you mean stack-ends or stack-record or stack-make?); nothing printed; help lists them all | 1 | 0 (+1) |
| refused: <path>'s Known gaps is not <v>: the hand-back text ends with gaps: <gap>; <gap> (each bullet's first sentence, in order) | 1 | 0 (+1) |
| ship <cr> <pr link> | 1 | 0 (+1) |
| stack <crs> needs --lease <n> (the number take printed); `lease stack` prints it; stack's lease <n> is live until <n>:<n>:<n>: the stack driver ships it; once t | 1 | 0 (+1) |
| CR-<n>: branch not based on CR-<n>'s head <sha>: rebase onto <path>, push, ship again; nothing recorded | 0 | 3 (-3) |
| inbox --epoch <n>: the steering session's command; <n> is your number as Foreman of the batch (Foreman n°<n>) | 0 | 3 (-3) |
| unknown CR stack in batch batch-<n> | 0 | 3 (-3) |
| claim lost: CR-<n> was taken again (lease <n>) at <n>:<n>; stop now: nothing recorded (`help lease`) | 0 | 2 (-2) |
| claim lost: CR-<n>'s lease <n> ended at <n>:<n>; stop now: nothing recorded (`help lease`) | 0 | 2 (-2) |
| could not apply <sha>... | 0 | 2 (-2) |
| next --lease <n> needs the CR: next <cr> --lease <n> | 0 | 2 (-2) |
| msg CR-<n> needs --lease <n> (the number take printed); `lease CR-<n>` prints it (`help lease`) | 0 | 1 (-1) |
| no topic restack; did you mean help stack or help retake or help retake-stack?; help lists them all | 0 | 1 (-1) |

### Drivers

| role | CR | transcript id | record holding effort | first-call tokens | model calls | chantier commands | text read | `note` | `phase` | `lease` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cr-driver | CR-101 | 88943675-29b6-41ca-b624-e1d8d5cb0f79 | assistant record, top level | 53654 | 31 | 35 | 41454 | 9 | 4 | 0 |
| cr-driver | CR-102 | 7d5d66b3-fafa-4759-a589-cbee6fe052d5 | assistant record, top level | 48354 | 23 | 33 | 36277 | 8 | 4 | 0 |
| cr-driver | CR-103 | f6dcdfe9-3814-4e9b-9640-048617b83831 | assistant record, top level | 53659 | 31 | 39 | 44525 | 9 | 6 | 0 |
| cr-driver | CR-104 | 29b17be9-939a-45b1-abce-2aaa31c3d3a1 | assistant record, top level | 50009 | 51 | 58 | 52321 | 14 | 8 | 0 |
| cr-driver | CR-105 | 0697c555-d154-44d5-bfc0-5b5b5a6e827d | assistant record, top level | 50005 | 37 | 40 | 50080 | 9 | 4 | 0 |
| stack-driver | batch | 459bbf8d-781d-4522-8c73-2eebd9d2f7e2 | assistant record, top level | 49816 | 62 | 57 | 40943 | 10 | 0 | 3 |

### Quality and time

| figure | this run | real-foreman run 8 |
| --- | --- | --- |
| audit | unknown: not given (the audit cannot run on a closed batch) | 495/497 checks passed, exit 1 |
| audit checks failed | unknown: not given (the audit cannot run on a closed batch) | 2 (difference unknown) |
| judge per CR | unknown: not given (the audit cannot run on a closed batch) | CR-101 pass, CR-102 pass, CR-103 pass, CR-104 pass, CR-105 pass, main pass |
| judge fails | unknown: not given (the audit cannot run on a closed batch) | 0 (difference unknown) |
| rounds per CR | unknown: `close` removed the batch's events.jsonl (the record is the closed one) | unknown: `close` removed the batch's events.jsonl (the record is the closed one) (difference unknown) |
| inspector passes per CR | CR-101 2, CR-102 2, CR-103 1, CR-104 3, CR-105 2 | CR-101 1, CR-104 2, CR-103 2, CR-105 3, CR-102 5 |
| verifier passes per CR | CR-101 4, CR-102 3, CR-103 3, CR-104 2, CR-105 3 | CR-101 2, CR-104 2, CR-103 2, CR-105 5, CR-102 6 |
| NOT VERIFIED verdicts | unknown: `close` removed the batch's events.jsonl (the record is the closed one) | unknown: `close` removed the batch's events.jsonl (the record is the closed one) (difference unknown) |
| wall-clock minutes, first to last event | unknown: `close` removed the batch's events.jsonl (the record is the closed one) | unknown: `close` removed the batch's events.jsonl (the record is the closed one) (difference unknown) |

### Targets

- `met` help-requests (help-cut): help_requests 49; target: help requests (topics and --help) < 60 for the run
- `met` usage-errors (help-cut): usage_errors 7; target: usage errors < 10
- `unknown` instruction-chars (help-cut): the baseline real-foreman run 7 is not given; target: help and card characters below run 7's
- `missed` first-call-tokens (help-cut): foreman 54249 (baseline 52380), cr-driver 53659 (baseline 51751), stack-driver 49816 (baseline 51612), retro-critic 11104 (baseline 51599), inspector 11955 (baseline 51983), verifier 12647 (baseline 52062), coder 12699 (baseline 52045), conflict-resolver 12606 (baseline 12382); not in the baseline, not compared: investigator; baseline note: run 8 does not count; audit and judge given from real-foreman-2026-12-03-run8.md, not computed; target: no role's highest first-call tokens above run 8's for that role
- `unknown` audit-judge (help-cut): audit_failed unknown: not given (the audit cannot run on a closed batch) (baseline 2), judge_fails unknown: not given (the audit cannot run on a closed batch) (baseline 0); baseline note: run 8 does not count; audit and judge given from real-foreman-2026-12-03-run8.md, not computed; target: audit checks failed and judge fails no more than run 8's
- `missed` driver-calls (bookkeeping): calls_highest 51; target: model calls per CR Driver <= 45 (the highest Driver)
- `met` driver-text-read (targets): text_read_highest 52321; target: characters of briefs, help and cards read per CR Driver <= 52,321 (the highest agent), run 13's measure
- `met` stack-driver-text-read (targets): text_read_highest 40943; target: characters of briefs, help and cards read by the stack driver <= 40,943 (the highest agent), run 13's measure
- `met` foreman-text-read (targets): text_read_highest 46183; target: characters of briefs, help and cards read by the Foreman <= 46,183 (the highest agent), run 13's measure
- `met` worker-threads (native-workers): worker_threads 0; target: workers started as threads: 0
- `met` driver-effort (effort): effort medium 5; target: every CR Driver's records carry effort `medium`
- `missed` worker-effort (effort): inspector high 8, medium 2, verifier high 10, medium 5, investigator high 1, medium 1, coder high 3, medium 2, conflict-resolver high 4; target: every worker's records carry its host's default effort (Claude `medium`, T3 Code `high`)
- `missed` driver-first-call (light-start): first_call_highest 53659; target: CR Driver first call < 25,000 tokens; or: the limit written down with its proof in `light-start`'s folder

