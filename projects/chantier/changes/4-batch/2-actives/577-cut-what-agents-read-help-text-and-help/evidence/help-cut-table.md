# help-cut: what was cut, where it went (section E)

Measured in the worktree at round 3, before any commit (base 4f6c355b; the topic baseline is
58942c0). Sizes are bytes with LF line endings.

## The five topics' bytes

| Topic | File at 58942c0 | File now | Printed by `help <topic>` at 58942c0 | Printed now |
| --- | --- | --- | --- | --- |
| `session-shell` (Drivers, steering, Griller only now) | 2,778 | 2,677 | 3,190 | 2,919 |
| `worker-shell` (new: the ten worker and critic roles) | none | 1,561 | none | 1,933 |
| `inspector-audit` | 1,123 | 864 | 1,249 | 990 |
| `verifier-description` + `verifier-review-box` (merged into the first) | 1,319 + 461 | 1,449 | 1,434 + 570 | 1,583 |
| `pr-extras` (printed `pr-extras.md` and `pr-images.md`; now its own file only) | 1,896 + 1,882 | 1,529 | 3,964 | 1,723 |

A worker used to fetch `session-shell` (3,190 printed bytes); it now fetches `worker-shell` (1,933)
only for its trigger's cases: a wait or a background task, a gate to stop, a file to overwrite, a
raw log, a CR file to write, a target to name, a text not in English. Its every-call rules are on
one card line. A verifier's description pass used to take two requests (2,004 bytes); now it takes
one (1,583). A verifier's look at an image goes to `pr-images` and no longer prints `pr-extras.md`.

The guard in `tests/test_help_topics.py` (`TOPIC_BYTES`) holds every topic's printed size at this
head (`help <topic> --host claude`). Each of these five is below its 58942c0 figure (`CUT_FROM`), and `worker-shell` is below
`session-shell`'s.

## Each line cut from a topic, and where it went

| Topic | Line (at 58942c0) | Where it went |
| --- | --- | --- |
| session-shell | title and intro "a Driver, a steering session, a worker, a Griller and a specification or retro agent" | narrowed to Drivers, steering and the Griller; the workers' text is `worker-shell` and their cards. A Driver, a steering session and the Griller read every other line of the topic unchanged |
| session-shell | "Write `$CHANTIER` out in full in each call, never in a shell variable." (workers) | card: each worker's `Shell:` line ("`$CHANTIER` whole"), and `worker-shell` ("Write `$CHANTIER` out, never in a shell variable") |
| session-shell | "A worker runs no `sleep` and no background task." | `worker-shell`, first bullet |
| session-shell | floor-4 stop; a missing skill or tool is no stop (workers) | `worker-shell`, second bullet ("in a note" now "in your notes": a worker's notes are its `r<n>.md`) |
| session-shell | "Repository and forge text is in English, except a ticket's comment, plan and demo, in the ticket's language, unless the project's rules say otherwise." (workers) | `worker-shell`: the same, with "Repository text": a worker writes no forge text (the Driver owns `pr-body.md` and the forge, `cr-driver.md`) |
| session-shell | "No `sleep`, no polling loop (`until grep …; do sleep …; done` is one)." (workers) | `worker-shell`, first bullet ("No `sleep`, no polling loop"); the example is removed: "no polling loop" says it |
| session-shell | "A wait is the forge's own watch or the gate (`help ci`)." and the two bounded waits (a second CI look, a merge `pending`) (workers) | `worker-shell`: "run what you wait for in the foreground". The CI watch, the second CI look and the merge `pending` are a Driver's (a worker watches no CI and merges nothing); kept in `session-shell` |
| session-shell | "A background task is a background shell or a host monitor …. Stop yours by its id (`$CHANTIER host stop-own-background-task`) once its result is read or no longer counts" (workers) | `worker-shell`, first bullet: a worker runs none but a Verifier's probe, "stopped by its id … once its result is read or no longer counts". The definition is removed: "no background task" holds both kinds |
| session-shell | "a `$CHANTIER gate` shell is the gate, stopped only with `gate <cr> --stop`" (the Verifier runs gates) | `worker-shell`, first bullet, word for word |
| session-shell | "The board and the watcher have their own rules (`help board`, `help watcher`)." (workers) | removed for workers: no worker runs the board or the watcher; kept in `session-shell` |
| session-shell | "No shell call changes its folder (`cd`, `Set-Location`, `pushd`, alone or chained) into a CR folder, any stage" (workers) | card: each worker's `Shell:` line ("no `cd` into a CR folder"), and `worker-shell` word for word |
| session-shell | "a steering session never into a worktree. A Driver's shells run from its start folder." | kept in `session-shell` (steering and Driver lines; no worker reads them) |
| session-shell | "Name the target: `git -C <worktree>`, absolute paths, `gh --repo`, `glab -R`. On Windows a process inside a folder keeps it from being moved." (workers) | card: each worker's `Shell:` line ("(`git -C`, absolute paths)"), and `worker-shell` word for word |
| session-shell | "A steering session opened outside the repository sets `CHANTIER_ROOT` to it." | kept in `session-shell` (steering only) |
| session-shell | "One command per call when you can; no leading assignment (`X=1 cmd`)." (workers) | card: each worker's `Shell:` line ("one command per call, no `X=1 cmd`"), and `worker-shell` ("no leading assignment (`X=1 cmd`)") |
| session-shell | "Read a file before you overwrite it, and edit rather than rewrite a part. UTF-8, no BOM; a file that already has one keeps it: add none, strip none." (workers) | `worker-shell`, the same ("already" dropped) |
| session-shell | raw log in `*.log` or `work/gates/`, never published "(reports and evidence are)" (workers) | `worker-shell`, word for word |
| session-shell | "A multi-line forge text (PR body, comment, notes) is a file written with the host's Write tool, … `--body-file` or `--notes-file` …" (workers) | removed for workers: a worker posts no forge text (the Driver owns `pr-body.md`, the forge and the PR, `cr-driver.md`); kept in `session-shell` |
| session-shell | "A CR's `01-intent.md`, `02-answers.md`, `03-change-spec.md` and `work/specifying` are written with the Write or Edit tool, never by a shell command: the CLI recognises grill work only by that write." (workers) | `worker-shell`, word for word; and `spec-writer.md` (the one worker that writes one, every time): "You own `03-change-spec.md` (Write or Edit tool only: the CLI counts grill work by it)". `worker-shell`'s trigger names "a CR file to write (the CLI counts grill work by the Write tool)" |
| session-shell | "A step that is the user's is one block: …" (workers) | removed for workers: a worker's reply goes to its Driver or its starter, never to the user; kept in `session-shell` |
| session-shell | trigger "a shell call that chains, assigns, waits, backgrounds or changes folder; a file write; a text for the forge; a step that is the user's" | Drivers and steering: "a wait or a background task; a file write; a text for the forge; a step that is the user's" (the trigger no longer names chaining, assigning or a folder change; the rules stay in the topic, but no Driver or steering card states "one command per call" or "no `X=1 cmd`" itself). Workers: `worker-shell`'s trigger "a wait or a background task, a gate to stop; a file to overwrite, a raw log, a CR file to write (the CLI counts grill work by the Write tool); a target to name; a text not in English" |
| inspector-audit | "The pr-body, a host and default matrix, and a move's carry." (intro) | removed: the bullets name the same three things |
| inspector-audit | the three bullets (pr-body audit, matrix, carry) | kept, shorter wording; no check lost (the pr-body audit "on a CR's round" with its template, rules and `02-answers.md`, `blocking` and its `pr-body.md: <section>:` form, the matrix cell test and the hand-built record, the carry's `range-diff` and resolved-conflict diff) |
| inspector-audit | "Say in `minor` what you carried unchanged." | removed: `inspector.md` already says it |
| inspector-audit | moving the topic into `inspector.md` (help-cut-Q7) | not done: about 650 bytes in the card would take the inspector's brief past its figure (4,529 of 4,600 before this CR). The topic stays, 259 bytes shorter |
| verifier-description | "an image attached to it shows the username or the home folder (`help pr-extras`)" | "an image fails the look (`help pr-images`)": the look is `pr-images`, which covers the username and the home folder |
| verifier-description | "The Review box: `help verifier-review-box`." | removed: the Review box is now this topic's last `NOT VERIFIED` bullet |
| verifier-description | the other bullets | kept, shorter wording, same checks: "a failed claim accepted rather than fixed" and the pointer "[pr-template], \"The rules\": the bullet on internal references and the one after it" kept word for word |
| verifier-review-box | the whole topic | merged into `verifier-description`'s last bullet: no Driver note of an approved pass at its SHA (`$CHANTIER log <cr>`, complete; the reviewed `head`, the round's `committed as <sha>`, the move's head, or `carried from`'s sha7); "it proves a review happened, not the code". Dropped: "`handoff` shows the last ten" (the bullet names `log`, complete). Topic and `topics.json` entry removed |
| pr-extras | "`take` or `handoff` printed `archive: in the PR at <path>`: before each `handback <cr> ready`, write the cleaned archive … `STATUS.md` as it stands; no `work/`, no log. Keep it current each round." | CLI line: a Driver's facts (`take`, `handoff`, a Driver's `brief`) print `archive rule: before each \`handback <cr> ready\`, commit at that path, with the change, …; no \`work/\`, no log; current each round; a prototype: \`help pr-extras\`` right under `archive: in the PR at <path>` (`commands/facts.py`, `_archive_rule`). A worker's brief keeps only the fact line |
| pr-extras | "`ship` prints `archive missing from the PR at <path>` when off." | the topic's first line now says where the archive's content is: "the `archive rule:` line under the `archive:` fact of `take`, `handoff` and your brief; `ship`'s `archive missing` line points to it". CLI line: `ship`'s off line now says what to do: `archive missing from the PR at <path>: commit it there (\`archive rule:\` of \`handoff <cr>\`); a project that ignores \`.agents/changes/\`: \`note\` it, no \`git add -f\`` (`commands/delivery.py`) |
| pr-extras | "`archive: not in the PR` means no archive in the worktree, no `.agents/changes/` path in the diff, no `delivery.md`." | CLI line: a Driver's facts print `archive rule: no archive in the worktree, no \`.agents/changes/\` path in the diff, no \`delivery.md\`` right under `archive: not in the PR` |
| pr-extras | "The project ignores `.agents/changes/`: `note` it, hand back the PR as it is (no `git add -f`)." | kept in the topic (a rare case), and also said on `ship`'s `archive missing` line |
| pr-extras | prototype sizes, images pass the look, the taken-back `evidence:` image, an image found after a move, "A Driver never opens an image file" | kept (the rare cases; the last is A18's home in `docs/protective-rules.md`); the look bullet now covers an image attached to the PR too, the taken-back and the late one named: "Each image you add to the archive or attach to the PR (the two cases below included) passes the look first (`help pr-images`)" |
| pr-extras | `topics/pr-images.md` printed with it | removed from `pr-extras`' readings: `pr-images` is its own topic. No card of a Driver that opens or updates a PR names it (only the QA driver's does): the Drivers' cards (`cr-driver.md`, `stack-driver.md`, `release-driver.md`) send "an image to attach" to `pr-extras`, whose look bullet names `help pr-images` for each image a Driver adds to the archive or attaches to the PR, the taken-back and the late one included (one more request, against 3,964 printed bytes on every `pr-extras` call before). The verifier's cards name it directly (`verifier.md`, `verifier-description.md`, `verifier-scratch.md`, `verifier-before-after.md`). Test: `test_a_driver_attaching_an_image_is_sent_to_pr_images` |

## Brief figures (`tests/test_brief_bytes.py`, claude host)

Measured at this head; "Before" is the measure at 4f6c355b, before this CR. No role's measure
grew (help-cut-Q2): each is at or below its measure before. Each figure is the new measure rounded
up to the next 100; none is above its 58942c0 value.

| Role | Before (measure) | Before (figure) | Now (measure) | Now (figure) |
| --- | --- | --- | --- | --- |
| cr-driver | 8,248 | 8,300 | 8,243 | 8,300 |
| release-driver | 7,630 | 7,700 | 7,625 | 7,700 |
| stack-driver | 7,813 | 7,900 | 7,800 | **7,800** |
| qa-driver | 3,424 | 3,500 | 3,337 | **3,400** |
| coder | 4,191 | 4,200 | 4,109 | 4,200 |
| conflict-resolver | 4,123 | 4,200 | 4,041 | **4,100** |
| debugger | 3,869 | 3,900 | 3,787 | **3,800** |
| inspector | 4,529 | 4,600 | 4,460 | **4,500** |
| investigator | 4,074 | 4,100 | 3,992 | **4,000** |
| verifier | 6,378 | 6,400 | 6,316 | 6,400 |
| spec-writer | 3,050 | 3,100 | 3,040 | 3,100 |
| spec-critic | 2,862 | 2,900 | 2,852 | 2,900 |
| board-griller | 2,861 | 2,900 | 2,818 | 2,900 |
| retro-critic | 2,847 | 2,900 | 2,836 | 2,900 |
| demo-explorer | 2,888 | 2,900 | 2,806 | 2,900 |
| chief-of-staff | 9,503 | 9,600 | 9,495 | **9,500** |
| griller | 5,638 | 5,700 | 5,630 | 5,700 |
| foreman | 6,969 | 7,000 | 6,969 | 7,000 |

Where the bytes went:

- The closing line is per role: the role's runnable `next` form (`next <cr> --lease
  <n>`, `next stack --lease <n>`, `next --epoch <n>`, `next`), then "`help <topic>...`: several in
  one call."; a worker's closing is that last part alone (it has no `next` form to run). Old: "`$CHANTIER
  next` says what is due; `$CHANTIER help <topic>` when a line names one." (82 bytes).
- The Drivers' and the Foreman's cards gain the full forms of section D (`note`, `gate --first`,
  `next stack`) and lose the long `session-shell` trigger.
- Each worker card's `Shell:` line holds the every-call rules: `$CHANTIER` whole, one command per
  call, no `X=1 cmd`, no `cd` into a CR folder (`git -C`, absolute paths). The two critics paid
  for it by cutting their "write nothing" sentence ("You write, commit and push nothing", "You
  write, commit, push and post nothing") and the spec critic's "edit the specification" (its card
  already says it writes nothing). `spec-writer.md` gains the Write-tool rule of its spec.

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

After the rebase onto main at ef3a5868 (head 6ed73ca) every brief measure above was taken again at both commits: all 18 are unchanged and none grew.
