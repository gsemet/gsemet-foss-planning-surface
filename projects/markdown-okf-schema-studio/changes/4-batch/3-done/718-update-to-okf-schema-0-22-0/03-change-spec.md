# Update to okf-schema 0.22.0

## 1. Goal

Studio's requirements are checked, and its requirements site is built, with okf-schema 0.22.0 before
release 1.19.0. Users of the extension see no change: okf-schema is a development tool here, and
nothing in `src/` or in the shipped writing skill calls it.

There is no `02-answers.md`. The given decisions are: version 0.22.0, one pull request, before
1.19.0, and no new optional feature unless the update needs it.

## 2. What 0.22.0 does to this repository

Tried on a copy of `origin/main` `02e884ee`, with 0.21.0 and 0.22.0 side by side.

| Change in 0.22.0 | Effect here |
| --- | --- |
| A link or junction that leaves `requirements/tiers/` stops the commands | None: the repository tracks no symbolic link |
| A scope folder outside the project is no longer scanned | None: every folder in `requirements/config.yml` is relative and inside the project; the trace has no warning |
| New warning `W006`, a requirement in force without a marker | Two warnings, exit code still 0: see 3.2 |
| Old `okfreq trace --json` files must be made again for `trace-compare` | None: the trace is written under `out/`, never committed, and `trace-compare` is not used. The only difference in the trace is the new key `marker_counts` |
| `validate`, `lint --check`, `update-coverage --check` | Exit code 0, no file to rewrite; 753 requirements, 0 errors, 46 warnings (44 with 0.21.0) |
| Report chunks used by the requirements site | Same files; only the version and the generation date differ. Compared with the diagrams left as Mermaid source, not drawn |
| Packaged requirement schemas, Python dependencies | Unchanged |

## 3. What changes

### 3.1 The version

- `pyproject.toml`: `okf-schema[diagrams]>=0.22.0` in the group `requirements`.
- `uv.lock`: made with `uv lock --upgrade-package okf-schema`. On the copy, only okf-schema moved; no
  other package may move in this pull request.
- `CONTRIBUTING.md`, the sentence on Python 3.12: "the floor of okf-schema 0.22".

### 3.2 The two requirements without a test marker

The tests exist but do not name the requirement, which the constitution (section 1) asks for. Add
these four comment lines, and change no test code and no existing marker:

- `test/core/render/plantUmlCache.test.ts`, above `a second render of the same source starts no
  process`: `// @tests_req SwRS-MDOKFSTUDIO-DIAG-047#S1`.
- `test/page/modules/firstClearance.test.ts`:
  - `// @tests_req SwRS-MDOKFSTUDIO-PREVIEW-072#S1` above `P3: an open first-block editor keeps its
    40px gap…` and above `P3: a first-block editor in a pane too narrow…`;
  - `// @tests_req SwRS-MDOKFSTUDIO-PREVIEW-072#S2` above `P4: the toolbar's bottom edge is
    published…`.

On the copy, these lines removed both warnings. Then run `just requirements-update`, which fills
`tested_in_files` of the two requirements, and add a dated entry to `requirements/tiers/log.md`: the
move to 0.22.0 and the two requirements, whose text does not change.

### 3.3 No CHANGELOG line

The pull request is a `build` change, with nothing for a user of the extension.

## 4. Out of scope

- `okfreq move`, `purge`, `trace-compare`, the `wording` rules (`W007`), `missing_markers: error`,
  `follows` and `known_deviation`.
- The packaged guideline and skills (question 1).
- Any other dependency, including Dependabot's #811, which also edits `uv.lock`: the second of the two
  to merge makes its lock again.

## 5. Evidence

- **C1**: after `just dev`, `uv pip show okf-schema` gives 0.22.0 (`okfreq` has no `--version`), and
  the diff of `uv.lock` moves okf-schema only.
- **C2**: `just requirements-lint` passes, and `uv run --no-sync --group requirements okfreq validate
  requirements --check-links --project-root .` prints no `W006`.
- **C3**: the two test files pass, and their diff holds only the four marker lines.
- **C4**: `just requirements-chunks` succeeds with 0.22.0 and the use case diagrams drawn, and the CI
  job `viewer-graph`, which tests the requirements pages, is green.
- **C5**: `just check` passes once on the rebased head, and the pull request CI is green at that commit.

## 6. Questions for the Chief of Staff

1. **Refresh the packaged guideline and skills in this pull request?**
   `requirements/guidelines/requirements.guidelines.md` and `.agents/skills/okfreq` and
   `okfreq-gardening` are older than 0.21.0: they still call `superseded_by` a list, which has been
   one path since 0.20. Recommended: no, in a change of its own after the release. The new guideline
   adds writing rules to compare with `project.guidelines.md`, and the `okfreq` skill holds a local
   note ("Studio benches") to put back. As written, this specification leaves them out.
2. **Does the release change request (716) let this one in?** Its decision D2 holds every other queued
   change until 1.19.0 is published. The owner's request of the same day puts this one before the
   release, so 716 should name it.
