# CR-699 verify (second pass, delta)

Result: VERIFIED
Head: d6cdc0efdd7cea9d0af3fb574e1964eac51d7506
open: none
Not this role's: C9 (the Driver's; the local long gate is still running).

## Claims

Judged head: d6cdc0efdd7cea9d0af3fb574e1964eac51d7506 (PR #761 head), base `origin/main` = 3988a0c77c67bdf6df87cef560e0e27077d34ebf. Delta from 142ffb2: `topics/worker-shell.md`, `test_help_topics.py`, `test_worker_slices.py`. Last pass kept in `verifier/verify-142ffb2.md`. `<W>` = the worktree. Evidence: `verifier/evidence/`. No image in this CR or this pass.

C1: PASSED (d6cdc0e; was FAILED at 142ffb2)
- `uv run --no-sync --project <W> chantier help worker-shell`: general rule, then the exception: the five roles; the excluded ones; Claude Code and T3 Code, none on Copilot; never `$CHANTIER gate`; forge watches; points 1 to 7; both forms; the `Gate:` line. Point 4 now says "one wait call per response, never two"; point 7 now names `$CHANTIER host end-turn-background`.
- `pytest test_host_pointers.py test_worker_slices.py` (way-out case: the CR changes the page and the test): `20 passed in 9.97s`.
- Forge at the head, all six pass (`ci-checks-d6cdc0e.txt`): `just check` ubuntu `5384 passed, 71 skipped`, windows 1/2 `2706 passed, 22 skipped`, windows 2/2 `2710 passed, 17 skipped`; so the existing tests on the page pass.
- The page's new statement, `powershell.exe -NoProfile` writes UTF-16LE: checked, the file starts `ff fe`; the PowerShell tool's own output file starts `ef bb bf` (UTF-8).

C2: PASSED, carried from 142ffb2: the delta touches no card nor `topics.json`.

C3: PASSED, carried from 142ffb2: the delta does not touch `inspector.md`.

C4: PASSED (d6cdc0e; was FAILED at 142ffb2)
- Page's forms as printed, Git Bash on Windows, `python -I slow.py 330 3`, one start, one wait call per response, file in `work/scratch/v2/work/gates/`.
- Waits, tool call to result: 216 s (no end line, the loop stopped by itself), then 113 s; both under 240 s, with the Driver's long gate running on the machine (`waits-d6cdc0e.txt`).
- End 12:28:27 UTC, second wait returned 12:28:33; it read `wait-end exit=3` (`c4-fail-d6cdc0e.txt`). The host's notice on the shell said "completed (exit code 0)".
- The passing run is carried from 142ffb2: the start form is unchanged and the wait still ends on the same `grep` of the end line (`c4-pass-1.txt`: `wait-end exit=0`); only the loop's bound changed. Host figures seen (120 s foreground limit then moved to background, bare `sleep` not refused) carried from 142ffb2.

C5: PASSED (d6cdc0e)
- Page's forms as printed, PowerShell tool (5.1), `python -I slow.py 600 7`, one start.
- Waits: 213 s (no end line), then 51 s; end 12:32:59 UTC, returned 12:33:02; read `wait-end exit=7` (`c5-fail-d6cdc0e.txt`; host notice: "failed with exit code 7").
- The passing run is carried from 142ffb2 for the same reason as C4 (`c5-pass-1.txt`: `wait-end exit=0`).

C6: PASSED, carried from 142ffb2: run with the page at 142ffb2; the delta changes the wait loop's bound and two sentences, not the steps the worker followed. The new loops are proved by C4 and C5 here.

C7: PASSED, carried from 142ffb2: the delta touches neither the CLI nor the gate-log test (it only adds phrases to the page's test).

C8: PASSED (d6cdc0e)
- The delta raises `TOPICS_TOTAL` to 399,800 and `REFERENCES_TOTAL` to 757,000; the `CR-699` comment lines above them cover both. Size tests pass in the three `just check` jobs at the head (counts under C1). `BRIEF_BYTES` unchanged since 142ffb2.

C9: not judged by this role (the Driver's). Forge at the head: `just check` (ubuntu, windows 1/2, windows 2/2), `eval-dry-run` (ubuntu, windows) and `scenario (ubuntu-latest)` pass. Local long gate: `handoff CR-699` shows "gate running", log `20261228-132110.log`, no pass yet.

C10: PASSED, carried from 142ffb2: the start form and the host's limit behaviour are unchanged. On the new loop, a file with no end line ended each wait by itself at 216 s (Git Bash) and 213 s (PowerShell).

## Host matrix

H1: Claude Code on Windows: C4 and C5 pass at d6cdc0e; C6 and C10 carried from 142ffb2.
H2: T3 Code, Claude provider: this pass's own waits (`waits-d6cdc0e.txt`): the request after each of the four read 45,143 to 46,823 tokens from cache and created 395 to 780. C6 was not run on T3 Code.
H3: Copilot: the page says "there is no exception"; no run owed.
H4: Linux and macOS: no real wait run.

## Cleanup

My three background shells ended (the two probes and the check watch). `work/scratch/v2` removed; `slow.py` and `waits.py` kept in `verifier/`. Worktree clean at the head.
