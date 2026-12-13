# CR-586 investigation

Head `9e20055e` (equal to the base). Selections made in the real page (Chromium harness) and
placed by `planNewThread`. The worktree is unchanged (`git status --short` is empty). Fixes were
tried as in-memory patches only (`work/scratch/proto.js`, `PROTO=fix,img`); `probe.js`,
`cases*.js`, `run1.txt` (current code), `run4-fix-all.txt` (patched) and `height-*.txt` are in
`work/scratch/`. "Inferred" marks a cause or a result that was read from the code, not run.

## Result in short

- Fix: the own-line `<img>` 14px forms (except one), footnote words, tight two-line item, bare or
  quoted tables, paragraph followed by `$$`, indented heading, trailing literal backslash. All are
  small changes with no measurable per-comment cost (O(1) per line, inferred).
- Known limits: footnote and definition-list later blocks, `(tgt)=` line start, `{list-table}`
  inside a directive or quote, one-token footnote definition, raw HTML, backtick directives,
  `_https://`, `- one\`, `- ## Title`.
- Every widening the specification lists is still there on this head (the `(tgt)=` one only for a
  start at the line start). Exact forms are listed at the end of section 2.

## 1. Own-line img closing a directive or alert

Still the same on this head. The end widens around the block (rule `endsContainerImage`,
`src/core/comments/inFilePlacement.ts` ~278-310, used at line 538). The preview then gains 14px in
note, dropdown, tab, card and alert when, next to the image, there is: an HTML comment or `$$`
above, a two-line definition above or after, or an `{index}` after. Cause: the end marker's `div`
becomes the container's last child, so the `:last-child` margin rules no longer reach the image's
`p`. No extra space: plain image, loose item, `{list-table}` cell, top level, quote, definition
list, Markdown image.

| Option | What | Result measured | Cost | Verdict |
| --- | --- | --- | --- | --- |
| 1 | Renderer puts the end marker as a `span` inside the image block's `p.okf-html-block` (`mystRawHtml.ts` ~213-265); delete `endsContainerImage` (about 35 lines) | All rows at the 1.6px baseline and exact, except `fn2Above` (+14px as today). Highlight on the image correct (note, alert, card, tab, dropdown) | none | **Recommended** |
| 2 | CSS `:last-child` becomes `:nth-last-child(1 of :not(:where(markers)))` in 5 style files | Fixes every row, `fn2Above` too | Style recalc after appending a sibling: 0.01-0.26 ms to about 3 ms (3000 top blocks) and 14 ms (12000); full recalc +10-25% | Rejected: costs performance |
| 3 | Renderer flags the element before trailing markers (`data-okf-last`); CSS `:is(:last-child, [data-okf-last])` | Not prototyped; should also fix `fn2Above` (inferred) | none (inferred), about 20 lines | Only if `fn2Above` must be fixed |

- `fn2Above` is `[^1]: first`, `    second`, then the image on the next line: the image is a lazy
  continuation of the footnote, rendered in the footnotes section.
- Option 1 needs: the closing walk to step back to the previous non-marker sibling, and
  `only`/`data-end-line` computed from the non-marker members of the run (a marker has no
  position).
- Image-only note or alert: no test row, and the page offers no Comment button on an image-only
  selection (`commentCompose.ts` `readSelection`, empty quote). Add planner-level rows.

### Wrong wording to correct

With option 1 these forms are exact, so remove the sentence rather than reword it. Keep at most
the `fn2Above` residual.

- `docs/user/review-comments.md`, "Known limits", lines 122-125.
- `skills/writing-for-markdown-okf-schema-studio/references/examples.md`, lines 253-255.
- `requirements/tiers/swrs/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-226.md`, scenario S2: the
  row "An end on an `<img>` tag that makes an HTML block of its own and is the last content..."
  (line 109) and, in the row before it, "nor where it ends a directive or an alert (the next row)".

## 2. Older widenings

Case ids are those of `work/scratch/cases*.js`. "Widens" means the markers go around the whole
top-level block.

### Fix

| Case | Today | Cause | Simplest fix (patched run: only the selected word is highlighted) |
| --- | --- | --- | --- |
| Words of a footnote definition (C5a) | widens, badge only | The page's quote holds the backlink character of the footnote | `rawCopyTree.ts` walk (~153): skip `a[data-footnote-backref]`; plus two planner rules: no previous-line fallback at a footnote's content start (extend the heading rule), no mixed block/inline attempt when an end is in a footnote. Without these two, C5b highlights "After." and "Footnotes" |
| Two-line item of a tight list, top or quote (C6a, a2, b) | widens | The item's `p` has no `data-end-line`, so only line 1 is aligned | `edgeOffset`: extend by the newlines of the edge text when `endLine == line`; not when the first line opens raw HTML (an existing test row fails without that guard) |
| Table without outer pipes, in a quote, in an alert (C7a, a2, b, c) | widens | `DELIMITER_ROW` does not see past `>`; a bare delimiter row is read as text | `rawCopyAlignment.ts`: strip the quote prefix before the test; skip a delimiter row when the line above has a pipe |
| Paragraph followed by `$$`, top, note, quote (C8a, b, c) | widens | `data-end-line` of the `p` covers the math, whose lines the alignment cannot consume | `alignRendered`: stop at a `$$` line once all rendered characters are matched |
| Heading indented 4 spaces after an item (C9, C9b) | widens | `blockContent` heading pattern allows 0-3 spaces (line 122) | Allow more only when it is the first line of the range (otherwise a paragraph continuation `    # x` regresses). This guard was not prototyped |
| Trailing literal backslash: paragraph, heading, item (C15a-d), `{list-table}` row (C10a) | widens | `alignRendered` never takes a final `\` (line ~269) | Take it when the rendered character is `\` and the line is last in the range or is followed by a blank, fence or list marker. A selection ending on the backslash itself still widens (inferred) |

"Copy as Markdown" shares `alignRendered` and the walk, so its two CR-545 notes (backslash,
indented heading) and the `$$` "Also seen" item should be fixed by the same changes (inferred, not
probed).

### Document as known limits

| Case | Today | Cause | Why not fix |
| --- | --- | --- | --- |
| Start at the first word of a footnote definition (C5b) | widens | A marker right after `[^1]: ` reads as a link destination (inferred) | marker grammar |
| Later paragraph, image, URL, heading, table indented in a footnote (C4a-d, C14) | widens, even once the offsets are found | A plain Markdown reader shows these lines as code, so inline markers would show (inferred) | would leak markers in other readers |
| Same in a definition list (C4e-g, C14b) | widens | The line scan has no definition-list container (read as indented code), nor has the plain reader | scan and reader change |
| `alpha words` under `(tgt)=` in item, quote, note (C11, b, d) | a start at the line start also marks the text before the target; mid-line words are exact | A marker cannot open that line without making an HTML block (inferred) | marker grammar |
| One-token footnote definition, with or without title (C16a, b) | widens | A plain reader takes it as a link definition | would break the page elsewhere |
| Tag line opening raw HTML (C17a, b; `- <span>`), end inside raw HTML (C18), HTML `<table>` (C20) | widens or no highlight | Raw HTML has no inline marker place | not simple |
| `{list-table}` in a note, dropdown, version, quote, alert (C19a-d) | widens | Inside a directive `data-line` is on the atomic `figure`; in a quote the alignment does not read the fence | renderer mapping and alignment, not simple |
| `_https://` underscores (C21), `- one\` (C22) | one extra character | A marker cannot follow a backslash (C22) | negligible |
| Backtick directives (C23b-e, g-i) | widens | Deliberate narrow reading in `planNewThread`: plain readers show markers there | by design. C23a and C23f are exact |
| `- ## Title` then words, tight item (found here) | widens to the whole list | The paragraph carries the item's `data-line` (renderer mapping); also the "Also seen" copy item | renderer mapping. **Add to the docs** |

### Other "Also seen" items

- Shortcut `[URL]` with a definition (C26b, not probed by the specification): widens to the
  paragraph, because `inlineConstructs` does not see a shortcut as a link. About 5 lines (count a
  defined `[URL]` with its brackets as one construct), not prototyped. Rare; recommend documenting
  unless the coder finds it that small.
- Without a definition (C26c) the highlight includes `]` as the page's own link does: exact.
- URL in link text (C26a): exact.
- Copy from link text to an image cuts the link: copy balancing, not highlight. Out of scope.

### Already exact (controls)

C6c (loose item), C7d (table in a note), C8d (`$$` in a tight item), C9c (3 spaces), C11c (top
level, mid-line).

## 3. Files, entry points, smallest change

| File | Change |
| --- | --- |
| `src/core/render/mystRawHtml.ts` (364 lines), `markerInRun`, `finishBlockLevel` | closing marker goes inside the image block |
| `src/core/comments/inFilePlacement.ts` (569 lines) | delete `endsContainerImage` and its constants; `edgeOffset` tight-item extension; two footnote rules |
| `src/core/mapping/rawCopyAlignment.ts` (416 lines) | delimiter row, `$$` stop, indented heading, final backslash |
| `src/core/mapping/rawCopyTree.ts` (221 lines) | skip the footnote backlink. Not in `core/export/chromeMarks.ts`, which HTML export shares |
| `test/core/comments/inFilePlacement.test.ts` | rewrite the row near line 536 ("an end on an img block that is the last content..."), add rows per fixed case; other widening rows to recheck (~212, 231, 430, 456, 494, 628, 743, 762, 812) |
| `test/core/mapping/rawCopy*.test.ts`, `test/core/render/mystRawHtml.test.ts`, `test/page/commentInContainerInChromium.test.ts`, `commentHighlightBlocksInChromium.test.ts` | copy, markup and page rows |
| docs, writing skill, REVIEW-226 (and BLOCK-273..275 if copy behaviour is listed there), `requirements/tiers/log.md`, `CHANGELOG.md` | wording; `just requirements-update` |

Known limits in `docs/user/review-comments.md` (lines 89-149): remove the tight two-line item
(107), tables (108), `$$` (109-112; the dropdown, definition-list and loose-list forms named there
were not probed, check them before removing), indented heading (113), img (122-125); narrow
"words of a footnote definition" (106) to words at its start and the backslash bullet (126-128) to
a passage ending on the backslash; keep the others; add the `- ## Title` item. Mirror in the
skill's `examples.md` (~243-272).

## 4. Risks

- `alignRendered` is shared with "Copy as Markdown" (`rawCopy.ts` `resolveEdge`): every alignment
  change moves copied text too.
- `data-line`/`data-end-line` of `p.okf-html-block`, and the `only` test, must ignore markers
  (option 1); mark ranges, the first-block gap and edit mode read marker elements
  (`commentPlan`, `commentPlacements`, `firstBlockMark`): recheck them in the page.
- Tight-item extension must not reach into raw HTML; the footnote backlink fix needs both planner
  rules; the heading change needs the first-line guard.
- File-size check (`scripts/check-file-sizes.mjs`, `file-size-baseline.json`): the two large files
  may not grow; limits not read.
- Checked with both patches: `out/test/core/comments/*`, `mapping/rawCopy*`,
  `render/commentMarkers`, `render/mystRawHtml` pass except the one img row to rewrite. Page
  (Chromium) tests and `just preflight` were not run. Option 1 and the fixes are prototypes on
  compiled output, not on the TypeScript.

## 5. Questions

None blocking: highlight-Q2 settles fix against document. One to confirm: the `fn2Above` form
(image glued under a two-line footnote) stays as a documented limit; if not, take option 3.

## 6. Evidence plan

- Kind: bug fix, visible in the preview (highlight extent; 14px spacing under a commented image).
- Before and after: screenshots as in `.agents/guidelines/pull-request.guidelines.md`,
  "Screenshots in the PR" (before from a detached worktree of the base, after from the pushed
  head, in `work/verifier/evidence/`), from a targeted page run built on
  `test/page/chromiumPage.ts` (no visual scenario shows comment placement today, only the chips):
  image closing a note under `<!-- c -->` or `$$`, tight two-line item, bare or quoted table,
  paragraph before `$$`, footnote words, indented heading, trailing backslash. Light theme is
  enough unless the guideline asks for both.
- Tests: planner rows (written text), page rows (highlighted text), copy rows for the shared
  alignment, a markup row for the renderer, and a height measure for the 14px
  (`work/scratch/height.js` as a starting point; its exact/WIDENED column is wrong, ignore it).
- Cannot be shown: a real VS Code webview (the harness is Chromium); GitHub's own rendering of the
  markers (only the markdown-it check asserts it); the documented limits.
