## Summary

On T3 Code, a thread that has completed is not woken when its background command ends, and the notice "Background shell command didn't finish before the previous session ended" is lost. A Driver (the chantier agent that takes one change request to a pull request) that ended its turn to wait for CI or a gate was therefore left stranded: three such notices in one Driver of the last eval run, and 7 of the 20 wakes of the Foreman (the agent that runs the Drivers) on a Driver's completion were stops on a wait. The cards told every host to start the wait in a background shell and end the turn.

After this change, a T3 Code Driver waits inside its turn, one bounded command at a time; Claude Desktop and Copilot keep exactly the text and behaviour they have today.

## Deliverables

What `help` prints for a long wait, by host (the printed text of Claude Desktop and Copilot is unchanged, word for word):

| Page | Claude Desktop, Copilot | T3 Code |
|---|---|---|
| `help ci` | start the forge's watch in a background shell, `lease … hold`, end the turn, the command's end wakes you | one foreground poll (`gh pr checks <pr> --watch`, `glab ci status --live`) with the shell tool's longest timeout; a return by the timeout is no result: stop the cut command by its id, read the checks, poll again |
| `help ci-beside-gate` | gate and CI watch side by side, the first to end wakes you | CI polled first, then the gate, one after the other in the turn, each bounded |
| `help stack-gate`, `help stack-make` | `lease stack hold` at each wake | `lease stack hold` again after each return of the shell tool |
| `help trouble-gate` | the gate's end wakes you after the hand-back | a completed thread is not woken; stop only what waits on the gate |

How the pages are chosen:

```mermaid
flowchart LR
  T[topics.json] -->|host map: claude, copilot, t3code| H[help ci / ci-beside-gate / stack-gate / trouble-gate]
  H -->|claude, copilot| A[ci-wait.md and today's pages]
  H -->|t3code| B[ci-wait-t3code.md and the -t3code pages]
  R[hosts/t3code.json end-turn-background] -->|host end-turn-background| D[the Driver]
```

Choices: the poll is the forge's own watch in the foreground, bounded by the shell tool's own timeout (no figure, no wrapper, no `t3_background_wait`); the `ci-beside-gate` page runs CI and the gate one after the other; the CLI offers no way to wait on a running gate, so the T3 Code pages say only that and name the case as an anomaly to report, not a workaround.

By hand, on Windows (PowerShell 5.1 and Git Bash), the shell tool's timeout set to 5 s on a command that prints a line then waits 40 s: the tool returned at the timeout with the line printed so far and moved the command to the background, still running (stopped by its id). The same happened with the real `gh pr checks <pr> --watch` in Git Bash at the tool's 600 s limit while this PR's CI ran: it returned at the timeout and was moved to the background. That is the sentence the `help ci` page now carries.

## Blast radius

Grade: 1. Plugin text, one host row, two test files, a docs proof section and one coverage line of `scenario/README.md`; no CLI code. Claude Desktop and Copilot print today's text. A `git revert` restores the previous pages.

## Autonomous decisions

- `topics/ci.md` loses its `# CI` title and wait paragraph, which move to the new `ci-wait.md`, so the printed page keeps today's text and order; only the file marker lines of `help ci` differ (the page prints one marker per reading).
- The long-wait bullets of the stack and release Drivers' cards are reworded to be shorter than before, a spec requirement, after a first wording that was a few bytes longer.
- `scenario/README.md` names the renamed test `test_every_topic_resolves_on_every_host`, which its coverage check requires.
- The `help ci` T3 Code page says that a poll cut by the tool's timeout keeps running in the background and is stopped by its id, after the hand proof showed it. The same sentence is not added for a gate: a `gate` shell is stopped only with `gate <cr> --stop`.

## Known gaps

- The CLI has no command that waits on a running gate, and a `gate` command that ends first (the shell tool's timeout, the thread's end) records nothing. The T3 Code pages state only that; a gate longer than the tool's timeout cannot be waited on in a turn. To file as a separate change: a way to wait on or poll a running gate within a bounded command.
- The row `end-turn-background` stays `untested`, and `docs/proofs/t3code.md` records observations only: another T3 Code version, a task that ends while its parent is in a turn and `t3_background_wait` were not tried. A new eval run proves it, not this PR.
- The hand proof ran PowerShell 5.1 on a sleeping command only, and the real `gh pr checks --watch` in Git Bash on Windows; no Linux or macOS shell was tried here.
- The long gate ran locally on Windows only; Linux and macOS are covered by CI alone (the pipeline's checks at the head are green).

<details>
<summary>Details</summary>

## Changes

- `hosts/t3code.json`: `end-turn-background` says a completed thread is not woken, never end the turn on a wait, poll with a bound, stop your own background tasks.
- `topics/ci-wait.md` (today's wait paragraph), `ci-wait-t3code.md`, `ci-beside-gate-t3code.md`, `stack-gate-t3code.md`, `trouble-gate-t3code.md`; `topics.json` maps each wait page to them by host.
- `cr-driver.md`, `stack-driver.md`, `release-driver.md`, `topics/session-shell.md`, `topics/conflicts-early-push.md`: the shared long-wait lines no longer say a command's end wakes the Driver; they point to `help ci` and the host row.
- `docs/proofs/t3code.md`: the section keeps "Untested." and records what was seen and what was not tried.
- Tests: `test_host_rows.py` (the row's stable words, the proof section), `test_help_topics.py` (every host map resolves on three hosts; the four wait pages say each host's own wait; no shared card says a command's end wakes the Driver).

## Human decisions

- Claude Desktop and Copilot keep their text and behaviour; only the T3 Code row and pages change.
- The poll is one command that waits and returns within the shell tool's own timeout: no figure, no named wrapper, no `t3_background_wait`; a check still running at the return is polled again in a new command.
- The other waits with the same flaw (CI beside the gate, the stack gate, the stuck gate, the release Driver's line) are in this change; CI and the gate run one after the other.
- The steering wake default and `help stack` are a separate change.
- The T3 Code row stays `untested`; the docs record observations, with what was not tried.

## Impacts

T3 Code Drivers wait for CI inside their turn instead of ending it. Other hosts: no visible change. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `23187bd` (the branch restacked on CR-558): long gate `scenario` (Windows): pass at `23187bd`; `just check` (Windows): 3462 passed, 39 skipped, release notes ok before the restack, and green on the Windows CI job at `23187bd` (no local re-run after the restack)
- [x] Evidence: hand proof of the bounded poll on Windows (PowerShell 5.1, Git Bash), run before the commit at base `55ae4bb`; the proof does not touch the shipped text beyond the sentence on a cut command
- [x] Review: approved before the restack; the restack move approved by an inspector at `23187bd`
- [x] Verified at `23187bd`
- [x] CI green at `23187bd`: just check (ubuntu, macos, windows), eval-dry-run, scenario (ubuntu)

## Internal references

CR-559 t3-code-no-turn-ends-on-a-background-wai (batch-33).

</details>
