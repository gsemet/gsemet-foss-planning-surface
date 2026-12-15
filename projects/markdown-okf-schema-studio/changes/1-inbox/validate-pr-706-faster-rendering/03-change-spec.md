# Change Specification: validate PR 706, faster rendering, less memory

Short name: `pr-706`. Destination: running batch batch-15.

## 1. Goal

A writer who edits or opens a large Markdown document (500 kB to 2 MB) sees the preview follow much faster and with less memory, and sees the same page as before: no visual change, no lost feature, no weaker security.

The code exists: pull request [#706](https://github.com/gsemet/markdown-okf-schema-studio/pull/706), "perf: accelerate large document rendering and cut memory usage", written outside chantier. This change request takes it over, proves what it claims, fixes what the proof finds, and brings it to the owner for the merge.

### State on 2026-12-15

| Item | Value |
| --- | --- |
| Branch | `t3/optimize-studio-rendering-memory`, one commit, head `ad9405e4b10aad5d48289810be5036eb104b42f4` |
| Base | `abe058dd93f3fa04b51ac3ecaaf9964097066dd0`, which is `origin/main` (0 commits behind) |
| Size | 41 files, +3175 / -460 |
| Pull request | open, draft, mergeable |
| CI at the head | `static`, `static-windows`, `security`, `visual` 1 to 4, `viewer-graph`, `embed`: green. `integration`, `acceptance`, `stress`, `perf`: **skipped, never run** |
| Figures in its body | its author's own, **not verified** |

## 2. Decisions of the grill (owner, 2026-12-15)

| Id | Decision |
| --- | --- |
| Order | The change goes to batch-15. It runs before CR-101 `restructure-requirements-pure-gfm-scope`, which renumbers about 1,260 files and needs a `main` that already holds it. |
| pr-706-Q1 | Validate and harden the pull request as it is: one pull request, no split into lots. |
| pr-706-Q2 | The P1 item `make-every-edit-cost-follow-the-changed-` stays in the backlog. What remains of it is decided after the gains of #706 are measured in the heavy CI. |
| pr-706-Q3 | Security proof of the incremental sanitizer: a test compares incremental and full sanitization byte for byte over a corpus (known XSS cases and mid-document edits), and `just security-scan` is green. |
| pr-706-Q4 | The CI `perf` job passes with its current maximums and no regression. The before and after figures of the 500k-mix and 2m-mix benchmarks are taken for the release notes. No -90 % threshold is imposed. |
| Critic | A spec critic reads this specification: the change touches security code and several areas. |

## 3. How the work runs

1. The Driver takes the existing branch and keeps pull request #706. No second pull request.
2. The branch is rebased on `origin/main` when `main` moves, and pushed with `--force-with-lease`. Never a merge commit.
3. The heavy CI is dispatched at the start, because it has never run on this code: `gh workflow run ci.yml --ref t3/optimize-studio-rendering-memory -f heavy=true`. It is dispatched again at the final head if the head has changed since the last green heavy run.
4. Round 1 adds the proofs of section 4 and fixes what they and the heavy CI find.
5. A fresh Verifier proves section 6 at the pushed head. The owner decides the merge.

## 4. What changes, area by area

The product code of #706 stays as it is, except where a proof below fails or a project rule is not met.

### 4.1 Incremental sanitizer (security)

Code: `src/core/security/incrementalSanitize.ts` (new: `rewriteSphinxHtmlChunks`, `shiftSanitizedChunkHtml`, a cache of 256 entries and 12,000,000 characters), `src/core/security/html-sanitizer.ts` (`rewriteSphinxHtml`, the full path, and `sanitizeHtmlFragment`), called by `buildPreviewWebviewHtml` in `src/session/webview.ts`.

Today `test/core/security/incrementalSanitize.test.ts` compares the two paths on one generated document of headings and plain paragraphs, with one insertion. It holds no XSS case, and its math test compares with nothing.

**To add**: an equality test over a corpus, in `test/core/security/` or `test/security/`. For each document:

1. Clear both caches (`clearIncrementalRenderCache`, `clearIncrementalSanitizeCache`). Render with `renderMyst`, then sanitize with `rewriteSphinxHtmlChunks` and with `rewriteSphinxHtml`, with the same context.
2. Apply a mid-document edit and repeat **without** clearing the caches, so that unchanged chunks come from the cache and are shifted.
3. Compare, byte for byte, the page content and its opening tag. Compare also the security diagnostics, the resources and the math styles of both results.

Rules of the test:

- It imports the two functions from `src/` at the head under test. No copy of the sanitizer.
- Each case states whether the incremental path must be taken. A case that expects it fails when `htmlChunks` is absent or `rewriteSphinxHtmlChunks` returns `undefined`. Without this, a silent fallback would make the comparison empty.
- A document must exceed 16,384 characters (`INCREMENTAL_MIN_CHARS`) to be split, so short attack cases are placed inside a long document: in the first, a middle and the last chunk.
- The cases are prepared texts, because no shipped document holds an attack. They are paired with real Markdown files of the repository, read at the head under test, that are long enough to be split.

The corpus holds at least:

| Family | Cases |
| --- | --- |
| Known XSS | Those already tested in `test/security/html-policy.test.ts`, `test/security/trustReq.requirements.test.ts`, `test/security/svgSanitizer.test.ts` and `test/core/render/mystRawHtml.test.ts`: scripts, event handlers, `javascript:` and other refused URLs, styles, hostile SVG, linked stylesheets, refused resources |
| Mid-document edits | Insert, delete and replace lines in a middle chunk; an edit that adds an attack; an edit that removes one; an edit that moves a chunk holding one |
| Ordinary content | Tabs, radio groups, checkboxes, math, tables, code blocks, diagrams, images, links, comment threads |
| Suspected differences | The five cases below |

Suspected differences, found by **reading** the code. None was run; each becomes a case:

1. **Text that looks like a position.** The shift of a moved chunk rewrites `data-line="5"`, `myst-tab-20-0`, `myst-radio-5`, `studio-math-style-2` or `source-block-3` by regular expression over the whole HTML string, text included. The writer does not escape `"` in text. A paragraph or a code block that shows such a string may therefore be altered.
2. **Deep nesting.** The depth limit `MAX_SANITIZER_DEPTH` counts from the document in the full path and from the fragment in the incremental path, so the cut may fall at another level.
3. **Unbalanced raw HTML** across a chunk boundary: a stray closing tag, an element left open, mis-nested elements.
4. **Links.** The result of `resolveNavigation` is not checked again on a cache hit, and the cache key does not hold it.
5. **Resources.** An image that becomes allowed, refused or missing between two renders while its chunk is unchanged.

The same text shift exists in `shiftRenderedHtmlLines` (`src/core/render/incrementalRender.ts`), **before** both sanitizers. A case that compares only the sanitizers would not see it: both would receive the same altered text. Case 1 therefore also compares with a fresh render (4.2).

`just security-scan` is green at the head.

### 4.2 Incremental render and the new HTML writer

Code: `src/core/render/incrementalRender.ts` (new), `fastMystToHtml.ts` (new, replaces the stock writer for every document, small ones included), and the edits of `mystEngine.ts`, `mystRenderer.ts`, `mystInlineTransforms.ts`, `mystGridToctree.ts`, `highlight.ts`, `renderPipeline.ts`, `mystTypes.ts`.

**To add**: the documents of 4.1 also prove that a chunked render equals a full one. After each edit, the HTML from warm caches equals the HTML of the same text rendered whole, without splitting. If no entry point can render a long document whole, the Coder adds the smallest one a test can use.

The existing cases stay: the constructs that force a full render (footnotes, references, link definitions, labels, table of contents markers, unclosed fences), and the refresh of a chunk whose included file changed.

### 4.3 Content patch: host and page

Code: `src/core/preview/contentPatchDelta.ts` (new, `planContentPatchDelta`), `src/core/preview/contentPatch.ts`, `src/core/protocol/hostToPage.ts` (`ContentPatchDelta` and its checks), `src/session/features/rendering.ts` and `pageDocument.ts`, `src/page/features/contentPatch.ts`, `src/page/modules/contentMorph.ts` (`applyDelta`).

The host now sends an empty `contentHtml` and a `delta` when only some chunks changed. If the page refuses the delta, it must still end on the right content.

**To prove**:

- After a delta, the content equals what a full patch of the same render gives, positions and block numbers included, for an insertion, a deletion and a replacement.
- When the page refuses a delta (changed element count, invalidated block), it recovers the whole new content. The test follows the refusal to the recovered page; a test that stops at `{ ok: false }` is not enough.
- The host message filter refuses a malformed delta (`test/core/protocol/hostToPage.test.ts`).

### 4.4 Page: diagrams, comments, layout

Code: `src/page/modules/diagramQueue.ts` (new) with `diagramRuntime.ts`, `mermaidCache.ts`, `mermaidPreview.ts`, `plantumlPreview.ts`, `vegaPreview.ts`, `exportSnapshot.ts`; `commentPlacements.ts`, `commentThreads.ts`; `alignedFloat.ts`, `firstBlockMark.ts`, `firstClearance.ts`, `widthMode.ts`; `scrollCore.ts` and `stickyHeadings.ts` in `src/page/features/`.

No new behaviour is asked. The heavy CI, the visual jobs and the existing tests prove that:

- every diagram is drawn in the end, also in an export or a print asked before the reader scrolls to it;
- comment marks stay on their text after an edit above, inside and below them;
- scrolling, sticky headings and width modes behave as before.

A gap found here gets a test that fails without its fix.

### 4.5 Requirements

The log entry of #706 says "no behaviour change" and names four requirements. All four are `proposed`, none is approved, so no owner agreement is needed to edit them.

- None of the five new source files and none of the three new test files carries a requirement marker. Add `@implements_req` and `@tests_req` markers at the code and tests that carry each requirement, never as a list at the top of a file.
- `SwRS-MDOKFSTUDIO-LIFE-069`, scenario S1, says that the patch holds "the inner HTML of the content container". This is no longer always true: describe the delta and the fallback.
- `SwRS-MDOKFSTUDIO-DIAG-009` is compared with the new drawing order (near the viewport first) and corrected where it differs.
- The equality of incremental and full sanitization is a guarantee that a test now proves. It gets a requirement in the `trust-security` scope: a scenario of an existing one, or a new one created `proposed`.
- `just requirements-update`, then complete the entry in `requirements/tiers/log.md` and correct "no behaviour change" if a requirement changed.

### 4.6 Changelog and pull request body

- The `perf:` line under `## Unreleased` of `CHANGELOG.md` gets its change request reference, before the pull request: `(CR-<number> pr-706, PR #706)`.
- The line says "over 90% faster", which nobody has verified. See question 5.
- The body follows `.github/PULL_REQUEST_TEMPLATE.md` and describes the pull request as it is at the end, for a reader outside the team. It separates the author's figures from those measured here.
- Commits keep the true attribution of who wrote them (`Assisted-by:`).

## 5. Performance

Two different measures. One does not replace the other.

| Measure | Command | Role |
| --- | --- | --- |
| CI `perf` job | `just ci-perf`, run by the heavy dispatch | **Gate.** Medians at or under the maximums of `PERF_KPIS` in `test/shared/perfKpi.ts`, which are not changed: `comment-selection` 40 ms, `comment-create` 1170 ms. No regression. |
| 500k-mix and 2m-mix, before and after | see question 1 | **Figures for the release notes.** No threshold. Before = `abe058dd`, or the base after a rebase; after = the final head; same machine, same arguments. |

The CI `perf` job measures one commented document only. It does **not** measure the 500k and 2m mixed documents, so a green job says nothing about the main claim of #706.

The figures are kept in the change's `evidence/` folder with the commit, the machine and the command. They are reported as measured, also when they are lower than those of the pull request.

## 6. Evidence

| # | Claim | Proof at the pushed head |
| --- | --- | --- |
| 1 | Incremental sanitization equals full sanitization | The corpus test of 4.1 passes, with the incremental path really taken |
| 2 | The corpus test can fail | With a deliberate defect in `shiftSanitizedChunkHtml` or in the cache (not committed), the test is red; the output is kept |
| 3 | The security scan is clean | `security` job green (`just security-scan`) |
| 4 | A chunked render equals a full render | The test of 4.2 passes |
| 5 | A delta gives the page of a full patch, and a refused delta recovers | The tests of 4.3 pass |
| 6 | Each defect found is fixed | For each, a test that is red on `ad9405e4` and green at the head |
| 7 | No feature is lost in real VS Code | Heavy run at the head: `integration` 1 to 3 and every `acceptance` group green |
| 8 | No flake is added | `stress` 1 and 2 read in the same run. They are advisory and do not turn `checks` red, so they are read one by one |
| 9 | No visual change | `visual` 1 to 4 green, with no reference image changed |
| 10 | Performance gate | `perf` job green, its medians compared with the reference of question 2. A red `perf` does not turn `checks` red either, so it is read by itself |
| 11 | Figures for the release notes | Before and after reports of 500k-mix and 2m-mix in `evidence/` |
| 12 | Project gates | `just check`, then `just preflight`. On Windows it runs only the static and security stages; CI runs the others |
| 13 | Requirements | `just requirements-lint` green; each marker of 4.5 present |

Heavy run of `main` at `abe058dd`, for comparison: run `49086722846`, whose `integration`, `stress` and `perf` jobs are green.

No test is weakened, skipped or retried to turn a job green, and no `perf` maximum is raised.

## 7. Out of scope

- Splitting #706 into several pull requests.
- The seven steps of the P1 item `make-every-edit-cost-follow-the-changed-`, and any new optimisation. The item stays in the backlog, unchanged.
- A performance threshold on the 500k and 2m documents, or a new CI performance job.
- The renumbering of the requirements (CR-101).
- The release itself and its notes. This change only supplies the figures.

## 8. Open questions for the Chief of Staff

1. **Which tool gives the 500k-mix and 2m-mix figures, and on which machine?** The benchmark behind the figures of #706 (Node plus headless Chromium) was not found in the repository. `just perf-campaign --document 500k,2m` exists, in real VS Code windows, proven on Windows only, and needs an unlocked and idle screen. Recommended: `just perf-campaign`, on the owner's machine, at a time the owner accepts. Its figures will not be comparable with those in the pull request body.
2. **What is "no regression" in the `perf` job compared with?** The maximums leave a wide margin, so a slower result can still pass. Recommended: compare the two medians with the `perf` job of `main` run `49086722846`, and choose the tolerance, since two CI runs never give the same figure.
3. **Which measure settles the P1 item (Q2)?** The answer says "measured in the heavy CI", but the heavy CI does not measure large mixed documents. Recommended: use the figures of question 1 as well.
4. **Must the output also be proven equal to the one of `main`?** #706 also rewrote the full sanitizer and replaced the HTML writer for every document. The test of Q3 compares the new code with itself, so it would miss a change common to both paths. Existing tests and visual jobs cover part of this. Recommended: yes, over the same corpus: the new writer against the stock `myst-to-html` writer, still a dependency, in a permanent test; the full sanitizer against `main` once, with the output kept as evidence.
5. **What replaces "over 90% faster" in the changelog?** Recommended: the figures measured under question 1, or no figure if they are not taken before the merge.
6. **When a corpus case differs, which fix is preferred?** Correct the incremental path, or send that construct to the full path. Both restore equality; the second is simpler but gives up the gain for such documents. Recommended: leave the choice to the Driver, with the affected constructs listed in the pull request.
7. **What happens to the four inbox items the request names?** `make-a-page-patch-cost-follow-the-change`, `draw-diagrams-when-they-come-near-the-vi`, `open-a-block-and-toggle-edit-mode-under-` and `find-why-leaving-edit-mode-can-take-14-t`. The grill settled only the P1 item. Recommended: leave them in place and decide them with it, after the measures.
