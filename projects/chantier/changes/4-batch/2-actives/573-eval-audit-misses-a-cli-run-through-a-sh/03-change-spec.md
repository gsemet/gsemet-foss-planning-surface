# Eval audit reads a chantier command run through a shell function

## Goal
A good run is not marked failed because the steering session put the CLI in a shell function or alias, and a command hidden that way does not escape the epoch check.

## Evidence of the defect
`real-foreman` run 8 (2026-12-03, PR #566): the Foreman ran `C() { uvx ... "$@"; }; C rules --batch batch-01`. In `evals/kit/audit.py`, `CLI_CALL` matches `chantier.py`, `uv run|uvx ... chantier` or a `$VAR`, not a function name: J14 "read the project's rules" failed falsely (a person had to check by hand), and C9 (every steering command carries its epoch) saw only part of the calls.

## What changes
In `evals/kit/audit.py`: within one shell command, a name defined to hold the chantier call is followed: a POSIX function `NAME() { <chantier call> "$@"; }` (or `function NAME`), an `alias NAME=...`, and a PowerShell `function NAME { <chantier call> @args }`. A use of `NAME` where a command starts counts as a chantier call for every rule built on `CLI_CALL` (`RULES_COMMAND`, `EPOCH_COMMANDS`, `DIRECT_EPOCH_COMMANDS`, and any other). A function that does not hold the chantier call changes nothing. A definition inside quoted text or a heredoc does not count.

## Decisions (`02-answers.md`)
Follow the function or alias for the rules check and the epoch checks alike; test with run 8's shape; no other audit rule is loosened.

## Out of scope
A definition made in an earlier shell call (the hosts keep no shell state between calls); other audit findings.

## Evidence
Tests on prepared commands: run 8's shape passes J14; the same shape running `take` without `--epoch` fails C9; an unrelated function changes nothing. `just check` and `just eval-dry-run`.
