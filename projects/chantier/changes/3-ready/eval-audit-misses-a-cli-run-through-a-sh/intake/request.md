# Eval audit misses a CLI run through a shell function

The eval audit misses a chantier command run through a shell function.

Found by `real-foreman` run 8 (2026-12-03, PR #566): the Foreman ran the CLI as `C() { uvx ... "$@"; }; C rules --batch batch-01`. `evals/kit/audit.py` (`CLI_CALL`, used by `RULES_COMMAND` and `EPOCH_COMMANDS`) matches `uvx ... chantier`, the old script or a `$VAR`, not a function name. J14 failed falsely, and C9 passed on only a part of the calls. This alone makes a good run count as failed.

Done when the audit reads such a call, with a test on that transcript shape.
