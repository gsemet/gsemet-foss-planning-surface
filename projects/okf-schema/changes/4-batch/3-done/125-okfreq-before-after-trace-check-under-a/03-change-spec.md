# okfreq: before/after trace check under a mapping

Project: okf-schema. Destination: running batch batch-03. The release is out of scope.
Base: `origin/main` at `5bfe42a` (0.21.0) or later. This change lands before `move` and
`bulk-purge`, which use its mapping format and its check.

Two points are open, at the end: Q1 (an old ID still in the bundle afterwards) and Q2 (a mapping
entry whose old ID is unknown). The places that depend on them say so.

## Goal

After requirements were renumbered or merged, a project proves with one command that no trace
evidence was lost. It keeps the output of `okfreq trace --json` from before and from after, and a
file that says which old ID became which new ID. `okfreq trace-compare` answers OK, or lists for
each requirement what differs: files, number of markers, scenario fragments, requirements that
came or went without being in the mapping.

The request comes from Markdown OKF Studio (1,336 requirement files), which did this with a script
of its own. Studio's restructure is done: nothing here migrates it.

## Decisions

From `02-answers.md`:

1. **Mapping input.** An explicit JSON or YAML file, old requirement ID -> new ID. Several old IDs
   may map to one new ID; `null` is for a requirement purged with no replacement. This is the one
   format of `trace-compare`, `move` and `bulk-purge`, and it is defined here.
2. **Form.** A new `okfreq` command that takes two `okfreq trace --json` outputs (before, after)
   and the mapping. It reports OK or lists the differences.
3. **Compared for each requirement.** The sets of implementing, testing and accepting files; the
   marker counts per verb; the scenario fragments (`#S<n>`); the requirements that appear or
   disappear outside the mapping.
4. **Counts in the JSON.** `okfreq trace --json` lists a file once per requirement and drops the
   repeated markers of a file, so the counts are added to it, without breaking its readers.
5. **Old before file.** A before file with no counts, made by an older okfreq, is refused with a
   clear message. The command never compares less in silence.
6. **Exit code.** 0 when nothing is lost, 1 when there are differences, 2 for unusable input.
7. **Merge and purge.** When several old IDs map to one, their files are united and their counts
   added. A `null` target must have had no marker.
8. **Read-only.** The command writes no file.

Technical consequences, chosen here:

- Counts are kept **per verb and per fragment**, as `intake/request.md` words it. Two tests moved
  from `#S1` to `#S2` are then seen, although the total is the same.
- The new key lists **every requirement of the bundle**, those with no marker included. Today the
  JSON names only requirements that have a marker, so one with none could disappear unseen, and
  decision 3 could not be kept.
- The command is named `trace-compare` and the mapping is a required `--mapping` option, so that
  three file names cannot be given in the wrong order.

## What changes

### 1. `okfreq trace --json`: the key `marker_counts`

`marker_scan` in `src/okf_schema/okfreq/core.py` returns one more key, written last:

```json
"marker_counts": {
  "SwRS-DEMO-001": {
    "implements": {"files": {"src/export.py": 2}, "fragments": {}},
    "tests": {"files": {"tests/test_a.py": 3, "tests/test_b.py": 1}, "fragments": {"S1": 3}},
    "accepts": {"files": {}, "fragments": {}}
  }
}
```

- One entry per requirement of the bundle, in every tier, in the order of `load_requirements`. The
  three verbs are always there, empty when there is no marker.
- `files`: each file and the number of markers of this verb and ID in it. The total of a verb is
  the sum of its files.
- `fragments`: each `S<n>` and the number of markers that carry it. A marker with no fragment
  counts in `files` only: in the example, one of the four test markers has none.
- The fragment of an `@implements_req` marker is not read, as
  `docs/source/reference/okfreq-acceptance-paths.md` says: its `fragments` is always empty.
- A marker is counted when today's scan accepts it: same pattern, same folders, same configured
  keywords, a file reached through two scopes read once. Every marker is counted, before the scan
  drops repeated ones (`seen_markers`, `seen_scenario_markers`).
- A marker on an upper-tier requirement counts too, even where today's keys keep only its ID
  (`non_leaf`). A marker that names an unknown ID stays in `missing_ids` only.
- As for the other keys, these are the raw markers, in every `strs_test_coverage_mode`.

The nine existing keys, their content and their order do not change, nor does the summary line of
`okfreq trace` without `--json`. `generate-report` does not carry the new key, so the
`format_version` of its two contracts does not move.

### 2. The mapping file

```yaml
# old ID: new ID
SwRS-DEMO-004: SwRS-DEMO-EXPORT-001
SwRS-DEMO-007: SwRS-DEMO-EXPORT-001   # merged into the same one
SwRS-DEMO-009: null                   # purged, no replacement
```

The same in JSON: `{"SwRS-DEMO-004": "SwRS-DEMO-EXPORT-001", "SwRS-DEMO-009": null}`.

- One flat mapping. A key is an ID, a value is an ID or `null`. A name in `.json` is read as JSON,
  any other name as YAML.
- An ID that is not in the file keeps its ID. `{}` is valid: nothing was renumbered.
- The entries apply all at once, not in a chain: with `A: B` and `B: C`, the old `A` is now `B` and
  the old `B` is now `C`. Two IDs can be swapped.
- A new ID may already exist before. When it is not renamed itself, its own evidence is united with
  that of the IDs that join it. This is the case of a requirement purged in favour of its
  replacement.
- Refused: a file that is not a mapping, a key or a value that is not text (a list, a number), an
  empty ID, and an old ID written twice, in JSON as in YAML (Python's JSON reader keeps the last
  one in silence, so it needs its own check).

### 3. `okfreq trace-compare`

```console
okfreq trace-compare BEFORE AFTER --mapping FILE
```

It reads the three files and nothing else: no bundle has to be there. The code is a new module,
`src/okf_schema/okfreq/trace_compare.py`, that separates reading a trace, reading a mapping and
comparing two traces already in memory, so that `move` and `bulk-purge` can call the comparison
without files. The command in `src/okf_schema/okfreq/cli.py` stays thin.

**Comparison.** Each requirement of the before file is carried to its new ID. For each new ID, the
expected files and fragments are the union, and the expected counts the sum, of what is carried to
it. The after file must hold the same: a gain is a difference as much as a loss. Compared are the
set of files per verb, the total per verb, and the count of each fragment for tests and accepts.

| Difference | Line printed |
|---|---|
| File lost | `NEW (from OLD1, OLD2): tests: file lost: tests/test_a.py` |
| File gained | `NEW (from OLD): implements: file added: src/b.py` |
| Total | `NEW (from OLD): tests: 5 markers before, 4 after` |
| Fragment | `NEW (from OLD): tests #S2: 2 markers before, 1 after` |
| Expected, not there | `NEW (from OLD): not in the after file` |
| Gone, not in the mapping | `OLD: disappeared, and the mapping does not name it` |
| New, not in the mapping | `NEW: appeared, and the mapping does not name it` |
| `null` with markers | `OLD: mapped to null but had 3 markers (tests 2, implements 1)` |

- `(from ...)` is there when an ID other than the new one is carried to it, and names them all.
- A requirement that is not in the after file gives that one line, not one per file and count.
- An old ID of the mapping that is still in the after file, without being a new ID too: see Q1.
- Lines are in the natural order of the IDs (`natural_key`), then implements, tests, accepts. The
  same input gives the same output.

**Result**, on standard output:

- Exit 0: `OK: 41 requirements before, 40 after, 2 mapped; files, marker counts and scenario fragments are the same.`
- Exit 1: the lines, then `3 differences in 2 requirements.` (singular when there is one).

**Unusable input**: exit 2, one `Error:` line on standard error that names the file, nothing on
standard output, no traceback.

| Case | Message |
|---|---|
| No `marker_counts` in a trace, before or after | `FILE has no marker counts: it was made by an older okfreq. Run "okfreq trace --json" again with this version, on the same state of the project.` |
| Not a trace | `FILE is not the output of "okfreq trace --json".` |
| Trace whose `marker_counts` is malformed | `FILE has unreadable marker counts for ID.` |
| Unreadable JSON or YAML | `FILE cannot be read as JSON: DETAIL` (or `as YAML`) |
| Mapping of the wrong shape | `FILE is not a mapping of old ID to new ID.` |
| Wrong value or key | `FILE: OLD must map to one ID or to null.` / `FILE: the ID KEY must be a text; put it in quotes.` |
| Old ID written twice | `FILE: OLD is there twice.` |

- A JSON object with the keys `implemented` and `tested` and no `marker_counts` is an older trace;
  anything else without `marker_counts` is not a trace.
- A missing file or option is Click's own usage error, whose exit code is already 2.
- `_HelpGroup.invoke` turns every `RequirementError` into exit 1. These errors must leave with 2.
- A mapping entry whose old ID is not in the before file: see Q2.
- Encoding: a trace saved with `>` is UTF-8 in Git Bash, Linux, macOS and PowerShell 7, and UTF-16
  with a byte order mark in Windows PowerShell 5.1. Both traces and the mapping are read in UTF-8,
  with or without the mark, and in UTF-16 with it.

### 4. Documentation, skills, requirements, examples

- **Docs.** `docs/source/reference/okfreq-cli.md`: the command, the mapping format (its place of
  reference), the exit codes, `marker_counts`, the limits below. Its text on `trace` says a file is
  listed once: add where the counts are. `docs/source/reference/okfreq-acceptance-paths.md`: the
  paragraph on the keys of `okfreq trace --json`.
  `docs/source/explanation/project-feature-coverage.md`: one row.
- **Limits to state.** Links are compared, not test results. The before file must be made by a
  version that writes counts: check out the earlier commit and trace it again. Markers that name an
  unknown ID (`missing_ids`) are not compared. A folder missing from both scans is not seen: read
  `warnings` first. Scenario numbers are expected to stay the same, so a merge that renumbers
  scenarios shows differences.
- **Skills.** `skills/okfreq/references/operations.md`: the procedure (trace, change, trace again,
  compare), the mapping, the exit codes and what to do for each kind of difference, complete without
  the documentation site. `skills/okfreq/SKILL.md`: route to it.
  `skills/okfreq-gardening/SKILL.md`: `marker_counts` in the list of keys of Phase 4. The rule
  "never renumber an existing requirement" does not change here: `move` changes it.
- **Scaffold.** The shipped guideline and `DEFAULT_CONFIG` do not change: this is a check a project
  runs when needed, not a rule for authors. The change summary says so.
- **Requirements.** One new SwRS in scope `okfreq`, made with `okfreq new swrs`, `proposed`,
  derived from `StRS-OKFSCHEMA-OKFREQ-001`, states the contract of the command and of the mapping.
  `SwRS-OKFSCHEMA-OKFREQ-003` gains a scenario for `marker_counts`. The new test file is added to
  `test_dirs` of the `okfreq` scope in `requirements/config.yml`, or its markers are not scanned.
  Generated fields, indexes and `requirements/tiers/log.md` follow.
- **Example.** `examples/okfreq-examples/showcase.py` gains one outcome, `trace_compare`: a
  disposable project traced, one requirement renumbered by hand with its markers, traced again,
  compared OK, then a marker removed and the difference shown. `tests/test_examples.py` counts the
  outcomes (14 today) and `examples/okfreq-examples/README.md` lists them.
- **Public specification.** `docs/spec/okf-rec.md` and
  `docs/source/specifications/okf-rec.md` show `okfreq trace`: reviewed, and the change summary says
  why each changed or not. `README.md` likewise. `CHANGELOG.md` is not edited by hand.

## Out of scope

- Renumbering, moving or purging anything, and writing a mapping file: `move` and `bulk-purge`.
- Guessing a mapping from two traces, or from UUIDs or titles.
- One old ID split into several new ones; a mapping of scenario numbers.
- Comparing without counts, or converting a file made by an older okfreq.
- Comparing the text, the lifecycle or the relations of requirements, or test results.
- A JSON form of the result of `trace-compare`.
- Studio's repository and the release.

## Evidence

New tests go in `tests/test_okfreq_trace_compare.py`, with their requirement markers, except where a
file is named.

- **C1**: `okfreq trace --json` on a project where one file repeats a marker gives the exact
  `marker_counts` of section 1: two markers of one ID in one file, two files, markers with and
  without fragment, `@accepts_req`, a requirement with no marker, one of an upper tier. An unknown
  ID is absent from it.
- **C2**: readers of the JSON are not broken: for one project, the output without `marker_counts` is
  equal to the output of `5bfe42a`, key order included. The two places that list the keys
  exactly, the example in the docstring of `marker_scan` and `tests/test_okfreq_acceptance_paths.py`,
  gain that one key and nothing else.
- **C3**: a renumbering with one rename, one merge of two IDs, one ID joining a requirement that
  existed before, one `null` without markers and one unmapped ID gives the exact OK line and exit 0.
  So do a swap of two IDs, and `{}` on two equal traces.
- **C4**: each line of the table of differences is produced by its own case, with its exact text and
  exit 1. Two cases must be seen although nothing else changes: a repeated marker removed from a
  file that keeps another one, and a marker moved from `#S1` to `#S2`.
- **C5**: a requirement with no marker that disappears, and one that appears, outside the mapping
  are listed.
- **C6**: a before file made by okfreq 0.21.0 (a prepared text, since the shipped command no longer
  writes that form) is refused with the exact message and exit 2, and so is such an after file.
- **C7**: every other line of the table of unusable input gives its message, exit 2, an empty
  standard output and no traceback; a missing file and a missing `--mapping` give exit 2.
- **C8**: the same mapping written in JSON and in YAML gives the same result.
- **C9**: host matrix, how a shell saves the trace. The tests write the bytes, so every cell runs on
  every host:
  - Git Bash, Linux, macOS, PowerShell 7: UTF-8 without mark, read.
  - A shell or editor that adds the mark: UTF-8 with mark, read.
  - Windows PowerShell 5.1: UTF-16 with mark, read.
- **C10**: the command changes no file: the three inputs and the folder they are in are identical
  after an OK, a difference and an error.
- **C11**: on this repository's own bundle at the head under test, `okfreq trace requirements
  --json` lists all its requirements in `marker_counts`; compared with itself under `{}` it is OK,
  and with one marker count lowered in the after file it exits 1 and names that requirement.
- **C12**: `just refresh-okfreq-examples` and the showcase run, with the outcome `trace_compare`; a
  second run leaves no diff.
- **C13**: the installed skills (`okfreq install-skills`) give the command, the mapping format and
  the exit codes without a link to `docs/` or `src/`.
- **C14**: `okfreq update-coverage requirements --check` and `okfreq lint requirements --check` pass
  with the new SwRS linked to its source and its tests; `just preflight` is green, and the diffs it
  generates are reviewed.
- **C15**: Q1 and Q2, once answered, each have a test of their exact result.

## Questions for the Chief of Staff

- **Q1. An old ID of the mapping is still in the bundle afterwards.** `okfreq supersede` keeps the
  old file; `move` and `bulk-purge` remove it. The answers speak only of requirements that appear or
  disappear.
  - A (recommended): accepted while the old ID has no marker left, since nothing is lost. A marker
    left on it is a difference: `OLD: mapped to NEW but still has 2 markers`. The command then also
    checks a merge done with `okfreq supersede`. `move` and `bulk-purge` check for themselves that
    the file is gone.
  - B: always a difference, because the mapping was not carried out.
- **Q2. The mapping names an old ID that is not in the before file** (a typing error, or a mapping
  made for another state of the project). The answers do not say which exit code it gets.
  - A (recommended): unusable input, exit 2: `FILE: OLD is not in the before file.` The mapping does
    not belong to this pair of files, so an OK would prove nothing.
  - B: a difference among the others, exit 1.
