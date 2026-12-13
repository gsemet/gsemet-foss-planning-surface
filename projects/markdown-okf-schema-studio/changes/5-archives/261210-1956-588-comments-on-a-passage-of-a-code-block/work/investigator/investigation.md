# CR-588 investigation

Base `9e20055e`. Paths are relative to the worktree. The shipped renderer and parser were run on code
block samples (fences, directives, containers, tab sets, raw HTML, diagrams; in memory, no file
written). The footnote, raw `<svg>` and broken-directive cases come from reading the code only. No test
was run.

## Smallest change

The code is never mapped by source lines: `block` is a rank in tree order, and the content is the
parser's `code.value` (what the page shows). No render change.

### 1. Core (`src/core/comments/`, pure)

- New `codeTarget.ts`: type `CodeTarget {block, start, end, text}`; one rule "this node is a code
  target block"; positions in code points; text at positions; find again (at `start`, else nearest in
  that block, tie after, else not found).
- `inFileFormat.ts`: `serializeThreadBlock(..., target?)`. Its other callers (`planAppend`,
  `src/page/modules/inlineEditActions.ts:316`) have no target, so the parameter is optional.
- `inFileThreads.ts`: `readThreadBlock` (line 114) reads `<target>`; today any other line makes the
  block not valid, which gives answer 9 for free. `DocumentThread` and `planCreate` carry the target.
- `inFileSource.ts`: `walk` already visits comments and re-parses grids and tab sets in document
  order. Collect the `code` nodes seen between a thread's start and end markers: that list is the
  rank. No line numbers needed. `walk` re-parses a text directive only when it holds a marker; it
  must also do so for code while a thread has a target.
- `inFilePlacement.ts`: only `NewThread` gains `target?`. `planNewThread` with a `kind: "block"`
  selection already places the markers. This keeps the overlap with CR-586 to one line.

### 2. Host and protocol

- `src/core/protocol/pageToHostMessages.ts` (create message, line 396), `pageToHost.ts` (validator,
  line 375), `hostToPage.ts:275` (`PostedCommentThread` gains `target` with `block` and the resolved
  range, and `targetNotFound`; `block` is needed even when not found, for the badge).
- `src/session/features/comments.ts` `handleCreate` (line 617): call `planNewThread` with a block
  selection and the target, read the planned text with `readThreadSource`, and require the target
  found exactly at `start`; else refuse `DOCUMENT_CHANGED`. This one check also catches a page and a
  host that counted differently. Do not pass the target text through `normalizeBody` (it trims).
- `src/session/features/documentComments.ts` `postedDocumentThreads` (line 26): post the target state.

### 3. Page, creation

- New `src/page/modules/codeSelection.ts` (`commentCompose.ts` is 605 of 800 lines): both ends in the
  same `pre > code`; offsets from `code.textContent`, converted to code points; at most 10 000 UTF-16
  units; rank = qualifying `pre > code` before it inside its top-level element of the content (the
  element the markers will wrap, so the rank the spec asks the page to send).
- `commentCompose.ts`: branch in `readSelection` (line 152) before `blockAt`, which returns nothing in
  `pre`; `submit` (line 430) adds `target`. `line`/`endLine` come from `code.closest("[data-line]")`.

### 4. Page, display

- `commentThreadData.ts`: `sanitize()` copies known fields only, so add `target`, `targetNotFound`.
- `commentPlan.ts`: collect `pre` elements in the marker walk (as images are), take the `block`-th
  qualifying one between the two markers. Found: mark pieces from its text nodes, and never run
  `between` for that thread. Not found: badge that `pre` (`badge()` already puts it after a `pre`);
  no such block: today's whole-block badge.
- `commentThreads.ts` `open()` (line 338): the "Target not found" line above the messages.
- `src/core/preview/styles/reviewCommentStyles.ts`: style of that line. The `mark` rule already sets
  `color: inherit`, so token colours stay.

### 5. Review skill

`skills/review/scripts/comment.py`: `parse_messages` already skips unknown lines; add reading of the
target and its output in `describe`/`do_list`. `reply` needs no change. `SKILL.md` format section.

### 6. The rest

`docs/user/review-comments.md`, the writing skill (`SKILL.md` Review row, `references/examples.md`),
`.agents/glossary/common.md`, `CHANGELOG.md`, `requirements/` (as listed in the spec, plus
`tiers/log.md`), visual fixture and scenarios, `test/integration/commentWrite.test.ts`.

## Risks

1. **Page and host must count the same blocks.** The DOM rule is `pre > code`, excluding
   `.myst-diagram-figure`, `.myst-diagram-file-error` and `[data-sphinx-preview-included]`. The host
   rule must match it:
   - diagram fences and `{code-block} mermaid` are `code` nodes drawn as figures: exclude with
     `diagramKindOfFence(lang)`; a readable `svg` fence is a picture (`svgPictures.ts`), an unreadable
     one stays code;
   - a broken directive is shown as `pre > code` (`mystDirectiveErrors.ts`) but is not a `code` node
     in the host tree: count `mystDirectiveError` (not `include`), or the page rank shifts;
   - an unreadable raw `<svg>` block is shown as code but is `html` for the host;
   - a ```` ```math ```` fence is shown as a code block, so it counts (`{math}` and `$$` do not);
   - a footnote definition's code moves to the end of the page: top-level rank needs its own case or
     no button there. Test it either way.
   Raw HTML `<pre><code>` renders as `p > code` and unknown directives as `pre` with no `code`.
2. **`data-line` is not always on `code`.** In a tab set it has `data-okf-marker-line` and the nearest
   `data-line` is the tab panel. Hidden tab panels are in the DOM, in source order, and count.
3. **Content.** Never slice source lines: in a list item the parser turns tabs into spaces, and
   container prefixes are gone. Parse as `readThreadSource` does and apply
   `restoreDollarPlaceholders`. `code` nodes inside code directives have no position.
4. **Trailing newline.** `textContent` ends with `\n`, `code.value` does not. A triple click ends at
   offset 0 of the next block. Trim leading and trailing line breaks from the passage on the page.
5. **Overlapping targets.** `claim()` gives text to the earlier thread, so a second thread on the same
   passage gets the plain badge, as text threads do today. It must not say "Target not found".
6. **`comment.py` passage is empty for a code thread** (it drops fenced lines, today's behaviour); the
   target lines are what shows the text.
7. Perf (`REVIEW-223/224/231`): collect code content only when a thread has a target; `readThreadSource`
   results are cached and `structuredClone`d.

## Questions for the user

None.

## Evidence plan

Kind of change: preview UI, a new on-disk format, a CLI's output.

| Shows | Before (detached worktree of base) | After (pushed head) |
| --- | --- | --- |
| Comment button on a passage in code | no button | button, then the box (select with the `drag` page action, not tried) |
| Highlight of the exact passage, two lines, and in an admonition | badge on the block | highlight on those characters only; light and dark |
| Popover of a code thread | from the badge | from the highlight |
| Target not found | no such state | badge on the code block, popover with the line, no Orphaned box |
| `comment.py list` and `--json` on one file with a target | output without target | output with block, start, end, text |
| Written file | not possible to create | diff of the file after a create (host or integration test): markers, target, code unchanged |

Technique: as "Screenshots in the PR" of `pull-request.guidelines.md`: visual scenarios on
`test/visual/fixtures/45-review-threads.md` with posted `previewComments`, `npm run visual:render` then
`uv run --no-sync --group docs python test/visual/capture.py --scenario <id>`, PNGs in
`work/verifier/evidence/`. Base has no such scenarios: copy the head's fixture and scenario files into
the base worktree for the "before". Real VS Code integration runs only on a CI dispatch
(`gh workflow run ci.yml --ref <branch> -f heavy=true`).

Not shown by an image: the shortcut, nearest-occurrence and tie rules, the 10 000 limit, refusals,
older-version behaviour (tests only; the visual page has a simulated host, so no write).

## Implementation split

One CR, one PR. In order; each slice compiles and is tested on its own.

| Slice | Content | Needs |
| --- | --- | --- |
| A | Core: `codeTarget.ts`, format, read, rank collection, `NewThread`; protocol types; `test/core/comments/` including a render-versus-host block count over every case of risk 1 | none |
| B | Host: validator, `handleCreate`, posted threads; `test/session/` | A |
| C | Page creation: `codeSelection.ts`, `commentCompose.ts`; page tests | A |
| D | Page display: thread data, plan, popover, CSS; page tests | A |
| E | Review skill script, `SKILL.md`, its two tests | A (format only) |
| F | Docs, writing skill, glossary, changelog, requirements, visual scenarios, integration test | B, C, D |

B, C, D and E touch no common file and can run side by side. C and D share only the "qualifying block"
page helper: write it in `codeSelection.ts` first. One coder can also take A to F in this order.
