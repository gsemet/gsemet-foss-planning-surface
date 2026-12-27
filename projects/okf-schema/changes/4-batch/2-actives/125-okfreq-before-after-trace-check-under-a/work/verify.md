# CR-125 verification: VERIFIED

Head: 10f314113f0677e591540a6b0be225ee848d0c22
open: none
C1 to C15 proved again at this head, on the merged result (base 661a085); no claim is carried or UNVERIFIED.
Gate: work/gates/20261227-010927.log (`just preflight` pass at 10f3141). CI at 10f3141: four jobs pass.

## Context

- Head judged: 10f314113f0677e591540a6b0be225ee848d0c22 (`git rev-parse HEAD`; `git status --porcelain` empty). PR 105 `headRefOid` is the same, base `main`, `MERGEABLE`, draft.
- `okfreq` below is `<worktree>/.venv/Scripts/okfreq.exe` (imports `<worktree>/src`, Python 3.12.10). "Before" is `5bfe42a` through `uvx`.
- The earlier verdict (74cae2f) is not reused: every run below was made again. Transcripts: `work/verifier/evidence/` (index and replay: `before-after.md`); drivers: `work/verifier/`. The drivers reported `FAILS: 0`.
- `v7-merged-result.log` had two failed checks on its first run, from my probe: `okfreq new` makes draft requirements, which `W006` ignores. Made `proposed`, the rerun has `FAILS: 0`.
- Gate log first line: `gate CR-125 branch chantier/batch-03/cr-125-okfreq-before-after-trace-check-under-a- head 10f314113f0677e591540a6b0be225ee848d0c22`; last line: `result: pass at 10f3141...`.
- `$CHANTIER handoff CR-125`: `[x] long gate passed`, `[ ] verdict VERIFIED`.
- `gh pr checks 105`: `preflight (3.12)`, `preflight (3.13)`, `macos`, `cross-platform (windows-latest)` pass; `publish-requirements-site` and `tag-release` skipping.

## The move from 74cae2f

(10f3141) `git range-diff d9831ec..74cae2f 661a085..10f3141`: the CR's commit differs only where the conflicts were (showcase, its README, `tests/test_examples.py`, `requirements/tiers/log.md`); two commits added.
- `cedae78`: one assertion of `tests/test_okfreq_trace_compare.py` compares `sorted(...)`. It passes on the Linux and macOS jobs at this head.
- `10f3141`: one `CHANGELOG.md` line, `**okfreq**: prove no trace evidence was lost after a renumbering`.

(10f3141) The merged result, `probe_merged.py` (`v7-merged-result.log`): a project with a SwRS with no marker and a `test_dirs` folder outside the project.
- `trace --json` keys: the 9 of 661a085, then `marker_counts`; without it, the standard output equals that of 661a085, text and order (this project and this repository's bundle).
- `warnings`: `scope away: a folder of test_dirs outside the project is not scanned`; its markers are not in `marker_counts`; the unmarked SwRS is listed with empty entries.
- `okfreq validate`: `W006 ... SwRS-default-002 has no implementation marker ... and no test marker`, exit 0; with `missing_markers: error`, exit 1. `trace --json` output is the same in both states.
- `trace-compare` on these traces: OK with itself, exit 0; one repeated marker removed: `SwRS-default-001: implements: 2 markers before, 1 after`, exit 1.

## Claims

### marker_counts

C1 (10f3141): exact `marker_counts` - pass
Command: `okfreq trace requirements --json` on a project with 2 StRS, 2 SwRS, repeated markers and a second scope reading the same folders (`v2-counts-and-compatibility.log`).
Output: `CHECK pass: C1 marker_counts equals the expected dict, in load order` (SwRS-default-001 `implements.files {"src/export.py": 2}`, `tests.files {"tests/test_a.py": 2, "tests/test_b.py": 1}`, `fragments {"S1": 2}`; StRS `tests #S2: 1`, `accepts #S1: 1`; requirements with no marker listed empty); `CHECK pass: C1 unknown ID absent from marker_counts, present in missing_ids`.

C2 (10f3141): readers of the JSON are not broken - pass
Command: the same project traced by 5bfe42a and by the head; this repository's bundle too (`v1-before-after.log`, `v2-counts-and-compatibility.log`).
Output: 9 keys in the same order, `marker_counts` last and only at head; `CHECK pass: C2 head JSON minus marker_counts == 5bfe42a stdout, text and key order` (both projects); `summary line unchanged`; `generate-report: format_version base=3 head=3; keys equal: True; content equal without generated_*: True`.
Command: `git diff 661a085..10f3141 -- tests/test_okfreq_acceptance_paths.py src/okf_schema/okfreq/core.py`
Output: the test list gains `"marker_counts",` only; the docstring list of `marker_scan` gains `'marker_counts'` only.

### Comparison

C3 (10f3141): preserved evidence gives the OK line and exit 0 - pass
Command: `okfreq trace-compare before.json after.json --mapping map.yml` on real traces (`v4-results.log`).
Output, exit 0 each:
- rename, merge, join of an existing ID, `null` without marker, unmapped: `OK: 8 requirements before, 5 after, 5 mapped; files, marker counts and scenario fragments are the same.`
- swap of two IDs: `OK: 3 requirements before, 3 after, 2 mapped; ...`
- `{}` on equal traces: `OK: 3 requirements before, 3 after, 0 mapped; ...`

C4 (10f3141): each difference line, exact text, exit 1 - pass
Command: same, one case per line of the table (`v4-results.log`).
Output (each exit 1, `1 difference in 1 requirement.` unless shown):
- `SwRS-default-006 (from SwRS-default-001, SwRS-default-002): tests: file lost: tests/test_a.py`
- `SwRS-default-006 (from SwRS-default-001): implements: file added: src/b.py`
- `SwRS-default-006 (from SwRS-default-001): tests: 5 markers before, 4 after` (repeated marker removed, file keeps another)
- `SwRS-default-006 (from SwRS-default-001): tests #S2: 2 markers before, 1 after`
- `#S1` moved to `#S2` only: `SwRS-default-001: tests #S1: 1 marker before, 0 after`, `... tests #S2: 0 markers before, 1 after`, `2 differences in 1 requirement.`
- `SwRS-default-006 (from SwRS-default-001): not in the after file`
- `SwRS-default-002: disappeared, and the mapping does not name it`
- `SwRS-default-006: appeared, and the mapping does not name it`
- `SwRS-default-001: mapped to null but had 3 markers (implements 1, tests 2)`
Remark, not judged a failure: the specification's table shows `(tests 2, implements 1)` in that last example. The command orders the verbs implements, tests, accepts, the order the specification gives for lines.

C5 (10f3141): a requirement with no marker that disappears or appears is listed - pass
Command: same, `{}` mapping (the two `C4/C5` cases of `v4-results.log`).
Output: `SwRS-default-002: disappeared, ...` and `SwRS-default-006: appeared, ...`, exit 1.

C6 (10f3141): a trace made by 0.21.0 is refused, as before file and as after file - pass
Command: `okfreq trace-compare old.json new.json --mapping empty.yml`, then `new.json old.json` (`old.json` written by 5bfe42a itself).
Output, both: `Error: old.json has no marker counts: it was made by an older okfreq. Run "okfreq trace --json" again with this version, on the same state of the project.`, exit 2 (`CHECK pass: C6 refused as before`, `... as after`).

C7 (10f3141): every other unusable input - pass
Command: `okfreq trace-compare ...` once per row (`v5-unusable-input.log`).
Output, each exit 2, one `Error:` line, empty standard output, no traceback: not a trace (list, object), unreadable marker counts for an ID, unreadable JSON trace and mapping, unreadable YAML, not a mapping (yml, json), list or number value, number key, old ID twice (yml, json), unknown old ID, each with the exact message of the table; missing file, missing `--mapping`, missing mapping file: exit 2.
Beyond the table (`hostile-input.log`): the hostile mappings and traces exit 2 with no traceback; a surrogate ID gives an ordinary difference, exit 1.

C8 (10f3141): JSON and YAML mappings give the same result - pass
Command: every case of `v4-results.log` rerun with `--mapping map.json`; host cells with `map.yml` and `map.json`.
Output: `CHECK pass: ...: map.json gives the same output and exit code` for every case; same blocks in `host-git-bash.log` and `host-powershell-5.log`.

C9 (10f3141): host matrix, how a shell saves the trace - pass
Commands: `bash verifier/mx_h1.sh`, `powershell.exe -NoProfile -File verifier/mx_ps.ps1` (with `PYTHONIOENCODING` removed: this session sets `utf-8`, which hid cp1252 in a first run), `python verifier/mx_bytes.py`, `cmd.exe /d /c verifier\mx_cmd.cmd`.
Output: each cell `OK: 6 requirements before, 4 after, 4 mapped; ...` exit 0, and on the lossy trace `... tests: 3 markers before, 2 after`, `... tests #S1: 2 markers before, 1 after`, `2 differences in 1 requirement.` exit 1.

| Cell | How saved | First bytes | Proof |
|---|---|---|---|
| Git Bash 5.3 | `>` | `7b 0d 0a` | real shell |
| Windows PowerShell 5.1.26100, `>` | UTF-16 with mark | `ff fe 7b 00` | real shell |
| Windows PowerShell 5.1, `Set-Content -Encoding utf8` | UTF-8 with mark | `ef bb bf 7b` | real shell |
| `cmd.exe`, `>` | - | - | real shell |
| UTF-8 without mark, LF and CRLF (Linux, macOS, PowerShell 7), UTF-16 BE | written bytes | `7b 0a`, `7b 0d 0a`, `fe ff` among them | bytes only, as C9 asks |
| Redirected output with a path outside cp1252, Git Bash and PowerShell 5.1 (`cp1252`) | `>` | - | real shell: `file lost: src/a\u2192b.py`, exit 1, no traceback |

No real Linux, macOS or PowerShell 7 shell saved a file.

C10 (10f3141): the command changes no file - pass
Command: OK run, difference run and error run in one folder, names, sha256 and mtime taken before and after (`v5-unusable-input.log`).
Output: `exit codes [0, 1, 2]; 19 files before, 19 after; names, sha256 and mtime equal: True`.

### Project surfaces

C11 (10f3141): this repository's bundle - pass
Command: `okfreq trace requirements --json`; `okfreq trace-compare self.json self.json --mapping e.yml`; then with one count lowered (`v6-this-repository.log`).
Output: 42 requirement documents, 42 `marker_counts` entries, same IDs; `OK: 42 requirements before, 42 after, 0 mapped; ...` exit 0; `SwRS-OKFSCHEMA-OKFREQ-021: tests: 17 markers before, 16 after`, `1 difference in 1 requirement.`, exit 1.

C12 (10f3141): example refresh and showcase - pass
Command: `just refresh-okfreq-examples` inside `just preflight` (gate log `20261227-010927.log`, not rerun).
Output: `showcase.py` prints 16 outcomes, the base's `missing_markers` and `"trace_compare": "a renumbered requirement keeps every file and marker; a dropped marker is reported"` both among them; then `3 passed`, `4 requirements, 0 errors, 0 warnings`.
No diff: the run started from the committed files and the worktree is clean at this head.

C13 (10f3141): installed skills - pass
Command: `okfreq install-skills <scratch>/v3/sk`; search of `sk` for `trace-compare`, `marker_counts`, `docs/`, `src/okf_schema`.
Output: `installed: okfreq`, `okfreq-gardening`, `okfreq-setup`; `okfreq/references/operations.md` section "Check traces after renumbering or merging" gives the command, the mapping format, exit codes 0, 1 and 2 and an action per difference line; `okfreq/SKILL.md:152` routes to it; `okfreq-gardening/SKILL.md:152` names `marker_counts`; no match for `docs/` or `src/okf_schema`.

C14 (10f3141): requirement checks and preflight - pass
Command: `just preflight` (gate log, not rerun).
Output: `okfreq lint requirements --check --check-links --project-root .`: `0 indexes would change`, `0 requirement OKF projections would change`; `okfreq update-coverage requirements --check`: `0 files would change`; `2596 passed, 16 skipped`; `result: pass at 10f3141...`.
`SwRS-OKFSCHEMA-OKFREQ-021` (`proposed`, derives from StRS-001) lists `cli.py` and `trace_compare.py` in `implemented_in_files`; `tests/test_okfreq_trace_compare.py` is in the scope's `test_dirs`.

C15 (10f3141): Q1 and Q2 each have a test of their exact result - pass
Command: gate log, `PASSED tests/test_okfreq_trace_compare.py::...`; real runs in `v4-results.log`.
Output: PASSED `test_each_difference_has_its_line[null-still-has-markers]`, `[renamed-still-has-markers]` (Q1), `test_markers_moved_on_a_real_project_compare_equal`, `test_a_mapping_that_cannot_be_applied_is_refused[unknown-old-id]` (Q2).
Real runs: `SwRS-default-001: mapped to SwRS-default-006 but still has 1 marker` exit 1; old ID kept with no marker, also after `okfreq supersede`: `OK: ...` exit 0; `Error: typo.yml: SwRS-default-099 is not in the before file.` exit 2.

### Section 4 of the specification (no claim number)

(10f3141) `git diff --stat 661a085..10f3141`: 21 files: the reference pages `okfreq-cli.md` and `okfreq-acceptance-paths.md`, one row in `project-feature-coverage.md`, the three skill files, SwRS-003 scenario, SwRS-021, `test_dirs`, `log.md`, showcase and its README, and the `CHANGELOG.md` line above. Shipped guideline and `DEFAULT_CONFIG` are not in the diff. The pull request description was not judged (full pass).
