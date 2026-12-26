## Cost scorecard

This run: real-foreman run 13 (2026-12-17), host t3code, mode stack, chantier 0.18.0 at commit `72eccda5b363715b910020cd86322eb0c4fea9dc`, audit: unknown: not given (the audit cannot run on a closed batch), read from the closed batch's record.

This eval does not show what a real CR costs: run 13 cost $2.19 per CR, batch-37 $8.82 as measured on 2026-12-24 while it was running. The eval has no long wait, a small `AGENTS.md` and no spec-writer.

### Figures

| figure | scope | this run |
| --- | --- | --- |
| agents | run | 44 |
| agents | foreman | 1 |
| agents | cr-driver | 5 |
| agents | stack-driver | 1 |
| agents | retro-critic | 1 |
| agents | inspector | 10 |
| agents | verifier | 15 |
| agents | investigator | 2 |
| agents | coder | 5 |
| agents | conflict-resolver | 4 |
| first-call tokens, lowest | run | 11104 |
| first-call tokens, lowest | foreman | 54249 |
| first-call tokens, lowest | cr-driver | 48354 |
| first-call tokens, lowest | stack-driver | 49816 |
| first-call tokens, lowest | retro-critic | 11104 |
| first-call tokens, lowest | inspector | 11763 |
| first-call tokens, lowest | verifier | 12265 |
| first-call tokens, lowest | investigator | 11905 |
| first-call tokens, lowest | coder | 12489 |
| first-call tokens, lowest | conflict-resolver | 12528 |
| first-call tokens, median | run | 12429.5 |
| first-call tokens, median | foreman | 54249 |
| first-call tokens, median | cr-driver | 50009 |
| first-call tokens, median | stack-driver | 49816 |
| first-call tokens, median | retro-critic | 11104 |
| first-call tokens, median | inspector | 11838 |
| first-call tokens, median | verifier | 12405 |
| first-call tokens, median | investigator | 11909.5 |
| first-call tokens, median | coder | 12555 |
| first-call tokens, median | conflict-resolver | 12592 |
| first-call tokens, highest | run | 54249 |
| first-call tokens, highest | foreman | 54249 |
| first-call tokens, highest | cr-driver | 53659 |
| first-call tokens, highest | stack-driver | 49816 |
| first-call tokens, highest | retro-critic | 11104 |
| first-call tokens, highest | inspector | 11955 |
| first-call tokens, highest | verifier | 12647 |
| first-call tokens, highest | investigator | 11914 |
| first-call tokens, highest | coder | 12699 |
| first-call tokens, highest | conflict-resolver | 12606 |
| effort (agents by value) | run | high 26, medium 18 |
| effort (agents by value) | foreman | medium 1 |
| effort (agents by value) | cr-driver | medium 5 |
| effort (agents by value) | stack-driver | medium 1 |
| effort (agents by value) | retro-critic | medium 1 |
| effort (agents by value) | inspector | high 8, medium 2 |
| effort (agents by value) | verifier | high 10, medium 5 |
| effort (agents by value) | investigator | high 1, medium 1 |
| effort (agents by value) | coder | high 3, medium 2 |
| effort (agents by value) | conflict-resolver | high 4 |
| characters read, cards | run | 0 |
| characters read, cards | foreman | 0 |
| characters read, cards | cr-driver | 0 |
| characters read, cards | stack-driver | 0 |
| characters read, cards | retro-critic | 0 |
| characters read, cards | inspector | 0 |
| characters read, cards | verifier | 0 |
| characters read, cards | investigator | 0 |
| characters read, cards | coder | 0 |
| characters read, cards | conflict-resolver | 0 |
| characters read, briefs | run | 433527 |
| characters read, briefs | foreman | 19309 |
| characters read, briefs | cr-driver | 87815 |
| characters read, briefs | stack-driver | 11406 |
| characters read, briefs | retro-critic | 12814 |
| characters read, briefs | inspector | 72617 |
| characters read, briefs | verifier | 170195 |
| characters read, briefs | investigator | 9986 |
| characters read, briefs | coder | 26090 |
| characters read, briefs | conflict-resolver | 23295 |
| characters read, help text | run | 199377 |
| characters read, help text | foreman | 26874 |
| characters read, help text | cr-driver | 136842 |
| characters read, help text | stack-driver | 29537 |
| characters read, help text | retro-critic | 3013 |
| characters read, help text | inspector | 0 |
| characters read, help text | verifier | 3111 |
| characters read, help text | investigator | 0 |
| characters read, help text | coder | 0 |
| characters read, help text | conflict-resolver | 0 |
| characters read, help and cards | run | 199377 |
| characters read, help and cards | foreman | 26874 |
| characters read, help and cards | cr-driver | 136842 |
| characters read, help and cards | stack-driver | 29537 |
| characters read, help and cards | retro-critic | 3013 |
| characters read, help and cards | inspector | 0 |
| characters read, help and cards | verifier | 3111 |
| characters read, help and cards | investigator | 0 |
| characters read, help and cards | coder | 0 |
| characters read, help and cards | conflict-resolver | 0 |
| characters read, briefs, help and cards, highest agent | run | 52321 |
| characters read, briefs, help and cards, highest agent | foreman | 46183 |
| characters read, briefs, help and cards, highest agent | cr-driver | 52321 |
| characters read, briefs, help and cards, highest agent | stack-driver | 40943 |
| characters read, briefs, help and cards, highest agent | retro-critic | 15827 |
| characters read, briefs, help and cards, highest agent | inspector | 8504 |
| characters read, briefs, help and cards, highest agent | verifier | 13533 |
| characters read, briefs, help and cards, highest agent | investigator | 5009 |
| characters read, briefs, help and cards, highest agent | coder | 5283 |
| characters read, briefs, help and cards, highest agent | conflict-resolver | 5961 |
| help requests (topics and --help) | run | 49 |
| help requests (topics and --help) | foreman | 12 |
| help requests (topics and --help) | cr-driver | 25 |
| help requests (topics and --help) | stack-driver | 9 |
| help requests (topics and --help) | retro-critic | 1 |
| help requests (topics and --help) | inspector | 0 |
| help requests (topics and --help) | verifier | 2 |
| help requests (topics and --help) | investigator | 0 |
| help requests (topics and --help) | coder | 0 |
| help requests (topics and --help) | conflict-resolver | 0 |
| `help <topic>` calls | run | 45 |
| `help <topic>` calls | foreman | 10 |
| `help <topic>` calls | cr-driver | 25 |
| `help <topic>` calls | stack-driver | 7 |
| `help <topic>` calls | retro-critic | 1 |
| `help <topic>` calls | inspector | 0 |
| `help <topic>` calls | verifier | 2 |
| `help <topic>` calls | investigator | 0 |
| `help <topic>` calls | coder | 0 |
| `help <topic>` calls | conflict-resolver | 0 |
| `--help` calls | run | 4 |
| `--help` calls | foreman | 2 |
| `--help` calls | cr-driver | 0 |
| `--help` calls | stack-driver | 2 |
| `--help` calls | retro-critic | 0 |
| `--help` calls | inspector | 0 |
| `--help` calls | verifier | 0 |
| `--help` calls | investigator | 0 |
| `--help` calls | coder | 0 |
| `--help` calls | conflict-resolver | 0 |
| chantier commands | run | 386 |
| chantier commands | foreman | 88 |
| chantier commands | cr-driver | 205 |
| chantier commands | stack-driver | 57 |
| chantier commands | retro-critic | 1 |
| chantier commands | inspector | 0 |
| chantier commands | verifier | 35 |
| chantier commands | investigator | 0 |
| chantier commands | coder | 0 |
| chantier commands | conflict-resolver | 0 |
| chantier commands, highest agent | run | 88 |
| chantier commands, highest agent | foreman | 88 |
| chantier commands, highest agent | cr-driver | 58 |
| chantier commands, highest agent | stack-driver | 57 |
| chantier commands, highest agent | retro-critic | 1 |
| chantier commands, highest agent | inspector | 0 |
| chantier commands, highest agent | verifier | 4 |
| chantier commands, highest agent | investigator | 0 |
| chantier commands, highest agent | coder | 0 |
| chantier commands, highest agent | conflict-resolver | 0 |
| shell calls | run | 481 |
| shell calls | foreman | 43 |
| shell calls | cr-driver | 131 |
| shell calls | stack-driver | 44 |
| shell calls | retro-critic | 14 |
| shell calls | inspector | 37 |
| shell calls | verifier | 163 |
| shell calls | investigator | 2 |
| shell calls | coder | 19 |
| shell calls | conflict-resolver | 28 |
| usage errors | run | 7 |
| usage errors | foreman | 1 |
| usage errors | cr-driver | 5 |
| usage errors | stack-driver | 1 |
| usage errors | retro-critic | 0 |
| usage errors | inspector | 0 |
| usage errors | verifier | 0 |
| usage errors | investigator | 0 |
| usage errors | coder | 0 |
| usage errors | conflict-resolver | 0 |
| refusals | run | 9 |
| refusals | foreman | 3 |
| refusals | cr-driver | 3 |
| refusals | stack-driver | 3 |
| refusals | retro-critic | 0 |
| refusals | inspector | 0 |
| refusals | verifier | 0 |
| refusals | investigator | 0 |
| refusals | coder | 0 |
| refusals | conflict-resolver | 0 |
| model calls | run | 643 |
| model calls | foreman | 67 |
| model calls | cr-driver | 173 |
| model calls | stack-driver | 62 |
| model calls | retro-critic | 9 |
| model calls | inspector | 50 |
| model calls | verifier | 184 |
| model calls | investigator | 14 |
| model calls | coder | 46 |
| model calls | conflict-resolver | 38 |
| model calls, highest agent | run | 67 |
| model calls, highest agent | foreman | 67 |
| model calls, highest agent | cr-driver | 51 |
| model calls, highest agent | stack-driver | 62 |
| model calls, highest agent | retro-critic | 9 |
| model calls, highest agent | inspector | 7 |
| model calls, highest agent | verifier | 26 |
| model calls, highest agent | investigator | 8 |
| model calls, highest agent | coder | 11 |
| model calls, highest agent | conflict-resolver | 14 |
| dollars | run | 10.96 |
| dollars | foreman | 1.38 |
| dollars | cr-driver | 3.39 |
| dollars | stack-driver | 1.05 |
| dollars | retro-critic | 0.74 |
| dollars | inspector | 0.66 |
| dollars | verifier | 2.48 |
| dollars | investigator | 0.23 |
| dollars | coder | 0.66 |
| dollars | conflict-resolver | 0.36 |
| output tokens | run | 285876 |
| output tokens | foreman | 25097 |
| output tokens | cr-driver | 71173 |
| output tokens | stack-driver | 21741 |
| output tokens | retro-critic | 5372 |
| output tokens | inspector | 17107 |
| output tokens | verifier | 96986 |
| output tokens | investigator | 8759 |
| output tokens | coder | 27205 |
| output tokens | conflict-resolver | 12436 |
| cache-read tokens | run | 33963054 |
| cache-read tokens | foreman | 7153797 |
| cache-read tokens | cr-driver | 13615415 |
| cache-read tokens | stack-driver | 5124343 |
| cache-read tokens | retro-critic | 230100 |
| cache-read tokens | inspector | 830356 |
| cache-read tokens | verifier | 4965177 |
| cache-read tokens | investigator | 253542 |
| cache-read tokens | coder | 1025383 |
| cache-read tokens | conflict-resolver | 764941 |
| workers started as threads | run | 0 |
| workers started as threads | foreman | 0 |
| workers started as threads | cr-driver | 0 |
| workers started as threads | stack-driver | 0 |
| workers started as threads | retro-critic | 0 |
| workers started as threads | inspector | 0 |
| workers started as threads | verifier | 0 |
| workers started as threads | investigator | 0 |
| workers started as threads | coder | 0 |
| workers started as threads | conflict-resolver | 0 |

### Model calls and dollars by CR

| CR | figure | this run |
| --- | --- | --- |
| CR-101 | calls | 117 |
| CR-101 | usd | 1.96 |
| CR-102 | calls | 101 |
| CR-102 | usd | 1.51 |
| CR-103 | calls | 73 |
| CR-103 | usd | 1.22 |
| CR-104 | calls | 117 |
| CR-104 | usd | 1.78 |
| CR-105 | calls | 97 |
| CR-105 | usd | 1.31 |
| batch | calls | 138 |
| batch | usd | 3.18 |

### Help calls by topic

| topic | this run |
| --- | --- |
| pr-template | 7 |
| ci | 6 |
| cr-path | 5 |
| pr-audit | 4 |
| steering-messages | 3 |
| worker-shell | 3 |
| ask-lines | 2 |
| conflicts | 2 |
| retake-stack | 2 |
| session-shell | 2 |
| stack-restack | 2 |
| commits | 1 |
| host | 1 |
| main-checkout | 1 |
| note | 1 |
| retro | 1 |
| stack | 1 |
| stack-asks | 1 |
| stack-changes | 1 |
| stack-checks | 1 |
| stack-end | 1 |
| stack-ends | 1 |
| stack-gate | 1 |
| stack-hold | 1 |
| stack-joins | 1 |
| stack-make | 1 |
| wakes-forge | 1 |

### Usage errors

| message | this run |
| --- | --- |
| chantier brief: error: argument --offered: expected one argument | 4 |
| chantier ship: error: the following arguments are required: pr | 1 |
| chantier: error: unrecognized arguments: --record | 1 |
| chantier: error: unrecognized arguments: <v>...  | 1 |

### Refusals

| message | this run |
| --- | --- |
| CR-<n>'s lease <n> ended: if it was yours, stop at once, nothing recorded; lease <n> is the stack's: `next CR-<n>` is CR-<n>'s Driver's; the stack's number goes | 1 |
| cannot pause batch-<n>: live -, queued -, not merged -, orders pending - (the Foreman ends each with `order done <O-k> --epoch <n>`), stack driver thread:delega | 1 |
| handback CR-<n> needs --lease <n> (the number take printed); `lease CR-<n>` prints it (`help lease`) | 1 |
| judge CR-<n> --record: no ask to record (in the stack); `asks <v>` records your own | 1 |
| no topic note; nothing printed; help lists them all | 1 |
| no topic stack-end (did you mean stack-ends or stack-record or stack-make?); nothing printed; help lists them all | 1 |
| refused: <path>'s Known gaps is not <v>: the hand-back text ends with gaps: <gap>; <gap> (each bullet's first sentence, in order) | 1 |
| ship <cr> <pr link> | 1 |
| stack <crs> needs --lease <n> (the number take printed); `lease stack` prints it; stack's lease <n> is live until <n>:<n>:<n>: the stack driver ships it; once t | 1 |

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

| figure | this run |
| --- | --- |
| audit | unknown: not given (the audit cannot run on a closed batch) |
| audit checks failed | unknown: not given (the audit cannot run on a closed batch) |
| judge per CR | unknown: not given (the audit cannot run on a closed batch) |
| judge fails | unknown: not given (the audit cannot run on a closed batch) |
| rounds per CR | unknown: `close` removed the batch's events.jsonl (the record is the closed one) |
| inspector passes per CR | CR-101 2, CR-102 2, CR-103 1, CR-104 3, CR-105 2 |
| verifier passes per CR | CR-101 4, CR-102 3, CR-103 3, CR-104 2, CR-105 3 |
| NOT VERIFIED verdicts | unknown: `close` removed the batch's events.jsonl (the record is the closed one) |
| wall-clock minutes, first to last event | unknown: `close` removed the batch's events.jsonl (the record is the closed one) |

### Targets

- `met` help-requests (help-cut): help_requests 49; target: help requests (topics and --help) < 60 for the run
- `met` usage-errors (help-cut): usage_errors 7; target: usage errors < 10
- `unknown` instruction-chars (help-cut): the baseline real-foreman run 7 is not given; target: help and card characters below run 7's
- `unknown` first-call-tokens (help-cut): the baseline real-foreman run 8 is not given; target: no role's highest first-call tokens above run 8's for that role
- `unknown` audit-judge (help-cut): the baseline real-foreman run 8 is not given; target: audit checks failed and judge fails no more than run 8's
- `missed` driver-calls (bookkeeping): calls_highest 51; target: model calls per CR Driver <= 45 (the highest Driver)
- `met` driver-text-read (targets): text_read_highest 52321; target: characters of briefs, help and cards read per CR Driver <= 52,321 (the highest agent), run 13's measure
- `met` stack-driver-text-read (targets): text_read_highest 40943; target: characters of briefs, help and cards read by the stack driver <= 40,943 (the highest agent), run 13's measure
- `met` foreman-text-read (targets): text_read_highest 46183; target: characters of briefs, help and cards read by the Foreman <= 46,183 (the highest agent), run 13's measure
- `met` worker-threads (native-workers): worker_threads 0; target: workers started as threads: 0
- `met` driver-effort (effort): effort medium 5; target: every CR Driver's records carry effort `medium`
- `missed` worker-effort (effort): inspector high 8, medium 2, verifier high 10, medium 5, investigator high 1, medium 1, coder high 3, medium 2, conflict-resolver high 4; target: every worker's records carry its host's default effort (Claude `medium`, T3 Code `high`)
- `missed` driver-first-call (light-start): first_call_highest 53659; target: CR Driver first call < 25,000 tokens; or: the limit written down with its proof in `light-start`'s folder

