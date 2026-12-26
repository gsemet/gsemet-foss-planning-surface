# CR-125 verification: VERIFIED

Head: 74cae2f7118558e26c882d166124c9e5c23bbcf1
open: none
C1 to C15 proved at this head; no claim is carried or UNVERIFIED.
Gate: work/gates/20261226-213401.log (`just preflight` pass at 74cae2f). CI: no check listed.

## Context

- Head judged: 74cae2f7118558e26c882d166124c9e5c23bbcf1 (`git rev-parse HEAD`; `git status --porcelain` empty). PR 105 `headRefOid` is the same.
- `okfreq` below is `<worktree>/.venv/Scripts/okfreq.exe` (editable install of the worktree, Python 3.12.10). "Before" is `5bfe42a` through `uvx`.
- Transcripts and the drivers that made them: `work/verifier/evidence/` (index and replay: `before-after.md`) and `work/verifier/`.
- Gate log first line: `gate CR-125 branch chantier/batch-03/cr-125-okfreq-before-after-trace-check-under-a- head 74cae2f7118558e26c882d166124c9e5c23bbcf1`; last line: `result: pass at 74cae2f...`.
- `$CHANTIER handoff CR-125`: `[x] long gate passed`, `before first push at 74cae2f: just preflight (long gate): pass`.
- CI: `gh pr checks` / `gh pr view 105 --json statusCheckRollup` gives `"statusCheckRollup":[]` (`ci.yml` runs on pull requests to main only).

## Claims

### marker_counts

C1 (74cae2f): exact `marker_counts` - pass
Command: `okfreq trace requirements --json` on a project with 2 StRS, 2 SwRS, repeated markers and a second scope reading the same folders (`v2-counts-and-compatibility.log`).
Output: SwRS-default-001 `implements.files {"src/export.py": 2}`, `fragments {}`; `tests.files {"tests/test_a.py": 2, "tests/test_b.py": 1}`, `fragments {"S1": 2}`; StRS-default-001 `tests #S2: 1`, `accepts #S1: 1`; the two requirements with no marker listed empty; `NOPE-1` absent from `marker_counts`, present in `missing_ids`. `CHECK pass: C1 marker_counts equals the expected dict, in load order`.

C2 (74cae2f): readers of the JSON are not broken - pass
Command: the same project traced by 5bfe42a and by the head; also this repository's bundle (`v1-before-after.log`, `v2-counts-and-compatibility.log`).
Output: 9 keys in the same order, `marker_counts` last and only at head; head JSON without it equals the 5bfe42a standard output, text and order (both projects); `implemented: 1; tested: 1; accepted: 1; missing IDs: 1` identical; `generate-report` `format_version` 3 and 3, same content without `generated_*`.
Command: `git diff d9831ec 74cae2f -- tests/test_okfreq_acceptance_paths.py src/okf_schema/okfreq/core.py`
Output: the test list gains `+"marker_counts",` only; the docstring list of `marker_scan` gains `'marker_counts'` only.

### Comparison

C3 (74cae2f): preserved evidence gives the OK line and exit 0 - pass
Command: `okfreq trace-compare before.json after.json --mapping map.yml` on real traces (`v4-results.log`).
Output, exit 0 each:
- rename + merge + join of an existing ID + `null` without marker + unmapped: `OK: 8 requirements before, 5 after, 5 mapped; files, marker counts and scenario fragments are the same.`
- swap of two IDs: `OK: 3 requirements before, 3 after, 2 mapped; ...`
- `{}` on equal traces: `OK: 3 requirements before, 3 after, 0 mapped; ...`

C4 (74cae2f): each difference line, exact text, exit 1 - pass
Command: same, one case per line of the table (`v4-results.log`).
Output (each exit 1, then `1 difference in 1 requirement.` unless shown):
- `SwRS-default-006 (from SwRS-default-001, SwRS-default-002): tests: file lost: tests/test_a.py`
- `SwRS-default-006 (from SwRS-default-001): implements: file added: src/b.py`
- `SwRS-default-006 (from SwRS-default-001): tests: 5 markers before, 4 after` (repeated marker removed, file keeps another)
- `SwRS-default-006 (from SwRS-default-001): tests #S2: 2 markers before, 1 after`
- `#S1` moved to `#S2` only: `SwRS-default-001: tests #S1: 1 marker before, 0 after`, `... tests #S2: 0 markers before, 1 after`, `2 differences in 1 requirement.`
- `SwRS-default-006 (from SwRS-default-001): not in the after file`
- `SwRS-default-002: disappeared, and the mapping does not name it`
- `SwRS-default-006: appeared, and the mapping does not name it`
- `SwRS-default-001: mapped to null but had 3 markers (implements 1, tests 2)`
Remark, not judged a failure: the specification's table shows `(tests 2, implements 1)` in that last example. The command and the reference page both order the verbs implements, tests, accepts, the order the specification gives for lines.

C5 (74cae2f): a requirement with no marker that disappears or appears is listed - pass
Command: same, `{}` mapping (`v4-results.log`, the two `C4/C5` cases).
Output: `SwRS-default-002: disappeared, and the mapping does not name it` and `SwRS-default-006: appeared, and the mapping does not name it`, exit 1.

C6 (74cae2f): a trace made by 0.21.0 is refused, as before file and as after file - pass
Command: `okfreq trace-compare old.json new.json --mapping empty.yml`, then `new.json old.json` (`old.json` written by 5bfe42a itself).
Output, both: `Error: old.json has no marker counts: it was made by an older okfreq. Run "okfreq trace --json" again with this version, on the same state of the project.`, exit 2.

C7 (74cae2f): every other unusable input - pass
Command: `okfreq trace-compare ...` once per row (`v5-unusable-input.log`).
Output, each exit 2, one `Error:` line, empty standard output, no traceback:
- `notatrace.json is not the output of "okfreq trace --json".` (list and object)
- `badcounts.json has unreadable marker counts for SwRS-default-001.`
- `cut.json cannot be read as JSON: Expecting property name ...` (also a mapping, and `cannot be read as YAML`)
- `list.yml is not a mapping of old ID to new ID.` (also `.json`)
- `list-value.yml: SwRS-default-001 must map to one ID or to null.` (also a number)
- `number-key.yml: the ID 12 must be a text; put it in quotes.`
- `twice.yml: SwRS-default-001 is there twice.` (also `twice.json`)
- missing file, missing `--mapping`, missing mapping file: Click usage error, exit 2.
Beyond the table (`hostile-input.log`): 19 hostile inputs (alias cycle, tags, deep nesting, binary, UTF-16 without mark, NaN, empty) exit 2 with no traceback; a surrogate ID gives an ordinary difference, exit 1.

C8 (74cae2f): JSON and YAML mappings give the same result - pass
Command: every case of `v4-results.log` rerun with `--mapping map.json`; host cells with `map.yml` and `map.json`.
Output: `CHECK pass: ...: map.json gives the same output and exit code` for every case; identical blocks in `host-git-bash.log` and `host-powershell-5.log`.

C9 (74cae2f): host matrix, how a shell saves the trace - pass
Commands: `bash verifier/mx_h1.sh`, `powershell.exe -NoProfile -File verifier/mx_ps.ps1`, `python verifier/mx_bytes.py`. Each cell compares a preserving trace and a lossy one.
Output: each cell `OK: 6 requirements before, 4 after, 4 mapped; ...` exit 0, and on the lossy trace `... tests: 3 markers before, 2 after`, `... tests #S1: 2 markers before, 1 after`, `2 differences in 1 requirement.` exit 1.

| Cell | How saved | First bytes | Proof |
|---|---|---|---|
| Git Bash 5.3 | `>` | `7b 0d 0a` | real shell |
| Windows PowerShell 5.1.26100, `>` | UTF-16 with mark | `ff fe 7b 00` | real shell |
| Windows PowerShell 5.1, `Set-Content -Encoding utf8` | UTF-8 with mark | `ef bb bf 7b` | real shell |
| UTF-8 without mark, LF and CRLF (Linux, macOS, PowerShell 7), with mark, UTF-16 BE | written bytes | `7b 0a`, `7b 0d 0a`, `fe ff` among them | bytes only, as C9 asks |
| Redirected output with a path outside cp1252, Git Bash and PowerShell 5.1 | `>` | - | real shell: `file lost: src/a\u2192b.py`, exit 1, no traceback |

No real Linux, macOS or PowerShell 7 shell was run.

C10 (74cae2f): the command changes no file - pass
Command: OK run, difference run and error run in one folder, names, sha256 and mtime taken before and after (`v5-unusable-input.log`).
Output: `exit codes [0, 1, 2]; 19 files before, 19 after; names, sha256 and mtime equal: True`.

### Project surfaces

C11 (74cae2f): this repository's bundle - pass
Command: `okfreq trace requirements --json`; `okfreq trace-compare self.json self.json --mapping e.yml`; then with one count lowered (`v6-this-repository.log`).
Output: 42 requirement documents, 42 `marker_counts` entries, same IDs; `OK: 42 requirements before, 42 after, 0 mapped; ...` exit 0; `SwRS-OKFSCHEMA-OKFREQ-021: tests: 17 markers before, 16 after`, `1 difference in 1 requirement.`, exit 1.

C12 (74cae2f): example refresh and showcase - pass
Command: `just refresh-okfreq-examples` (run by `just preflight`, gate log).
Output: `uv run --no-sync -- python examples/okfreq-examples/showcase.py` prints 15 outcomes, the last `"trace_compare": "a renumbered requirement keeps every file and marker; a dropped marker is reported"`; then `3 passed`, `4 requirements, 0 errors, 0 warnings`.
No diff: the run started from the committed files and left no content diff under `examples/` (`work/gates/preflight-byproducts.patch` holds `CHANGELOG.md` only; the handoff notes line endings there, restored), so a second run starts from the same content. The recipe was not run again by me.

C13 (74cae2f): installed skills - pass
Command: `okfreq install-skills <scratch>/v/sk`; `grep -rn -e trace-compare -e marker_counts sk`; grep for link targets under `docs/` or `src/`.
Output: `installed: okfreq`, `okfreq-gardening`, `okfreq-setup`; `okfreq/references/operations.md` section "Check traces after renumbering or merging" gives the command, the mapping format, exit codes 0, 1 and 2 and an action per difference line; `okfreq/SKILL.md:152` routes to it; `okfreq-gardening/SKILL.md:145` names `marker_counts`; no link to `docs/` or `src/` (grep exit 1).

C14 (74cae2f): requirement checks and preflight - pass
Command: `just preflight` (gate log, not rerun).
Output: `okfreq lint requirements --check --check-links --project-root .`: `0 indexes would change`, `0 requirement OKF projections would change`; `okfreq update-coverage requirements --check`: `0 files would change`; `2540 passed, 16 skipped`; docs `build succeeded`; `result: pass`.
`SwRS-OKFSCHEMA-OKFREQ-021` (`proposed`, derives from StRS-001) lists `cli.py`, `trace_compare.py` as implementation and `test_examples.py`, `test_okfreq_trace_compare.py` as tests; the markers are in those files.
Generated diffs reviewed: only the `CHANGELOG.md` heading, not part of this change.

C15 (74cae2f): Q1 and Q2 each have a test of their exact result - pass
Command: gate log, `grep "PASSED tests/test_okfreq_trace_compare.py"`; real runs in `v4-results.log`.
Output: PASSED `test_each_difference_has_its_line[null-still-has-markers]`, `[renamed-still-has-markers]` (Q1), `test_markers_moved_on_a_real_project_compare_equal` (old ID kept), `test_a_mapping_that_cannot_be_applied_is_refused[unknown-old-id]` (Q2).
Real runs: `SwRS-default-001: mapped to SwRS-default-006 but still has 1 marker` exit 1; old ID kept with no marker, also after `okfreq supersede`: `OK: ...` exit 0; `Error: typo.yml: SwRS-default-099 is not in the before file.` exit 2.

### Section 4 of the specification (no claim number)

(74cae2f) `git diff --stat d9831ec 74cae2f`: 20 files; reference pages `okfreq-cli.md` and `okfreq-acceptance-paths.md`, one row in `project-feature-coverage.md`, the three skill files, SwRS-003 scenario, SwRS-021, `test_dirs`, `log.md`, showcase and its README. Shipped guideline, `DEFAULT_CONFIG` and `CHANGELOG.md` are not in the diff. The pull request description was not judged (full pass).
