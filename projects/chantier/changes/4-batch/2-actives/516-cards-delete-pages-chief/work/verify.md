# Verification of CR-516 (PR 496)

Head: 5c2c1228d2d6defca327e4c71b18fc45cf69bf49

Base compared: origin/main = 5776b305cdec1b8fd442e57b032a5086b3d62191. NO_COLOR unset (checked: `${NO_COLOR-unset}` printed `unset`). All commands run from the worktree
`C:/Users/gaeta/Projets/chantier.worktrees/batch-32-CR-516`; the CLI is its own code (`uv run --no-sync --project <worktree> python -c "import chantier"` prints
`...\batch-32-CR-516\skills\chantier\scripts\cli\src\chantier\__init__.py`). CI and the long gate are not judged (waived, stack).

## 0. Head identity (SHA 5c2c1228)

- `git rev-parse HEAD` -> `5c2c1228d2d6defca327e4c71b18fc45cf69bf49`
- `gh pr view 496 --repo gsemet/chantier --json headRefOid,isDraft,baseRefName` -> `{"baseRefName":"main","headRefOid":"5c2c1228d2d6defca327e4c71b18fc45cf69bf49","isDraft":true}`
- `git status --short` -> clean. `git log --oneline origin/main..HEAD` -> one commit, `5c2c1228`.

## 1. `chantier help` first line: 240 -> 224 (judged at 5c2c1228)

- Command: `uv run --no-sync --project <worktree> chantier help | head -1`
  Output: `topics: 224; help <topic> prints one, help --for <role> lists a role's`
- Base: `git show origin/main:skills/chantier/references/topics.json | python -I -c "...len(d['topics'])"` -> `topics 240` (also keys: version 1, paths 154, topics 240).
- Head, same count on the shipped file: 224 topics; 0 missing reading files; 0 of the 16 removed names present; all 21 "kept" topic names present.

CLAIM HOLDS.

## 2. The 33 pages gone; the 16 names answer `no topic` (5c2c1228)

- Loop over the 33 stems of spec part 1: no file `skills/chantier/references/topics/<stem>.md` exists at the head (no `EXISTS` line), and each existed at `origin/main` (no `NOT AT BASE` line). `ls topics | wc -l`: 301 at base, 268 at head (-33).
- `git diff --name-status origin/main...HEAD | awk '{print $1}' | sort | uniq -c` -> `33 D`, `31 M`, nothing else (no added or renamed file).
- `chantier help <name>` for the 16 names (asks, board-lines, compacting, cost, foreman-start-more, forge-permissions-gitlab, grill-example, griller-cost, options, orders-queue, pr-template-own, qa-order, ready-asks, refused-forge-chain, retro-lines, sync-offer): each prints `error: no topic <name>; ...; help lists them all`. Verbatim samples:
  - `error: no topic cost; help lists them all`
  - `error: no topic sync-offer; help lists them all`
  - `error: no topic asks; did you mean help wakes or help ask-lines?; help lists them all`
  Narrowing: for 14 of the 16 names the CLI inserts a `did you mean ...` suggestion before `help lists them all`, and the line starts with `error: `; the PR text's `no topic <name>; help lists them all` is a shortened form of it (only `cost`, `pr-template-own` and `sync-offer` print it with nothing between). The CLI behaviour is unchanged by this CR (no src change); the refusal is the one the specification names (`no topic ...`). Not a failure.

CLAIM HOLDS (with the narrowing above).

## 3. No dead pointer (5c2c1228)

- Tests: `uv run --no-sync --project <worktree> python -m pytest tests/test_help_topics.py test_brief_bytes.py test_card_homes.py test_command_names.py test_event_audience.py test_launch_modes.py -q` (the six files this CR touches or that pin its figures; the new pointer test is in `test_help_topics.py`) -> `112 passed in 16.16s`.
- `git grep -nE "help[` ]+(asks|board-lines|compacting|cost|foreman-start-more|forge-permissions-gitlab|grill-example|griller-cost|options|orders-queue|pr-template-own|qa-order|ready-asks|refused-forge-chain|retro-lines|sync-offer)([^a-zA-Z0-9_-]|$)" -- . ':!docs/release-notes'` -> only 3 lines, all fixtures of the new pointer test itself (`skills/chantier/scripts/cli/tests/test_help_topics.py:113,116,117`, a deliberately dead `help ready-asks` that the test must report with file and line). Zero hits in cards, pages, CLI strings, hooks, host rows, docs, evals, README.
- `git grep` over all tracked files (release notes excluded) for the 33 page stems and the removed names as whole tokens -> the same fixture lines only (`test_help_topics.py:112,113,116,117`). The other matches of `asks`/`cost` (AGENTS.md, CONTRIBUTING.md, docs/*, evals/README.md) are the CLI commands `asks` and `cost`, not `help` pointers.
- A multi-line `help` + newline + name search over skills/docs/evals/README/hooks: no hit.

CLAIM HOLDS: zero dead pointers, zero deleted page file names outside the test fixture.

## 4. Rules moved: quotes exist verbatim at the cited place (5c2c1228)

Sampled by reading each cited line at the head (`sed -n <line>p <file>`), 27 rows of the PR's Details table and spec part 3, spread across all deleted pages, including every stop-by-PID, refused-push and publish-on-yes row:

| deleted page | rule | home found at head (file:line) |
|---|---|---|
| asks | `--read all` never clears | chief-of-staff.md:39 `\`--read all\` never clears the list`; status-layout.md:14 `\`--read all\` only once every unread ask listed was relayed or acted on` |
| asks | refused send reported | floor.md:13 `9. Report a refusal with its exact text; never work around it.`; griller-skill.md:29 `A refused send is reported, never sent another way.` |
| refused-forge-chain, refused-push-chief-more-p2 | never `--force`, another form, permission change; once | chief-of-staff.md:10 `...\`--force-with-lease\`, never \`--force\`, another form or a permission-settings change ... run it once on the yes. A failed lease is told at once, never retried.` |
| refused-push-chief-more-p2 | on the yes once unchanged; refused again: exact text, no second try | topics/refused-push-chief-more-p1.md:4 `On the yes: run it once, unchanged; ... Refused again: record it, show the user the exact text and the command ... no second try. On the no: answer with their reason.` |
| refused-forge-chain | forge command only on a batch PR | chief-of-staff.md:5 `Settles alone, once, unchanged, ...`; floor.md:13 |
| board-lines, board-p2 | stop only by `serve --restart`; another session's board is the user's | chief-of-staff.md:28 `a board another session serves is the user's to stop`; chief-of-staff.md:14 `Stopping a Foreman or a process you did not start, your own board or watcher too; never by name, pattern or PID (floor 10).`; topics/board-restart.md:4-5 `A refusal: one line with the printed stop command, never run by you.`; floor.md:14 `10. Never stop a process by name or pattern; ...` |
| board-lines | link is no readiness proof; never blocks; once; LAN untested | topics/board-p1.md:8 `Pass each \`board\` line on once, as printed. An announced link is no readiness proof (only a successful probe ...) ... say LAN reach is untested. ... The board never blocks a session, a preflight, a batch or a report.`; chief-of-staff.md:29 `or as fact what the host marks unproved` |
| board-p1 (spec: stop by PID removed) | no PID stop in board-p1 | `grep -n PID topics/board-p1.md` -> no output (exit 1); line 6 reads `A watcher's board stops by itself when the seat leaves or 30 minutes after its last client.` |
| sync-offer-p1/p2, session-start-surface-p2 | stop none but own board and watcher, on the yes, never by PID; webui named with its stop command for the user | sync-checkout.md:13 `You stop none but your own board and watcher, on the user's yes ...`, `(\`taskkill /PID <n> /T /F\` on Windows, \`kill <n>\` elsewhere), for the user to run by hand: chantier neither stops it nor offers to`; :15 `stop them by the host's stop of their background task, never by PID` |
| sync-offer-p1/p2 | conditions and limits | sync-checkout.md:13-15: `own board ... \`--seat <this session's id>\``, `unless another session's watcher takes the hub`, `No offer while another holder is listed or a gate runs`, `no third line`, `the yes covers the restart`, `A holder still listed is waited on, never killed`, `No answer: the offer stands. After a no, do not ask again` |
| watcher-board-p2 | "rescan" decides nothing | floor.md:11 `7. Only the user starts work.` |
| watcher-events-p2 | tell the user, act on nothing; `batch.slots` offered, not sent | topics/watcher-events-p1.md:6 `...one line to the user, act on nothing (the CR is not claimed, moved or grilled) ... A \`batch.slots\` change: offer \`order slots --note <new>\` for the running batch, send nothing before their word.`; :7 `...one line, no tool call, no action.` |
| ticket-summary-post-p1 | publish on yes only, by the Chief of Staff only, texts from files; refused post: exact text, stop; artifact fails: no comment; read back; record | topics/ticket-summary-post-p2.md:3 `7. Publish on the yes only, by the Chief of Staff only, every text from its file, never typed in a shell ... A refused or failed post: the exact text to the user and stop, the texts kept in \`work/\`, nothing retried another way; if an artifact fails, the comment is not posted.`; :4 `8. Read back ...; say what is visible and to whom.`; :5 `9. Record under the yes in \`02-answers.md\`: ...` |
| demo-p2 | fixture outside tracked files, removed | topics/demo-p1.md:5 `Prepare any fixture outside the repository's tracked files and remove it at the end.` |
| demo-p2 | a problem found is the user's decision | topics/demo-p1.md:6 `A problem the demo finds is the user's decision: \`order note <cr>\`, a round of fixes, or the inbox.` |
| demo-p2 | subagent never commits/pushes/writes in a worktree | topics/demo-p1.md:3 `It never starts an implementation: no commit, push, PR, or write in a CR's worktree.` |
| allow-rules-more-p2 | `unreadable` not written; refused edit: exact text, no retry | topics/allow-rules-more-p1.md:5 `A refused settings edit: the exact text (floor 9), ... no other file, tool or retry. A settings file P10 reports \`unreadable: ...\`: do not write it; the user fixes it first` |
| orders-queue | start every CR `take` accepts, up to the free slots | foreman.md:13 `... never a \`watch:\` line, ... start every CR \`take\` accepts, up to the free slots.` |
| wakes-p1 | watcher with the printed command, as is; no heartbeat when paused with no CR | foreman.md:16 `start \`watch: not running\`'s command as is; paused with no CR, no heartbeat.`; topics/wakes-p2.md:3 `your watcher aside: it outlives the heartbeat and the pause`, :5 `with the command your \`watch: not running: for the Foreman\` line prints, as is ... What the row says of an expiry or an end wins over this.`, :7 `help wakes-forge` |
| retro-lines | never rewrite an earlier section; which problems; refused-command line; untagged line | topics/retro.md:4 `(never rewrite an earlier one)`; :6 `A problem is an ask, a block, a refusal, ...`; :7 `A refused command is one line per distinct command: ...`; :8 `A batch with no problem gets one untagged line saying so.` |
| batch-close-p2 | held CR: offer wait or send out; never a timer | topics/batch-close-p1.md:5 `A CR still held at the end: offer to wait or to send it out (...), and act on the answer only; a held agent that still runs: wait for its hand-back, never a timer.` |
| batch-close-p2 | `close --yes` only on the yes | chief-of-staff.md:16 `4. Deleting branches or folders: \`close --yes\`, ...`; floor.md:13 |
| batch-close-stopped-p2 | a trashed CR returns only on the user's word | chief-of-staff.md:26 `\`abandon\`, \`restore\` or set a priority, label or group but on the user's word.` |
| pr-template-own | own PR template is a CR | chief-of-staff.md:41 `own PR template: [pr-template](pr-template.md) "A customised version"`; pr-template.md:136 `## A customised version` |
| foreman-start-more | workaround passed in their words, never a rule | topics/foreman-start-p2.md:3 `suggest no way around; one the user allows for that batch only is passed to the Foreman in their words, never made a rule.` |
| griller-cost, grill-specify-p2 | cost in no batch; no `triage` for a CR marked for the running batch | griller-skill.md:29 `run no \`triage\` ... A refused send is reported ... Your cost is in no batch.` |
| grill-specify-p2 | writer/critic take no slot; `triage --priority Pn`; `running batch:` line | topics/grill-specify-p1.md:8 and :10 `help grill-critic` |
| ready-asks, qa-order | send the line `judge`/`asks` prints first; on `qa done`: `order done` | topics/ask-lines.md:16-17 `Send the line \`judge\` or \`asks\` prints first, never an earlier ask again; after a release finishes (\`release done:\`), judge and ask anew. On a QA's \`qa done\`: \`order done\`` |
| first-turn-p2 | fork/auto mode/no worktree: explained, never done | topics/first-turn-p1.md:6 `...explain the steps (the fork, auto mode, no worktree) and never do them yourself.` |
| forge-permissions-gitlab | GitLab: no probe, say not checked | topics/forge-permissions-p2.md:6 `GitLab: no probe is written; say the forge permissions were not checked.` |

- `docs/protective-rules.md`: `git diff --stat origin/main...HEAD -- docs/protective-rules.md` -> 11 insertions, 11 deletions (no line removed, no line added: each of the 11 changed lines was edited in place; rules C21, P7/C16/D21, N7, P9, D11, D14, B19, C22, N9, N1, C4). A script took each changed line's `` `file.md` "quote" `` pairs (28 pairs) and tested the quote (whitespace-flattened) against the cited file under `skills/chantier/references/`: 25 found, 3 reported "MISSING FILE" only because my script looked under `references/` for `skills/<x>/SKILL.md` (B19); those three quotes (`Never stop or kill a process for a sync, nor ask anyone to`) were then found by `grep -c` = 1 in each of `skills/chantier/SKILL.md`, `skills/chief-of-staff/SKILL.md`, `skills/griller/SKILL.md`, and are unchanged lines of the CR. No quote missing or different. No line of the file names a deleted page (git grep of the 33 stems finds none in that file).
- Rows checked by sentence only (not by script) read as above. No row's quote is missing or different.

CLAIM HOLDS: every sampled rule, and all of the stop-by-PID, refused-push and publish-only-on-the-yes rows, is at its cited home with its sentence.

## 5. Byte ceilings (5c2c1228)

`pytest .../test_brief_bytes.py -s` (inside the 112-passed run) printed:
- `brief-bytes role=chief-of-staff bytes=24497` (ceiling 24500: 3 bytes free)
- `brief-bytes role=foreman bytes=22700` (ceiling 22700: 0 free)
(and the other 16 roles, all under their ceilings; test passed.) The test's figures are unchanged by the diff (`git diff --stat` shows no change to `test_brief_bytes.py`).

CLAIM HOLDS.

## 6. Diff scope (5c2c1228)

`git diff --stat origin/main...HEAD` -> 64 files changed, 140 insertions, 465 deletions. Files: `docs/protective-rules.md`; `evals/ticket-summary/RUNBOOK.md`; cards `chief-of-staff.md`, `foreman.md`, `griller-skill.md`, `status-layout.md`, `sync-checkout.md`; `topics.json`; 33 deleted pages and 20 edited pages under `references/topics/`; five tests (`test_card_homes.py`, `test_command_names.py`, `test_event_audience.py`, `test_help_topics.py`, `test_launch_modes.py`).
`git diff origin/main...HEAD --stat -- skills/chantier/scripts/cli/src hooks types` -> empty. No CLI source, hook or type change.
All of those files are inside the specification's list (part 1-5, plus `docs/protective-rules.md` of 3b and the RUNBOOK of part 4).

CLAIM HOLDS.

## Not proved (UNVERIFIED, stated in the PR too)

- That an agent follows a moved or shortened sentence as it followed the deleted page (no eval was run).
- CI and the long gate: not judged here (waived for this stack CR; CI runs in parallel).
- The PR text's counts "413 pointers" and the recorded dead-pointer proof file `evidence/pointer-test-dead-proof.txt` were not re-run by me; the new pointer test itself passes at the head (112 passed).

VERIFIED
