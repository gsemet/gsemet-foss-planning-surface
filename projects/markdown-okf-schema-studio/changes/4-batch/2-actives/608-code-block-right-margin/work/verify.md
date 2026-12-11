# CR-608 verification

Head: a760cc0fe35b8107a7d421817a61c996d724b388

Base: 12fa1adb0bd9424d2f5bc058d7bcb083c5b9f07d. `git rev-parse HEAD` in the worktree gives the head above,
`git status --short` is empty, `gh pr view 682` gives `headRefOid` a760cc0fe35b8107a7d421817a61c996d724b388.
No code was edited. Logs and probes are in `work/verifier/`, images in `work/verifier/evidence/`.
Chromium: 159.0.8154.6 (Playwright), Node 24.

## Claims

Each claim is judged at a760cc0 unless a SHA is given.

### 1. The tests pass at the head, none skipped

`STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs verifier` on `codeBlockRightMargin`,
`codeBlockBreakout`, `codeBlockStyles`, `previewStyles`, `commentStyles`, `findBar`, `codeCopy`,
`e2eGroups` (`head-tests.log`): tests 159, pass 159, fail 0, skipped 0.

### 2. The tests fail on the previous code (12fa1ad, with the head's test files)

Same runner in a detached worktree of base (removed afterwards), `codeBlockRightMargin`,
`codeBlockBreakout`, `codeBlockStyles`, `findBar` (`base-tests.log`): tests 44, pass 31, fail 13,
skipped 0. Failing: the stylesheet test, 6 "Auto fits/caps" tests, the 4 margin cells, the exact-fit
test and the find test. The tinted-container and file-name tests pass on base: they guard properties the
change adds.

### 3. Behaviour 1 and the host and default matrix: 1em at scroll start, middle and end

`probe.js <base|head>` then `analyze.js` (`analyze.log`): dark background on/off, line numbers on/off,
dark and white themes, Margin, Auto and Full width, 460 px.
- base: 648 of 648 readings of scrolling blocks have something drawn within 1em of the right border;
  end gap -0.23 to 0.44 px.
- head: 0 of 648; smallest drawn gap 12 px (1em = 12.88 px); end gap 12.44 to 13.34 px in each of
  margin, auto and full (72 readings each); the page scrolls sideways 0 times.
- 1100 px pane, head: 0 of 36 per mode drawn within 1em, end gap 12.70 to 13.38 px, no page overflow.
- The 4 matrix cells of the spec are also the 4 margin tests of claim 1 (Margin and Auto, diff included).

### 4. Behaviour 2: every block kind

Same run, kinds: plain, numbered, diff, emphasized, file name, captioned, `:linenos:`, nested in a list,
in an admonition, short. All are in the head figures of claim 3. HTML export: `htmlExport.ts` imports
and writes `PREVIEW_THEME_CSS` (lines 10 and 68), so it has the same rules; not rendered.

### 5. Behaviour 1 and 5: the new scrollbar, the exact fit, Auto width

`analyze.log`, "fit": a block scrolls if and only if its line is wider than the room between the margins
(0 mismatches in 8 settings). Margin 460 px: first scrolling line 51 characters (base 53), numbered 47
(base 49). Auto width widens instead: 51 characters 371.4 to 374.4 px, 53 characters 374.4 to 387.4 px.
No page overflow. Excluded blocks (unknown directive placeholder, Mermaid source) are the same on base
and head (display block, no cover).

### 6. Behaviour 3 and 4: nothing wraps, nothing else moves

`analyze.log`: wrapped lines 0; outer box x, y, width, height differences against base 0 (Margin, scroll
start); scroll bar and borders 17,15 on both; Copy button offsets identical (6.2 px from the right,
6.1 to 6.5 px from the top); the left 60 px of three blocks (inset, line numbers) are pixel-identical.

### 7. Behaviour 5: scroll offset, find, comment marks

`analyze.log`, "features": `scrollLeft` 150 kept over margin, auto, full, margin on base and head. A find
match ends 13.05 px from the right border at head, 0.05 px at base. Comment marks and grips: the text
they are placed from does not move (claim 6); the code target scenarios ran in the visual jobs, which
pass at a760cc0 (`gh pr checks 682`). Not measured here.

### 8. The cover has the colour of the block

`contexts.js head` (`contexts-head.log`): 23 containers (plain, quote, tab set, dropdown, card, grid card,
sidebar, margin, topic, list-table row and header, definition list, versionadded, seealso, warning,
admonition, colon note, GitHub alert, HTML details and div, code-cell, code directive, indented), themes
current, white, cream, dark, and dark with the dark code background, at rest and on hover (Copy button
hidden for the sample): the margin has the block's colour in all. Side-by-side panes and an HTML frame in
edit mode: the tinted-container test of claim 1.

### 9. Requirements, changelog, test configuration

`git diff origin/main...HEAD`: CODE-007 normative text, S4 restated, S6 with the 9 rows of the spec,
verification notes corrected, file lists; LAYOUT-023 text and S8; TOOLBAR-010 S3 (the reveal margin);
log entry; one `fix` line under `## Unreleased` ending `(CR-608 code-block-right-margin, PR #682)`.
Markers: `@implements_req SwRS-MDOKFSTUDIO-CODE-007` at `codeBlockStyles.ts:24`, `@tests_req` S6 and S4 in
the new tests, S8 kept in `codeBlockBreakout.test.ts`. `.secrets.baseline`: the new hash is the SHA-1 of
the new digest of `commentStyles.test.ts` (`a73c2384...`).

### 10. Gates

- `work/gates/preflight.log`, first line a760cc0fe35b8107a7d421817a61c996d724b388: check passed
  (requirements-lint included), ci-static passed, ci-security passed, security-scan 0 blocking findings.
  Windows skips the visual and real VS Code stages.
- `$CHANTIER handoff CR-608`: PR 682, head a760cc0; note "CI: gh pr checks 682 at a760cc0: static,
  static-windows, security, viewer-graph, visual x4, report pass".
- `gh pr checks 682`, run here: the same pass; integration, acceptance, perf and stress skipped.

### 11. The pull request as posted

Body equal to `work/pr-body.md`; title `fix(render): keep a right margin in code blocks`.
- Diagram: `mermaid.js` renders it (4 nodes, 3 edges); it matches the diff (grid, `code` over both
  columns, `::after` cover).
- Highlight over the whole long line: 703 px at head, 344 px at base. Long file name over a scrolling
  block: 16 px high at head (one line), 32 px at base; over a block that does not scroll, 32 px on both
  (`contexts-head.log`, `contexts-base.log`).
- "Letting it wrap made a block in a table cell or a flex item wider": `filename.js`
  (`filename-head.log`), name held in the first column: table cell 188.6 to 202.6 px, flex item 264.4 to
  324.1 px; as shipped, equal to the block layout in all 8 cases.
- Existing tests: the diff of the test files matches the list (562 to 563, one file in `test:breakout`
  and its mirror in `test_workflows.py`, pinned stylesheet length and digest).
- Review box: handoff note "r3 inspector approved at a506e399df157af27d03b827d95736e16407d85e, committed
  as a760cc0". `git diff a506e399 a760cc0f --stat`: `CHANGELOG.md` only.
- No GitHub issue is recorded for the CR. Internal reference is under "Internal references" only.
- Images are not yet in the body ("Before and after screenshots follow."): the description pass must find
  them under Impacts, labelled before 12fa1ad and after a760cc0.

### 12. Images

The 8 images of `evidence/` (list and captions in `evidence/before-after.md`) were opened one by one: no
user name or home folder path; same crop in each pair; before shows the text at or cut by the border,
after shows the margin.

### 13. Description pass on the posted body, with images (a760cc0)

Supersedes the last bullet of claim 11 (images not yet posted).
- `gh pr view 682`: head a760cc0fe35b8107a7d421817a61c996d724b388, title unchanged; `diff --strip-trailing-cr
  work/pr-body.md <posted body>` exit 0.
- Rendered body (`gh api .../pulls/682`, `body_html`): headings Summary, Deliverables, Autonomous decisions,
  Changes, Impacts, Blast radius, Known gaps, Test plan, Internal references; 4 tables, the Mermaid block,
  6 of 6 boxes checked.
- `posted_images.py`: 8 images, each HTTP 200 image/png and byte-identical to the evidence file its alt text
  names (before and after in the right columns). All 8 opened as downloaded: no user name or home folder;
  each shows what its sentence says (text at or cut by the border before, margin after).
- The five wording lines below are applied as written. No `STALE` mark.
- Review box: `log CR-608`: "r3 inspector approved at a506e399df157af27d03b827d95736e16407d85e, committed as
  a760cc0". Local gates box: first line of `work/gates/preflight.log` is a760cc0. CI box: `gh pr checks 682`
  all pass or skipped.
- No new wording fault.

## Wording

Applied in the posted body (claim 13).

Wording: Deliverables: "In Auto width, a top-level block widens by 1em instead, while there is room." -> "In Auto width, a top-level block widens by up to 1em instead, while there is room."
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (they fail on the previous code, except the two guards of the cover colour and of the file name width)"
Wording: Test plan: "`just preflight` passed at `a506e39`" -> "`just preflight` passed at `a760cc0`"
Wording: Test plan: "approved, committed as `a506e39`" -> "approved, committed as `a760cc0`"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at `a760cc0` (the real VS Code jobs are skipped on pull requests)"

VERIFIED
