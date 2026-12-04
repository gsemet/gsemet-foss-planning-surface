## Summary

Chantier's agents read short help pages ("topics") on demand. Many of the pages on the Foreman, Driver, worker and host side repeat what a role's card already says, give host-specific how-tos that belong in a host row, or list trials with no rule in them. Each page costs bytes in a brief or a `help` listing and drifts from the card it copies. This PR deletes 31 of them, and before each goes, places every rule it protected in a smaller home: an existing card or topic, a new `chantier host` row, or the host reference. A rule the owner judged only a how-to, an explanation or unproved is dropped on purpose and listed below.

## Deliverables

Where a deleted page's protective statements live now (a page's row is "exists" when the home was already there and is not edited):

| Page | Statement | Home afterwards |
| --- | --- | --- |
| `worker-shell` | One command per call, no leading assignment, `$CHANTIER` in full, no `cd` into a CR folder, read before overwrite, UTF-8 no BOM | exists: `session-shell-p1.md`, `-p2.md`, now told to the workers (topic `session-shell` gains the seven worker roles) |
| `worker-shell` | A worker runs no `sleep` and no background task; a file with a BOM keeps it; a raw log goes in a `*.log` file or `work/gates/`; a `$CHANTIER` that cannot run is a stop; repository text in English | new lines in `session-shell-p1.md` and `-p2.md` |
| `worker-shell` | A missing skill or tool is not a stop; notes in `<work folder>/<role>/` | exists (`concepts.md`, each worker card) and one new line in `session-shell-p1.md` |
| `verifier-images` | Image and video rules of a Verifier | exists: `pr-images.md` (topic `pr-extras`, now told to `verifier`) |
| `checkpoints` | The commit message rule | exists: `cr-ship.md` (now told to `release-driver` and `stack-driver` too); a pushed commit is never rewritten for a message alone: new line in `cr-ship.md` |
| `cr-proof` | The verifier runs at the pushed head with the plan and the previous `verify.md`; `NOT VERIFIED` is a round | new line in `cr-ship.md`; the reply format already lives in `verifier.md` |
| `cr-proof` | A CR whose PR was sent back turns the PR to draft first | new line in `retake.md` |
| `matrix` | A matrix in the evidence plan; the probe before the first push; later verifiers get the last `matrix-r<n>.md`; the board's write paths pass the scratch rule | new lines in `cr-rounds.md` and `cr-ship.md`; the Verifier's side exists in `verifier-delta-matrix.md` |
| `pr-gitlab` | (three unproved lines) | dropped: nothing protective |
| `merge-stack-gitlab` | An MR stack merges one MR at a time from the bottom; a merge-train MR is recorded once the forge reads it merged; the next MR mergeable once shown so | new lines in `forges/gitlab.md`, marked unproved |
| `merge-stack-gitlab` | A folded middle MR: `order merged <k>` at once with its note; tell the Foreman and the user | `merge-recorded.md`, written out with no forge name |
| `stack-run` | Pass the `brief:` of `take stack` unchanged, then `agents set` | exists: `foreman.md`, `stack-ends.md` |
| `release-thread` | No agent posts the announcement thread | exists: `release-driver.md` Never; the "thread" promise is removed from `release-template.md` and `release-notes.md`; the thread's format is dropped |
| `direct-mode-p1` | `take --reclaim` of a live lease only on the user's word | exists: `foreman.md` Never, `help lease` |
| `direct-mode-p3` | An ask is recorded with `asks` and told at once; a refused push is the steering session's; in direct mode only your Drivers count as running | `chief-of-staff.md` Direct mode paragraph; `direct-mode-p2.md` |
| `direct-mode-epoch-p2` | A CR's grill files are written with the Write or Edit tool, never a shell command | new line in `session-shell-p2.md`; how the cost lines price the steering session is dropped (`cost` prints it) |
| `host-configuration`, `host-allow-rules`, `host-allow-extra`, `host-allow-not-add`, `host-allow-rules-copilot`, `host-configuration-copilot` and the two T3 Code readings | How an allow rule matches; the PowerShell 5.1 split argument; release and fix rules only on the user's grant; branches stay force-pushable; an unwatched Copilot session may stop on a prompt; no allow rule on T3 Code | new rows `allow-rules` and `windows-powershell-args` (all three hosts), one paragraph of matching facts in `hosts/claude-code.md`; the P10 note and `Edit(…/**)` notes in the same file |
| `host-auto-mode`, `-steering`, `-trials` | One command per call; a refusal reported with its exact text; the first-turn warning | new row `auto-mode`; the warning exists in `allow-rules-more-p1.md`; trial lists stay in `docs/proofs/claude-code.md` |
| `host-for-you`, `host-for-you-sessions` | A user's step given as one block, cost first | new line in `chief-of-staff.md` and `session-shell-p2.md` (the Griller reads it too); the new-session block is dropped (how-to) |
| `host-reuse-foreman` | Never say a message wakes a closed session; `/compact`, never `/clear` | two means added to the `start-foreman` row |
| `host-foreman-worktree`, `host-sessions-more`, `host-surfaces`, `host-write-guard`, `host-write-guard-shell` | The Foreman's worktree check; the message limit; write only where `writes:` allows; a fork with no id | exist (`foreman.md`, `message-limit` rows, the guard's own text, `coder.md`); one line in `seat-p2.md`; the surfaces option matrix is dropped (unproved) |

Three Copilot readings stay, left for a later step that brings a host map naming one host into `help`: `host-claude-only.md` (the Copilot reading of nine kept topics), `host-compact-copilot.md` and `host-sessions-copilot.md`. Removing one now would need new CLI behaviour.

Pages deleted (31): `host-allow-extra`, `host-allow-not-add`, `host-allow-rules`, `host-allow-rules-copilot`, `host-allow-rules-t3code`, `host-auto-mode`, `host-auto-mode-steering`, `host-auto-mode-trials`, `host-configuration`, `host-configuration-copilot`, `host-configuration-t3code`, `host-for-you`, `host-for-you-sessions`, `host-foreman-worktree`, `host-reuse-foreman`, `host-sessions-more`, `host-surfaces`, `host-write-guard`, `host-write-guard-shell`, `merge-stack-gitlab`, `stack-run`, `release-thread`, `direct-mode-p1`, `direct-mode-p3`, `direct-mode-epoch-p2`, `verifier-images`, `worker-shell`, `checkpoints`, `cr-proof`, `matrix`, `pr-gitlab`.

## Blast radius

Grade: 2

The pages are read only through `chantier help`, `chantier brief` and the cards' "Rare cases" lines, and no CLI behaviour changes (one comment line in `permissions.py`). What could break is a role losing a rule that had no new home, or a brief growing past its size ceiling. Revert restores the pages; the rule table above is the check.

## Autonomous decisions

- On the rebase onto the sibling branch, the floor `MIN_POINTERS` of `test_help_topics.py` goes from 380 to 360 (361 help pointers remain once 31 pages go, none dead), and the chief-of-staff brief ceiling to 26,000 (measured 25,901).
- The two T3 Code readings (`host-configuration-t3code`, `host-allow-rules-t3code`), added after the specification was written, are deleted too (31 pages, not 29); their rules without another home are in the T3 Code `allow-rules` and `auto-mode` rows.
- The three new host rows and their proof headings also exist for T3 Code, all marked `untested`, because the host-row test wants the same capabilities on every host.
- `docs/incidents.md` points to `chantier host allow-rules`, not `windows-powershell-args`, for the allow-rules incident, since that incident is about rules counted as strings.
- Row means avoid the words the row test bans; the `pr-extras` and `release-evidence` triggers lose "GitLab forms" and "the announcement thread"; the `direct-mode-p2` and `direct-mode-epoch-p1` pages are retitled now that their sibling parts are gone.
- The `host-allow-broad` trigger loses "a rule the base set leaves out" (its page no longer says it).

## Known gaps

- The byte ceilings in `test_brief_bytes.py` are raised for eleven briefs: chief-of-staff 24,500 to 26,000; foreman 22,700 to 23,900; cr-driver 11,100 to 11,200; release-driver 10,500 to 10,600; stack-driver 10,300 to 10,400; inspector 4,400 to 4,500; coder 4,000 to 4,100; conflict-resolver 3,900 to 4,000; investigator 3,900 to 4,000; spec-writer 3,000 to 3,100; demo-explorer 2,800 to 2,900. The three new host rows print in every brief that lists the host rows, and the longer `session-shell`, `cr-ship` and `cr-rounds` triggers print in the cards' "Rare cases". A later change in the same release stops printing the rows and lowers the ceilings again.
- `host-claude-only`, `host-compact-copilot` and `host-sessions-copilot` stay (see Deliverables).
- The sentence "tell the user the impact (Write refused, no work or evidence)" of rule N1 is dropped, not placed; N1 itself is not edited here (on the branch below this one it cites `foreman-start-p2.md` only).
- Dropped on purpose, as nothing protective: the `--amend` fold how-to, the new-session block, the surfaces option matrix, the announcement thread's format, the `release done:` note order (the CLI holds it).
- The three new rows are `untested`: no trial of them is recorded.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/topics/`: 31 pages deleted; `topics.json` drops 22 topics whole and a reading from eight kept ones; `session-shell` gains the seven worker roles and a trigger that names a file write, a text for the forge and a step that is the user's (the Griller's lead-in and every card's "Rare cases" parenthesis read it); `cr-ship` and `cr-rounds` triggers name the matrix.
- Pointers repaired in the cards' "Rare cases", the verifier and review-step cards, `cr-ship`, `cr-rounds`, `merge-recorded`, `host-*` topics, `docs/incidents.md` and one comment in `permissions.py`.
- `hosts/claude-code.json`, `copilot.json` and `t3code.json`: rows `allow-rules`, `auto-mode`, `windows-powershell-args`; `claude-code.json` `start-foreman` goes from 2 to 4 means; matching proof headings in `docs/proofs/*.md`.
- `hosts/claude-code.md` "Allow rules": matching facts (a compound command passes only if every part is allowed; no match past a leading assignment; P10 counts commands).
- Tests: `test_host_rows.py` (`KNOWN` 50 to 53), `test_brief_bytes.py`, `test_cli_stop.py`, `test_launch_modes.py`, `test_triage_moves.py`, `test_help_topics.py` follow the deletions.

## Human decisions

- All 65 dead pages go now, in small changes, and each change says where every protective rule goes before it deletes (git keeps the pages).
- Topic cards are agnostic of the host and the forge, save exceptions; the one word kept is PR.
- Raise the byte ceilings here and lower them again later; delete the two T3 Code pages too; rule N1 is left to its sibling change; the Q4 statements are placed or dropped as in the table above.

## Impacts

An agent that ran `chantier help <name>` for a deleted page now gets `no topic <name>`; the cards and `chantier host <capability>` carry the rule instead. `chantier help session-shell` now serves the workers. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_host_rows.py` counts 53 rows; the others follow moved needles
- [x] Local gates at `f0af479`: `just check` pass, `just eval-dry-run` pass
- [ ] Evidence: before at `5776b30`, after at `f0af479`: `help` lists no removed topic; `host allow-rules|auto-mode|windows-powershell-args` print on each host
- [x] Review: approved at `f0af479` (rounds 2 and 3 at `aae1a3c`, then the rebase's conflict resolution and two test edits reviewed, committed as `f0af479`)
- [ ] Verified at `f0af479`
- [ ] CI green at `f0af479`

## Internal references

CR-517 cards-delete-pages-crew, batch-33. Investigation and coder notes: `work/investigator/investigation.md`, `work/coder/r1.md`, `work/coder/r2.md`. Questions answered by the owner (2026-12-01): `work/questions.md`.

</details>

