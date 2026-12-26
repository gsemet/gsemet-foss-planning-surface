## Cost scorecard

This run: real-foreman run 12 (2026-12-12), host t3code, mode stack, chantier 0.17.0 at commit `19bf97cf93779aca2a5636ee13000a748270f222`, audit: unknown: not given (the audit cannot run on a closed batch), read from the closed batch's record.

This eval does not show what a real CR costs: run 13 cost $2.19 per CR, batch-37 $8.82 as measured on 2026-12-24 while it was running. The eval has no long wait, a small `AGENTS.md` and no spec-writer.

### Figures

| figure | scope | this run |
| --- | --- | --- |
| agents | run | 54 |
| agents | foreman | 1 |
| agents | cr-driver | 6 |
| agents | stack-driver | 3 |
| agents | retro-critic | 1 |
| agents | coder | 7 |
| agents | inspector | 12 |
| agents | verifier | 21 |
| agents | conflict-resolver | 3 |
| first-call tokens, lowest | run | 10770 |
| first-call tokens, lowest | foreman | 52647 |
| first-call tokens, lowest | cr-driver | 48684 |
| first-call tokens, lowest | stack-driver | 48502 |
| first-call tokens, lowest | retro-critic | 10770 |
| first-call tokens, lowest | coder | 12030 |
| first-call tokens, lowest | inspector | 11450 |
| first-call tokens, lowest | verifier | 11984 |
| first-call tokens, lowest | conflict-resolver | 12172 |
| first-call tokens, median | run | 12138 |
| first-call tokens, median | foreman | 52647 |
| first-call tokens, median | cr-driver | 52254 |
| first-call tokens, median | stack-driver | 48564 |
| first-call tokens, median | retro-critic | 10770 |
| first-call tokens, median | coder | 12137 |
| first-call tokens, median | inspector | 11536.5 |
| first-call tokens, median | verifier | 12169 |
| first-call tokens, median | conflict-resolver | 12233 |
| first-call tokens, highest | run | 52647 |
| first-call tokens, highest | foreman | 52647 |
| first-call tokens, highest | cr-driver | 52259 |
| first-call tokens, highest | stack-driver | 52099 |
| first-call tokens, highest | retro-critic | 10770 |
| first-call tokens, highest | coder | 12242 |
| first-call tokens, highest | inspector | 11654 |
| first-call tokens, highest | verifier | 12422 |
| first-call tokens, highest | conflict-resolver | 12287 |
| effort (agents by value) | run | high 8, medium 46 |
| effort (agents by value) | foreman | medium 1 |
| effort (agents by value) | cr-driver | medium 6 |
| effort (agents by value) | stack-driver | medium 3 |
| effort (agents by value) | retro-critic | medium 1 |
| effort (agents by value) | coder | medium 7 |
| effort (agents by value) | inspector | high 2, medium 10 |
| effort (agents by value) | verifier | high 5, medium 16 |
| effort (agents by value) | conflict-resolver | high 1, medium 2 |
| characters read, cards | run | 0 |
| characters read, cards | foreman | 0 |
| characters read, cards | cr-driver | 0 |
| characters read, cards | stack-driver | 0 |
| characters read, cards | retro-critic | 0 |
| characters read, cards | coder | 0 |
| characters read, cards | inspector | 0 |
| characters read, cards | verifier | 0 |
| characters read, cards | conflict-resolver | 0 |
| characters read, briefs | run | 528205 |
| characters read, briefs | foreman | 21774 |
| characters read, briefs | cr-driver | 90046 |
| characters read, briefs | stack-driver | 34438 |
| characters read, briefs | retro-critic | 13695 |
| characters read, briefs | coder | 36033 |
| characters read, briefs | inspector | 86365 |
| characters read, briefs | verifier | 227588 |
| characters read, briefs | conflict-resolver | 18266 |
| characters read, help text | run | 256316 |
| characters read, help text | foreman | 23304 |
| characters read, help text | cr-driver | 142026 |
| characters read, help text | stack-driver | 63868 |
| characters read, help text | retro-critic | 19709 |
| characters read, help text | coder | 0 |
| characters read, help text | inspector | 3876 |
| characters read, help text | verifier | 3533 |
| characters read, help text | conflict-resolver | 0 |
| characters read, help and cards | run | 256316 |
| characters read, help and cards | foreman | 23304 |
| characters read, help and cards | cr-driver | 142026 |
| characters read, help and cards | stack-driver | 63868 |
| characters read, help and cards | retro-critic | 19709 |
| characters read, help and cards | coder | 0 |
| characters read, help and cards | inspector | 3876 |
| characters read, help and cards | verifier | 3533 |
| characters read, help and cards | conflict-resolver | 0 |
| characters read, briefs, help and cards, highest agent | run | 49575 |
| characters read, briefs, help and cards, highest agent | foreman | 45078 |
| characters read, briefs, help and cards, highest agent | cr-driver | 49575 |
| characters read, briefs, help and cards, highest agent | stack-driver | 42897 |
| characters read, briefs, help and cards, highest agent | retro-critic | 33404 |
| characters read, briefs, help and cards, highest agent | coder | 5172 |
| characters read, briefs, help and cards, highest agent | inspector | 8837 |
| characters read, briefs, help and cards, highest agent | verifier | 14641 |
| characters read, briefs, help and cards, highest agent | conflict-resolver | 6620 |
| help requests (topics and --help) | run | 55 |
| help requests (topics and --help) | foreman | 12 |
| help requests (topics and --help) | cr-driver | 23 |
| help requests (topics and --help) | stack-driver | 14 |
| help requests (topics and --help) | retro-critic | 2 |
| help requests (topics and --help) | coder | 0 |
| help requests (topics and --help) | inspector | 3 |
| help requests (topics and --help) | verifier | 1 |
| help requests (topics and --help) | conflict-resolver | 0 |
| `help <topic>` calls | run | 50 |
| `help <topic>` calls | foreman | 10 |
| `help <topic>` calls | cr-driver | 23 |
| `help <topic>` calls | stack-driver | 11 |
| `help <topic>` calls | retro-critic | 2 |
| `help <topic>` calls | coder | 0 |
| `help <topic>` calls | inspector | 3 |
| `help <topic>` calls | verifier | 1 |
| `help <topic>` calls | conflict-resolver | 0 |
| `--help` calls | run | 5 |
| `--help` calls | foreman | 2 |
| `--help` calls | cr-driver | 0 |
| `--help` calls | stack-driver | 3 |
| `--help` calls | retro-critic | 0 |
| `--help` calls | coder | 0 |
| `--help` calls | inspector | 0 |
| `--help` calls | verifier | 0 |
| `--help` calls | conflict-resolver | 0 |
| chantier commands | run | 489 |
| chantier commands | foreman | 118 |
| chantier commands | cr-driver | 218 |
| chantier commands | stack-driver | 97 |
| chantier commands | retro-critic | 2 |
| chantier commands | coder | 0 |
| chantier commands | inspector | 3 |
| chantier commands | verifier | 51 |
| chantier commands | conflict-resolver | 0 |
| chantier commands, highest agent | run | 118 |
| chantier commands, highest agent | foreman | 118 |
| chantier commands, highest agent | cr-driver | 55 |
| chantier commands, highest agent | stack-driver | 60 |
| chantier commands, highest agent | retro-critic | 2 |
| chantier commands, highest agent | coder | 0 |
| chantier commands, highest agent | inspector | 1 |
| chantier commands, highest agent | verifier | 5 |
| chantier commands, highest agent | conflict-resolver | 0 |
| shell calls | run | 606 |
| shell calls | foreman | 56 |
| shell calls | cr-driver | 165 |
| shell calls | stack-driver | 77 |
| shell calls | retro-critic | 9 |
| shell calls | coder | 22 |
| shell calls | inspector | 53 |
| shell calls | verifier | 202 |
| shell calls | conflict-resolver | 22 |
| usage errors | run | 10 |
| usage errors | foreman | 1 |
| usage errors | cr-driver | 7 |
| usage errors | stack-driver | 2 |
| usage errors | retro-critic | 0 |
| usage errors | coder | 0 |
| usage errors | inspector | 0 |
| usage errors | verifier | 0 |
| usage errors | conflict-resolver | 0 |
| refusals | run | 14 |
| refusals | foreman | 1 |
| refusals | cr-driver | 3 |
| refusals | stack-driver | 8 |
| refusals | retro-critic | 0 |
| refusals | coder | 0 |
| refusals | inspector | 0 |
| refusals | verifier | 2 |
| refusals | conflict-resolver | 0 |
| model calls | run | 771 |
| model calls | foreman | 89 |
| model calls | cr-driver | 210 |
| model calls | stack-driver | 90 |
| model calls | retro-critic | 8 |
| model calls | coder | 41 |
| model calls | inspector | 74 |
| model calls | verifier | 230 |
| model calls | conflict-resolver | 29 |
| model calls, highest agent | run | 89 |
| model calls, highest agent | foreman | 89 |
| model calls, highest agent | cr-driver | 62 |
| model calls, highest agent | stack-driver | 58 |
| model calls, highest agent | retro-critic | 8 |
| model calls, highest agent | coder | 7 |
| model calls, highest agent | inspector | 9 |
| model calls, highest agent | verifier | 20 |
| model calls, highest agent | conflict-resolver | 14 |
| dollars | run | 12.94 |
| dollars | foreman | 1.77 |
| dollars | cr-driver | 4.2 |
| dollars | stack-driver | 1.6 |
| dollars | retro-critic | 0.81 |
| dollars | coder | 0.55 |
| dollars | inspector | 0.73 |
| dollars | verifier | 3.01 |
| dollars | conflict-resolver | 0.26 |
| output tokens | run | 314751 |
| output tokens | foreman | 29123 |
| output tokens | cr-driver | 87111 |
| output tokens | stack-driver | 30872 |
| output tokens | retro-critic | 4193 |
| output tokens | coder | 21169 |
| output tokens | inspector | 18986 |
| output tokens | verifier | 113550 |
| output tokens | conflict-resolver | 9747 |
| cache-read tokens | run | 42434915 |
| cache-read tokens | foreman | 9896255 |
| cache-read tokens | cr-driver | 17661045 |
| cache-read tokens | stack-driver | 6576314 |
| cache-read tokens | retro-critic | 193501 |
| cache-read tokens | coder | 741685 |
| cache-read tokens | inspector | 1138742 |
| cache-read tokens | verifier | 5692094 |
| cache-read tokens | conflict-resolver | 535279 |
| workers started as threads | run | 0 |
| workers started as threads | foreman | 0 |
| workers started as threads | cr-driver | 0 |
| workers started as threads | stack-driver | 0 |
| workers started as threads | retro-critic | 0 |
| workers started as threads | coder | 0 |
| workers started as threads | inspector | 0 |
| workers started as threads | verifier | 0 |
| workers started as threads | conflict-resolver | 0 |

### Model calls and dollars by CR

| CR | figure | this run |
| --- | --- | --- |
| CR-101 | calls | 62 |
| CR-101 | usd | 1.05 |
| CR-102 | calls | 97 |
| CR-102 | usd | 1.49 |
| CR-103 | calls | 159 |
| CR-103 | usd | 2.31 |
| CR-104 | calls | 101 |
| CR-104 | usd | 1.67 |
| CR-105 | calls | 165 |
| CR-105 | usd | 2.23 |
| batch | calls | 187 |
| batch | usd | 4.18 |

### Help calls by topic

| topic | this run |
| --- | --- |
| pr-audit | 9 |
| ci | 7 |
| cr-path | 7 |
| pr-template | 6 |
| conflicts | 5 |
| stack-joins | 5 |
| stack-make | 4 |
| stack-restack | 3 |
| session-shell | 2 |
| ask-lines | 1 |
| lease | 1 |
| lost-restart | 1 |
| main-checkout | 1 |
| retake-stack | 1 |
| retro | 1 |
| stack | 1 |
| stack-asks | 1 |
| stack-changes | 1 |
| stack-checks | 1 |
| stack-hold | 1 |
| stack-merge | 1 |
| steering-messages | 1 |
| verifier-before-after | 1 |
| wakes-forge | 1 |
| worker-shell | 1 |

### Usage errors

| message | this run |
| --- | --- |
| chantier brief: error: argument --offered: expected one argument | 6 |
| chantier ship: error: the following arguments are required: pr | 2 |
| chantier phase: error: argument phase: invalid choice: <v> (choose from <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>, <v>) | 1 |
| chantier: error: unrecognized arguments: --record | 1 |

### Refusals

| message | this run |
| --- | --- |
| CR-<n>: <url> is on main and out of draft, but its head <sha> carries CR-<n> (<url> merging it would merge them too. First put the PR back to draft and ship aga | 2 |
| ship <cr> <pr link> | 2 |
| CR-<n>'s lease <n> ended: if it was yours, stop at once, nothing recorded; lease <n> is the stack's: `next CR-<n>` is CR-<n>'s Driver's; the stack's number goes | 1 |
| CR-<n>: <url> is on main and out of draft, but its head <sha> carries CR-<n> (<url> CR-<n> (<url> CR-<n> (<url> merging it would merge them too. First put the P | 1 |
| a stack driver is recorded (<id>); one that ended | 1 |
| failed to remove directory `\\?<path>`: Accès refusé. (os error <n>) | 1 |
| gate CR-<n>: CR-<n>'s lease <n> ended: if it was yours, stop at once, nothing recorded; if you are the stack driver, run `gate CR-<n> <name>…` with no --lease ( | 1 |
| gh api -X PATCH <path> -f base=<path>: gh: Validation Failed (HTTP <n>) (`forge-stack rebuild` replaces a stack) | 1 |
| inbox --epoch <n>: the steering session's command; <n> is your number as Foreman of the batch (Foreman n°<n>) | 1 |
| msg: text is at most <n> characters (got <n>): shorten it | 1 |
| ship CR-<n>: CR-<n>'s lease <n> ended: if it was yours, stop at once, nothing recorded; if you are the stack driver, run `ship CR-<n> <pr link>` with no --lease | 1 |
| unstacked #<n> | 1 |

### Drivers

| role | CR | transcript id | record holding effort | first-call tokens | model calls | chantier commands | text read | `note` | `phase` | `lease` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cr-driver | CR-101 | b36f6d52-a310-4948-9d91-bba96b40866d | assistant record, top level | 52251 | 28 | 32 | 37532 | 8 | 5 | 1 |
| cr-driver | CR-102 | d5fd798f-ea47-46c0-9612-b15be67cd301 | assistant record, top level | 52252 | 29 | 33 | 42925 | 8 | 4 | 0 |
| cr-driver | CR-103 | 33eecb72-ea25-4cab-a408-9f660dd3ece7 | assistant record, top level | 52259 | 40 | 49 | 41502 | 13 | 9 | 1 |
| cr-driver | CR-104 | 3d8022e1-a5fc-4165-992d-1710ba53bd5a | assistant record, top level | 52259 | 10 | 7 | 27741 | 0 | 0 | 0 |
| stack-driver | batch | cbfec717-9090-4554-b1ff-35f8e0d17c80 | assistant record, top level | 48502 | 58 | 60 | 42897 | 4 | 0 | 3 |
| cr-driver | CR-105 | 4cedd633-2c2c-4653-8f1d-da5e697def00 | assistant record, top level | 48684 | 62 | 55 | 49575 | 14 | 10 | 0 |
| cr-driver | CR-104 | 12d46a6e-f3ed-4930-bc94-5498475a6764 | assistant record, top level | 52256 | 41 | 42 | 32797 | 11 | 7 | 0 |
| stack-driver | batch | 9e5fab65-d78c-4126-a5fa-fa9ccf86165d | assistant record, top level | 52099 | 12 | 15 | 19018 | 0 | 0 | 0 |
| stack-driver | batch | 0299c486-3602-4296-ba4b-4c4dd8889b62 | assistant record, top level | 48564 | 20 | 22 | 36391 | 1 | 0 | 1 |

### Quality and time

| figure | this run |
| --- | --- |
| audit | unknown: not given (the audit cannot run on a closed batch) |
| audit checks failed | unknown: not given (the audit cannot run on a closed batch) |
| judge per CR | unknown: not given (the audit cannot run on a closed batch) |
| judge fails | unknown: not given (the audit cannot run on a closed batch) |
| rounds per CR | unknown: `close` removed the batch's events.jsonl (the record is the closed one) |
| inspector passes per CR | CR-101 1, CR-102 2, CR-105 4, CR-103 3, CR-104 2 |
| verifier passes per CR | CR-101 2, CR-102 4, CR-105 5, CR-103 7, CR-104 3 |
| NOT VERIFIED verdicts | unknown: `close` removed the batch's events.jsonl (the record is the closed one) |
| wall-clock minutes, first to last event | unknown: `close` removed the batch's events.jsonl (the record is the closed one) |

### Targets

- `met` help-requests (help-cut): help_requests 55; target: help requests (topics and --help) < 60 for the run
- `missed` usage-errors (help-cut): usage_errors 10; target: usage errors < 10
- `unknown` instruction-chars (help-cut): the baseline real-foreman run 7 is not given; target: help and card characters below run 7's
- `unknown` first-call-tokens (help-cut): the baseline real-foreman run 8 is not given; target: no role's highest first-call tokens above run 8's for that role
- `unknown` audit-judge (help-cut): the baseline real-foreman run 8 is not given; target: audit checks failed and judge fails no more than run 8's
- `missed` driver-calls (bookkeeping): calls_highest 62; target: model calls per CR Driver <= 45 (the highest Driver)
- `met` driver-text-read (targets): text_read_highest 49575; target: characters of briefs, help and cards read per CR Driver <= 52,321 (the highest agent), run 13's measure
- `missed` stack-driver-text-read (targets): text_read_highest 42897; target: characters of briefs, help and cards read by the stack driver <= 40,943 (the highest agent), run 13's measure
- `met` foreman-text-read (targets): text_read_highest 45078; target: characters of briefs, help and cards read by the Foreman <= 46,183 (the highest agent), run 13's measure
- `met` worker-threads (native-workers): worker_threads 0; target: workers started as threads: 0
- `met` driver-effort (effort): effort medium 6; target: every CR Driver's records carry effort `medium`
- `missed` worker-effort (effort): coder medium 7, inspector high 2, medium 10, verifier high 5, medium 16, conflict-resolver high 1, medium 2; target: every worker's records carry its host's default effort (Claude `medium`, T3 Code `high`)
- `missed` driver-first-call (light-start): first_call_highest 52259; target: CR Driver first call < 25,000 tokens; or: the limit written down with its proof in `light-start`'s folder

