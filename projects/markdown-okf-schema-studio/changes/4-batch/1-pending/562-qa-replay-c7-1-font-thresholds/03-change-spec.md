# Measure the thresholds of QA replay c7-1 instead of fixed pixels

Short name: `qa-replay-c7-1-font-thresholds`. Repository: `gsemet/markdown-okf-schema-studio`,
written against `main` 8d44f0bf ("chore: version 1.15.1"). The project's rules rank above this
specification: `AGENTS.md`, `.agents/constitution.md`, the requirements guidelines
(`requirements/guidelines/requirements.guidelines.md`, `requirements/guidelines/project.guidelines.md`,
"During a change"), `.agents/guidelines/git-commit-message.guidelines.md`. When this text and a rule
conflict, the rule wins and the conflict is reported.

This CR has no `intake/request.md` and no `02-answers.md`: no grill answer exists. The only input is
[01-intent.md](01-intent.md) (filed 2026-11-01 from CR 228, round 2 Inspector review), cited as I1
to I4 below. Every choice the intent leaves open is a question of section 8, never a decision;
where section 5 or 6 needs one, it gives the recommended answer marked "pending Qn", and the
section follows the answer the Chief of Staff brings back.

## 1. Goal

The real-input replay c7-1 ("unrolling the toolbar keeps the first lines clear") checks its layout
against fixed pixel values. The owner wants it to keep passing when a font size or a theme changes
(for example on the Linux CI runner), and to keep failing when the bug it guards comes back.

- I1: the bug c7-1 found (the unrolled toolbar covering the first lines of a narrow side preview)
  is fixed; only the robustness of its test is left.
- I2: the wait "the unrolled rows to reach their full height" requires the toolbar to be taller
  than 120 px; its threshold is derived from a measured element (the collapsed toolbar's height)
  instead.
- I3: `besideToolbar` (the first paragraph starts above the toolbar's bottom edge) is derived from
  a measured element (the paragraph's line height) and retried instead of checked once.
- I4: proof: the scenario passes with a changed font size or theme, and still fails on the
  pre-fix layout.

## 2. Out of scope

- Any change to `src/`: the toolbar, its float (`#sphinx-myst-preview-content::before`,
  `src/core/preview/styles/contentLayoutStyles.ts`) and `src/page/modules/firstClearance.ts` stay
  as they are.
- The fixture `TOOLBAR_DOCUMENT`, the 900 x 900 viewport, the narrow-preview check
  (`width <= 460`), the `scrollY === 0` check, the wrap check on the heading and the paragraph
  (`linesUnderToolbar(...).hits.length === 0`) and the restore of the toolbar state in `finally`.
- The other QA 210 replays of `test/integration/realInput/qa210Replays.ts`, and the visual
  scenarios of `test/visual/toolbarFloatScenarios.ts` (v88 to v90), which have their own
  baselines.
- SwRS text, release notes, `CHANGELOG.md`, the writing skill
  `skills/writing-for-markdown-okf-schema-studio/` and a feature clip: no behaviour and no rendered
  syntax change.
- CI workflows and `ci-*` targets: the replay already runs in the real VS Code jobs.

## 3. Facts found while writing this specification

### 3.1 The scenario

`scenarioToolbarExpandKeepsFirstLinesClear` in `test/integration/realInput/qa210Replays.ts` (the
intent's path `test/integration/qa210Replays.ts` has moved under `realInput/`), lines 534 to 565,
with its helper `linesUnderToolbar` (lines 499 to 513):

1. Viewport 900 x 900, side preview of `TOOLBAR_DOCUMENT` (an `h1`, a two-line paragraph, a note),
   the preview at most 460 px wide.
2. The toolbar is collapsed if it was expanded, then expanded with a real click on
   `[data-sphinx-preview-toolbar-collapse]` (`clickToolbarCollapse`).
3. Lines 546 to 549, the first threshold: `waitFor("the unrolled rows to reach their full
   height", ...)` until `[data-sphinx-preview-toolbar-more]` has no
   `data-sphinx-preview-toolbar-animating` attribute **and**
   `[data-sphinx-preview-toolbar].getBoundingClientRect().height > 120`.
4. Line 550: the page is at its top.
5. Lines 552 to 554: `waitFor` until no text line box of `main > h1` nor of `main > p` intersects
   the toolbar rectangle (the guard of the fixed bug).
6. Lines 555 to 556, the second threshold: a one-shot `assert.ok(linesUnderToolbar(page,
   "main > p").besideToolbar)`, where `besideToolbar` is
   `element.getBoundingClientRect().top < bar.bottom` (line 511): a precondition saying the wrap
   check of step 5 is not vacuous for the paragraph.

It carries `@tests_req SwRS-MDOKFSTUDIO-LAYOUT-043#S1` and `#S4`. It runs in the full real-input
sequence (`test/integration/realInput/run.ts`, line 346) and alone with
`STUDIO_REAL_INPUT_SCENARIO=qa210-replays` (line 260), launched by
`npm run test:integration -- --trusted-only` (as in `CONTRIBUTING.md`, line 522).

### 3.2 What the toolbar's height depends on today

`src/core/preview/styles/pageChromeStyles.ts`: buttons are 30 x 30 px (line 450), rows and the
rows group have a 2 px gap, the toolbar has 3 px padding and a 1 px border (lines 155 to 189). Rows
2 to 4 sit in `[data-sphinx-preview-toolbar-more]` (`src/core/preview/previewToolbar.ts`, line 48).
So the collapsed toolbar is about 38 px tall and the expanded one about 134 px: no font enters it,
and 120 px sits about 14 px under the full height. What breaks the 120 px threshold is a change of
button size, gap or padding, a theme that changes the border, or a row added to or removed from the
group; the derived threshold of section 5.1 follows all of these.

### 3.3 What the paragraph's position depends on

The paragraph's top is the heading's top (the 40 px first gap) plus the heading's height and
margins. The heading's size follows `--sphinx-preview-font-size`
(`var(--studio-markdown-font-size, 14px)`, `pageChromeStyles.ts`, line 290) times
`--sphinx-preview-zoom`, and the heading may wrap to two lines in the narrowed column. A larger font
therefore pushes the paragraph down towards, then past, the toolbar's bottom edge (about 146 px
from the viewport top: 12 px offset plus 134 px). The exact positions at 14 px were not measured for
this specification (it needs a real VS Code run).

### 3.4 How a test can reproduce the pre-fix layout

The fix the replay guards is the invisible float `#sphinx-myst-preview-content::before`, sized by
`--sphinx-preview-toolbar-float-width` and `-height` (`contentLayoutStyles.ts`, lines 58 to 64). A
style element added to the preview frame with
`#sphinx-myst-preview-content::before { display: none !important; }` removes it, so the text runs
under the toolbar again, as before CR 226, without touching `src/`.

### 3.5 How a test can change the font size and the theme

Inside the preview frame (`withCurrentFrame` and `frame.evaluate`), after the render:
- font size: `document.documentElement.style.setProperty("--studio-markdown-font-size", "<n>px")`;
  `firstClearance.ts` observes the root's `style` attribute (line 334) and the content's size
  (ResizeObserver, line 312), so the float follows;
- theme: `data-sphinx-preview-theme-mode` on `<html>` takes `cream`, `white`, `dark` or `current`
  (`src/page/features/themeMode.ts`, line 79). Setting it in the frame changes no stored
  preference, unlike the toolbar's Theme button.

## 4. Decisions

None: there is no `02-answers.md`. The exact derived thresholds (I2, I3) and the shape of the proof
(I4) are questions Q1 to Q3. Sections 5 and 6 follow the recommended answers, pending them.

## 5. What changes

### 5.1 The full-height wait, `test/integration/realInput/qa210Replays.ts` (pending Q1)

- Before the click that expands the toolbar (after the collapse of step 2, when the state is
  `collapsed`), the scenario measures in the frame the collapsed toolbar's height
  (`[data-sphinx-preview-toolbar].getBoundingClientRect().height`) and the height of its main row
  (`[data-sphinx-preview-toolbar-row="main"]`).
- The wait of lines 546 to 549 keeps "no animating attribute" and replaces `> 120` with: toolbar
  height `>=` collapsed height `+` (number of `[data-sphinx-preview-toolbar-row]` elements inside
  `[data-sphinx-preview-toolbar-more]`) `x` main row height. Gaps are left out on purpose, so the
  floor sits a few pixels under the full height (about 128 of 134 px today) and never above it.
- The `waitFor` description names the measured floor, for example
  `` `the unrolled rows to reach their full height (at least ${floor} px)` ``, so a timeout says what
  was expected.

### 5.2 The paragraph-beside-toolbar check (pending Q1)

- `linesUnderToolbar` returns, instead of `besideToolbar` from the element's top, the paragraph's
  first line box (the first client rect it already filters) and the toolbar's bottom; the
  precondition becomes: the first line box's bottom is at or above the toolbar's bottom edge, that
  is the paragraph's top is at least one of its own line heights above the toolbar's bottom, so a
  whole line of it sits beside the toolbar and would be covered without the float.
- The check moves into a `waitFor` (retried, default 10 s timeout), either joined to the wrap wait
  of lines 552 to 554 or right after it, with the description "the first paragraph to start beside
  the toolbar, where it could be covered" (the current assertion message).
- The JSDoc of `linesUnderToolbar` and of the scenario says the thresholds are measured, and why
  (fonts and theme metrics differ between machines).

### 5.3 Requirements

No behaviour changes and no requirement is touched: no SwRS edit, no `requirements/tiers/log.md`
entry. The markers `@tests_req SwRS-MDOKFSTUDIO-LAYOUT-043#S1` and `#S4` stay on the function.
`just requirements-update` is run and shows no change.

### 5.4 Commit

One commit, type `test`, no scope (the allowed scopes are for `fix` and `feat` only), for example
`test: measure the toolbar and line thresholds of replay c7-1`.

## 6. Evidence

1. The proof of I4 (pending Q2 and Q3), recorded in the PR body with the last lines of each run,
   never committed. A temporary patch on the branch's working tree runs the scenario's checks
   (from the expand click on) after one of these, applied in the preview frame after the render
   (section 3.5):
   - font size 12 px and 18 px (`--studio-markdown-font-size`);
   - theme mode `white` and `dark` (the default run is `cream` or `current`, whichever the
     integration profile gives).

   Each variant passes with the change of section 5. Then, with the style of section 3.4 that
   hides the float (the pre-fix layout), the run fails on "the first heading and paragraph to wrap
   around the unrolled toolbar", at the default font and theme. The patch is reverted and
   `git diff` shows only section 5.
   Command, after `just compile`:
   `STUDIO_REAL_INPUT_SCENARIO=qa210-replays npm run test:integration -- --trusted-only`
   (through `fnm exec --` on Windows).
2. The same command without the patch passes.
3. `just check` and `just preflight` pass (on Windows, its static and security stages; the real
   VS Code jobs, where the full sequence runs this replay, run on the push to `main`, or on the
   branch with `gh workflow run ci.yml --ref <branch> -f heavy=true` if the Chief of Staff asks).

## 7. Files

- Changed: `test/integration/realInput/qa210Replays.ts`.
- Read, unchanged: `src/core/preview/previewToolbar.ts`, `src/core/preview/styles/pageChromeStyles.ts`,
  `src/core/preview/styles/contentLayoutStyles.ts`, `src/page/modules/firstClearance.ts`,
  `src/page/modules/toolbarCollapse.ts`, `src/page/features/themeMode.ts`,
  `test/integration/realInput/harness.ts`, `test/integration/realInput/run.ts`,
  `requirements/tiers/swrs/layout-width/SwRS-MDOKFSTUDIO-LAYOUT-043.md`.

## 8. Questions for the Chief of Staff

- Q1: are the derived thresholds of sections 5.1 and 5.2 what I2 and I3 mean? Recommended: toolbar
  height at least the collapsed height plus one main-row height per hidden row (gaps excluded), and
  the paragraph's first line box ending at or above the toolbar's bottom, retried in a `waitFor`.
  Note that the second one is stricter than today's check (a whole line beside the toolbar, not
  only the paragraph's top), so it must be confirmed at 14 px in the first run.
- Q2: which font sizes and themes must the proof cover? Section 3.3 shows that a large enough font
  pushes the paragraph below the toolbar, where the precondition fails by design (the wrap check
  would be vacuous): no threshold can pass at every size. Recommended: 12 px and 18 px, `white` and
  `dark`. If a variant fails the precondition, should the scenario instead accept the heading as
  the text beside the toolbar (weaker), or should the fixture change (out of scope today)?
- Q3: is the proof an uncommitted patch reported in the PR body (as in section 6, item 1), or should
  the variants and the pre-fix negative control become committed steps of the scenario (longer
  real-input run, one more restore of the frame's style in `finally`)?
