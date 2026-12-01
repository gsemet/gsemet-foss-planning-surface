# Spec critic, round 1: `site`

Read: 01-intent.md, 02-answers.md (item 7), intake/parts/, evidence/, 03-change-spec.md, against
`origin/main` `0e7bcf5f` (fetched; it is still the head).

Verdict: **not ready**. Two findings block; six more should be fixed in the same edit.

## Blocking

### B1. The rulings of 02-answers.md item 7 are not in the spec

The spec still ends with "Open points" 1 and 2, and it contradicts ruling 7a in three places:

- Decision 4 and section 2 say "What the release taught us" "is not touched". Ruling 7a says its
  opening words "The same afternoon" become "After release 1.6.1" (docs/how-we-ship.md line 87).
- AC2 checks that `git diff 0e7bcf5f -- docs/how-we-ship.md` changes only the introduction and the
  release section. The Verifier would then fail a correct head. AC2 must also allow that one
  sentence and check it ("After release 1.6.1, two remarks of the owner ...").
- Ruling 7b allows five boxes, "grouped so that the two steps are visible". The figure in section 2
  has no grouping. The spec must say that boxes 1 and 2 form the owner's step 1 and boxes 3 to 5
  form step 2: two labelled bands or frames, numbered like the list below the figure. The `<desc>`
  must name both groups. Test 5 should check that the `<desc>` holds both, and screenshot S2 should
  show them.

Remove "Open points" once these rulings are folded into the spec.

### B2. The no-wrap rule rests on a wrong fact and would break tables elsewhere on the site

Decision 7 says Markdown pages are "home, Contributing, How we ship, How we test" and that the
longest first-column label "is 26 characters". That is wrong. `renderedMarkdownFiles()`
(test/site/buildSite.ts) renders README, CONTRIBUTING and **every** `.md` under `docs/`, which is
104 files. At `0e7bcf5f` their first-column cells (images excluded) run up to:

| Length | Page | Cell (start) |
| --- | --- | --- |
| 104 | docs/user/comparison.md | Schema-aware OKF frontmatter (JSON Schema diagnostics, ... |
| 88 | docs/VISION.md | Annotation: review threads in a side JSON file, ... |
| 82 | docs/release-evidence.md, docs/feasibility-source-mapping.md | `uv run --no-sync --group docs pytest ...` |
| 68 | docs/security-evidence.md | Raw HTML, active HTML elements, inline scripts, ... |
| 53 to 64 | docs/user/open-studio.md, docs/demo-video/guidelines/*.md | several rows |

`main td:first-child:not(:has(img)){white-space:nowrap}` would put each of these on one line. The
tables would become wider than the column and scroll sideways, and the other columns would be
squeezed. That is a new layout fault, the opposite of the intent.

Fix: make the rule depend on the table, not the page. In the same parse5 pass that wraps tables
(decision 8), the build adds a class (for example `short-labels`) to a table only when every
first-column cell is text only and short (a stated limit, for example 30 characters, which leaves
room above "Real VS Code integration", 24, and "1. Pick and grill"). The CSS no-wrap rule targets
only that class. Then update:

- decision 7 and section 1, with the real page set;
- CORE-086 S5 THEN: "a long first-column label wraps";
- test 3: a fragment with a long first cell stays unmarked, a short one is marked, a picture cell is
  not marked;
- the screenshots: add `docs/user/comparison.html` (its feature table) as S9, before and after.

## To fix in the same edit (not blocking alone)

1. **An existing assertion changes.** test/site/siteTheme.test.ts line 86 asserts
   `SITE_CSS.includes("table{display:block;max-width:100%;overflow-x:auto}")` (CORE-086 S1/S2).
   Test 3 inverts it. AC6 names only the Known issues card as an allowed removal. Name this
   replacement too, or the Inspector or Verifier will flag it as a weakened assertion.
2. **Test 2 rebuilds the render pipeline by hand.** `renderMarkdown` is private and writes through
   the module's `siteRoot`. "The same render, clip and link pass and table wrapper" in a test means a
   copy that can drift. Export one body function, for example
   `renderMarkdownBody(source, relativeSource, relativeOutput)`, that both `renderMarkdown` and the
   test call.
3. **"Each new assertion fails at 0e7bcf5f" is not true of every check.** The check "the area table
   spans `.req-table-wrap`" passes at the base (`.req-table{width:100%}` already). The area names
   probably fit on one line at the base too. Mark these as non-regression guards, or drop them.
4. **Cell spacing.** SITE_CSS sets no cell padding or border today: the browser defaults apply
   (2 px spacing, 1 px padding). `border-collapse:collapse` removes the spacing, so neighbouring
   cells' text would touch. "Padding and borders stay as they are today" is therefore not enough.
   State a cell padding, for example `th,td{padding:.3rem .75rem .3rem 0}`. Test 2's one-line height
   check does not depend on it.
5. **Test 1 wording.** "Exactly one `@implements_req`, two `@tests_req` and one `@accepts_req`
   text": count the SVG's `<text>` (or `<tspan>`) elements, not the raw SVG string, because the
   `<desc>` also names the markers.
6. **Line number.** The "How it works" hint is home.ts line 167, not 170.

## Checked and correct at `0e7bcf5f`

- SITE_CSS line 68. `pageDocument` holds the `main` rules. `renderMarkdown` is at line 135.
  `SIMPLE_CARDS` how-we-ship is at lines 167 and 168. No test asserts "one real release".
- `release-1-6-1.svg` is used only by docs/how-we-ship.md. No anchor anywhere links to the removed
  section. The release-process quote exists (line 7). release.yml publishes to Open VSX.
- "Simulated bench" appears in exactly the places the spec lists (page lines 40, 53, 122 and 273; the
  SVG line 3 three times and line 69; CONTRIBUTING 143; glossary 7, 14 and 99; project.guidelines
  180; okfreq SKILL 361, a project note; checkMarkers.test.ts 329), plus log.md, which stays.
  No line-broken mention exists. CORE-069 S5 "a simulated walk" is a different word.
- Removing the Where column loses no folder: `test/build/*.py`, stressPlan and
  `test/integration/acceptance` are named in their sections. Only the simulated files need the
  addition the spec plans.
- home.ts: the Known issues card is at line 124 and `diagram()` at lines 19 to 41. viewer.css:
  `.gwt div` padding is 14 px (line 138) and `.scn-tests` is at line 242. `.req-stats` uses
  auto-fill with 190 px columns.
- The fixture trace gives a SwRS scenario "unit" tags (test/a.test.ts). `test:viewer-graph` exists,
  and `ci-viewer-graph` sets `STUDIO_REQUIRE_CHROMIUM=1`. buildSite.ts guards `main()` with
  `require.main`.
- CORE-069, CORE-082, CORE-086 and StRS CORE-008 are all `proposed`. CORE-086 has S1 to S4 (the new
  S5 is free), and CORE-082 S5 exists.
