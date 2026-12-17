# Verify CR-651

VERIFIED
Head: 31dc1d648b873c6ea967e1c57778ba1de1e315ee
open: none

## Claims (all judged at 31dc1d6)

1. Five worker cards ask for a head block of 15 lines at most: `grep -n -i -E "head block|15 lines" skills/chantier/references/{verifier,coder,investigator,debugger,conflict-resolver}.md` prints one line in each: verifier.md:7 (result, `Head:` line at a line start, failed/UNVERIFIED claims, `open: none`; "written last and before `verdict`"), coder.md:7 (result, fast gate, "a checklist item marked `open` or left unmarked is one", `open: none`), investigator.md:5, debugger.md:5, conflict-resolver.md:5 (gate command and result, unresolved conflicts, `open: none`). Round 4's byte-trimmed cards (coder, conflict-resolver, investigator) still hold the rule.
2. `cr-path.md:14` tells the Driver to read the first 15 lines then a range (list of ranges, no-block case: note `<file> has no head block`, no restart); `cr-path.md:7` names `status <cr>`, never plain; `cr-path.md:8` bars `git worktree list`. `restart.md:4` (resume: closing): block first, then claim SHAs, UNVERIFIED claims, evidence files. `conflicts.md:7`: block first, then hunks by range.
3. `status CR-651 --batch batch-36` (worktree code, `uv run --no-sync --project <worktree>`, read-only on the live project): exit 0, 618 bytes: batch line, CR-651 row, rows of CR-640, CR-653, CR-644 (merged ones shown), last line `full: status`. Plain `status` still prints (7544 bytes). Unknown CR: `error: unknown CR CR-999 in batch batch-36`, exit 1. `status CR-651 --refresh`: `error: status <cr> takes no --refresh, --since, --epoch or --stop-heartbeat: use `status` with no CR`, exit 1. `--notes` adds the last note per row. The diff shows `_status_cr` only when `cr` is given; plain path unchanged.
4. Context line: `git diff <base>...HEAD` shows `driver_context_line` returning bare `context: not measured` for host copilot or t3code, otherwise `context_line`; used in `round`, `note`, `phase`; `stack`, `next` and `lease renew` still call `context_line` (grep). `docs/agents-and-models.md` Copilot and T3 Code rows say `not measured` alone and name `playbook --context`. Not run live (it would write notes into the live batch); tests `test_context_line.py` and `test_cli_runs.py` are in the diff and the forge's check list at the head is all green (8 jobs pass, per the brief).
5. Verdict test: `test_verdict_note.py` adds a case with `Head:` inside a head block next to the refused no-`Head:` case.
6. Gates: CI 8 jobs pass at 31dc1d6; long gate `scenario` pass at 31dc1d648b873c6ea967e1c57778ba1de1e315ee (log 20261217-083426.log, per the brief). Not rerun, not mine.

Not checked here: the PR description (not given); the 1,500-byte size test on a 12-CR batch (a CI test, green).
