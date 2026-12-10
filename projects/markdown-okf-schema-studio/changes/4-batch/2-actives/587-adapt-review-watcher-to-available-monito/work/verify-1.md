# CR-587 verification

Head: d89832750af725534b637992a4540410164748c2

Verdict: NOT VERIFIED. The product meets the specification (claims 1 to 7). One statement of the posted PR
body is false (claim 8). Fixing it needs an edit of the body only, no new commit.

All claims judged at d898327. `<WT>` is the worktree, `<S>` a probe folder under the CR's `work/scratch/`
(removed after the run). Logs are in `verifier/evidence/`, probe scripts in `verifier/`. Windows 11.

## 1. One-shot wait: PASS

Command: `uv run python -I verifier/probe.py <WT> <S>`, which runs `uv run <WT>/skills/review/scripts/watch.py
FILE --state-dir <S>/s` over pipes. Log: `probe-d898327.log`, sections 1a to 1c.

- No `--delay`, no `--stream`: one report (`changed:`, diff `-First.` `+Second.`), exit 0, ended 3.6 s after
  the save, stderr empty, state holds the new content.
- `--timeout 2`, no change: exit 3, `no change in 2 s`.
- Missing file and non UTF-8 file: exit 2, `watch: cannot read <path>: <reason>` on stderr only, stdout empty,
  state folder unchanged. With `--stream`: the same line on stdout and stderr, exit 2, state unchanged.

## 2. Stream wait: PASS

Logs: `probe-d898327.log` 2a to 2c, `probe2-d898327.log`, `probe3-d898327.log`.

- Two saves, read through the pipe while the process runs: report 1 after 3.2 s, report 2 after 3.7 s, same four
  processes, still running; report 2 is diffed against report 1 (` Second.` is context, `+Third.` added); the
  state holds each reported content.
- A touch, then a change reverted within the delay: no line, still running, state unchanged.
- Two files saved together: one report with two `changed:` parts. Delete: `deleted:`, entry removed. Re-create:
  `changed:` against empty content. No end-of-report line.
- Kill of the whole process tree, of the script's interpreter alone, or of the `uv` launcher with the pipes
  closed: after a later save the state still holds the last report, and a one-shot run without `--fresh` exits 0
  with `-Before the kill.` `+Saved after the kill.`.
- No `--timeout`: after 571 s (past the one-shot default of 540 s) still running, nothing on stdout or stderr;
  a save made then is reported 3.8 s later.
- `--timeout 6`, no change: exit 3 after 6.2 s, `no change in 6 s`, state holds the file.
- `--timeout 8`: report 6.3 s after the start, exit 3 8.0 s after that report (14.3 s after the start).
- Deleted file re-created empty: `deleted:` then `changed:` + `(only the line endings changed)`, as the PR's
  "Known gaps" says (inline probe, `--delay 0.5 --timeout 5`, exit 3 at the end).

### Observation, not a failure of the specification

`probe2-d898327.log`, case D: when only the `uv` launcher is killed and its pipes stay open and unread, the two
python processes live on, report the next save into the dead pipe and record it as reported; the next one-shot
run says `no change in 4 s`, so that save is lost. The script itself was not killed, which is what S5 states. The
one-shot wait has the same shape but ends after 540 s; a stream does not end. No such process was left after the
Driver's `Monitor` run (`Get-CimInstance Win32_Process` filtered on `watch.py` at 13:55 listed only this probe's
processes), so Claude Code's `TaskStop` did not do this. A monitor expiry was not tried. Worth a follow-up
decision by the Driver.

## 3. Skill text: PASS

`cat skills/review/SKILL.md`, `wc -l`: 103 lines (limit 160); `grep -c -P '[^\x00-\x7F]'`: 0.

Step 2 has every point of specification section 2: the per-line tool first (`Monitor` as an example only),
`--stream`, longest duration, no `--timeout`, step 3 for each report then keep listening, no second watcher, a
report in several notifications, parts at `changed:` or `deleted:`; otherwise the one-shot wait as a blocking
shell call, never in the background, with its timeout and exit codes 0 and 3; `--fresh` on the first start only;
exit 2 or a `watch: cannot read` line stops the review; restart without `--fresh` otherwise. Steps 4 and 7 stop a
running stream with the tool's own stop. Step 6 is unchanged.

## 4. Tests: PASS

- Head: `uv run --no-sync --group requirements python -m pytest test/build/test_review_skill.py -q`:
  `52 passed in 59.42s`.
- Base: `git archive origin/main skills` (9e20055e) plus the head's test file, same command:
  `10 failed, 42 passed` (`base-tests-d898327.log`). The 10 failures are the 10 new tests.
- The diff of the test file only adds lines.

## 5. Requirements: PASS

- `okfreq validate requirements --check-links`: exit 0 (the W2 warnings shown are in files the CR does not touch).
- `okfreq update-coverage requirements --check`: `0 files would change`, exit 0.
- `scripts/requirements_log.py --check`: `requirements-log: passed`.
- `just requirements-ids-check`: `passed (0 ids added, 33 refs compared)`.
- `okfreq trace --json`: SwRS-232 S1 to S6 each have a test marker (S5 at line 413 onward, S6 at line 529);
  SwRS-234 S1 too.
- SwRS-232 text, description, S4, S5, S6 and SwRS-234 text, description, S1 hold the clauses of specification
  section 4; `log.md` has a 2026-12-10 entry; the CHANGELOG line is under `## Unreleased` with CR and PR.

## 6. CI and preflight: PASS (read, not rerun)

- `gh pr checks 672`: `checks`, `security`, `static`, `static-windows`, `viewer-graph`, `visual-scope` pass; the
  others are `skipping`. `gh run view 48547387125`: event `pull_request`, head d898327, `success`.
- `work/gates/preflight-d898327.log`: first line d89832750af7...; `ci-static: passed`, `security-scan: passed`
  (blocking findings 0, failures 0), `ci-security: passed`.
- `git diff --stat 64e795d d898327`: `CHANGELOG.md` only. `out/reports/check/unit.log`: `tests 6259`, `fail 0`,
  `skipped 4`; `release-tests.log`: `732 passed`.

## 7. Manual run, against the PR body's account: PASS, with a stated limit

`work/manual-monitor-run.md` supports each statement: saves at 13:28:56 and 13:29:59, reports at 13:29:00 and
13:30:02 (4 s and 3 s), one process, second diff against the first, first report in two notifications, stopped
with `TaskStop`, slash command not invoked. Not rerun: the Verifier has no `Monitor` tool.

Limit: the specification's Evidence asks for the run through `/markdown-okf-schema-studio:review`, the agent
choosing the stream from the skill and stopping it when asked to leave. That was not done. The body says the
command was not invoked, so it is disclosed.

## 8. Posted PR title and body: FAIL

Body saved in `verifier/evidence/pr-body-posted.md`. Title `feat: stream review changes to agents with a monitor
tool` fits the diff. Draft: true. The Mermaid fence parses (`node verifier/parse-mermaid.mjs`: `flowchart-v2`).
No internal id in the body. Human and autonomous decisions match `02-answers.md`.

False statement, in Test plan: "CI green at d898327 (the visual and real-window jobs are skipped: no path of
theirs changed)". The real-window jobs have no path list and never run on a pull request:
`.github/workflows/ci.yml` ("Heavy: the real VS Code window tests. They run on every push to main and never on a
pull request"; `integration`, `acceptance` and `stress` need `release-check`, which runs only on a push to main),
and AGENTS.md says the same. Only the visual jobs are skipped by path (`scripts/visual-scope-paths.txt`). A
reviewer would believe a change of the right path would have run the real-window jobs here.

Wording: Test plan: "CI green at d898327 (the visual and real-window jobs are skipped: no path of theirs changed)" -> "CI green at d898327 (the visual jobs are skipped: no path of theirs changed; the real-window jobs do not run on a pull request)"

NOT VERIFIED
