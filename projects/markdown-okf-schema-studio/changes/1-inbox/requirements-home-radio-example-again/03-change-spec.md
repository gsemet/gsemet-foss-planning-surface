# The requirements home shows the radio list as its example again

Short name: `home-example`

## Goal

The home page of the requirements site (`out/site/requirements/index.html`) explains how a
requirement is tied to its code and to its test, with "A real example". That example becomes the
radio choice list again (SwRS-MDOKFSTUDIO-MDEXT-005), something Studio adds to Markdown. Its code and
test excerpts have coloured code, the line numbers of the file and a highlighted marker line.

CR-625 delivered this. CR-642 (PR #747) lost it when okfreq started to write the home page: okfreq
0.20 takes the first requirement it can show, today SwRS-MDOKFSTUDIO-DELIV-001, and prints plain
excerpts. okf-schema 0.21.0, on PyPI since 2026-12-23, brings what was missing.

## Current state (`main` at ea6babe6)

- `pyproject.toml` asks for `okf-schema[diagrams]>=0.20.0`; `uv.lock` holds 0.20.0.
- `just requirements-chunks` runs `okfreq generate-report requirements --html-chunks ...`. okfreq
  writes the whole page body, the example included, and `viewer.css`. Studio adds the frame and the
  cream settings (`test/site/requirementsSite/theme.ts`).
- `test/site/requirementsSite/chunks.test.ts` has a test that requires plain code blocks: "the home
  shows a real requirement with the marker of its code and the marker of its test, each captioned with
  its file and line and shown as a plain code block". It fails on the output of 0.21.0.
- DELIV-001 S1, its Verification notes and its second Known issue describe the plain excerpts.

What okf-schema 0.21.0 does, read in its source and run in memory on this repository:

- The optional top-level key `report_example` of `requirements/config.yml` names the example. If that
  requirement cannot be shown, okfreq prints one warning, shows the automatic choice and still exits 0.
- MDEXT-005 is accepted, with no warning.
- An excerpt is `<pre class="req-code">` with one `<span class="req-line" data-line="N">` per line. The
  marker line also has `req-mark`; coloured runs have `req-comment`, `req-keyword`, `req-string`,
  `req-number` or `req-name`. An excerpt is one line before the marker and six after.
- okfreq takes the first file, in alphabetical order, that holds a marker. No setting chooses the file.
  For MDEXT-005 today: `src/core/render/attributeShift.ts:38` and
  `test/core/render/radioGroups.test.ts:35`.
- `validate`, `lint --check` and `update-coverage --check` of 0.21.0 pass on the bundle, with no
  generated file to change.

## What changes

### 1. The dependency (`pyproject.toml`, `uv.lock`, `CONTRIBUTING.md`)

- The `requirements` group asks for `okf-schema[diagrams]>=0.21.0`.
- `uv.lock` moves okf-schema only (`uv lock --upgrade-package okf-schema`). Its new dependency
  Pygments is already locked, at 2.21.0. No other package changes version.
- In "Dependency Updates" of `CONTRIBUTING.md`, "the floor of okf-schema 0.20" becomes 0.21. The Python
  floor stays 3.12.

### 2. The setting (`requirements/config.yml`)

Add the top-level key `report_example: SwRS-MDOKFSTUDIO-MDEXT-005`, with a short comment saying why:
the radio list is a Studio addition.

### 3. The test on the real chunks (`test/site/requirementsSite/chunks.test.ts`)

The test named above changes its intent, because the plain block was the known limit this change
removes; the pull request says so (constitution, section 3). It gets a name that matches, and keeps
its marker `@tests_req SwRS-MDOKFSTUDIO-DELIV-001#S1`. What it checks is in "Evidence", 1.

### 4. The page in Chromium (`test/site/siteLayout.browser.test.ts`)

One new test, with the same marker, checks that the excerpts look right with the site's stylesheet. See
"Evidence", 2.

### 5. The requirement and the documents

- SwRS-MDOKFSTUDIO-DELIV-001, S1: the example is the requirement the project names in its
  configuration. Its excerpts are shown in coloured code, with the line numbers of the file and the
  marker line highlighted. "Shown as a plain code block" goes; the captions `<file>:<line>` and "a
  marker that names a scenario counts" stay.
- Same file, Verification notes: the S1 test names follow the renamed and new tests, and Criteria no
  longer says "in a plain code block". `report_example` and MDEXT-005 are named here.
- Same file, Known issues: remove "the okfreq chunks give the excerpts of the real example no line
  numbers of the file and no highlighted marker line". The other Known issue stays.
- The normative statement of DELIV-001 and the text of MDEXT-005 do not change.
- `requirements/tiers/log.md`: a dated entry with the reason. Then `just requirements-update`.
- `CONTRIBUTING.md`, in the paragraph on `out/site/requirements/`: "one real requirement as an example"
  also says that `report_example` chooses it.
- `CHANGELOG.md` gets an "Unreleased" line only if the pull request is a `feat` or a `fix`.

## Colours

The site is cream and light only, so the default code colours of okfreq work without any
`--okfreq-code-*` setting. Measured contrast ratios (4.5 is the minimum for text):

| Text | On the excerpt (`#fbf8f1`) | On the marker line (`#ececec`) |
| --- | --- | --- |
| Comment `#57606a` | 6.02 | 5.41 |
| Keyword `#a0245a` | 6.84 | 6.14 |
| String `#14661f` | 6.71 | 6.03 |
| Name `#1a4fa0` | 7.42 | 6.66 |
| Line number `#5e5850` | 6.63 | 5.95 |
| Other code `#2b2a27` | 13.53 | 12.15 |

This change adds no colour setting, unless question 2 is answered otherwise.

## Decisions

| Answer | Decision | Where |
| --- | --- | --- |
| 2026-12-17, the owner | The example is the radio choice list requirement, with its code and test excerpts | Goal, 2 |
| 2026-12-23, the owner | Restored with an okfreq setting, then a small Studio change | 1, 2 |
| 2026-12-23, the owner | okf-schema is released: finish the adaptation | 1 to 5 |
| Destination | Running batch batch-16 | |

## Out of scope

- Any change to okf-schema, or a second highlighter in Studio.
- The behaviour of the radio list, and the rest of the home page (diagram, figures, areas).
- A dark theme for the site.
- Refreshing the copied skill `.agents/skills/okfreq` from okf-schema 0.21.0.
- Any change under `src/`, unless question 1 is answered with option A.

## Evidence

1. **The real chunks** (`chunks.test.ts`). The test reads `report_example` in
   `requirements/config.yml` at the head under test, and the home page written from the real chunks:
   - `report_example` is SwRS-MDOKFSTUDIO-MDEXT-005 and the example card links to that requirement.
     This check matters: okfreq falls back to another requirement without failing;
   - there are two excerpts, code then test, each captioned with its file and line;
   - the line numbers of an excerpt follow each other, and the text of each line equals that line of
     the repository file;
   - each excerpt has exactly one highlighted line. Its number is the one of the caption, and it holds
     `@implements_req` or `@tests_req` with the id of the example;
   - each excerpt has at least one coloured run.

   The test fails on the previous code.
2. **In Chromium** (`siteLayout.browser.test.ts`), on the written home page:
   - the marker line has another background than its neighbours, and the line number is drawn;
   - a comment, a keyword and a string in the test excerpt have three colours, all different from
     plain code;
   - every text colour of the excerpts, line numbers included, reaches 4.5:1 on its background;
   - the page does not scroll sideways at 1128 px and at 390 px.
3. **No warning.** The output of `just requirements-chunks` has no line starting with
   `okfreq: report_example`.
4. **The lock file.** The diff of `uv.lock` changes okf-schema and its dependency list only.
5. **Gates.** `just requirements-lint`, `just ci-viewer-graph` and `just preflight` pass. On Windows
   `just preflight` runs the static and security stages only, and `just check` skips `chunks.test.ts`,
   so `just ci-viewer-graph` is run as well. The job `viewer-graph` confirms it in CI. The visual jobs
   also run on this pull request, because `pyproject.toml` and `uv.lock` are in
   `scripts/visual-scope-paths.txt`.
6. **Screenshots** in the pull request: the example card before and after, from the built site, in a
   1128 px wide window. No image shows the username or the home folder.

## Questions for the Chief of Staff

1. **Which code does the code excerpt show?** With the setting alone, okfreq picks
   `src/core/render/attributeShift.ts:38`. There the marker sits above a long comment, so the excerpt
   is comment lines only: no line of real code, and one colour. The test excerpt is fine. CR-625
   preferred `src/core/render/radioGroups.ts`, which okfreq 0.21.0 cannot be told to use.
   - A (recommended): in `attributeShift.ts`, move the marker line between the comment and
     `export function shiftIdentifierList`. The excerpt then shows the function. It is a small helper
     that renumbers the identifiers of a radio group, not the rendering itself. No behaviour changes.
   - B: keep the comment-only excerpt.
   - C: ask okf-schema for a setting that chooses the file, and wait for a release.

   The rest of the change does not depend on the answer. With A, evidence 1 also requires a keyword run
   in the code excerpt.
2. **Is the grey marker line right on the cream page?** The default `#ececec` is a neutral grey, faint
   on the excerpt (1.11:1), with a bar in the link colour at its left. CR-625 used the cream
   `--code-bg` (`#ede6da`, 1.17:1), where all the text colours still pass (4.5:1 or more). Recommended:
   set `--okfreq-code-mark` to that site token in `theme.ts`. The test "every setting of the
   requirements bodies equals its site token, its font or its scope colour" in `siteTheme.test.ts`
   counts the settings, so it changes too. Without an answer, the default stays.
