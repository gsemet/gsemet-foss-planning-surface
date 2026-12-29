# Six use cases no longer wrongly reported as missing coverage

## 1. Goal

A maintainer who reads the traceability report (`just requirements-report`) no longer sees
`StRS-MDOKFSTUDIO-GFM-001` as "missing" because of a behaviour that has been replaced. The same goes
for the five other use cases that the report wrongly calls "missing".

The fix is in okfreq, the requirements tool, and is published in okf-schema 0.23.1. This change makes
the project require that version. No requirement changes.

## 2. Why the report was wrong

Two defects of okfreq 0.22.0, the version the project uses today:

| Defect | Use cases reported "missing" | Because of |
| --- | --- | --- |
| A replaced (superseded) SwRS still counts | `GFM-001` | `SwRS-MDOKFSTUDIO-GFM-012` |
| | `PREVIEW-001` | `SwRS-MDOKFSTUDIO-GFM-004` |
| The test of a SwRS exempt from markers is ignored | `DELIV-002` | `SwRS-MDOKFSTUDIO-DELIV-049` |
| | `TRUST-005` | `SwRS-MDOKFSTUDIO-TRUST-014` |
| | `TRUST-006` | `SwRS-MDOKFSTUDIO-DELIV-030` |
| | `WORK-001` | `SwRS-MDOKFSTUDIO-WORK-056` |

The use cases are `StRS-MDOKFSTUDIO-<name>`. The replacements of the two superseded SwRS,
`SwRS-MDOKFSTUDIO-PREVIEW-077` and `SwRS-MDOKFSTUDIO-PREVIEW-076`, already derive from `GFM-001` and
`PREVIEW-001` and are covered, so no link is missing.

Both published versions were run on `origin/main` `c83b8613`, without changing a file:

| | 0.22.0 | 0.23.1 |
| --- | --- | --- |
| Use cases covered, in the report | 102 of 108 | 108 of 108 |
| "StRS covered" on the home page of the requirements site (computed, page not built) | 104 of 108 | 108 of 108 |
| Requirements in the report totals | 754 | 752 (the two superseded ones leave) |
| SwRS implemented and tested | 640 of 642 | 640 of 640 |
| Warnings of `okfreq validate` | 34 `W2`, 10 `W12` | the same |
| `okfreq lint --check` and `okfreq update-coverage --check` | pass | pass, no file to update |

## 3. What changes

1. `pyproject.toml`, group `requirements`: `okf-schema[diagrams]>=0.22.0` becomes
   `okf-schema[diagrams]>=0.23.1`.
2. `uv.lock`: run `uv lock --upgrade-package okf-schema==0.23.1`. Only the okf-schema entry and the
   version the project asks for change. 0.23.1 has the same dependencies as 0.22.0, so no other package
   moves; if one does, stop and report.
3. `CONTRIBUTING.md`, "Dependency Updates": "the floor of okf-schema 0.22" becomes "the floor of
   okf-schema 0.23". The Python floor stays 3.12.
4. Install the locked version (`just dev`), then run `just requirements-report`. The report is written
   under `out/reports/requirements/`, which is never committed.
5. Run `just requirements-update`. It is expected to change no file; if it changes one, stop and report.

`requirements/tiers/log.md` gets no entry: it records changes to requirements, and there is none.

The pull request gives the covered use cases before and after, and names the six use cases.

### What 0.23 changes, and its effect here

| Change in 0.23.0 or 0.23.1 | Effect on this project |
| --- | --- |
| New warnings `W25` to `W28`, which fail `validate --strict` | None: the bundle has none of them, and the `okfreq validate` that `just requirements-lint` runs has no `--strict` |
| An error whose path starts with `W` is an error, no longer a warning | None: `okfreq validate` still reports no error |
| `okfkb update --check` writes nothing, and can now fail | None: no recipe, script or CI job runs `okfkb` |

## 4. Decisions applied

| Decision of `02-answers.md` | How |
| --- | --- |
| Fix okfreq, do not purge in Studio (user, 2026-12-28) | The two superseded requirements stay, and so does what the site's History shows |
| Update the required okf-schema version from 0.22.0 to 0.23.1, then regenerate the report | Section 3 |
| No requirement change | No file under `requirements/` changes |
| No product change | No file under `src/` changes |
| Report the other requirements with the same defect and fix them in the same change | The five other use cases of section 2, repaired by the same update |
| Derive `GFM-001` from the SwRS that replaced `GFM-012` (first decision, before the okfreq fix) | Already true; nothing to do |
| Back in batch-16 | Nothing to wait for: 0.23.1 is on PyPI |

## 5. Out of scope

- Any change under `src/`, `requirements/` or `test/`, the site's History button and search included.
- `okfreq purge`, and any other removal of `SwRS-MDOKFSTUDIO-GFM-004` or `SwRS-MDOKFSTUDIO-GFM-012`.
- The update of any other dependency.
- The copies of the okfreq skills and guidelines in `.agents/skills/` and `requirements/guidelines/`:
  the previous version update did not refresh them either.

## 6. Questions for the Chief of Staff

None.

## Evidence

C3, C4 and C6 proved the purge, which is no longer done; their ids are not reused.

- **C1**: the JSON report of `just requirements-report`, made with 0.22.0 and then with 0.23.1 on the
  same base, shows the six use cases of section 2 going from "missing" to "covered". No other use case
  changes status. The covered total is given for both; it is 102, then 108, of 108 on `c83b8613`.
- **C2**: in the report after the change, no use case lists `SwRS-MDOKFSTUDIO-GFM-004` or
  `SwRS-MDOKFSTUDIO-GFM-012` among its linked SwRS, and the report gives 0.23.1 as the okfreq version.
- **C5**: after `just requirements-chunks`, `npm run test:viewer-graph` passes with
  `STUDIO_REQUIRE_CHROMIUM=1` and `STUDIO_REQUIRE_REQUIREMENTS_REPORT=1`, so that no test is skipped for
  a missing browser or report. No test file changes, so the History tests still find the two superseded
  requirements.
- **C7**: `just requirements-lint` and `just requirements-ids-check` pass with 0.23.1, and
  `just requirements-update` leaves the working tree unchanged.
- **C8**: `just check` passes once on the rebased head, and the pull request CI is green at that commit.
- **C9**: the diff holds `pyproject.toml`, `uv.lock` and `CONTRIBUTING.md` only, and in `uv.lock` only
  the okf-schema entry and the version the project asks for change.
