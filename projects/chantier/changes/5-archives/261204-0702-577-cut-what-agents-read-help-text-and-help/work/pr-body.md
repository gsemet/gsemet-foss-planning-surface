## Summary

Agents working with chantier printed 858,000 characters of `help` text in 297 requests during one measured eval run, and hit 68 command-line usage errors, mostly because `help` refused the `--batch` option every other batch command takes. This cuts the most asked topics to what each reader needs, has the CLI print the needed line where it matters, and makes `help` accept the forms agents type.

## Deliverables

`help` before and after:

| Call | Before | After |
| --- | --- | --- |
| `help <topic> --batch <b>` | usage error | same output as `help <topic>` |
| `help a b` | usage error (one topic per call) | each topic whole, in order, a repeat printed once |
| `help a nope` | usage error, exit 2 (a second name was not accepted) | exit 2, every unknown name with its near match, nothing printed |
| `help nope` | refused, exit 1 | refused, exit 2 |
| `next stack --lease <n>` | `unknown CR stack` | prints the stack, after the lease check |

Bytes of the most asked topics (before: 58942c0):

| Topic | File at 58942c0 | File now | Printed by `help <topic>` at 58942c0 | Printed now |
| --- | --- | --- | --- | --- |
| `session-shell` (Drivers, steering, Griller only now) | 2,778 | 2,677 | 3,190 | 2,919 |
| `worker-shell` (new: the ten worker and critic roles) | none | 1,561 | none | 1,933 |
| `inspector-audit` | 1,123 | 864 | 1,249 | 990 |
| `verifier-description` + `verifier-review-box` (merged into the first) | 1,319 + 461 | 1,449 | 1,434 + 570 | 1,583 |
| `pr-extras` (printed `pr-extras.md` and `pr-images.md`; now its own file only) | 1,896 + 1,882 | 1,529 | 3,964 | 1,723 |

Each role's start text, in bytes: none grows. "Before" is measured at ef3a586, the base of this change.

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

The usage-error forms of the measured run, and what became of each. These counts are error lines printed, so a shell call that ran several `help --batch` counts each; the 68 in the summary counts calls:

| Form | Count | Fate at this head |
| --- | --- | --- |
| `help <topic> --batch <b>` | 78 | accepted and ignored (`declare/help.py`: `--batch`, "accepted and ignored: help reads no batch", and the epilog "also accepted: `--batch B`, ignored"); same output as `help <topic>`. |
| `next stack --lease <n>` | 4 | accepted: it prints the stack as `stack` does (its order, each CR's row, the `context:` line) after the same lease check as a CR's form (`claim lost` on a stale lease). On a batch that is not a stack it refuses with `batch <b> is not a stack: next <cr> --lease <n> for a CR`. The card form is unchanged and the stack driver's `context:` pointer now names it too. |
| `next --lease <n>` without the CR | 2 | kept refusal, which prints `next <cr> --lease <n>`; the Drivers' brief closing now gives `$CHANTIER next <cr> --lease <n>`. |
| `inbox` without `--epoch` | 3 | kept refusal (`inbox --epoch <n>: the steering session's command …`), no current number printed; `foreman.md` already gives `inbox --epoch <n>`. |
| `msg steering …` without `--lease` | 1 | kept refusal, which prints `needs --lease <n> (the number take printed)`; the `steering-messages` topic gives the full form with `--cr <unit> --lease <n>`. |
| `help <name>` of no topic | 5 | kept refusal with its near match, now exit 2. Every unknown name of a call is named, and nothing is printed; `help topics` runs as `help`. |
| `claim --help` | 1 | kept refusal (argparse's invalid choice). |

Each line cut from a topic, and where it is now:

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
| inspector-audit | moving the topic into `inspector.md` | not done: about 650 bytes in the card would take the inspector's brief past its figure (4,529 of 4,600 before this change). The topic stays, 259 bytes shorter |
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

## Blast radius

Role cards and CLI output that every agent reads. A lost rule would change agent behaviour; a plain `git revert` restores the previous text.

Grade: 2

## Autonomous decisions

- `next stack --lease <n>` is accepted rather than the stack driver's card being changed: the form has one meaning. It prints what `stack` prints.
- `inspector-audit` stays a topic, shorter: moving it into the inspector card would take that role's start text past its budget.
- `session-shell` is split in two so a worker reads no line only a Driver or a steering session needs.
- The `archive rule:` line is printed in a Driver's facts only, so workers' start text does not grow.
- An unknown topic now exits 2, as the specification states.
- The closing line of a start text now names the role's own command form for the roles that have one (the Drivers of a change, a release or a stack, the two steering roles and the Griller); every other role's closing line only says how to ask help topics. For the Drivers of a change, a release or a stack and for the Foreman that one line is 4 to 10 characters longer than before; every role's whole start text is still no larger than before (table above), because the same change cuts more elsewhere.
- `pr-extras` no longer prints `pr-images`, so a Driver attaching an image now asks `help` a second time; in exchange every other `pr-extras` request is much shorter.

## Known gaps

- The "one command per call" and "no leading assignment" rules reach a Driver or a steering session only through the `session-shell` topic, whose one-line trigger no longer names chaining or assigning, and their cards do not state them: such a session may not ask for the topic on that account. A card line (within the start-text budget) or the old trigger words would close it.

<details>
<summary>Details</summary>

## Changes

- `declare/help.py`, `commands/help.py`: several topics, `--batch` accepted and ignored, one unknown name refuses the whole call, `help topics`.
- `declare/next.py`, `commands/next_advice.py`: `next stack --lease <n>`.
- `commands/brief_closing.py` (new): the closing line of a start brief. Drivers of a change, a release or a stack, the two steering roles and the Griller get their runnable `next` form; every other role gets only the line on asking help topics.
- `commands/facts.py`, `commands/delivery.py`: the archive lines.
- Role cards, `topics.json` and the topics above.
- `evals/kit/behaviour.py`: a call naming several topics is one help request, each topic counted; `help --batch` is no usage error.
- `AGENTS.md`, `docs/incidents.md` kept true.

## Human decisions

- Fewer cards read at start; progressive disclosure and the CLI's tools used to the full.
- What an agent reads must go down, not move: no role's start text grows.
- No rule is dropped silently: each cut line is said by the CLI, enforced by a refusal, or listed with why.
- "Help requests" counts `help` and `--help` calls together.
- A test holds every topic's size as its cap.
- The inspector's audit topic may move into its card only if that card's start text does not grow and no check is lost.
- One change, not split.

## Impacts

Agents and users can pass `--batch` to `help` and ask several topics at once. No visual change.

## Test plan

- [x] New or changed tests (`test_help_topics.py`, `test_help_pages.py`, `test_usage_forms.py`, `test_external_archive.py`, `test_brief_bytes.py`)
- [x] Local gates at `6ed73ca`: `just check` (3787 passed, 39 skipped), `just eval-dry-run` (35 of 35)
- [x] Evidence: start-text sizes before at `ef3a586`, after at `6ed73ca`
- [x] Review: approved at `6ed73ca` (carried from 446f628)
- [x] Verified at `6ed73ca`
- [x] Long run at `6ed73ca`: `just scenario` green in the pipeline's ubuntu job; no local Windows run, which the project rules ask only of the top of this stack
- [x] CI green at `6ed73ca`

## Internal references

CR-577 cut-what-agents-read-help-text-and-help. The full cut table, brief figures and the measured usage-error forms are in the change's `evidence/help-cut-table.md`.

</details>
