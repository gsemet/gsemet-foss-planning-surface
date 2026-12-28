# Two use cases no longer reported as missing coverage

**Not ready to build: question 1 of section 6 must be answered first.** The link the answers ask for
already exists and does not fix the report. The only fix found inside the requirements deletes two
retired files, which okfreq allows only on the user's request.

## 1. Goal

A maintainer who reads the traceability report (`just requirements-report`) no longer sees
`StRS-MDOKFSTUDIO-GFM-001` as "missing" because of a behaviour that has been replaced. The same goes
for every use case with the same defect.

## 2. What was found

Checked on `origin/main` `adea5c41` with okf-schema 0.22.0, the version the project requires. The
trials ran in a throwaway clone.

- `StRS-MDOKFSTUDIO-GFM-001` is "missing" for one reason: `SwRS-MDOKFSTUDIO-GFM-012`, which is
  superseded and has no test, still derives from it. Its seven other SwRS are covered and it has a
  validation test.
- The replacement, `SwRS-MDOKFSTUDIO-PREVIEW-077`, already derives from `StRS-MDOKFSTUDIO-GFM-001`
  (since 2026-12-17) and is covered.
- One other use case has the same defect: `StRS-MDOKFSTUDIO-PREVIEW-001`, through
  `SwRS-MDOKFSTUDIO-GFM-004`. Its replacement, `SwRS-MDOKFSTUDIO-PREVIEW-076`, already derives from it
  and is covered. These two SwRS are the only retired requirements of the project.
- okfreq causes the defect: its report (`okfreq/core.py`) counts retired SwRS, while its site pages
  (`use_case_tested` in `okfreq/html_model.py`) leave them out. Version 0.23.0 has the same code.

| Way to stop counting the two retired SwRS | Result |
| --- | --- |
| Empty their `derives_from` | Refused by `okfreq validate`: "SwRS requires derives_from" |
| Mark a test on them | Rejected: it would claim evidence for a requirement no longer in force |
| `okfreq purge` (new in 0.22.0) | Works: covered use cases go from 93 to 95 of 108, and validate, lint, main paths, wording, log and id checks pass |
| Leave retired SwRS out of the report, in okfreq | Not tried: it is a change in another project |

## 3. What changes, if question 1 is answered "purge"

### 3.1 Requirements

1. Preview with `uv run --no-sync --group requirements okfreq purge --path requirements`. It must list
   exactly `SwRS-MDOKFSTUDIO-GFM-004` and `SwRS-MDOKFSTUDIO-GFM-012`; if it lists anything else, stop
   and report. Then run it again with `--yes`.
2. The purge deletes the two files, adds both ids to `retired_ids` in `requirements/config.yml` (so
   they are never reused), and writes the old and new ids to `requirements/mappings/purge-<date>-1.yml`,
   which is committed.
3. Run `just requirements-update`. Only generated fields and links change in
   `StRS-MDOKFSTUDIO-GFM-001`, `StRS-MDOKFSTUDIO-PREVIEW-001`, `SwRS-MDOKFSTUDIO-PREVIEW-076`,
   `SwRS-MDOKFSTUDIO-PREVIEW-077` and the `gfm` index. `StRS-MDOKFSTUDIO-PREVIEW-001` is approved: its
   text, `approved_by` and `approved_at` stay as they are, and the pull request names it.
4. In `requirements/tiers/log.md`, move the line the purge adds under a topic of its own, with the
   reason, the two use cases repaired and the user's agreement to the purge.

`requirements/id-mapping-2026-12.md` and `.csv` keep the old ids: they are history.

### 3.2 Site tests that read the two retired rows

The site keeps its History button, but the project then has no retired requirement to show. These
tests read the real ones and would fail:

| Test | What it needs |
| --- | --- |
| `test/site/requirementsSite/chunks.test.ts`, "every active requirement has its page…" | Drop the minimum of two retired requirements; keep the check that a retired one has no page |
| Same file, "a retired behaviour is a row of its use case…" | A scratch bundle with a superseded behaviour |
| `test/site/siteLayout.browser.test.ts`, "History shows the retired requirements…" | The same scratch bundle, opened in Chromium |
| Same file, "a reviewer opens the site…", its last step | The same scratch bundle for that step; the rest stays on the real site |

- `test/site/requirementsSite/scratchBundle.ts` gains a superseded behaviour that names its
  replacement, and okfreq writes its pages as it does for `okfreqChunks.test.ts`.
- Each moved test keeps its assertions and its `@tests_req` or `@accepts_req` markers. Only the source
  of the retired row changes, and the pull request says why.
- The verification notes of `SwRS-MDOKFSTUDIO-DELIV-007`, `DELIV-010` and `DELIV-017` follow if a test
  changes name or file.

## 4. Decisions applied

| Decision of `02-answers.md` | How |
| --- | --- |
| Derive GFM-001 from the SwRS that replaced GFM-012 | Already true, kept as it is; it does not repair the report alone |
| Requirements only, no product change | Nothing changes under `src/`; the purge also needs the test changes of 3.2 |
| Report the other requirements with the same defect and fix them in the same change | `StRS-MDOKFSTUDIO-PREVIEW-001`, repaired by the same purge |

## 5. Out of scope

- Any change under `src/`, to the preview, or to the History button and search of the site.
- A change in okfreq, unless question 1 is answered that way.
- The 13 other use cases reported as missing, whose causes differ:
  - no validation test: `FM-001` to `FM-007`, `MDEXT-001` and `MDEXT-002`. CR-712 and CR-714 cover
    these areas;
  - a SwRS exempt from markers, which okfreq counts as missing although it lists a test: `DELIV-002`,
    `TRUST-005`, `TRUST-006` and `WORK-001` (question 2).

## 6. Questions for the Chief of Staff

1. **Which way should the two retired SwRS stop counting?** The user must answer if it is the purge.
   - **Fix okfreq (recommended).** Its report would leave out retired SwRS, as its site pages already
     do. Nothing is deleted, no test changes here, and the defect does not return at the next
     supersession. This change then becomes an okf-schema version update, waits for that release and
     probably leaves batch-16. Section 3 is rewritten.
   - **Purge, as in section 3.** It fits batch-16. The text of the two requirements remains only in
     git, the site's History has nothing left to show, four tests change, and the defect returns each
     time a requirement is superseded, until the next purge.
2. **Should the four use cases with an exempt SwRS get their own item?** Recommended: yes, for
   okfreq. In the project's coverage mode, it ignores the tests of an exempt SwRS.

## Evidence

For the purge of section 3; to be rewritten if question 1 is answered otherwise.

- **C1**: the JSON report of `just requirements-report`, before and after on the same base, shows
  `StRS-MDOKFSTUDIO-GFM-001` and `StRS-MDOKFSTUDIO-PREVIEW-001` going from "missing" to "covered". No
  other use case changes status.
- **C2**: in the report after the change, no use case lists a superseded or deprecated SwRS.
- **C3**: the purge prints that its trace check is OK, with two requirements fewer and two mapped. The
  mapping file gives `GFM-004` to `PREVIEW-076` and `GFM-012` to `PREVIEW-077`, and both old ids are in
  `retired_ids`.
- **C4**: the diff of `StRS-MDOKFSTUDIO-PREVIEW-001` holds only its `derived_by` list and its generated
  links; `approved_by` and `approved_at` are unchanged.
- **C5**: after `just requirements-chunks`, `npm run test:viewer-graph` passes with
  `STUDIO_REQUIRE_CHROMIUM=1` and `STUDIO_REQUIRE_REQUIREMENTS_REPORT=1`, so that no test is skipped.
- **C6**: each test moved to the scratch bundle fails when that bundle's superseded behaviour is made
  active again (tried, not committed).
- **C7**: `just requirements-lint` and `just requirements-ids-check` pass, and the diff holds no file
  under `src/`.
- **C8**: `just check` passes once on the rebased head, and the pull request CI is green at that commit.
