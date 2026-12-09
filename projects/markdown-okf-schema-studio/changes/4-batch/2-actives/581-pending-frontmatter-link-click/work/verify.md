# CR-581 verification

Head: cd73e25c2911deeca68c3f1fd0cfbed338fc219f

Every claim below is judged at `cd73e25c` unless it names another SHA. Commands run in the CR worktree.

## Failed

### F1. The pending link keeps today's look (specification, area 1): NOT met

- Specification: "the pending link keeps today's look [...] an `<a>` must not add a colour, underline or outline the span did not have".
- Command: `npm run visual:render`, then `test/visual/capture.py --scenario frontmatter-schema/v03-links-loading-dark-900`, at `b7efd4fe` and at `cd73e25c`; pixel difference and computed style of `[data-okf-link-status]`.
- Output: 3845 pixels differ in box (422,390)-(630,468). Colour of the pending link, its underline and spinner: `rgb(204, 204, 204)` before (SPAN), `rgb(77, 170, 252)` after (A).
- Cause: the new `<a>` takes the anchor colour; `.okf-link-pending` in `propertiesStyles.ts` sets no colour.
- Pair: `verifier/evidence/before-after.md`.

### F2. Description, Impacts: "No visual change: the pending link keeps its look (visual scenarios of the frontmatter-schema group unchanged)": false

- Proof: F1. The scenario passes its machine checks, but its picture changed; `capture.py` compares no baseline, so a passing run does not show "unchanged".
- Impacts then needs the before and after screenshots (pull-request.guidelines.md), or the colour fixed so the sentence becomes true. Coder note `coder/r1.md` line 8 ("no baseline change and no CSS change needed") is wrong for the same reason.

### F3. SwRS-MDOKFSTUDIO-FMSCHEMA-063 updated as the specification asks: NOT met in full

- Command: `git diff b7efd4fe HEAD -- requirements/tiers/swrs/frontmatter-schema/SwRS-MDOKFSTUDIO-FMSCHEMA-063.md`, and a search for "First paint" in that file.
- Specification: "S5 'First paint' now says the pending link is a keyboard-focusable link carrying the navigation request okf-link and the status pending, with its spinner and busy mark" and "Update the description and Verification notes".
- Output: S9, S10, S11 and the Verification notes were added; S5 and the description are unchanged. S5 still reads "each link shows its text and a spinner labelled File links are being resolved and is marked busy, without the Studio link tooltip". S9 says the link is an anchor with its navigation request, but neither S5 nor S9 states keyboard focus or the status `pending`.

### F4. Description lists the decisions taken without the user: NOT met

- Rule: pull-request.guidelines.md, line 40: "A decision an agent took without the user is listed in the PR body under 'Autonomous decisions'."
- Command: read of `pr-body.md`, `02-answers.md` and the specification's "Decided by the Chief of Staff (2026-12-09)".
- Output: the body has no "Autonomous decisions" section. Decided by the Chief of Staff, not by the owner: a dropped click stays silent and a failed resolution shows "Link unavailable" with its message (Q2); both page changes are tested (Q3); a click on the page still shown while the preview switches is followed as before (Q4).

### F5. Description, Review box: "approved, committed as f4b330f": no Driver note at that SHA

- Command: search of `STATUS.json` and `STATUS.md` for "approved at" and "committed as".
- Output: last notes are "r2 approved at 61ad844b..., committed as fc667d51" and "r3 approved at fc667d51..., committed as 3d3b2d80"; none names `f4b330f`.
- The patch itself is carried: `git patch-id` of `src`, `test` and `requirements/tiers/swrs` is `d913032d27ee` for both `fc667d51` and `f4b330f6`; `git range-diff` of `3d3b2d80` and `d78d6970` differs only in changelog context; `cd73e25c` adds one blank line to `requirements/tiers/log.md`. The fix is a Driver note, or the box citing a noted SHA.

## Wording

Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (those of the fixed behaviour fail on the previous code; the page tests and the no-op guard tests pass on both)"

## Proven

### P1. A real pointer click on a pending link opens its target, in a real VS Code window

- Command: `STUDIO_REAL_INPUT_SCENARIO=pending-link-click npm run test:integration -- --trusted-only` (one window at a time).
- Output: `passed: real-input/pending-link-click (1888 ms)`, exit code 0.

### P2. A Studio tab hidden then shown ends with the link valid, without a refresh

- Command: the same with `pending-link-hide-show`.
- Output: `passed: real-input/pending-link-hide-show (1880 ms)`, exit code 0.
- Negative control: with the `repostPatchedTable` call removed from the built `out/bundle/extension.js` only, `failed: real-input/pending-link-hide-show: Timed out waiting for the shown table to hold the resolved link.`, exit code 1. The bundle was rebuilt afterwards.
- No test process of this worktree was left running.

### P3. Tests of Evidence 1 to 5 pass at the head, and those of the fix fail on the base

- Command: `npm run compile`, `npm run bundle`, `node scripts/node-test.mjs <suite>` on the compiled `propertiesTable`, `linkFiles.memory`, `session/links`, `session/linkEnrichment`, `session/diagReq.links.requirements` and `page/runtimeFrontmatterFields` tests.
- Output at head: tests 112, pass 112, fail 0.
- Head's test files on `61ad844b` (the specification's base): 96 pass, 16 fail. On `b7efd4fe` (the base this branch carries, the cleaner one: at `61ad844b` the page file also holds later CR-580 tests): 98 pass, 14 fail.
- Failing on `b7efd4fe` include: one link resolves alone; the pending link is a keyboard-focusable link; first paint holds a clickable pending link; failed resolution; click schedules enrichment; reloaded page gets the table; a followed or unusable pending link.
- Three harness stubs reject on the base, so I repeated the revision-changed, page-left and Q4 tests with the compiled base copy's stub returning a link: revision changed gave a `local` navigation where `dropped` is expected, page left followed the stale target, Q4 passed on both, as Evidence 3(d) says.
- Evidence says each test fails on the base; the 3 new page tests (Evidence 4) and the no-op guard tests (no overwrite of a newer revision, no table for ready-before-patch, stale enrichment dropped, move away and back, disposed preview) pass on both. `src/page` is unchanged and the page tests build their markup by hand, so they cannot fail there; the constitution's rule (a behaviour change has a failing test) is met.

### P4. Failed resolution and changed results

- Output of the session tests of P3: a rejected analysis ("disk gone") leaves no pending link and no spinner, each link unavailable with W15 "The linked files could not be resolved: ..."; a result for a changed revision or a page left during the resolution is neither followed nor warned about.

### P5. Requirement ids do not collide

- Command: `just requirements-ids-check origin/chantier/batch-13/cr-579-keep-the-side-by-side-mode-when-navigati`, then `just requirements-ids-check origin/main`.
- Output, both: `check-requirement-ids: passed (1 ids added, 27 refs compared)`, exit code 0.

### P6. CI at the head (read on the forge, nothing re-run)

- `gh run view` of 48398758057 (pull request, attempt 2): success, `static`, `static-windows`, `security`, the visual jobs, `viewer-graph`, `report`, `checks`. Attempt 1 failed `static-windows` on the 20,000-deep page-build test of `trustReq.pageBuild` (120 s timeout).
- 48398803751 (heavy, workflow_dispatch): failed `static` (`trustReq.pageBuild`), `integration (1)` (`comment-write`: "Timed out waiting for the save to finish"), then `report` and `checks`; the other jobs succeeded.
- Both failures are on main too: run 48389630179 (`f264ace5`) fails `trustReq.pageBuild` in `static` and `static-windows`; run 48402213250 (`3c7d21ca`) fails `integration (1)` on the same `comment-write` message. Neither is this CR's.
- PR 661: head `cd73e25c`, base `main`, draft, CONFLICTING; `git merge-tree --write-tree HEAD origin/main` conflicts in `CHANGELOG.md` only. The forge body is older than `pr-body.md` (it cites `fc667d5`); `pr-body.md` is what is judged here.

### P7. The rest of the description matches the diff

- Summary, Deliverables, Changes, Blast radius and Internal references match `git diff b7efd4fe HEAD`; the mermaid diagram of `pr-body.md` renders with the repository's mermaid. "CI green" is left unchecked.

## Gate

`$CHANTIER handoff CR-581`: "long gate passed ... none in chantier.yaml"; no long gate log to cite.

NOT VERIFIED
