# CR-122 verification (normal pass, PR #99 draft)

Result: VERIFIED
Head: 0b9e655d5e3c904da11ea36803965c9ebe0a1ca7
open: none

All claims below were judged at `0b9e655` by this pass; none is carried. The r2 failure (a use case named in `report_example`) is fixed: claim 3.
Not judged: the macOS CI job (the brief: not the Verifier's) and the wording of the PR description (a full pass never judges it).

Placeholders: `<worktree>` the CR's worktree, `<work>` this folder, `<scratch>` a disposable folder under `<work>/scratch` (removed at the end).
`okfreq` is the command installed from the head's wheel (claim 9). Scripts and raw logs: `<work>/verifier/probe-r3/`.

## 1. Head, gate and CI

SHA `0b9e655`. `git -C <worktree> rev-parse HEAD`, then `git status --short`:

```text
0b9e655d5e3c904da11ea36803965c9ebe0a1ca7
(status: no output, at the start and at the end)
```

Long gate, not run again. First line of `work/gates/20261223-160608.log`, its last line, and `chantier handoff CR-122`:

```text
gate CR-122 branch chantier/batch-03/cr-122-okfreq-report-choose-the-example-require head 0b9e655d5e3c904da11ea36803965c9ebe0a1ca7
result: pass at 0b9e655d5e3c904da11ea36803965c9ebe0a1ca7
[x] long gate passed
```

`gh pr view 99 --json headRefOid,isDraft,statusCheckRollup`:

```text
0b9e655d5e3c904da11ea36803965c9ebe0a1ca7, draft true
preflight (3.12) SUCCESS; preflight (3.13) SUCCESS; cross-platform (windows-latest) SUCCESS
cross-platform (macos-latest) CANCELLED; publish-requirements-site SKIPPED; tag-release SKIPPED
```

## 2. Matrix: setting and output

SHA `0b9e655`. `<scratch>/v/.../python -I probe-r3/matrix.py` (121 `generate-report` runs of the installed `okfreq` on projects made with `okfreq init` and `okfreq new`): exit 0, 251 PASS lines, `FAILS: []`.
`SwRS-default-001` is the automatic choice, `SwRS-default-002` the other usable requirement. Rows of the specification:

```text
not set | --html-site   | exit 0 | card SwRS-default-001 | stderr ''
not set | --html-chunks | exit 0 | card SwRS-default-001 | stderr ''
not set | --html-single | exit 0 | report written, no card | stderr ''
usable  | --html-site   | exit 0 | card SwRS-default-002 | stderr ''
usable  | --html-chunks | exit 0 | card SwRS-default-002 | stderr ''
usable  | --html-single | exit 0 | report written, no card | stderr ''   (equals the not-set page, times removed)
```

Unusable, each reason, each with `--html-site`, `--html-chunks`, `--html-single` and the three together: exit 0, card `SwRS-default-001` (site, chunks), exactly one stderr line. The line of the run with the three outputs:

```text
okfreq: report_example "" cannot be shown: the value is not a requirement ID. The report shows SwRS-default-001 instead.      (also an empty value, a list, the number 12)
okfreq: report_example SwRS-default-999 cannot be shown: no requirement has this ID. The report shows SwRS-default-001 instead.
okfreq: report_example SwRS-default-003 cannot be shown: it is retired. The report shows SwRS-default-001 instead.
okfreq: report_example SwRS-default-004 cannot be shown: it has no scenario. The report shows SwRS-default-001 instead.
okfreq: report_example SwRS-default-005 cannot be shown: it is exempt from markers. The report shows SwRS-default-001 instead.   (it has markers)
okfreq: report_example SwRS-default-006 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.
okfreq: report_example SwRS-default-007 cannot be shown: it has no test marker. The report shows SwRS-default-001 instead.
```

Several reasons at once give the first of the table (retired; no scenario; exempt; no code marker), one line each.

Unusable with no automatic choice (`--html-site`, `--html-chunks`, three together; unknown ID, empty value, no test marker): exit 0, no card, for example

```text
okfreq: report_example SwRS-default-999 cannot be shown: no requirement has this ID. The report shows no example.
no automatic, not set | --html-site | exit 0 | no card | stderr ''
```

Unusable with no HTML output (no option, `--output-json`, `--output-summary-md`, both), every case: exit 0, `stderr ''`.

`lint`, `lint --check`, `--diff`, `--prose`, `--check-links` and `validate`, with and without each unusable entry: `differing commands: []`.

## 3. Use cases and values that are not text (the r2 failure and `a055544`)

SHA `0b9e655`. Same run. A StRS with declared scenarios and a code marker, each output and the three together:

```text
okfreq: report_example StRS-default-001 cannot be shown: it has no code marker. The report shows SwRS-default-001 instead.
```

The same reason for a StRS without declared scenario; `it is retired` and `it is exempt from markers` for a retired and an exempt StRS.
This project's own use cases, which have `#### Path` headings and no `### Scenario`: `python -I probe-r3/own.py <worktree>` (requirements, sources and tests of the head, extracted to `<scratch>`):

```text
report_example: StRS-OKFSCHEMA-OKFREQ-001 (front matter scenarios: True; '#### Path' headings: 3; '### Scenario' headings: 0)
exit 0; stderr: okfreq: report_example StRS-OKFSCHEMA-OKFREQ-001 cannot be shown: it has no code marker. The report shows SwRS-OKFSCHEMA-CORE-001 instead.
report_example: StRS-OKFSCHEMA-CORE-001 (... '#### Path' headings: 2; '### Scenario' headings: 0)
exit 0; stderr: ... StRS-OKFSCHEMA-CORE-001 cannot be shown: it has no code marker. The report shows SwRS-OKFSCHEMA-CORE-001 instead.
```

(both runs also print the usual notice that the diagrams stay as Mermaid source.)

Values that are not text warn, exit 0, and do not crash. `report_example` value, then the written form in the same line `... cannot be shown: the value is not a requirement ID ...`:

```text
{2026-01-01: a} -> {...}      &a [*a] -> [null]      &a {k: *a} -> {"k": null}      0xfff...f -> ...
{a: 1} -> {"a": 1}            true -> true           two lines of text -> "SwRS-default-002\nx"
```

An unquoted date `2026-01-01` is loaded as text by okfreq's parser and gets `no requirement has this ID`, which is right for a text.

## 4. `init` keeps the entry and writes none

SHA `0b9e655`. Same run, `okfreq init --force` on a project with the entry, and a new project:

```text
init --force exit 0 entry kept: True
new project writes the entry: False
```

## 5. Matrix: host and colours

SHA `0b9e655`. `<worktree>/.venv/.../python -I probe-r3/browse.py` (headless Chromium on the site, chunks and documentation written at the head): exit 0, `FAILS: []`, no script error.

| Row | Measured | Result |
| --- | --- | --- |
| Own site, defaults (system light and dark) | paper `#fafafa`, mark `#ececec`, text `#000000`, bar 3px `#333333`; comment `#57606a` keyword `#a0245a` string `#14661f` number `#000000` name `#1a4fa0` line `#595959`; lowest text contrast 5.41 | pass |
| Embedding page, defaults (both stylesheet orders) | the same values; the host's bare-element rules do not reach the excerpt | pass |
| Embedding page, own `--okfreq-code-*` (both orders) | the host's colours, mark `#fff1c2`, lowest 7.22; host style names no `req-` class | pass |
| Read the Docs light (auto, button, button on a dark system) | paper `#f8f9fb`, mark `#ececec`, bar `#2757dd` (5.09), lowest 5.41 | pass |
| Read the Docs dark (auto, button on either system) | paper `#1a1c1e`, mark `#2c3035`, bar `#5ca5ff` (5.24), lowest 5.05 | pass |

Also: print media keeps the marker line (`print-color-adjust: exact`); copy and paste gives lines 2 to 9 of the file without numbers (`pasted text equals lines 2-9 of the file: True`, site and embedding page); at 360px the region takes the focus, scrolls sideways and keeps `aria-label` `Marker in src/manifest.py`.
Looks at `verifier/evidence/colours-{site-defaults,site-print,embed-defaults,embed-own,docs-light,docs-dark,docs-dark-button}.png`: each opened once; numbered, marked, coloured excerpts as measured; no user name, home folder or absolute path.

## 6. Other check 1: excerpts

SHA `0b9e655`. `python -I probe-r3/excerpts.py` against the real files: exit 0, `FAILS: []`; each case `RESULT PASS`, numbers equal the file's lines, one marked line (the marker's), chunks identical to the site.

```text
colours           src/manifest.py marker 3, shown 2-9; classes comment keyword name number string
blank lead lines  marker 6, shown 5-8          marker on line 1   shown 1-3
inside a string   marker 5, shown 4-8, string  unknown .zzz       plain, numbered, marked, no warning
source with HTML  escaped (&lt;script&gt;)     CRLF+BOM, form feed  numbers right
```

## 7. Other check 2: agreement tests

SHA `0b9e655`. Not run by this pass. Gate log `20261223-160608.log` (`2319 passed, 16 skipped`; the skips are acceptance tests): `PASSED` lines of `tests/test_okfreq_html_stylesheet.py` 23, `test_okfreq_format_names.py` 12, `test_okfreq_html_example.py` 52, `test_okfreq_html_example_colours.py` 4, `test_docs_okfreq_report.py` includes `test_the_stylesheet_uses_only_documented_names`. CI `preflight` 3.12 and 3.13 and Windows are green at this head (claim 1).
`git diff 24c205b..0b9e655`: the fixture `okfreq_format_names.json` gains the 9 `req-` classes and the 7 `--okfreq-code-*` settings and removes none.

## 8. Format numbers

SHA `0b9e655`. `grep format_version` on the manifest of `--html-chunks` and on `--output-json` of the installed `okfreq`:

```text
manifest.json "format_version": 1
JSON report   "format_version": 3
```

## 9. Other check 3: wheel in a clean environment

SHA `0b9e655`. `uv build --wheel --out-dir <scratch>/dist <worktree>`; `uv venv --python 3.13 <scratch>/v`; `uv pip install --python <scratch>/v <wheel>` (no development group): 10 packages, among them `pygments 2.21.1`. `METADATA`:

```text
Version: 0.20.0
Requires-Dist: pygments>=2.20.0
```

The reports of claims 2 to 6, written by this install, are coloured (`req-` classes). `pyproject.toml` adds `"pygments>=2.20.0"` to `dependencies`; `uv.lock` adds it to the project's entries.

## 10. Other check 4: preflight, generated diffs, docs

SHA `0b9e655`. Gate log of claim 1:

```text
$ just preflight  [preflight]
uv run --no-sync -- okfreq lint requirements --check --check-links --project-root .
0 indexes would change
0 requirement OKF projections would change
uv run --no-sync -- okfreq update-coverage requirements --check
0 files would change
just refresh-all-examples        (includes just refresh-okfreq-examples)
just docs ... sphinx-build -W -b html docs/source docs/_build/html ... build succeeded.
```

Generated diffs: the worktree is clean after that gate, so there is none, the checked-in example outputs included.
This pass also built the documentation: `sphinx-build -q -W --keep-going -b html -d <scratch>/dt <worktree>/docs/source <scratch>/docs`: exit 0, no output, `git status` clean.

## 11. Other check 5: screenshots

SHA after `0b9e655`, before `24c205b`. `probe-r3/shots.py`; pairs and reproduction in `verifier/evidence/before-after.md`. Under the CR folder's `evidence/`, each opened once: it shows its caption; no user name, home folder or absolute path visible.

| Path | Caption | Seen |
| --- | --- | --- |
| `evidence/01-site-before-24c205b.png` | Before (24c205b): the example card on okfreq's own site, plain excerpts | plain, unnumbered |
| `evidence/02-site-after-0b9e655.png` | After (0b9e655): the same card, numbered and coloured excerpts, marker line highlighted | lines 2-9 and 1-3, muted hues, grey marker line and bar |
| `evidence/03-embedded-own-colours-0b9e655.png` | After (0b9e655; before 24c205b): a host page embedding the chunks with its own --okfreq-code-* values | host header and footer, cream marker line |
| `evidence/04-readthedocs-light-0b9e655.png` | After (0b9e655; before 24c205b): the Read the Docs view, light | blue bar, lines 408-415 and 53-60 |
| `evidence/05-readthedocs-dark-0b9e655.png` | After (0b9e655; before 24c205b): the Read the Docs view, dark | dark surface, readable |

The before comes from the base's wheel: `0` `req-line` in its home page, the card present.

## 12. Sections 7 to 11 and Other check 6: the six surfaces

SHA `0b9e655`. `git diff --stat 24c205b..0b9e655` (26 files) and the diff read; the behaviour sentences agree with claims 2 to 5.

| Surface | At the head |
| --- | --- |
| Runtime | `html_model.py`, `html_pages.py`, `html_report.py`, `viewer.css` (its head comment names the excerpts); `cli.py` docstring only, no new option |
| Human documentation | configuration (entry, usable rule, reasons, warning), report formats (classes, settings, defaults, neutral-look nuance), CLI (warning), embed how-to (recolouring), feature coverage. README and installation pages list no dependency (searched), unchanged |
| Agent skills | `embedding.md` (same classes, settings and defaults), `operations.md` (entry, warning, what to do). The `SKILL.md` files list no `config.yml` settings (searched), unchanged |
| Generated guidance | `src/okf_schema/data/` unchanged: the entry is optional with a working default, and `init` does not write it (claim 4) |
| Project requirements | `SwRS-OKFSCHEMA-OKFREQ-016` adds S15 to S17, S13 allows the excerpts' hues, S1 to S14 keep their IDs; `log.md` entry; `config.yml` lists the two new test files; S15, S16, S17 carry `@tests_req` markers in the new tests. `-018` and `-019` list none of the new names, unchanged |
| Examples | `showcase.py` names `report_example` in its project and checks the card and the warning (`test_okfreq_showcase_runs_in_an_empty_project PASSED` in the gate log); example README; checked-in outputs regenerated by the gate with no change (claim 10) |
| Verification and packaging | two new test files, stylesheet and format-name tests extended, `pyproject.toml`, `uv.lock`, `CHANGELOG.md` |
