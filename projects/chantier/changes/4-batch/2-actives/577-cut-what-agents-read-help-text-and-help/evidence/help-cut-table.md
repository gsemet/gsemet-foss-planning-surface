# help-cut: what was cut, where it went (section E)

Round 1, measured in the worktree before any commit (base: CR-572's branch; the topic baseline is
58942c0). Sizes are bytes with LF line endings.

## The five topics' bytes

| Topic | File at 58942c0 | File now | Printed by `help <topic>` at 58942c0 | Printed now |
| --- | --- | --- | --- | --- |
| `session-shell` (Drivers, steering, Griller only now) | 2,778 | 2,677 | 3,190 | 2,919 |
| `worker-shell` (new: the ten worker and critic roles) | none | 869 | none | 1,105 |
| `inspector-audit` | 1,123 | 847 | 1,249 | 973 |
| `verifier-description` + `verifier-review-box` (merged into the first) | 1,319 + 461 | 1,375 | 1,434 + 570 | 1,509 |
| `pr-extras` (printed `pr-extras.md` and `pr-images.md`; now its own file only) | 1,896 + 1,882 | 1,427 | 3,964 | 1,621 |

A worker used to fetch `session-shell` (3,190 printed bytes); it now fetches `worker-shell` (1,105)
only for a wait, a background task or a file it overwrites. Its every-call rules are on one card
line. A verifier's description pass used to take two requests (2,004 bytes); now it takes one
(1,509). A verifier's look at an image goes to `pr-images` and no longer prints `pr-extras.md`.

The guard in `tests/test_help_topics.py` (`TOPIC_BYTES`) holds every topic's printed size at this
head (`help <topic> --host claude`). Each of these five is below its 58942c0 figure (`CUT_FROM`).

## Each line cut from a topic, and where it went

| Topic | Line (at 58942c0) | Where it went |
| --- | --- | --- |
| session-shell | title and intro "a Driver, a steering session, a worker, a Griller and a specification or retro agent" | narrowed to Drivers, steering and the Griller; the workers' text is `worker-shell` and their cards |
| session-shell | "A worker runs no `sleep` and no background task." | moved to `worker-shell` (its first bullet); a Driver's own wait rules stay in `session-shell` |
| session-shell | `$CHANTIER` whole, no shell variable; one command per call; no `cd` into a CR folder (for workers) | card: each worker's `Shell:` line (`coder`, `conflict-resolver`, `debugger`, `demo-explorer`, `investigator`, `inspector`, `verifier`, `spec-writer`, `spec-critic`, `retro-critic`, `review-step`) |
| session-shell | floor-4 stop, read before you overwrite, BOM, raw log, English, spec files written with Write (for workers) | `worker-shell` (shorter wording; a worker reads no forge-text, user-step, `CHANTIER_ROOT`, steering `cd` or merge `pending` line) |
| session-shell | forge texts, the user's step, `CHANTIER_ROOT`, the steering `cd` rule, the merge `pending` wait | kept in `session-shell`, now read only by Drivers, steering and the Griller |
| inspector-audit | "The pr-body, a host and default matrix, and a move's carry." (intro) | removed: the bullets name the same three things |
| inspector-audit | the three bullets (pr-body audit, matrix, carry) | kept, shorter wording; no check lost (the pr-body audit with its template, rules and `02-answers.md`, `blocking` and its `pr-body.md: <section>:` form, the matrix cell test and the hand-built record, the carry's `range-diff` and resolved-conflict diff) |
| inspector-audit | "Say in `minor` what you carried unchanged." | removed: `inspector.md` already says it |
| inspector-audit | moving the topic into `inspector.md` (help-cut-Q7) | not done: about 650 bytes in the card would take the inspector's brief past its figure (4,529 of 4,600 before this CR). The topic stays, 276 bytes shorter |
| verifier-description | "an image attached to it shows the username or the home folder (`help pr-extras`)" | "an image fails the look (`help pr-images`)": the look is `pr-images`, which covers the username and the home folder |
| verifier-description | "The Review box: `help verifier-review-box`." | removed: the Review box is now this topic's last `NOT VERIFIED` bullet |
| verifier-description | the other bullets | kept, shorter wording, same checks |
| verifier-review-box | the whole topic | merged into `verifier-description`'s last bullet: no Driver note of an approved pass at its SHA (`$CHANTIER log <cr>`, complete; the reviewed `head`, the round's `committed as <sha>`, the move's head, or `carried from`'s sha7); "it proves a review happened, not the code". Dropped: "`handoff` shows the last ten" (the bullet names `log`, complete). Topic and `topics.json` entry removed |
| pr-extras | "`take` or `handoff` printed `archive: in the PR at <path>`: before each `handback <cr> ready`, write the cleaned archive … `STATUS.md` as it stands; no `work/`, no log. Keep it current each round." | CLI line: a Driver's facts (`take`, `handoff`, a Driver's `brief`) print `archive rule: before each \`handback <cr> ready\`, commit at that path, with the change, …; no \`work/\`, no log; current each round; a prototype: \`help pr-extras\`` under `archive: in the PR at <path>` (`commands/facts.py`, `_archive_rule`). A worker's brief keeps only the fact line |
| pr-extras | "`ship` prints `archive missing from the PR at <path>` when off." | CLI line: `ship`'s off line now says what to do: `archive missing from the PR at <path>: commit it there (\`archive rule:\` of \`handoff <cr>\`); a project that ignores \`.agents/changes/\`: \`note\` it, no \`git add -f\`` (`commands/delivery.py`) |
| pr-extras | "`archive: not in the PR` means no archive in the worktree, no `.agents/changes/` path in the diff, no `delivery.md`." | CLI line: a Driver's facts print `archive rule: no archive in the worktree, no \`.agents/changes/\` path in the diff, no \`delivery.md\`` under `archive: not in the PR` |
| pr-extras | "The project ignores `.agents/changes/`: `note` it, hand back the PR as it is (no `git add -f`)." | kept in the topic (a rare case), and also said on `ship`'s `archive missing` line |
| pr-extras | prototype sizes, images pass the look, the taken-back `evidence:` image, an image found after a move, "A Driver never opens an image file" | kept (the rare cases; the last is A18's home in `docs/protective-rules.md`) |
| pr-extras | `topics/pr-images.md` printed with it | removed from `pr-extras`' readings: `pr-images` is its own topic, named by the Drivers' cards and now by the verifier's cards (`verifier.md`, `verifier-description.md`, `verifier-scratch.md`, `verifier-before-after.md`) |

## Brief figures (`tests/test_brief_bytes.py`, claude host)

Measured at this head. Lowered figures are the new measure rounded up to the next 100. None was
raised.

| Role | Before (measure / figure) | Now (measure / figure) |
| --- | --- | --- |
| cr-driver | 8,248 / 8,300 | 8,268 / 8,300 |
| release-driver | 7,630 / 7,700 | 7,650 / 7,700 |
| stack-driver | 7,813 / 7,900 | 7,825 / 7,900 |
| qa-driver | 3,424 / 3,500 | 3,362 / **3,400** |
| coder | 4,191 / 4,200 | 4,093 / **4,100** |
| conflict-resolver | 4,123 / 4,200 | 4,025 / **4,100** |
| debugger | 3,869 / 3,900 | 3,771 / **3,800** |
| inspector | 4,529 / 4,600 | 4,444 / **4,500** |
| investigator | 4,074 / 4,100 | 3,976 / **4,000** |
| verifier | 6,378 / 6,400 | 6,300 / **6,300** |
| spec-writer | 3,050 / 3,100 | 2,965 / **3,000** |
| spec-critic | 2,862 / 2,900 | 2,873 / 2,900 |
| board-griller | 2,861 / 2,900 | 2,843 / 2,900 |
| retro-critic | 2,847 / 2,900 | 2,858 / 2,900 |
| demo-explorer | 2,888 / 2,900 | 2,790 / **2,800** |
| chief-of-staff | 9,503 / 9,600 | 9,520 / 9,600 |
| griller | 5,638 / 5,700 | 5,655 / 5,700 |
| foreman | 6,969 / 7,000 | 6,994 / 7,000 |

The Drivers and steering briefs grew a few bytes but stay within their figures. Two things add
those bytes. First, the closing line now gives each role's runnable `next` form (`next <cr> --lease
<n>`, `next stack --lease <n>`, `next --epoch <n>`) and says that several topics go in one call.
Second, the full forms of `note`, `gate --first` and `next stack` were added (section D). A worker's
closing no longer names `next`, which it has no form to run. The two critics' briefs grew 11 bytes:
their old one-line pointer was shorter than the new `Shell:` line, which states the every-call
rules they used to fetch.

## Run 8's usage-error forms and their fates

| Form | Count | Fate at this head |
| --- | --- | --- |
| `help <topic> --batch <b>` | 78 | accepted and ignored (`declare/help.py`: `--batch`, "accepted and ignored: help reads no batch", and the epilog "also accepted: `--batch B`, ignored"); same output as `help <topic>`. Test: `test_help_accepts_and_ignores_batch_and_says_so` |
| `next stack --lease <n>` | 4 | accepted: it prints the stack as `stack` does (its order, each CR's row, the `context:` line) after the same lease check as a CR's form (`claim lost` on a stale lease). On a batch that is not a stack it refuses with `batch <b> is not a stack: next <cr> --lease <n> for a CR`. The card form is unchanged and the stack driver's `context:` pointer now names it too. Tests: `test_the_stack_drivers_card_form_of_next_runs_on_a_stack_batch`, `test_next_stack_on_a_batch_that_is_no_stack_prints_the_cr_form` |
| `next --lease <n>` without the CR | 2 | kept refusal, which prints `next <cr> --lease <n>`; the Drivers' brief closing now gives `$CHANTIER next <cr> --lease <n>`. Test: `test_a_kept_refusal_prints_the_form_to_run_and_no_epoch` |
| `inbox` without `--epoch` | 3 | kept refusal (`inbox --epoch <n>: the steering session's command …`), no current number printed; `foreman.md` already gives `inbox --epoch <n>`. Test: same |
| `msg steering …` without `--lease` | 1 | kept refusal, which prints `needs --lease <n> (the number take printed)`; the `steering-messages` topic gives the full form with `--cr <unit> --lease <n>`. Test: same |
| `help <name>` of no topic | 5 | kept refusal with its near match, now exit 2. Every unknown name of a call is named, and nothing is printed; `help topics` runs as `help`. Tests: `test_one_unknown_topic_refuses_the_whole_call_naming_each`, `test_help_topics_lists_them_as_help_does` |
| `claim --help` | 1 | kept refusal (argparse's invalid choice). Test: `test_claim_help_stays_refused` |

## `--help` calls asked twice or more: the line that now gives the full form

| Command (run 8 count) | Line |
| --- | --- |
| `verdict` (4) | `verifier.md` already gives `$CHANTIER verdict <cr> VERIFIED` / `"NOT VERIFIED"`; the inspector and review step's "verdict" is their reply's field, not a command |
| `inbox` (4) | `foreman.md`: `inbox --epoch <n>` (already) |
| `handoff` (3) | `verifier.md`: `$CHANTIER handoff <cr>` (was a bare `handoff`) |
| `gate` (3) | `verifier.md`: `$CHANTIER gate <cr> <name>` (already); the Drivers' `next:` lines: `gate <cr> <gate> --lease <n>`; `foreman.md`: `gate <cr> --first --epoch <n>` (was a bare `gate --first`) |
| `next` (3) | brief closing per role: `next <cr> --lease <n>`, `next stack --lease <n>`, `next --epoch <n>`, `next` |
| `ship` (3) | the Drivers' `next:` lines: `ship <cr> <pr link> --lease <n>` (already) |
| `stack` (3) | `stack-driver.md`: `$CHANTIER next stack --lease <n>` for the `context:` line (was `$CHANTIER stack`) |
| `forge-stack` (3) | `stack-driver.md`: `$CHANTIER forge-stack show` (already) |
| `msg` (3) | `steering-messages` topic: `$CHANTIER msg steering anomaly\|blocked\|note "<text>" --cr <unit> --lease <n>`; `stack-driver.md`: `--cr stack --lease <n>` (already) |
| `foreman` (2) | `foreman.md`: `$CHANTIER foreman set <session id> --epoch <n>`, `foreman transcript … --epoch <n>` (already) |
| `note` (2) | `cr-driver.md`, `release-driver.md`: `$CHANTIER note <cr> "<state>" --lease <n>` (was a bare `note`) |

## PR choices the specification asks to explain

- `next stack --lease <n>`: accepted, rather than changing the card to another form. It prints
  what `stack` prints, since no separate "next step" of the stack unit exists in the CLI, and it
  checks the stack lease as `next <cr> --lease <n>` checks a CR's.
- `inspector-audit` stays a topic, shorter (see its row).
- `session-shell` is split in two: `session-shell` for Drivers, steering and the Griller, and
  `worker-shell` for the ten worker and critic roles. Each worker card carries a `Shell:` line with
  its every-call rules.
- The archive rule is printed only in a Driver's facts (`cr_facts`), on its own `archive rule:`
  line under the unchanged `archive: …` fact. A worker's brief does not grow, and the parsers that
  read `archive: in the PR at <path>` (tests, scenario) are untouched.
- Exit code of an unknown topic: exit 2, as the specification says twice (section D and
  Evidence). The specification calls that code `EXIT_USAGE`, but that constant is exit 1 in
  `core/errors.py`. The constant whose value is 2 is `EXIT_PRECONDITION`, and it is used for this
  refusal only. `help <topic> --for <role>` and an unknown role still exit 1 (`EXIT_USAGE`).
