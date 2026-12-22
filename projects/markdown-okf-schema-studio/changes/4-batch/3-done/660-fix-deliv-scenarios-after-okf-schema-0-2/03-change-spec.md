# Bring the delivery SwRS back in line with the okf-schema 0.20 site

## Goal

When the published site switched to the okfreq / okf-schema 0.20 chunks (PR #747), six delivery scenarios
stopped matching what the site does, three more still describe a trace file okfreq no longer reads, nine
scenarios lost their test marker, and the Verification notes of the delivery SwRS kept naming the viewer tests
that PR deleted. Release 1.18.0 shipped with these gaps named in its notes. This change makes the delivery
requirements say again what the site does today, and puts a test that runs in CI under every scenario that lost
one, or removes or declares what no test can show. The owner approved each rewrite below on 2026-12-21
(`02-answers.md`, "Oui à tout"); the Chief of Staff settled the points the spec left open on the same day,
following that answer and the constitution (see "Decisions of the Chief of Staff", Q8 to Q15 of
`02-answers.md`).

One pull request, in the Studio repository (`C:/Users/gaeta/Projets/markdown-okf-schema-studio`), stacked after
CR-657 (see "Order with CR-657"). No change to `src/`: the behaviour under test is the site wrapper
`test/site/requirementsSite/` and the okfreq chunks it embeds. Every requirement rewording here is a contract
wording change with no product change, and the PR body lists each one as such (area 11).

Reference: `intake/deliv-gaps-before-after.html` (the before/after report of PR #747: before = 4d98eed4,
after = 531ed6eb). It is evidence, not a mock; it holds the exact messages, HTML and widths quoted below.

## Rules to load

- `.agents/constitution.md` (requirements describe what the extension does today; a known bug is written
  "Known issue: …"; markers move with the code).
- `requirements/guidelines/requirements.guidelines.md` and `requirements/guidelines/project.guidelines.md`,
  section "During a change" (markers, scenario fragments, `just check-markers`, at most 3 IDs per marker
  block, the dated `requirements/tiers/log.md` entry).
- Every SwRS touched here is `req_lifecycle: proposed`: no `approved_by` / `approved_at` to set. The generated
  frontmatter lists (`implemented_in_files`, `tested_in_files`), `status` and the Links block are never edited
  by hand: `just requirements-update` writes them.
- `.agents/guidelines/ci.guidelines.md` for the `test:viewer-graph` change (area 4).

## Where a test on okfreq output runs (applies to every area)

- A test that reads the real chunks (`out/requirements-chunks/`, written by `just requirements-chunks`) goes in
  a file listed in the `test:viewer-graph` script of `package.json`, so it runs in the CI job `viewer-graph`,
  where the chunks are written and `STUDIO_REQUIRE_REQUIREMENTS_REPORT=1` makes their absence a failure. It
  never goes only in a file that runs where no chunks exist and so only skips: `test:unit` (`just check`, job
  `static`) writes no chunks.
- `test/site/requirementsSite/chunks.test.ts` is such a file today: it runs only in `test:unit`, where it skips,
  and it carries `DELIV-036#S1`. The coder either adds `out/test/site/requirementsSite/chunks.test.js` to
  `test:viewer-graph`, or moves its real-chunk tests (with their markers) into a file of that script. Either
  way, every test this CR restores or keeps on real chunks runs, not skipped, in `viewer-graph`.
- A test that runs okfreq on a scratch bundle goes in the new okfreq-step file (area 3), also listed in
  `test:viewer-graph`.

## What changes

### 1. DELIV-001 S1: today's output, the gap as a Known issue (answer 1, decisions Q8 and Q14)

File: `requirements/tiers/swrs/delivery/SwRS-MDOKFSTUDIO-DELIV-001.md`.

- The THEN of S1 is reworded to today's output: the statement and a scenario of one real requirement, with the
  marker comment of its code and the marker comment of its test, each read from a source file, captioned with
  its file and line (`<file>:<line>`) and shown as a plain code block. The words "in coloured code with the line
  numbers of the file and the marker line highlighted" go. The rest of S1 (the three layers, the areas, the
  chain diagram, the CI checks, 50 % / 100 % of the 2 marker targets, "Retired requirements", the Requirements
  link) stays. Facts from the report: 0 coloured spans in both `<pre>`, no line numbers, no highlighted band;
  the example is the first active SwRS okfreq finds with scenarios, implemented and tested (`html_model.py`,
  `model.example`), today SwRS-MDOKFSTUDIO-DELIV-001 itself.
- Under `### Known issues`, an entry names the gap and no okf-schema version: "Known issue: the okfreq chunks
  give the excerpts of the real example no line numbers of the file and no highlighted marker line." (wording
  the coder's, content as given).
- Test: an assertion on the real chunks, under `@tests_req SwRS-MDOKFSTUDIO-DELIV-001#S1`, in a
  `test:viewer-graph` file (for example `siteLayout.browser.test.ts`, or `chunks.test.ts` once it joins the
  script): the home's example shows two plain code blocks (`<pre>` with no coloured span), each captioned
  `<file>:<line>` (a path and a line number), one for the code marker and one for the test marker.
- The request to okf-schema (line numbers and a highlighted marker line) is outside this CR: the Chief of Staff
  passes it on, on the owner's word. Nothing in this PR asks okf-schema for it.

### 2. DELIV-001 S3, its statement, and DELIV-011 S2: the build stops (answer 2, decision Q11)

Files: `SwRS-MDOKFSTUDIO-DELIV-001.md`, `SwRS-MDOKFSTUDIO-DELIV-011.md`.

- DELIV-001 S3 (refusal), reworded: GIVEN no chunks manifest (`out/requirements-chunks/manifest.json`), or a
  file that is not an okfreq report manifest; WHEN the site is built; THEN the build stops (exit 1) with the
  message "The requirements chunks are missing: <path>/manifest.json does not exist (run `just
  requirements-chunks`)." or "okfreq report manifest: this file is not an okfreq report manifest.", and writes
  no `requirements/`. The messages are those of `readManifest` and `checkManifestFormat` in
  `test/site/requirementsSite/manifest.ts`; quote them exactly as the code throws them. The scenario title
  ("Report missing or unreadable") may follow the new wording.
- The clause "a marker file that cannot be read, or that holds no marker of the requirement, is left out with
  its caption, and no sentence takes its place, and the statement and the scenario stay" is checked against the
  okfreq installed by `just dev` (okf-schema 0.20.0 in `uv.lock`): kept if true, removed if not. The
  Spec-writer's reading of the okf-schema 0.20.0 source (`okf_schema/okfreq/html_pages.py`, `_snippet`): a file
  that cannot be read or holds no marker keeps its caption and gets the sentence "The marker could not be read
  from this file when the report was built.", so the clause does not hold and is removed. The coder confirms
  this on the installed package (read the installed `html_pages.py`, or run okfreq on a scratch bundle) and
  writes the outcome in the PR body. If it turns out true after all, it stays and gets a test.
- The Normative behavior and the `description:` of DELIV-001 are reworded in this CR so they agree with S3:
  "or states that the report was not generated" becomes that the build stops, naming what is missing, when the
  chunks are missing or are not an okfreq report manifest. Both texts say the same thing (the `description:`
  is the statement on one paragraph).
- DELIV-011 S2 (boundary, "No report"), reworded with S3: GIVEN no chunks manifest, or a file that is not an
  okfreq report manifest; THEN the build stops with the same message (exit 1) and writes no search index.
- Tests (hand-written chunks, so they run in `test:unit`): the existing tests in
  `test/site/requirementsSite/manifest.test.ts` (lines 21, 27, 34) and `write.test.ts` ("a manifest the site
  cannot read, or chunks that are missing, stop the writing before any page") keep
  `@tests_req SwRS-MDOKFSTUDIO-DELIV-001#S3`; add `@tests_req SwRS-MDOKFSTUDIO-DELIV-011#S2` to the
  `write.test.ts` test, extended so it also covers the "not a manifest" case
  (`{"hello":"not a manifest"}` as `manifest.json`, the exact message) and asserts no `search-index.js` is
  written. Keep the 3-ID cap of a marker block.

### 3. DELIV-014 S3: accepted, tested on the okfreq chunks step (answer 3)

File: `SwRS-MDOKFSTUDIO-DELIV-014.md`. The scenario text stays: the message is word for word the same, now
raised by `okfreq generate-report … --require-diagrams` (recipe `requirements-chunks` in the `justfile`) before
the site build starts.

- New test file, for example `test/site/requirementsSite/okfreqChunks.browser.test.ts` (the name is the
  coder's): it writes a scratch requirements bundle in the temp folder (never the project's `requirements/`),
  runs okfreq on it with the arguments of the `requirements-chunks` recipe, and checks the result. okfreq is run
  as the project runs it: `uv run --no-sync --group requirements okfreq generate-report <bundle> --html-chunks
  <out> --folder-links --require-diagrams` (never a global install).
- So that the test guards the shipped recipe and not a copy, it reads the `requirements-chunks` recipe from
  the `justfile` at the head under test and fails when the recipe's okfreq flags differ from the ones it runs.
- The S3 test: one use case whose `### Use case diagram` fence Mermaid cannot parse (as in the report:
  `H --> A[[[Area page`). It asserts exit code 1, that the output names the use case id, its file path and
  Mermaid's parse message, and that no chunks folder (or no `manifest.json` and no diagram) is written. Marker:
  `@tests_req SwRS-MDOKFSTUDIO-DELIV-014#S3`.
- The browser this file needs is not the Node Playwright Chromium that `siteLayout.browser.test.ts` launches:
  okfreq draws the diagrams in the Chromium of Python Playwright (installed by `just dev`). The skip rule
  therefore probes what okfreq uses: before its cases, the file runs okfreq once on a valid scratch bundle with
  `--require-diagrams` (or an equivalent probe of the requirements group's Python Playwright Chromium); when
  `uv`, the requirements group or that Chromium is missing, it skips every case with a message naming what is
  missing, unless `STUDIO_REQUIRE_CHROMIUM=1`, where it fails.
- In `test:unit`: the glob of `test:unit` (`out/test/{…,site}/**/*.test.js`) matches this file, so
  `just check` (job `static`, and locally) runs it too. Where `just dev` was run (requirements group and Python
  Playwright Chromium present) it runs every case; where they are absent (the `static` job installs no Python
  Playwright Chromium) it skips with its message, since `STUDIO_REQUIRE_CHROMIUM` is not set there. The coder
  reports in the PR body the time the file adds to `just check` locally. Its CI proof is the `viewer-graph` job
  (area 4).
- Verification notes of DELIV-014 rewritten: they name this test, the `siteLayout.browser.test.ts` test of S1,
  and no longer `test/site/requirementsViewer/useCaseDiagram.test.ts` or `pages.test.ts`.

### 4. CI and the files that describe it

- Add the new okfreq-step file, and `chunks.test.js` if the coder keeps the real-chunk tests there, to the
  `test:viewer-graph` script of `package.json`. They run in `just ci-viewer-graph`, job `viewer-graph`
  (`ubuntu-latest`, on every pull request and every push to `main`), which already has Python Playwright
  Chromium, `uv` and the requirements group, since it runs `just requirements-chunks`, and sets
  `STUDIO_REQUIRE_CHROMIUM=1` and `STUDIO_REQUIRE_REQUIREMENTS_REPORT=1`. No new job, no new target, no new step;
  the job keeps its 15-minute timeout.
- Files that describe what `viewer-graph` runs, updated so each names the okfreq chunks step tests (and the
  real-chunk tests of `chunks.test.ts` if they join) next to the requirements pages tests:
  - the comment above the `viewer-graph` job in `.github/workflows/ci.yml`;
  - the comment above `ci-viewer-graph` in the `justfile` (lines 596–598 today);
  - `CONTRIBUTING.md` lines 531–535 (what `ci-viewer-graph` runs) and lines 614–630 (the requirements site
    paragraph: the "waived" badge only in the acceptance-paths coverage mode, area 5; where the wrapper's tests
    and `chunks.test.ts` run, and that `chunks.test.ts` "skips when they are absent" only outside
    `viewer-graph`; the okfreq-step test);
  - `docs/how-we-test.md` lines 153–156 (the `*.browser.test.ts` files of `test/site`) and the
    `just ci-viewer-graph` "Command:" line (158–159).
  Line numbers are those of `main` at the spec's writing; after CR-657 lands, the coder finds the same
  passages.
- What only the first CI run proves: okfreq and Mermaid in Python Playwright's Chromium on Linux, and the job's
  total time with the added tests (areas 1, 3, 5, 6, 7) under its timeout.

### 5. The trace file okfreq 0.20 no longer reads (answer 4, decisions Q9 and Q12)

okfreq 0.20 `generate-report` takes no trace file: it reads the markers of the source files itself (its options
are `--output-json`, `--output-summary-md`, `--html-single`, `--html-site`, `--html-chunks`,
`--require-diagrams`, `--folder-links`). Four scenarios still speak of `requirements-trace.json`, "a trace" or
"no trace file". All four get the same rewording, in this CR.

The rule, the same for each: a GIVEN "a trace that names …" becomes "markers (`@tests_req` / `@accepts_req`)
that name …"; a clause "with no trace file …" is reworded to the case that exists now, the paths or scenarios
that no marker names, if a test shows the behaviour the clause states (or the behaviour the site has in that
case, written as it is); otherwise the clause is dropped. The PR body says, for each clause, which way it went
and why.

- **DELIV-036 statement, `description:` and S2** (boundary, a waived path), file `SwRS-MDOKFSTUDIO-DELIV-036.md`:
  - S2 reworded: in the coverage mode `linked-swrs-and-acceptance-paths`, an active use case with
    `acceptance_exemption: true` and a reason has each path carry a "waived" badge and the reason in place of
    the accepted files. The scenario says that this project uses `linked-swrs-and-validation-test`
    (`requirements/config.yml`, `strs_test_coverage_mode`), where okfreq ignores the exemption and the page
    shows "Accepted by 0" and no badge and no reason, and that no StRS of the project uses an exemption today.
  - "With or without a trace file" becomes "whether or not a marker names its paths" if the badge and the
    reason show in both cases; otherwise the clause is dropped.
  - The Normative behavior and the `description:` ("… or its acceptance waiver and the reason") are reworded to
    agree with S2: the waiver and its reason show in place of the accepted files in the acceptance-paths
    coverage mode only. Both texts say the same thing.
  - Tests, in the okfreq-step file of area 3, under `@tests_req SwRS-MDOKFSTUDIO-DELIV-036#S2`:
    (a) a scratch bundle whose `config.yml` sets `strs_test_coverage_mode: linked-swrs-and-acceptance-paths`
    and one StRS with `acceptance_exemption: true` and `acceptance_exemption_reason`: the chunk body of the use
    case holds, on each path row, `<span class="tag waived">waived</span>` and the reason under "Accepted by";
    (b) the same use case with no `@tests_req` / `@accepts_req` marker naming any of its paths anywhere in the
    scratch project, checked the same way; (c) the same bundle with
    `strs_test_coverage_mode: linked-swrs-and-validation-test`: no `waived` badge, no reason, and "Accepted
    by 0" on each path.
- **DELIV-036 S1** (nominal, paths with their tests and acceptances): the GIVEN "a trace that names a test file
  for S1 and S2 and an acceptance file for S1" becomes markers that name them. The clause "with no trace file the
  paths are listed without files and the page says that the trace file was not generated" is reworded to a use
  case whose paths no marker names (for example: the paths are listed with no tested and no accepted file), as
  the chunks show it, or dropped. The existing test (`test/site/requirementsSite/chunks.test.ts`, marker at line
  148) keeps `@tests_req SwRS-MDOKFSTUDIO-DELIV-036#S1` and runs in `viewer-graph` (see "Where a test on okfreq
  output runs"); the "no marker" case, if kept, is tested on a scratch bundle in the okfreq-step file, under the
  same marker.
- **DELIV-009 S5** (nominal, each scenario lists its tests): the GIVEN "a trace that names a test file for S1
  only" becomes a marker `@tests_req <ID>#S1` and no marker for S2. The clause "with no trace file, no scenario
  is marked "missing" and no test is listed per scenario" is reworded to the case of a behaviour none of whose
  scenarios a marker names, as the chunks show it, or dropped. The rest of the THEN (the Tested by list keeps
  the side margin of the GIVEN / WHEN / THEN columns) stays. The existing test
  (`test/site/siteLayout.browser.test.ts`, marker at line 278) keeps `@tests_req SwRS-MDOKFSTUDIO-DELIV-009#S5`;
  the reworded clause, if kept, is tested on a scratch bundle (okfreq-step file) under the same marker.
- **DELIV-001 S5** (nominal, paths and scenarios counted): the GIVEN "a report and a `requirements-trace.json`
  (`okfreq trace requirements --json`) for 2 active StRS …" becomes "a report built from requirements and
  markers for 2 active StRS …"; the counts and cards of the THEN stay as written if the existing test still
  shows them (`test/site/siteLayout.browser.test.ts`, marker at line 305, keeps
  `@tests_req SwRS-MDOKFSTUDIO-DELIV-001#S5`). S5 has no "no trace file" clause; its trace-less case is S6 (area 7).
- Verification notes of DELIV-001, 009 and 036 are rewritten with area 9: they name `chunks.test.ts`,
  `siteLayout.browser.test.ts` and the okfreq-step file, no longer `pages.test.ts`, `model.test.ts`,
  `home.test.ts` or "the trace fixture".

### 6. DELIV-008 S4: rounded to the pixel, on every map, overlaps tested again (answer 5)

Files: `SwRS-MDOKFSTUDIO-DELIV-008.md`, `test/site/siteLayout.browser.test.ts` (or another `test:viewer-graph`
file).

- S4 reworded: "… the SVG is never wider than its natural width and at least 85 % of it, rounded to the
  pixel, …"; the rest of the THEN stays (scroll at 800 px, no text box widened by 5 % on each side
  overlapping another text or a pill, nor running past the SVG).
- The width check runs on every use case page that has a map, at 1280 px and 800 px, as the overlap test does
  (not on one page only): `mapWidth <= natural` and `mapWidth >= 0.85 * natural - 0.5` (the 0.5 px tolerance of
  the old `metroMap.browser.test.ts`). The test "a use case page draws its map and its diagram, the map is at
  least 80 % …" changes with it: its title and the comment that explains why S4 was untagged go, and
  `@tests_req SwRS-MDOKFSTUDIO-DELIV-008#S4` goes back on it (or on the new overlap test; mind the 3-ID cap: this
  block already holds DELIV-008, DELIV-014 and DELIV-018).
- A test covers "no text overlaps" again: port the `measure` check of the deleted
  `test/site/requirementsViewer/metroMap.browser.test.ts` (read it with `git show
  4d98eed4:test/site/requirementsViewer/metroMap.browser.test.ts`): every `text` / `tspan:not(.code)` box
  widened by 5 % on each side, no overlap over 0.5 px with another text or a `rect.pill`, no text past the SVG.
  It runs on the real chunks written by `just requirements-chunks`, in the pinned fonts (`pinSiteFonts`), on
  every use case page that has a map, at 1280 px and 800 px. Marker: `@tests_req SwRS-MDOKFSTUDIO-DELIV-008#S4`.
  The tolerance is never loosened; an overlap it finds is a real finding (see "If a restored test fails").
- Verification notes of DELIV-008 rewritten: no `requirementsViewer/` file; name the tests above.

### 7. The nine lost markers: a test, a removal or a declared gap (answer 6, decisions Q9 and Q13)

For each scenario below, the coder restores a Studio-side test where one can check the scenario, otherwise the
SwRS declares the gap (a line in its Verification notes, "Not tested since okfreq 0.20: …, why"). DELIV-001 S6
is the exception: Q13 removes it when no test can show it (below). A test on the real chunks goes in a
`test:viewer-graph` file; a test on a scratch bundle in the okfreq-step file (see "Where a test on okfreq output
runs"). The column "Lead" is the Spec-writer's reading of where a test can go, not a decision; the coder may
choose another place within that rule.

| Scenario | What it says | Lead |
| --- | --- | --- |
| DELIV-001 S4 | no SwRS needs markers: the figures read "n/a" | scratch bundle whose only SwRS is exempt; okfreq's `percent` writes `n/a` for a zero whole |
| DELIV-001 S6 | no `requirements-trace.json`: counts n/a, the page says the trace file was not generated | okfreq 0.20 takes no trace file (area 5). Decisions Q9 and Q13: reword S6 to what the home shows today in the nearest case that exists (for example, requirements whose paths and scenarios no marker names: declared counts kept, tested counts at 0) if a test can show it; otherwise remove S6 (its `scenarios:` entry and its section), and the PR body lists the removal as a contract wording change |
| DELIV-001 S7 | the "How it works" diagram: three labelled rows, the boxes and the three markers | real chunks: the home page's diagram labels and marker boxes (`html_pages.py`, `_diagram_box`), at least in the HTML; the geometry (same top, no crossing) in the browser. The GIVEN "the site built, with or without a report" is reworded to "the site built" (a site without a report no longer builds, area 2) |
| DELIV-008 S2 | two paths share states: one `join` circle, one group per shared step, "2 paths" line, legend | real chunks: a use case with two paths that share a state, or a scratch bundle |
| DELIV-008 S3 | no Main paths: "paths are not written yet", behaviours listed, no map | scratch bundle with a StRS without `### Main paths`, or a real one if any exists |
| DELIV-009 S3 | a table scenario shows its table, no empty Given / When / Then columns | real chunks (the old guard "no scenario card of the requirements bundle is empty") or a scratch bundle |
| DELIV-009 S4 | steps, a note and a table, in source order | scratch bundle with one such scenario |
| DELIV-010 S1 | a retired SwRS row: "superseded by" with a link to the replacement's full ID, `retired` class, no page | real chunks: SwRS-MDOKFSTUDIO-GFM-012 superseded by SwRS-MDOKFSTUDIO-PREVIEW-077 (already used by the History test of `siteLayout.browser.test.ts`) |
| DELIV-014 S2 | no diagram section: the page is the page without this behaviour | real chunks: a use case without `### Use case diagram` has no `figure.ucd`, or a scratch bundle |

Each restored test carries `@tests_req <SwRS-ID>#S<n>`. Each declared gap is a line in the SwRS and a line in
the PR body; a reworded or removed DELIV-001 S6 and the reworded DELIV-001 S7 GIVEN are listed in the PR body as
contract wording changes with no product change.

Not part of the nine: DELIV-001 S2 and DELIV-009 S2 have no test marker either, but had none before PR #747
(checked at 4d98eed4); they are out of scope.

### 8. Order with CR-657 (decision Q15)

CR-657 also edits `test/site/siteLayout.browser.test.ts` and `docs/how-we-test.md`. This CR lands after
CR-657: its branch is stacked on CR-657's (or rebased on `main` once CR-657 has merged), per
`.agents/guidelines/stacked-prs.guidelines.md`, and its edits to those two files are made on top of CR-657's.

### 9. Verification notes of the thirteen delivery SwRS (answer 7, decision Q10)

All thirteen delivery SwRS whose Verification notes name a deleted test file are updated: DELIV-001, 007, 008,
009, 010, 011, 012, 013, 014, 016, 017, 018 and 036. The deleted files they name include
`test/site/requirementsViewer/` (`home.test.ts`, `pages.test.ts`, `model.test.ts`, `metroMap.test.ts`,
`metroMap.browser.test.ts`, `mainPaths.test.ts`, `useCaseDiagram.test.ts`, `search.test.ts`, `bundle.test.ts`,
`cards.test.ts`, `searchMatch.test.ts`, `idLayout.browser.test.ts`, `write.test.ts`). Each Verification notes
section names only test files that exist at the head of the PR and the tests that now carry its markers, and no
longer mentions a trace file or "the trace fixture". The "Statement before the rewrite, kept for its details"
lines are history and stay as they are.

### 10. Requirements bookkeeping

- `just requirements-update` (generated file lists, coverage, navigation), committed.
- A dated entry in `requirements/tiers/log.md` naming the rewritten scenarios and statements, the restored
  markers, the removed scenario if any and the declared gaps.
- `just requirements-lint` and `just check-markers` green; `okfreq validate --check-links --project-root .` as CI
  runs it.

### 11. Commits and PR

- Commit types per `.agents/guidelines/git-commit-message.guidelines.md` (`test:` for the tests, `docs:` for
  the requirement text, or as the guideline says; no scope outside `fix` / `feat`). A `CHANGELOG.md` line only if
  the PR holds a `feat` or `fix` commit (pull-request guidelines, "CHANGELOG line").
- The PR body (template sections) lists: the requirement IDs changed, with their source and test files; each
  of these as a contract wording change with no product change:
  - DELIV-001: the statement, `description:`, S1 and its Known issue, S3, S5, the S7 GIVEN, and S6 (reworded or
    removed);
  - DELIV-008 S4; DELIV-009 S5; DELIV-011 S2;
  - DELIV-036: the statement, `description:`, S1 and S2.
  It also gives the outcome of the marker-file check of area 2 and of each "no marker names it" clause of area 5
  (kept as reworded, or dropped, and why), every declared gap of area 7, the time the okfreq-step file adds to
  `just check` locally, and which of the new tests ran locally and which were proven only in `viewer-graph`
  (Evidence 2). No CR number in the body text.

## Decisions of the Chief of Staff (2026-12-21)

Given on the owner's "yes to all" and the constitution (Q8 to Q15 of `02-answers.md`):

- Q8. DELIV-001 S1: the THEN describes today's output (plain code blocks); a Known issue next to it names what
  is missing (line numbers and a highlighted marker line). (Area 1; refined by Q14.)
- Q9. DELIV-036 S2 "without a trace file": reworded to the case that exists now, a use case whose paths no
  marker names, if the badge behaviour holds there; otherwise the clause is dropped. DELIV-001 S6: reworded to
  today's behaviour if a test can show it (the "otherwise declare a gap" branch is replaced by Q13). Each
  rewording is listed in the PR body as a contract wording change with no product change. (Areas 5, 7, 11.)
- Q10. All thirteen delivery SwRS whose Verification notes name deleted test files are updated. (Area 9.)
- Q11. DELIV-001's Normative behavior and `description:` are reworded in this CR to agree with the reworded S3.
  (Area 2.)
- Q12. DELIV-001 S5, DELIV-009 S5 and DELIV-036 S1 get the same rewording as DELIV-036 S2, in this CR.
  (Areas 5, 11.)
- Q13. If no test can show a reworded DELIV-001 S6, S6 is removed; the PR body lists the removal as a change to
  the contract's wording. (Area 7.)
- Q14. The Known issue of DELIV-001 S1 names the gap (the okfreq chunks give no line numbers and no highlighted
  marker line) and no okf-schema version; the request to okf-schema stays outside this CR, and the Chief of
  Staff passes it on, on the owner's word. (Area 1.)
- Q15. This CR lands after CR-657, which edits `test/site/siteLayout.browser.test.ts` and `docs/how-we-test.md`
  too. (Area 8.)

## If a restored test fails

A test restored by this CR that fails on the current chunks (an overlap in a real map, a map under 85 % on some
page, a missing `join`, an empty card) is a finding about okfreq 0.20, not a reason to loosen the test: the
coder stops and reports it to the Chief of Staff with the failing case, and does not change the check's
tolerance, narrow the pages it runs on, or delete the case.

## Out of scope

- The okf-schema request (line numbers and a highlighted marker line): the Chief of Staff, on the owner's word.
- Any change to `src/`, to the okfreq chunks or to the site's look.
- Switching `strs_test_coverage_mode` to `linked-swrs-and-acceptance-paths`.
- DELIV-001 S2 and DELIV-009 S2 (untested before PR #747 as well).
- Restoring the degraded Requirements home without a report.

## Evidence

1. `just dev` in the worktree, then `just requirements-chunks` (okf-schema 0.20.0 installed; the main checkout's
   `.venv` still holds 0.19.0).
2. The PR's CI run of the job `viewer-graph`, green at the head: its report (`out/reports/viewer-graph/`, the
   job log) shows the okfreq-step tests, the real-chunk tests of areas 1, 5, 6 and 7 and the `chunks.test.ts`
   tests (if they join) as run, not skipped, and the job under its 15-minute timeout. Locally, on Windows, the
   coder runs the new and changed tests as far as Windows allows (`just ci-viewer-graph`, or the files one by
   one with `STUDIO_REQUIRE_CHROMIUM=1` and `STUDIO_REQUIRE_REQUIREMENTS_REPORT=1`), and the PR body says which
   ran locally and which only in CI; the CI run is the proof.
3. The DELIV-014 S3 test fails when its broken fence is replaced by a valid one, and the DELIV-008 S4 width check
   (run on every map, area 6) fails at `0.85 * natural - 0.3` on StRS-MDOKFSTUDIO-REVIEW-005 at 800 px (short by
   0.40 px, so the 0.5 px tolerance is what lets it pass): each shown once by a local mutation, not committed.
4. `uv run --no-sync --group requirements okfreq trace requirements` (or the coverage output CI uses): every
   scenario of area 7 is listed with a test, declared as a gap in its SwRS, or (DELIV-001 S6) removed; DELIV-001
   S1, S3 and S5, DELIV-009 S5, DELIV-011 S2, DELIV-014 S3, DELIV-036 S1 and S2 and DELIV-008 S4 are listed with
   a test.
5. No file of `requirements/tiers/swrs/delivery/` names, outside the "Statement before the rewrite" history
   lines, a test file that does not exist at the head (a search for the deleted file names of area 9 finds
   none) or `requirements-trace.json` / "trace file" / "a trace that"; DELIV-001's statement, `description:`
   and S3 no longer say the report "was not generated"; no Known issue names an okf-schema version.
6. `just requirements-lint`, `just requirements-update` (no diff after), `just check`, then `just preflight`
   (on Windows, its static and security stages).
7. The PR's `static` job green at the head (the okfreq-step file skipping there with its message).

## Questions for the Chief of Staff

None: Q8 to Q15 of `02-answers.md` settle every point this spec and its critic raised.
