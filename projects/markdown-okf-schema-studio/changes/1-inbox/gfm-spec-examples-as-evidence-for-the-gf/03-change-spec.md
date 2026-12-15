# GFM spec examples as evidence for the gfm requirements

Short name: `gfm-evidence`. Destination: the running batch, batch-15 (Q1); nothing starts before the
owner says so. It runs after CR-620 `restructure-requirements-pure-gfm-scope` has merged: it needs
that CR's `gfm` scope, new requirement ids, id mapping file, GFM conformance note and site scope map.
The answers call that CR "CR-101", its number in the folder this request came from.

## Goal

The project says its `gfm` scope renders GitHub Flavored Markdown (GFM) as GitHub does. Today that
claim rests on trust in the parser: no test compares the Studio's output with the GFM spec. This CR
adds the evidence. A small, hand-picked set of examples from the five extension sections of the GFM
spec 0.29-gfm is rendered by the Studio and compared, by structure, with the HTML the spec expects.
Each example either matches or is a listed deviation with its reason. The requirements guidelines and
the requirements site then say "checked against representative examples of the GFM spec, known
deviations listed" in place of "presumed conformant", and link to the list.

No rendering behaviour changes.

## Facts this specification relies on

Read on 2026-12-15 at `main` `cb488e09`, before CR-620. Ids below are **old** ids. CR-620 reuses the
old tokens for other requirements, so an old id must never be copied into the code: look each one up
in CR-620's mapping.

### Rendering and tests

- `renderMyst` (`src/core/render/mystRenderer.ts`) returns the HTML, then `rewriteSphinxHtml`
  (`src/core/security/html-sanitizer.ts`) gives what a reader sees.
  `test/core/render/bareUrlAutolink.test.ts` calls both and shows the context the sanitizer needs.
- The sanitizer moves the target of an external link from `href` to
  `data-sphinx-preview-navigation`, and puts the content in a `<main>` element.
- `test/core/render/dom.ts` has the parse5 helpers (`parseHtml`, `findElements`, `attribute`,
  `textContent`).
- Tests run compiled from `out/test/`. `test/core/render/alertTitle.test.ts` shows how a test reads a
  fixture folder of the source tree. `tsconfig.json` does not import JSON modules.
- `npm run test:unit` runs `test/core/` and `test/site/`; it is part of `just check`, which CI runs on
  every pull request.

### What the Studio renders today

Inputs modelled on the spec examples were rendered and sanitized on 2026-12-15 with a build of
`d1e5b131` (the CR-613 worktree). The coder confirms each line at the head under test.

| Section | Spec examples tried | Result |
| --- | --- | --- |
| Tables | 198 to 205 | All match, `align` included |
| Strikethrough | 492 | Matches |
| Strikethrough | 491 | Deviates: `~there~` stays literal |
| Strikethrough | 493 | Deviates: `~~~not~~~` gives `~<del>not</del>~`; the spec strikes nothing |
| Autolinks | 629 (`http`, `https`) | Matches |
| Autolinks | 622 to 628 (`www.`) | Same elements and text; the target is `https://`, the spec expects `http://` |
| Autolinks | 630 (e-mail), 633 (`mailto:`, `xmpp:`) | Deviates: not linked |
| Task lists | 279, 280 | Same checkboxes and nesting, but each item's content is in a `<p>` the spec does not have |
| Tagfilter | 657 | Deviates: disallowed tags are removed, not escaped, and the text of the second block is lost |

### Requirements involved

- SwRS-MDOKFSTUDIO-GFM-001, bare URLs: S1 prose, lists and tables, with `www.` opened as `https://`;
  S2 trailing punctuation and parentheses; S3 text left alone, `a@example.com` included; S4 only
  `http`, `https` and `www.`.
- SwRS-MDOKFSTUDIO-GFM-008: S1 `~~` strikes; S2 single tildes stay literal; S5 and S6 column
  alignment.
- SwRS-MDOKFSTUDIO-GFM-016, task lists. CR-620 splits it; its `gfm` part covers items in a list.
- SwRS-MDOKFSTUDIO-GFM-031, raw HTML **tables** rebuilt from an allow-list: S5 active content
  removed, S6 unknown tag unwrapped. It does not cover raw HTML outside a table.

### What CR-620 is planned to leave

It is not merged; the coder checks these names at the head.

- `requirements/id-mapping-2026-12.csv`, with a `.md` twin (possibly under `docs/requirements/`),
  mapping each old id and scenario to the new one.
- A "GFM conformance note" in `requirements/guidelines/project.guidelines.md`. It says the parser is
  presumed conformant and names three deviations: bare e-mail addresses, the single-tilde pair, and
  the sanitizer in place of the tagfilter.
- A committed scope map for the site (for example `test/site/requirementsViewer/scopes.ts`), whose
  `gfm` entry carries that note in one sentence.

### The site

`areaPage` (`test/site/requirementsViewer/pages.ts`) shows the area description as escaped text in
`<p class="lead">`. The home page row (`home.ts`) shows the same text inside a link. `blobUrl(model,
file)` (`urls.ts`) already builds a GitHub link to a file at the commit the site is built from.

## Decisions (from `02-answers.md`)

| Answer | Decision | Section |
| --- | --- | --- |
| 1 (Q1) | Destination: running batch (batch-15), after the restructure CR; nothing is started now | Header |
| 2 (Q2) | Hand-picked representative examples, a few per extension section, including those that expose a known deviation; not whole sections, no CommonMark core | 1 |
| 3 (Q3) | Structural comparison: same elements, nesting and text; the Studio's own attributes and classes ignored; the interactive checkbox equivalent by type and checked state | 2 |
| 4 (Q4) | An unknown deviation is documented only; a new CR fixes it if the owner decides | 3 |
| 5 (Q5) | Representative examples only; inputs and expected HTML written by the project, citing the spec example number; no spec text copied | 1 |
| 6a | The deviation list next to the test is the source; the guidelines note links to it; no "Known issues" on the SwRS | 3, 4 |
| 6b | `@tests_req` on existing `gfm` SwRS only; no new SwRS | 4 |
| 6c | Spec version: GFM 0.29-gfm | 1 |
| 6d | The test uses the new ids of the restructure CR's mapping file | 4 |
| 7 | The `gfm` area sentence on the site changes and links to the list; nothing else on the site | 5 |
| 8 (Q8) | Exact list: the test fails on an unlisted mismatch, and when a listed deviation now matches | 3 |
| 9 (Q9) | The site link opens the deviation list's file on GitHub at the commit the site is built from | 5 |

## What changes

### 1. The examples

New file `test/core/render/gfm-spec-examples/examples.json`. Each entry holds the section, the spec
example number, the Markdown input and the expected HTML. The file also holds the spec version,
`0.29-gfm`, and this notice:

> Examples written for this project after the GFM spec 0.29-gfm (https://github.github.com/gfm/);
> each cites the spec example it follows. No spec text is copied.

- The coder picks a few examples per section: tables, strikethrough, extended autolinks, task list
  items, tagfilter. The table of results above is the pool to pick from. The tagfilter section has
  only one example in the spec (657).
- The set includes examples that expose each known deviation: a bare e-mail address, a single-tilde
  pair, the tagfilter, a `www.` link and a triple-tilde run.
- Each input and expected HTML uses the project's own words and addresses, with the same construct
  and the same expected structure as the cited example.
- The test reads the committed file; nothing is fetched from the network.

### 2. The comparison

New unit test `test/core/render/gfmSpecExamples.test.ts`, with one `test` per example named
`GFM 0.29 example <n> (<section>)`. Each test is written out, not generated in a loop, so that it can
carry its own `@tests_req` markers; a shared helper does the work:

1. Render the input with `renderMyst`, then sanitize it with `rewriteSphinxHtml`.
2. Reduce the content of `<main>` and the expected HTML to trees of element names, nesting and text.
   Whitespace between blocks is ignored.
3. Compare the trees. On a failure, the message shows both.

Attributes follow this reading of answer 3 (see question 1):

- An attribute the expected HTML carries is compared: `align` on a cell, the target of a link. The
  target is read from `data-sphinx-preview-navigation` after the sanitizer.
- Every other attribute and every class is the Studio's own and is ignored.
- A checkbox matches on `type="checkbox"` and its checked state. `disabled` is ignored.

One more test checks that every entry of `examples.json` has its test and that every deviation names
an existing example.

### 3. The deviation list

New file `test/core/render/gfm-spec-examples/deviations.json`, the only source of the known
deviations. One entry per example that does not match, with:

- the example number;
- a one-line reason;
- the structure the Studio renders instead (see question 3);
- the `gfm` requirement and scenario, by new id, that specifies this behaviour, or "no requirement".

The test passes when an example matches and is not listed, or when it is listed and differs as the
entry says. It fails on an unlisted mismatch and when a listed deviation now matches (answer 8).

Expected entries, from the results above:

| Deviation | Specified by (old id) |
| --- | --- |
| Bare e-mail address not linked | GFM-001 S3 |
| `mailto:` and `xmpp:` not linked, if such an example is picked | GFM-001 S4 |
| `www.` link opened as `https://` | GFM-001 S1 |
| Single-tilde pair kept literal | GFM-008 S2 |
| Triple-tilde run struck | No requirement found |
| Task item content wrapped in `<p>` | No requirement found (see question 2) |
| Disallowed raw HTML removed by the sanitizer, not escaped | No requirement found outside raw HTML tables |

Any deviation beyond CR-620's three is named in the pull request under "New deviations found", with
its requirement or "no requirement". Nothing in `src/` changes for it (answer 4), and no SwRS gains a
"Known issues" entry (6a).

### 4. The requirements

- Each test carries `@tests_req <new SwRS id>#S<n>` for the existing `gfm` scenario it exercises. An
  example that exercises no existing scenario carries no marker, and the pull request names it: the
  project guidelines forbid picking a scenario by guess. No SwRS and no scenario is added (6b).
- The "Verification notes" of each marked SwRS name `test/core/render/gfmSpecExamples.test.ts`.
- The GFM conformance note of `requirements/guidelines/project.guidelines.md` changes from "presumed
  conformant" to "checked against representative examples of the GFM spec 0.29-gfm, known deviations
  listed". It links to `deviations.json` as the source, its summary of the deviations agrees with the
  list, and the remark that the list is incomplete until this CR goes away.
- `requirements/tiers/log.md` gets a dated entry: examples per section and deviations found.
- `just requirements-update` runs after these changes.

### 5. The requirements site

- In CR-620's scope map, the conformance sentence of the `gfm` area becomes "checked against
  representative examples of the GFM spec, known deviations listed".
- The `gfm` area page shows a link to the list in or next to the lead paragraph. Its target is
  `blobUrl(model, "test/core/render/gfm-spec-examples/deviations.json")` (answer 9).
- The description itself stays plain text: it is escaped, and the home page shows it inside a link,
  where a second link is not possible. The home row therefore has the sentence without a link.
- Nothing else on the site changes.

## Out of scope

- CommonMark core examples and whole extension sections (answer 2).
- GitHub features outside the GFM spec, such as alerts and footnotes: the spec has no expected HTML
  for them.
- Fixing any deviation, known or new (answer 4).
- New SwRS, new scenarios and "Known issues" entries (6a, 6b).
- Any other change to the site (answer 7).
- The restructure itself: scopes, renumbering, first text of the conformance note (CR-620).
- The writing skill: no rendered syntax changes.

## Evidence

1. **The examples run.** `gfmSpecExamples.test.ts` passes under `npm run test:unit`. The pull request
   gives the number of examples per section and lists the deviations.
2. **The list is exact.** The pull request shows two local runs, each undone afterwards: with one
   deviation entry removed, its example fails; with a matching example added to the list, the test
   says it now matches.
3. **The comparison sees differences.** The pull request shows three local runs, each undone
   afterwards, that fail: one changed element, one changed link target, one changed checked state.
4. **The examples follow the spec.** A reviewer compares at least one example per section with the
   published spec, and checks that no spec text is copied.
5. **Traceability.** `just requirements-lint` and `just check-markers` pass. `okfreq trace` shows the
   new test under each marked SwRS. The diff adds no SwRS and no scenario.
6. **The guidelines agree with the list.** The reviewer compares the conformance note with
   `deviations.json` at the head.
7. **The site says it.** A unit test in `test/site/requirementsViewer/` reads the shipped scope map
   and checks the new `gfm` sentence, the absence of "presumed conformant", the link on the area page
   with the model's commit, and that the linked file exists at the head under test. `just
   ci-viewer-graph` passes, and the pull request shows a screenshot of the `gfm` area page.
8. **No behaviour change.** The diff touches nothing under `src/`.
9. **Gate.** `just check` and `just preflight` pass (on Windows, preflight runs the static and
   security stages; CI runs the others).

## Questions for the Chief of Staff

The text above follows the recommended option of each question.

1. **Does a different link target count as a deviation?** Answer 3 names elements, nesting and text,
   and ignores the Studio's *own* attributes; it does not say what happens to an attribute the spec
   itself expects. It matters for `www.` links: the Studio opens them as `https://`, as its
   requirement says, and the spec expects `http://`. Recommended: yes, compare the attributes the
   spec expects, and list `www.` as a deviation. Otherwise a wrong link target or column alignment
   would pass unseen.
2. **Is the `<p>` around each task item's content a deviation?** The spec has none in a tight list.
   By the letter of answer 3 it is an extra element, so every task-list example tried would be a
   listed deviation and none would count as a match. Recommended: list it, as the answer says. The
   alternative is to treat this `<p>` as the Studio's own wrapper and ignore it, which widens answer 3
   and needs the owner's word.
3. **Must a listed deviation stay the same deviation?** Answer 8 covers a listed example that starts
   to match, not one that starts to differ in another way. Recommended: yes, each entry records the
   structure the Studio renders, and the test fails if it changes. Without this, a listed example
   could break further and still pass.
