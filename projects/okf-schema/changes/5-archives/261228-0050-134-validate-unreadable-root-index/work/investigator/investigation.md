# CR-134 investigation

Smallest change: four warnings in `validator.py` with one shared set of their codes, one scan helper (fences, comments, headings), a `ValueError` catch in `formatter.lint_bundle`, three small CLI/okfreq edits, then the docs, requirements and tests of the spec.
Questions for the user: none.
Risk R1: the impossible date also crashes in the formatter, not only in the validator.
Risk R2: title-only test indexes get W27 (76 tests fail).
Risk R3: W25 and W26 are easy to place where an early return hides them.
Risk R4: the W27/W28 scan has no Markdown parser to lean on.
Risk R5: the how-to command of leftover 6 has two bad options, not one.
Risk R6: the worktree was rebased onto `origin/main` (`72b6d18`) during this investigation.

## Files and entry points

Source (`src/okf_schema/`, line numbers at `72b6d18`):

| Where | What goes there |
|---|---|
| `validator.py` L1-39 | code list "W1-W24" becomes W1-W28; add the shared set `{W25..W28}` |
| `validator.py` `bundle_version` L616-653 | catch `ValueError`, return `None` |
| `validator.py` beside `_report_unknown_version` L675, called at L1616-1617 and L1739 | W25 (own read of the root `index.md`); this covers `validate` and `validate-md --bundle-root` once each |
| `validator.py` `_validate_document` L1177, top | W26, before the returns at L1228-1245 |
| `validator.py` `validate_index` L1402 | W26 for the root index only; W27 for every index |
| `validator.py` `validate_log` L1511 | W28, skipped when W5 was given; `log_heading_findings` unchanged |
| `formatter.py` `lint_bundle` L446 | root `index.md` only: on `ValueError`, keep the text |
| `cli.py` `validate` L507 | new last line when a new code is present and there is no error |
| `okfkb/cli.py` L27, L343-364, docstring L310 | exempt set W19 + new codes; new success line; W19-only line unchanged |
| `okfreq/core.py` L3738-3741 | add W27 to `_OKF_IGNORED_CODES`, amend the comment |

- `_internal/yaml.extract_frontmatter` is shared by the formatter, API, projection, okfkb, okfreq and supersession: leave it. W26 compares the two raw lines itself; a closing `----` already matches its `\n---`.
- W27 predicate is "a concept at any depth" (`api._holds_concept` L1675), not `utils.has_concept_files`, which counts reserved files.
- Fence detection exists in `api._fence_flags` L1441, but `api` imports `validator`: move it under `_internal/` rather than copy it.
- `log.md` and a nested `index.md` keep `E3` alone (no W26). `lint` findings, `okfkb update` and `okfreq` need no wiring beyond the above: they go through `validate_bundle`.

Docs (the spec's list is complete for what I searched). Values derived from the old top code or the single exemption:

- `validator.py` L4; `docs/source/reference/validation-codes.md` L215 (heading "W0–W24", no anchor links to it) and L1014 (validation scope); `skills/okf-schema/SKILL.md` L45 and L363.
- "only W19": `README.md` L485, `how-to/setup-okfkb.md` L379, `reference/kb-commands.md` L12, L223, L275, `docs/spec/okf-kb.md` L38, L688, L763, L808, `okfkb/cli.py` L310.
- "warnings fail only with `--strict`": `reference/okf-schema-vs-spec.md` L332, `docs/spec/okf-schema.md` L844, `docs/source/specifications/okf-schema.md` L97.
- "OKF-compliant": `docs/source/index.md` L23.

Requirements: new `S10` in `SwRS-OKFSCHEMA-CORE-001` (S1-S9 exist, amend S6), new `S4` in `SwRS-OKFSCHEMA-OKFKB-004`, amend `SwRS-OKFSCHEMA-OKFREQ-014` S2.

## Risks

### R1 Second crash site

Measured at the base with `okf_version: 2026-13-45`: `validate`, `lint --check` and `okfkb validate` die in `bundle_version`; `okfkb update` and `lint` die in `formatter._load_round_trip` (catches `YAMLError` only). `index` and `list` already pass. Fixing the validator alone fails C3. Keep the catch to the root index, since a concept keeps its traceback.

`DuplicateKeyError` is a `YAMLError`, so it needs no extra catch. A `ValueError` has no `problem_mark`: that W25 message has no line number. For a `YAMLError`, file line = `problem_mark.line + 1`.

### R2 Tests that newly get W27

I ran the suite with a rough prototype of the four codes. Only W27 broke tests, 76 of them, all from four helpers:

| File | Helper | Failing |
|---|---|---|
| `tests/test_public_specs.py` | `ROOT_INDEX` L58, `add_indexes` L196, `_schema_bundle` L611 | 68 |
| `tests/test_okf03_rules.py` | `_index` L73 | 4 |
| `tests/test_cli_core.py` | `_bundle_with_schema_files` L761 | 3 |
| `tests/test_okf03_lint_output.py` | `_every_code_bundle` L462 | 1 |

With `add_indexes` writing real links, `test_public_specs.py` had one failure left, `test_w3_and_w22_are_two_findings` (`_schema_bundle`).

- `tests/fixtures/bundle/invalid/`: nine `subdir/index.md` (e1, e4, e5, w1 twice, w2, w3, w6, w7) get W27 and `e3-log-frontmatter/log.md` gets W28. No test fails from them; the spec still asks for real entries.
- `_every_code_bundle`: its `log.md` gives W5, so W28 needs the second bundle, like W25.
- No new code on `requirements/tiers`, the three example bundles, `data/kb`, or fresh `okf-schema init`, `okfkb init`, `okfreq init` (C9, C10 hold under the prototype). In `skills-evals/fixtures`, only `init-structure-trap` (expected).
- The other failures of that run are from my ad hoc environment (no Chromium, docutils not from `uv.lock`); they also fail without the prototype.

### R3 Early returns

- `_report_unknown_version` returns when the version is `None`, which is every W25 case. W25 must not sit behind it.
- Never closed: `extract_frontmatter` returns `None`, so W25 needs its own test (first line `---`, next non-blank line a `key:` line, no later line starting `---`).
- BOM: a `utf-8` read keeps `\ufeff` and `extract_frontmatter` returns `None`; test for it first.
- `_validate_document` returns early for W19 and `E1`: C4 asks W26 beside W19.

### R4 Scan details for W27 and W28

- `utils.MARKDOWN_LINK_RE` is inline links only; W27 also needs reference links, `<https://…>` and `<a href>`. No Markdown parser is a dependency; do not add one.
- A `---` under a list item or a blank line is a rule, not a setext heading.
- Also drop inline code spans before looking for a link, else `` `[a](b)` `` counts, a case the vs-spec page would not list.

### R5 How-to command

`docs/source/how-to/bootstrap-knowledge-base.md` L125 is `okfkb validate --strict --path knowledge/`. `okfkb validate` takes `[PATH]` only, so dropping `--strict` still leaves a failing command. Write `okfkb validate knowledge/`.

### R6 Base and environment

- `HEAD` is `72b6d18`, equal to `origin/main`; the reflog shows a rebase from `b4d4682`, not mine. The two trees are identical, so diff against `origin/main`.
- The worktree `.venv` (git-ignored) is an empty Python 3.15 one that appeared while my first test run was going: use `uv sync --python 3.12`.
- The full suite takes over 7 minutes here with `-n 8`.

## Questions for the user

None.

## Evidence plan

Kind: command-line output and exit codes, plus documentation text. No screenshot: the project has no screenshot guideline, and text transcripts show all of it. Technique: the real commands on prepared bundles in a temporary folder, run at base `72b6d18` and at the head, with relative paths so no username shows. Before: the four breaks print nothing (C1, C4-C6) and the date case prints a traceback (C3).

| Check | What shows it |
|---|---|
| C1, C2 | one bundle per W25 cause plus empty, comment-only and leading-rule; `validate`, `--strict`, `validate-md --bundle-root`; finding count and exit code |
| C3 | the six commands on the date bundle, before and after |
| C4 | each delimiter case and a CRLF file; line number; `validate` and `validate-md` |
| C5, C6 | one bundle per index and log case; `index` then rerun |
| C7, C7b | table of exit code and last line per command: new codes only, plus W1, clean, W19 only |
| C7c | `okfreq init`, `new strs`, then the three `okfreq` commands and `okf-schema validate` on `tiers/` |
| C8 | `lint` output beside `validate`; hash of the root index before and after, and the `----` line compared. `--- ` may vanish when `lint` rewrites a concept (spec accepts it) |
| C9, C10 | fresh inits and the four shipped bundles at head; list of the four codes found (none) |
| C11, C12 | diff of the six leftovers; `pytest tests/test_public_specs.py`; each case the vs-spec page lists run with `--strict` |
| C13 | the same output compared base to head with the new codes' lines removed, on the test fixtures; existing tests pass with only their indexes changed |
| C14 | `just preflight` output, the two `okfreq` checks |

Cannot be shown before the PR exists: CI green on Linux and Windows (second half of C14).
