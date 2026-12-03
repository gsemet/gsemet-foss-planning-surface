## Summary

The eval audit reads the shell commands of a recorded run and checks them against the rules. A session that wraps the CLI in a shell function or alias was not seen: a real run was marked failed on "read the project's rules" although it had read them, and a command run that way without its epoch (the number a steering session passes to prove it still holds the seat) escaped that check.

## Deliverables

The audit now follows a function or alias that the same shell command defines to hold the CLI call:

| Command | Rules check before | after | Epoch check before | after |
| --- | --- | --- | --- | --- |
| `C() { uvx … chantier "$@"; }; C rules` | fails | passes | | |
| `C() { uvx … chantier "$@"; }; C take CR-1` | | | passes (missed) | fails |
| `C() { git "$@"; }; C rules` | fails | fails | | |

Followed forms: a POSIX `NAME() { … "$@"; }` or `function NAME`, an `alias NAME=…`, and a PowerShell `function NAME { … @args }`.

## Blast radius

Local to the eval audit; the plugin and the CLI are untouched. A plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- A function or alias is followed only when it runs the CLI and passes the arguments on, with at most global options before them: one that fixes the command (`… chantier status "$@"`) is not the CLI under another name.
- The latest definition of a name before its use decides.
- A help call (`--help`, `-h`) through a followed name does not count: it runs nothing, and counting it would still fail the run that showed the defect.
- A body that runs the CLI through `eval` or `timeout <n>` is followed.
- Shell comments are not read as commands.
- A use inside `"$(…)"` counts, because it runs; other quoted text does not.
- The epoch check still looks for `--epoch` in the command as typed, so every command that failed before still fails.

## Known gaps

- A definition made in an earlier shell call is not followed: the hosts keep no shell state between calls.
- A `$(…)` in single quotes nested inside double quotes is read as if it ran.
- A body that runs the CLI through `env`, `nohup`, `bash -c`, `timeout --signal …`, or an `eval` string with escaped inner quotes is not followed.
- A use right after `elif`, `while`, `until` or a `case` pattern, or inside backticks, is not seen.
- An argument holding `$(du -h …)` or another `-h` flag in a substitution can be read as a help call, which does not count.
- The epoch check asks for `--epoch` anywhere in the shell command, not per call, as before.
- A CLI typed directly as `chantier --project … rules`, with no launcher, is still not matched, as before.

<details>
<summary>Details</summary>

## Changes

- `evals/kit/audit.py`: finds function and alias definitions outside quoted text and here-documents, and adds one CLI line per use of a followed name before the rules check and the epoch check read the command.
- The eval audit's reader tests cover the followed and ignored shapes, and the epoch check through a function.

## Human decisions

- Follow the function or alias for the rules check and the epoch checks alike.
- Test with the shape the failed run used.
- No other audit rule is loosened.

## Impacts

No visual change. A recorded eval run that wraps the CLI in a function or alias is now judged on what it ran.

## Test plan

- [x] New or changed tests (they fail on the previous code, which does not follow a function or alias)
- [x] Local gates at `b203573`: `just check` (3762 passed, 39 skipped), `just eval-dry-run` (35 of 35 cases)
- [x] Evidence: before at `6152bb7`, after at `b203573`: the audit's own checks on prepared commands, and on the failed run's transcript the rules check goes from failing to passing, with the epoch check still passing
- [x] Review: approved at `b203573` (the reviewed changes, committed and rebased without conflict)
- [x] Verified at `b203573`
- [x] CI green at `b203573`

## Internal references

CR-573 eval-audit-misses-a-cli-run-through-a-sh

</details>
