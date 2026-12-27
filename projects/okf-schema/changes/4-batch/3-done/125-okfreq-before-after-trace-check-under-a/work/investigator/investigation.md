# CR-125 investigation (base 6740cb9)

Smallest change: count markers in `marker_scan` (before the two dedupes, key `marker_counts` last); new pure module `okfreq/trace_compare.py`; thin `trace-compare` command; tests, SwRS-OKFSCHEMA-OKFREQ-021, docs, skill, showcase.
Questions for the user: open: none (Q1 A and Q2 A settled).
Risks (details below):
- R1 redirected Windows output: a path outside cp1252 gives a traceback with exit 1 (reproduced on a click probe).
- R2 the YAML reader raises errors that are not `YAMLError`; details are multi-line.
- R3 marker lines in new fixtures or skill text are scanned as this repository's own markers.
- R4 two values derive from what changes: the 9 JSON keys and the 14 showcase outcomes.
- R5 small gaps in the specification, decided below.
- R6 `just preflight` on Windows rewrites a Linux-only SVG.
- R7 exit code: `_HelpGroup` turns a `RequirementError` into exit 1.

## Files and entry points

| File | Change |
|---|---|
| `src/okf_schema/okfreq/core.py`, `marker_scan` (line 2124) | Start `counts` with every ID of `requirements`, three verbs, `files` and `fragments` empty. In the match loop, after `relative` and before the `scenario_markers` and `seen_markers` dedupes, count when `identifier in requirements`; fragment only when the target is not `implemented`. Put `marker_counts` after `warnings`. Docstring key list and `versionchanged:: 0.22.0` |
| `src/okf_schema/okfreq/trace_compare.py` (new) | `read_trace(path)`, `read_mapping(path)`, one BOM-aware decode (UTF-16 BOM, else `utf-8-sig`), pure `compare_traces(before, after, mapping)` that returns the lines and the three counts of the OK line, and raises on an old ID unknown to `before` (the command adds the file name) |
| `src/okf_schema/okfreq/cli.py` (next to `trace`, line ~470) | `trace-compare BEFORE AFTER --mapping FILE`, `click.Path(exists=True, dir_okay=False)`; unusable input as a `ClickException` with `exit_code = 2`; differences `ctx.exit(1)` |
| `tests/test_okfreq_trace_compare.py` (new), `tests/test_okfreq_acceptance_paths.py:258`, `tests/test_examples.py:38` | New tests with `#S<n>` markers; one key; 14 to 15 |
| `requirements/config.yml`, `requirements/tiers/` | Test file in `test_dirs` of `okfreq`; `okfreq new swrs` (next number 021) with `scenarios:`; new scenario S4 in `-003`; `log.md` |
| `examples/okfreq-examples/showcase.py`, `README.md` | Outcome `trace_compare` in its own disposable folder |
| `docs/source/reference/okfreq-cli.md`, `okfreq-acceptance-paths.md` (line 279), `explanation/project-feature-coverage.md`, `skills/okfreq/{SKILL.md,references/operations.md}`, `skills/okfreq-gardening/SKILL.md` (line 136) | As specification section 4 |
| Reviewed, no change expected | `report()` picks scan keys one by one (core.py ~3630), so reports, manifest and `format_version` do not move; `retire` and `html_model` read named keys; `data/`, `DEFAULT_CONFIG`; `okf-rec` pages and `README.md` show `trace` and at most its `scenario_markers` |

## Risks

### R1 Output encoding

`okfreq` does not reconfigure stdout (only `okf_schema/cli.py:62` does). On this host a redirected Python 3.12 stdout is cp1252, and `click.echo` of `tests/test_日.py` raised `UnicodeEncodeError` (probe `work/scratch/probe_yaml.py`). Encode each result line for the stream with `backslashreplace`; test with `CliRunner(charset="cp1252")`. Error lines go to stderr, which already escapes.

### R2 Reading the mapping

Probed on ruamel.yaml 0.19.1: a date such as `2026-13-45` and `!!int x` raise `ValueError`, deep nesting `RecursionError`; int, date, null and list keys load without error. Composing nodes (`YAML(typ="safe", pure=True).compose`) and checking tags constructs no value and gives the key text for "is there twice". In JSON use `object_pairs_hook`. Catch `OSError`, `ValueError`, `YAMLError`, `RecursionError`; join DETAIL to one line. In trace counts, refuse `bool` and values below 1.

### R3 Self-scan

The new test file and `skills/okfreq` are scanned. A line that starts with `@implements_req`, `@tests_req` or `@accepts_req` (bare or commented, in a triple-quoted fixture or a skill code block) counts, and breaks `test_live_requirements...` and C11. Build fixtures with `\n` inside one-line strings; use unknown IDs nowhere at a line start.

### R4 Derived values

Nine JSON keys: docstring example of `marker_scan`, `test_okfreq_acceptance_paths.py:258-266` (searched; `test_project_contract` lists report keys, unaffected). 14 outcomes: `tests/test_examples.py:38`; the README of the examples lists them. The repeated-marker tests compare single keys, not whole scans.

### R5 Specification gaps, decided here

- `N mapped`: the number of entries in the mapping file, `null` ones included.
- Verbs inside `had N markers (...)`: implements, tests, accepts, verbs at zero left out. The table's example shows "tests 2, implements 1"; it is read as a placeholder.
- "1 marker" when the number it follows is 1.
- A `null` or renamed old ID that still has markers: one "still has" line (`mapped to null but still has N markers` for `null`), beside the "had" line when both apply.
- An unmapped ID that nothing joins and is gone: "disappeared"; one that others join: "not in the after file".
- Empty key: "is not a mapping of old ID to new ID"; empty value: "must map to one ID or to null". `marker_counts` that is not an object: "is not the output".
- Sort on `(natural_key(id), id)` and sort file names and `S<n>` by number: sets must not decide the order.

### R6 Gate on this host

No `.venv` in the worktree: `uv sync --python 3.12 --all-groups --all-extras`. `just preflight` rewrites `examples/okfreq-examples/dist/requirements-use-case-diagram.svg`, which the recipe says not to commit from Windows; review `CHANGELOG.md` too.

### R7 Exit code

The command must catch the module's error itself (or the error must be a `ClickException`); a `RequirementError` subclass that escapes leaves with 1, which reads as "differences". An unexpected traceback also exits 1, hence R1 and R2.

## Evidence plan

Kind: a new command and one added JSON key. Text only, nothing visual: no screenshot; the project names no screenshot guideline. Technique: terminal transcripts from real commands on a disposable project under `work/scratch`, with the scratch prefix replaced by `<scratch>` (the absolute path holds the home folder). The tool under test is the one built from the head; "before" is `uvx --python 3.12 --from "git+file:///C:/Users/gaeta/Projets/okf-schema@5bfe42a" okfreq`.

### Host matrix (C9)

This host has Git Bash, Windows PowerShell 5.1 and cmd; no PowerShell 7, WSL or Docker.

| Cell | How the trace is saved | Bytes | Real shell here | Proven by |
|---|---|---|---|---|
| H1 Git Bash | `>` | UTF-8, no mark, CRLF | yes | V3 |
| H2 Linux | `>` | UTF-8, no mark, LF | no | V3 (bytes written), CI ubuntu |
| H3 macOS | `>` | same as H2 | no | V3 (bytes), CI macOS (never blocks) |
| H4 PowerShell 7 | `>` | UTF-8, no mark | no (absent) | V3 (bytes); the shell itself cannot be shown |
| H5 adds the mark | PowerShell 5.1 `Set-Content -Encoding utf8` | UTF-8 with mark | yes | V3 |
| H6 Windows PowerShell 5.1 | `>` | UTF-16 LE with mark, CRLF | yes | V3; CI windows runs the byte test |
| H7 UTF-16 BE with mark | not a shell of the list | "UTF-16 with it" | no | unit test (CI), V3 bytes |
| H8 Windows, output redirected, a path outside cp1252 | not input: output | cp1252 stdout | yes | V4 |

Every input cell covers both traces; H1, H5 and H6 also read the mapping.

### Verifier flows

| Flow | Shows | Claims |
|---|---|---|
| V1 before and after | 5bfe42a: `trace-compare` is "No such command" and `trace --json` has no `marker_counts`; head: both there | - |
| V2 same project, both versions | Head JSON minus `marker_counts` equals 5bfe42a's, key order included; counts exact (repeat in one file, two files, fragments, accepts, empty, upper tier, unknown ID); the 5bfe42a file is the real old trace, refused with exit 2, as before and as after | C1, C2, C6 |
| V3 host shells | H1, H5, H6 in the real shell, first bytes shown, then OK and exit 0; H2 to H4 and H7 from byte-written files | C9 |
| V4 results | Rename, merge, join, null, unmapped; swap; `{}`; one case per difference line, the repeated marker and `#S1` to `#S2` included; Q1 A and Q2 A; JSON and YAML mapping; the H8 path | C3, C4, C5, C8, C15 |
| V5 unusable input | Each row: one `Error:` line, exit 2, empty stdout; missing file and option; hashes and file list of the folder equal after OK, difference and error | C7, C10 |
| V6 this repository | `trace requirements --json` to scratch: number of entries equals the number of requirements; itself under `{}` is OK; one count lowered gives exit 1 and names it | C11 |
| V7 shipped surfaces | `showcase.py` prints `trace_compare`; `install-skills` into scratch holds command, mapping and exit codes, no link to `docs/` or `src/`; C14 and the refresh's second run cited from the gate log | C12, C13, C14 |

The test suite is the gate's and CI's, not the Verifier's. Cannot be shown here: a real Linux, macOS or PowerShell 7 shell saving the file.
