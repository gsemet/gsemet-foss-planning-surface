# CR-699 verify (first full pass)

Result: NOT VERIFIED
Head: 142ffb2c7327fb234b7a992950c317a218866fd8
Failed:
- C1: an existing test on the page fails at the head (`test_host_pointers.py`, `[bare]`); CI `just check` is red on it.
- C4: the Git Bash wait form as printed runs 244 to 259 s, over the 4 minutes.
open: C1, C4

## Claims (judged at 142ffb2c7327fb234b7a992950c317a218866fd8)

Base: `origin/main` = 3988a0c77c67bdf6df87cef560e0e27077d34ebf. PR #761 head = the SHA above. `<W>` = the worktree. Evidence files: `verifier/evidence/`. No image in this CR or this pass.

Test runs here are the card's way-out case: the CR adds `test_worker_slices.py` and changes the size tests and the page the existing tests read.

C1: FAILED (page content holds; "the existing tests on the page pass" does not)
- `uv run --no-sync --project <W> chantier help worker-shell`: prints the general rule, then the exception: the five roles; excluded (Demo driver, Investigator, specification writer, critics, reviewers, a project's added review step); Claude Code and T3 Code, none on Copilot; never `$CHANTIER gate`; the forge watches; points 1 to 7; both forms; the `Gate:` line. No host default figure is stated, only "2 hours at most".
- `<W>/.venv/Scripts/python.exe -m pytest ... test_host_pointers.py`: `1 failed, 3 passed`; failing case `test_every_host_pointer_names_a_row_and_no_line_points_at_a_row_without_one[bare]`.
- Forge, job 161679221642 (ubuntu): `1 failed, 5378 passed, 71 skipped`; job 161679221585 (windows 1/2): `1 failed, 2702 passed, 22 skipped`. Both: `AssertionError: ('topics/worker-shell.md', "7. Never end your turn while it runs, whatever your `end-turn-background` host row says: ...`. `main`'s last CI runs are green, so the red is the CR's.
- Cause: point 7 says "host row" without the command that prints it. Likely fix (not tried): name `$CHANTIER host end-turn-background` on that line.
- The new test and `test_help_pages.py`, `test_help_topics.py`, `test_brief_bytes.py`: `113 passed in 368.42s`. The new test reads the shipped page for the 4-minute limit, "never start it again", "2 hours at most", "Never `$CHANTIER gate`".

C2: PASSED
- Grep `^Shell: ` in `skills/chantier/references/*.md`: coder, verifier, inspector, debugger, conflict-resolver carry the identical line naming "a command that may last more than 4 minutes"; demo-driver, investigator, retro-critic, spec-critic, spec-writer, study-reviewer do not.
- `topics.json` trigger: "for a role that runs tests, a command that may last more than 4 minutes; ...".
- `git diff --name-only origin/main...HEAD` over the six other cards, `review-step.md`, `hooks`, `types`, `agents`, `com.github.copilot`, CLI `src`: 0 files.
- `test_only_the_five_cards_and_the_trigger_name_the_long_command`: in the 113 passed; fails on base.

C3: PASSED
- `git diff`, `inspector.md`: "Write nothing but the output file of a command you wait for in slices, in the CR's `work/gates/` (`help worker-shell`): your reply is the output."

C4: FAILED (only the 4-minute bound)
- Forms as printed, Git Bash on Windows, `<file>` under my scratch `work/gates/`, command `python -I slow.py <s> <code>`.
- Pass (320 s, code 0): one start; end 12:06:11; second wait returned 12:06:13; file's last line `wait-end exit=0`.
- Fail (345 s, code 3): one start; end 12:06:37; wait returned 12:06:39; `wait-end exit=3`. The host's notice on that shell said "completed (exit code 0)": only the end line tells.
- Full wait slices, tool call to result, from the transcripts: 247 s (pass, first wait), 252 s and 259 s (C10's two), 244 s (C6 worker's first). All four are over 240 s. Spec point 4, the page's own point 4 and C4 say 4 minutes at most.
- Cause: the loop is bounded by 23 iterations, not by time. `23 iterations with sleep 0: 20479 ms` on this machine (about 0.9 s per `grep` and `sleep` start), so 230 s becomes about 251 s. On a machine busy with the suite it waits for, the same loop can pass the 5-minute cache life.
- Likely fix (used here with 200, not timed at 220): `end=$((SECONDS+220)); until grep -q '^wait-end exit=' "$L" 2>/dev/null || [ $SECONDS -ge $end ]; do sleep 10; done; tail -n 20 "$L"`.
- Host behaviour seen (T3 Code, Claude provider): a foreground call with no timeout running 150 s: "did not complete within its 120s timeout and was moved to the background", then ran to `exit 0` (default 2 minutes; moved, not killed). A call starting with a bare `sleep 30`: not refused. Default background limit (30 minutes): not observed, only stated by the tool's description.
- Files: `c4-pass-1.txt`, `c4-fail-1.txt`.

C5: PASSED
- Forms as printed, Windows PowerShell 5.1 tool.
- Pass (405 s, code 0): one start; end 12:07:42; wait 62 s, returned 12:07:45; `wait-end exit=0`.
- Fail (435 s, code 7): one start; end 12:08:13; wait 32 s, returned 12:08:21; `wait-end exit=7` (host notice: "failed with exit code 7").
- A full slice of the same wait form, on C10's PowerShell file: 12:17:14 to 12:21:05, 231 s.
- Seen: a native command's stderr line is wrapped in the file as a `NativeCommandError` block; a bare `Start-Sleep 30` is not refused; `$LASTEXITCODE` is empty in a fresh call. The files came out as UTF-8 on this host; a 5.1 host whose `*>` writes UTF-16 was not tried.
- Files: `c5-pass-1.txt`, `c5-fail-1.txt`.

C6: PASSED
- Claude Code 2.1.358, headless `claude -p --model sonnet --plugin-dir <W>`, scratch git repository; its main agent started one `general-purpose` subagent with a Coder brief (card's `Shell:` line, the `end-turn-background` row's text, one gate of 6 minutes that fails with code 4), told to read the page at `<W>`.
- Transcript (`c6-subagent-transcript.txt`): one start (`run_in_background`, `timeout` 3600000); two waits (244 s, then 114 s), `timeout` 300000; no end of turn before the result; reply `Gate: python -I .../check.py: fail: FAILED test_total: expected 3, got 4`, matching the file (`c6-output-coder-r1-check.txt`, `wait-end exit=4`).
- Cache: read 33,088, 33,625, 33,962 and creation 537, 337, 761 across the waits (gaps 246 s and 115 s), all 5-minute entries: no rewrite of the context.
- Its first slice, 244 s, is counted under C4.

C7: PASSED
- `test_a_workers_wait_file_is_not_taken_for_the_long_gates_log`: in the 113 passed. Code read: `facts.py:314` `gates.glob("*.log")`, `views.py:67` `"*.log"`; the page names the worker's file `.txt`, never `.log`.
- Whether the new test fails on base: run in a `git archive origin/main` copy with the new test added: the 9 phrase cases and the cards test fail; this gate-log test passes (`1 passed, 10 deselected`), as the CLI code is unchanged: it guards, it is not a red-then-green test.

C8: PASSED
- `test_brief_bytes.py` and `test_help_topics.py` in the 113 passed. Raised: coder 4,400 to 4,500, conflict-resolver 4,200 to 4,300, `TOPICS_TOTAL` 396,700 to 399,600, `REFERENCES_TOTAL` 754,000 to 756,700; each with its `CR-699` comment lines.
- The cut in `verifier.md` ("or keep an image showing the username or home folder") is text said twice: floor rule 8 and the card's "The look".

C9: not judged by this role (the Driver's). Forge's check list at the head: ubuntu `just check` fail, windows 1/2 fail (see C1), windows 2/2 pass, both `eval-dry-run` pass, `scenario (ubuntu-latest)` pass. Local long gate: `handoff CR-699` shows no pass yet, "gate running"; log `20261228-115538.log`.

C10: PASSED
- Start forms as printed, `python -I forever.py`, background limit 260 s, in Git Bash and in PowerShell.
- Waits went on: 12:08:29 to 12:12:40 (no end line), then past the limit 12:12:51 to 12:17:09 (no end line); PowerShell 12:17:14 to 12:21:05 (no end line).
- At the limit the host marked each shell `killed`, "was stopped after reaching its background time limit", and ended its processes: recorded PIDs 8408, 26816, 19332, 46576 all gone, 0 processes left on `forever.py`, last heartbeat at 255 s, 0 `wait-end` lines. Result: no result.
- Files: `c10-bash-1.txt`, `c10-ps-1.txt`.

## Host matrix

H1: Claude Code on Windows: C5, C6, C10 pass; C4 fails.
H2: T3 Code, Claude provider: this Verifier's own waits show it (`h2-verifier-own-waits.txt`): after single slices of 247 s and 252 s the next request read 63,694 and 68,566 tokens from cache (creation 768 and 2,429). C6 was not run on T3 Code.
H3: Copilot: the page says "there is no exception" (C1); no run owed.
H4: Linux and macOS: not run.

## Observation (not a failed claim)

- I once put two wait calls in one response. They ran one after the other (259 s + 231 s), 504 s passed between requests, and the next one rewrote the whole context (read 9,803, creation 64,044). "One wait per call" does not forbid this; the page could say one wait call per turn.

## Cleanup

All my background shells ended (completed, or killed at their limit for C10). My scratch folder `work/scratch/v` is removed. Worktree clean at the head. The headless run's own transcript stays in the host's folder.
