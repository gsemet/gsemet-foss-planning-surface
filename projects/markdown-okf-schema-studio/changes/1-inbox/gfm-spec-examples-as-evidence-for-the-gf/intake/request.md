# GFM spec examples as evidence for the gfm requirements

Relayed on the owner's order from the Chief of Staff of a stray local planning folder (`.agents/changes/` of the repository, `1-inbox/gfm-spec-examples-as-evidence-for-the-gf`); nothing here was ever run on this surface. Read the text below whole; the specification was written and critiqued there, judge it again before use.

Order: runs after the CR `restructure-requirements-pure-gfm-scope` (this relay's first item).

## Intent

# GFM spec examples as evidence for the gfm requirements

Prove GFM compatibility of the `gfm` scope with a small, fixed set of examples taken from the GFM spec (tables, strikethrough, extended autolinks, task list items, tagfilter), rendered by the Studio and compared with the spec's expected HTML, with the known deviations documented (no e-mail autolinks; tagfilter replaced by the stricter sanitizer).

Why: the `gfm` scope holds only what is GFM / GitHub-compatible, but today GFM conformance rests on trust in the parser (myst-parser) and there is no spec-based test. The restructure CR writes the note "the library is presumed conformant, known deviations: ..."; this CR adds the evidence, linked to the `gfm` StRS and SwRS through `@tests_req` markers.

Depends on: restructure-requirements-pure-gfm-scope- (the new `gfm` scope and its IDs).


## Answers

Short name: `gfm-evidence`

1. gfm-evidence-Q1: **Destination.** Owner: running batch batch-01 (after the restructure CR, `depends.json` already set). Destination: running batch batch-01.
2. gfm-evidence-Q2: **Which examples.** Owner: a hand-picked selection of representative examples, not the whole sections and not CommonMark core ("we assume the models know CommonMark by heart"). Griller's reading: a few examples per extension section (tables, strikethrough, extended autolinks, task list items, tagfilter), including the ones that expose a known deviation.
3. gfm-evidence-Q3: **Strictness.** Owner: structural comparison (same elements, nesting and text; the Studio's own attributes and classes ignored; the interactive task-list checkbox counts as equivalent by type and checked state).
4. gfm-evidence-Q4: **Unknown deviation found.** Owner: document it only (in the deviation list); a new CR fixes it if the owner decides.
5. gfm-evidence-Q5: **Licence.** Owner: include only representative examples. Griller's decision (routine gap): the repository's own inputs and expected HTML are written by us and cite the spec example number; no text of the spec is copied, so the MIT licence is unaffected.
6. Griller's decisions (routine gaps, said to the owner): (a) deviations are written in the conformance note of the guidelines and in the deviation list next to the test, the list being the source (the note links to it); no "Known issues" entry on the SwRS; (b) requirement changes: `@tests_req` markers on the existing `gfm` SwRS only, no new SwRS; (c) spec version: GFM 0.29-gfm (the version GitHub documents); (d) the test uses the new ids of CR-101's mapping file.
7. Griller's decision on the writer's Q-H (routine gap, said to the owner): the sentence CR-101 writes in the `gfm` area description on the site (`buildAreas`, `model.ts`) changes in this CR from "presumed conformant" to "checked against representative examples of the GFM spec, known deviations listed" with a link to the list; the site is in scope for that sentence only.


## Change specification (as written there)

# GFM spec examples as evidence for the gfm requirements

Short name: `gfm-evidence`. Runs in batch `batch-01` (gfm-evidence-Q1), after CR-101
`restructure-requirements-pure-gfm-scope-` has merged (`depends.json`): it needs the new `gfm` scope,
its ids, the mapping file and the GFM conformance note that CR writes.

## Goal

Today the claim "the `gfm` scope renders GitHub Flavored Markdown as GitHub does" rests on trust in
the parser (`myst-parser` on `markdown-it`, then `myst-to-html` and the Studio's sanitizer): no test
compares the Studio's output with the GFM spec. This CR adds that evidence: a small, hand-picked set
of examples from the five extension sections of the GFM spec 0.29-gfm (tables, strikethrough,
extended autolinks, task list items, tagfilter), rendered by the Studio as a reader sees them and
compared, by structure, with the HTML the spec expects. Each example either matches or is a listed
deviation with its reason. The known deviations are bare e-mail addresses (not linked), a single
`~x~` pair (kept literal) and the tagfilter (the Studio's stricter sanitizer stands in its place).
The tests point to the `gfm` SwRS through `@tests_req` markers, and the GFM conformance note, in the
guidelines and in its one-sentence copy on the requirements site, changes from "presumed conformant"
to "checked against representative examples of the GFM spec, known deviations listed", linking to
the list.

## Facts this specification relies on

Read on 2026-12-15, `main` at `abe058dd`, before CR-101 merges. Requirement ids below are old ids;
the coder uses their new ids from `requirements/id-mapping-2026-12.csv` (written by CR-101,
gfm-evidence decision 6d).

- Rendering: `renderMyst` (`src/core/render/mystRenderer.ts`), then the sanitizer `rewriteSphinxHtml`
  (`src/core/security/html-sanitizer.ts`), as `test/core/render/bareUrlAutolink.test.ts` does. The
  sanitized HTML is what a reader sees.
- Test helpers: `test/core/render/dom.ts` (`parseHtml` on parse5, `findElements`, `attribute`,
  `textContent`). Unit tests run under `npm run test:unit` (`out/test/{...,core,...,site}/**/*.test.js`),
  part of `just check`.
- The `gfm` requirements involved, after CR-101 under new ids:
  - SwRS-GFM-001 (bare URLs become safe links): http, https and `www.` only; S3 and S4 leave other
    text unlinked, `a@example.com` included.
  - SwRS-GFM-008 (strikethrough, footnotes, pipe tables): S2 keeps a single `~x~` pair literal; S5
    and S6 cover column alignment (the Studio renders `align="left"` / `align="right"` on cells, as
    the spec does: `test/core/render/mystTablesTree.test.ts`).
  - SwRS-GFM-031 (raw HTML tables rebuilt from an allow-list) and the sanitizer: they stand where the
    tagfilter would.
  - The `gfm` part of SwRS-GFM-016 (task-list items in a list), split by CR-101; it derives from the
    `gfm` part of StRS-GFM-002 (README-style rendering), which is the StRS these tests reach through
    the parent links.
- Each SwRS has a "Verification notes" section that names its tests.
- The Studio draws its own interactive checkboxes in place of the parser's read-only ones
  (`test/core/render/checkboxRendering.test.ts`), and adds its own attributes (source-line
  attributes, classes) to many elements: a byte-for-byte comparison cannot pass.
- CR-101's conformance note in `requirements/guidelines/project.guidelines.md` lists the three
  deviations above and says the list is not complete until this CR runs. CR-101 also puts the note in
  one sentence in the `gfm` area description of the requirements site: `buildAreas`
  (`test/site/requirementsViewer/model.ts`) builds each area's description, today from the `scope`
  text of the group in `test/shared/e2eGroups.ts` (`GROUPS`).
- On the site, an area description is escaped plain text: the home page shows it inside a row that
  is itself a link (`home.ts`, the `arow` anchor), and the area page shows it as the lead paragraph
  (`pages.ts`, `<p class="lead">`). Site tests (`test/site/**/*.test.ts`) run under
  `npm run test:unit`.
- The GFM spec (`https://github.github.com/gfm/`, 0.29-gfm) is published under CC BY-SA 4.0; this
  repository is MIT. No file from the spec is in the repository today.

## Decisions (from `02-answers.md`)

| Q | Decision | Where |
| --- | --- | --- |
| Q1 | Destination: running batch `batch-01`, after the restructure CR (`depends.json` set) | Header |
| Q2 | Hand-picked representative examples, a few per extension section (tables, strikethrough, extended autolinks, task list items, tagfilter), including those that expose a known deviation; not whole sections, no CommonMark core | 1, Out of scope |
| Q3 | Structural comparison: same elements, nesting and text; the Studio's own attributes and classes ignored; the interactive task-list checkbox equivalent by type and checked state | 2 |
| Q4 | A deviation not yet known is only documented (in the deviation list); a new CR fixes it if the owner decides | 3, Out of scope |
| Q5 | Only representative examples; the repository's inputs and expected HTML are written by the project and cite the spec example number; no text of the spec is copied, so the MIT licence is unaffected | 1 |
| 6a | Deviations written in the deviation list next to the test (the source) and in the conformance note of the guidelines, which links to the list; no "Known issues" entry on the SwRS | 3, 4 |
| 6b | Requirement changes: `@tests_req` markers on the existing `gfm` SwRS only; no new SwRS | 4 |
| 6c | Spec version: GFM 0.29-gfm | 1 |
| 6d | The test uses the new ids of CR-101's mapping file | 4 |
| 7 | The `gfm` area sentence CR-101 writes on the site changes from "presumed conformant" to "checked against representative examples of the GFM spec, known deviations listed", with a link to the list; the site is in scope for that sentence only | 5, Out of scope |

## What changes

### 1. The examples (Q2, Q5, 6c)

A committed, fixed list, data and not code, next to the test:
`test/core/render/gfm-spec-examples/examples.json` (or a `.ts` module exporting the same data, the
coder's choice). Each entry holds: the spec version (`0.29-gfm`), the section, the spec example
number, the Markdown input and the expected HTML.

- Selection: a few examples per section, about three to five each, chosen by the coder to be
  representative of the section's rules (for tables: a basic table, alignment, a cell with an escaped
  pipe, a header-only table; for autolinks: `www.`, `http(s)`, trailing punctuation, an e-mail
  address; and so on), plus every example that exposes one of the three known deviations (a bare
  e-mail address, a single-tilde pair, a tagfilter case). CommonMark core examples are not in it.
- Licence: each input and expected HTML is written by the project, modelled on the cited example (the
  same construct and the same expected structure), never pasted from the spec. The file's header
  says so: "Examples written for this project after the GFM spec 0.29-gfm
  (https://github.github.com/gfm/); each cites the spec example it follows. No spec text is copied."
- The list is never fetched from the network; the test reads the committed file at the head under
  test.

### 2. The comparison (Q3)

A unit test, `test/core/render/gfmSpecExamples.test.ts`, one `test` per example, named
`GFM 0.29 example <n> (<section>)`:

1. renders the input with `renderMyst` and sanitizes it with `rewriteSphinxHtml`;
2. parses the output and the expected HTML with `parseHtml` and reduces both to a structure tree:
   element names, their nesting and their text (whitespace between block elements ignored);
3. compares the two trees.

Attributes: the Studio's own attributes and classes (source-line attributes, `class`, any attribute
the expected HTML does not carry) are ignored. The attributes the spec's expected HTML carries on an
element (for example `href` on a link, `align` on a table cell) are compared, being part of what the
spec says is rendered. The one exception is the task-list checkbox: an `input` of `type="checkbox"`
matches when the type and the checked state are the same; `disabled` and the Studio's interactive
attributes are ignored. This reading of Q3 ("the Studio's own attributes ignored") is the coder's
rule; the PR states it.

The test passes for an example when the trees match, or when the example is in the deviation list
(section 3) and does not match. It fails when a listed deviation now matches, so the list stays exact.
A failure message shows both trees.

### 3. Deviations (Q4, 6a)

A committed deviation list next to the examples (`test/core/render/gfm-spec-examples/deviations.json`
or a field of each example entry): one entry per example that does not match, with the example
number, a one-line reason, and the `gfm` requirement and scenario (new id) that specifies what the
Studio does instead. It is the source of the known deviations.

- Expected entries: the bare e-mail address (SwRS-GFM-001 S3), the single-tilde pair (SwRS-GFM-008
  S2), the tagfilter examples (SwRS-GFM-031 and the sanitizer).
- A deviation the coder finds that is not one of these three is added to the list with its reason and
  named in the PR body under "New deviations found"; nothing in `src/` changes for it (Q4). Where no
  `gfm` requirement specifies the Studio's behaviour for it, the entry says "no requirement" and the PR
  names it as a candidate for a new CR, for the owner to decide.
- No SwRS gains a "Known issues" entry (6a).

### 4. Requirements (6a, 6b, 6d)

- `@tests_req <SwRS-ID>#S<n>` marker lines on each test, with the new ids of the mapping file, pointing
  to the existing `gfm` SwRS and scenario the example checks: tables (SwRS-GFM-008 S5/S6, or the `gfm`
  SwRS that holds pipe-table rendering after CR-101), strikethrough (SwRS-GFM-008 S1/S2), extended
  autolinks (SwRS-GFM-001 S1 to S4), task list items (the `gfm` part of SwRS-GFM-016), tagfilter
  (SwRS-GFM-031). Where an example matches no existing scenario, the test carries the marker of the
  SwRS's closest scenario and the PR names the example; no scenario and no SwRS is added (6b).
- The "Verification notes" of each marked SwRS name `test/core/render/gfmSpecExamples.test.ts`.
- `requirements/guidelines/project.guidelines.md`, the GFM conformance note: "presumed conformant"
  becomes "checked against the GFM spec 0.29-gfm examples of
  `test/core/render/gfm-spec-examples/`"; it lists the deviations of the deviation list (the three of
  CR-101, confirmed or corrected, plus any new one) and links to the list as their source.
- `requirements/tiers/log.md`: a dated entry (the examples added as evidence, how many per section,
  the deviations found).
- `just requirements-update` after the changes.

### 5. The requirements site sentence (decision 7)

The one sentence CR-101 writes in the `gfm` area description (built by `buildAreas`,
`test/site/requirementsViewer/model.ts`, from wherever CR-101 put the text, for example the `scope`
of the `gfm` group in `test/shared/e2eGroups.ts`) changes from "presumed conformant" to "checked
against representative examples of the GFM spec, known deviations listed", with a link to the
deviation list (`test/core/render/gfm-spec-examples/deviations.json`, or the examples file when the
list is a field of each entry).

- The description is escaped plain text, and the home page row that shows it is itself a link: the
  link to the list goes where the site renders the `gfm` area page (the lead paragraph or next to it,
  `pages.ts`), not as raw HTML inside the description string. Its target is the list's file in the
  GitHub repository at the commit the site is built from (the model's `sha`), as the site already
  links source files.
- The home row keeps the sentence as text (no nested link).
- Nothing else on the site changes (decision 7).

### 6. Writing skill

Not touched: no rendered syntax changes (Q4 leaves behaviour as it is).

## Out of scope

- CommonMark core examples, and whole extension sections (Q2).
- The GitHub extras outside the GFM spec (alerts, footnotes): the spec has no expected HTML for them.
- Any change of rendering behaviour, a deviation found included (Q4): a fix is a new CR, on the
  owner's word.
- Linking e-mail addresses, striking a single-tilde pair, replacing the sanitizer with the tagfilter.
- New SwRS, new scenarios or "Known issues" entries (6a, 6b).
- Any site change beyond the `gfm` area sentence and its link (decision 7).
- The scope restructure, the renumbering and the first text of the conformance note (CR-101).

## Evidence

1. **The examples run.** `gfmSpecExamples.test.ts` passes under `npm run test:unit`; the PR gives the
   number of examples per section and the deviation entries.
2. **The list is exact.** The PR shows two local runs, entries restored after: one deviation entry
   removed (its example fails, showing both trees) and one matching example added to the deviation
   list (the test reports it now matches).
3. **The comparison is not blind.** The PR shows one local run where an expected HTML of a matching
   example is changed (one element or one `href`) and the test fails, restored after.
4. **The examples follow the spec.** Each entry cites `0.29-gfm` and its example number; a reviewer
   checks three of them against the published spec and that no spec text is pasted (Q5). The test
   reads the committed files at the head under test, never a copy.
5. **Traceability.** `just requirements-lint` and `just check-markers` pass; `okfreq trace` shows
   the new test file under each marked `gfm` SwRS; no requirement file is added.
6. **One source for deviations.** At the head, the conformance note of `project.guidelines.md` links
   to the deviation list and names the same deviations (checked in review).
7. **The site says it.** A site unit test (next to `test/site/requirementsViewer/pages.test.ts`)
   builds the model from the head's requirements and checks that the `gfm` area description holds
   "checked against representative examples of the GFM spec" and not "presumed conformant", and that
   the `gfm` area page links to the deviation list's path at the head under test; the PR shows a
   screenshot of the `gfm` area page of the built site.
8. **Gate.** `just check` and `just preflight` (on Windows, the static and security stages) pass.

## Questions for the Chief of Staff

None: decision 7 settled the former Q-H (the site sentence).

