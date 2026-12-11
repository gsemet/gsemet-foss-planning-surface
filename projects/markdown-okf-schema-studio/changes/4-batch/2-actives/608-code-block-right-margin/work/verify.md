# CR-608 verification

Head: da6104cf825366348e95acaf3c0ecb6f0cce496e

Restack of a760cc0 (base 12fa1ad) onto CR-593 (base c09fbf1fa6d6c79b376f358b43f037a11214cc54), with
`CHANGELOG.md` conflicts. `git rev-parse HEAD` gives the head above, `git status --short` is empty,
`gh pr view 682` gives `headRefOid` da6104c. No code was edited. Logs and probes are in `work/verifier/`,
images in `work/verifier/evidence/`.

## The move (judged at da6104c)

- `git range-diff 12fa1adb..a760cc0 c09fbf1..da6104c`: two commits for two; only the `CHANGELOG.md` context
  differs.
- `diff` of the `+`/`-` lines of both patches outside `CHANGELOG.md`: "same +/- lines outside CHANGELOG".
  The added `CHANGELOG.md` lines are the same too; the CR-608 line sits above CR-593's, both whole, with
  `PR #682`. `git log --merges c09fbf1..da6104c`: empty.
- `git diff --name-only a760cc0 da6104c -- src test/page test/visual test/core package.json scripts`: empty.
  The base brought only the performance campaign, its report, tests of other areas, `justfile`,
  `.secrets.baseline`, requirements of other scopes and packaging files.

## Claims

### 1. The tests pass at the head, none skipped (da6104c)

`npm run compile` (exit 0), then `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs verifier` on the
compiled `codeBlockRightMargin`, `codeBlockBreakout`, `codeBlockStyles`, `previewStyles`, `commentStyles`,
`findBar`, `codeCopy`, `e2eGroups` (`head-tests-da6104c.log`): exit 0, tests 159, pass 159, fail 0,
skipped 0.

### 2. The tests fail on the previous code (a760cc0)

Carried from a760cc0: the new base has the same `src` and the same CR tests as 12fa1ad had.
Detached worktree of 12fa1ad with the head's test files (`base-tests.log`): tests 44, pass 31, fail 13,
skipped 0 (stylesheet test, 6 "Auto fits/caps", 4 margin cells, exact fit, find). The tinted-container and
file-name tests pass there: they guard properties the change adds.

### 3. Behaviour 1 and the host and default matrix (a760cc0)

Carried from a760cc0: no file the probe runs changed. `probe.js`, `analyze.js` (`analyze.log`): dark
background on/off, line numbers on/off, dark and white themes, Margin, Auto, Full width, 460 px. Base: 648
of 648 readings of scrolling blocks draw within 1em of the right border. Head: 0 of 648; smallest gap 12 px
(1em = 12.88 px); end gap 12.44 to 13.34 px; no sideways page scroll. 1100 px pane: 0 of 36 per mode.

### 4. Behaviour 2: every block kind (a760cc0)

Carried from a760cc0: same reason. Plain, numbered, diff, emphasized, file name, captioned, `:linenos:`,
list, admonition, short: all in claim 3's figures. HTML export writes `PREVIEW_THEME_CSS`
(`htmlExport.ts` lines 10 and 68); not rendered.

### 5. Behaviour 1 and 5: new scrollbar, exact fit, Auto width (a760cc0)

Carried from a760cc0: same reason. `analyze.log`, "fit": a block scrolls if and only if its line is wider
than the room between the margins (0 mismatches in 8 settings); first scrolling line at 460 px 51
characters (base 53), numbered 47 (base 49); Auto width widens instead (371.4 to 374.4 px, 374.4 to
387.4 px); no page overflow; excluded blocks same as base.

### 6. Behaviour 3 and 4: nothing wraps or moves (a760cc0)

Carried from a760cc0: same reason. `analyze.log`: 0 wrapped lines; outer box differences 0; scroll bar and
borders 17,15 on both; Copy button offsets identical; left 60 px of three blocks pixel-identical.

### 7. Behaviour 5: scroll offset, find, comment marks (a760cc0)

Carried from a760cc0: same reason. `analyze.log`, "features": `scrollLeft` 150 kept across width modes; a
find match ends 13.05 px from the right border (base 0.05 px). Comment marks and grips: not measured; the
code target scenarios run in the visual jobs, which pass at da6104c (claim 10).

### 8. The cover has the colour of the block (a760cc0)

Carried from a760cc0: same reason. `contexts.js head` (`contexts-head.log`): 23 containers, 5 themes or
backgrounds, at rest and on hover: the margin has the block's colour in all.

### 9. Requirements, changelog, test configuration (da6104c)

- `git diff c09fbf1 da6104c`: same lines as the a760cc0 judgment (see "The move"): CODE-007 text, S4, S6
  with 9 rows; LAYOUT-023 text and S8; TOOLBAR-010 S3; log entry; markers; one `fix` line under
  `## Unreleased` ending `(CR-608 code-block-right-margin, PR #682)`; the `.secrets.baseline` entry.
- `uv run --no-sync --group requirements okfreq validate --check-links --project-root .`: exit 0 (W2
  broken-link warnings only, `okfreq-da6104c.log`); tree clean afterwards.

### 10. Checks at the head (da6104c)

`gh pr checks 682 --watch`, then the list: static, static-windows, security, viewer-graph, visual,
visual-2, visual-3, visual-4, visual-scope, report, checks pass; integration, acceptance, perf, stress
skipped. `gh api .../actions/runs/48821667126`: head_sha da6104c, success, pull_request.
No `just preflight` at da6104c: `work/gates/preflight.log` names a760cc0. Its stages on Windows (static,
security) pass at da6104c in CI.

### 11. The pull request as posted (da6104c)

- Posted body equal to `work/pr-body.md` (`diff --strip-trailing-cr -B` exit 0), unchanged since the
  description pass at a760cc0; title unchanged.
- `body_html`, `posted_images.py` (`posted-images-da6104c.log`): the nine headings, 4 tables, the Mermaid
  block, 6 of 6 boxes checked; 8 images, each HTTP 200 and byte-identical to its evidence file.
- Diagram, measured facts and "Existing tests" list: carried from a760cc0: the CR's lines are the same.
- Proofs named at a760cc0 (after images, preflight, review, CI): each still holds at da6104c (no source
  change; CI above; same patch). The posted text does not say they are carried: see "Wording".
- Review box: `log CR-608` has "r3 inspector approved at a506e399..., committed as a760cc0". It has no
  Inspector note for the da6104c move.

### 12. Images (a760cc0)

Carried from a760cc0: the posted images are byte-identical to the evidence files (claim 11), which were
opened one by one: no user name or home folder path; before shows text at or cut by the border, after
shows the margin.

## Note for the Driver

PR 682 targets `main` and is in draft; the stack is not linked yet (`gh api .../pulls/682`: base `main`,
4 commits, 58 files, `stack` null). Its diff therefore also shows the two commits of PR 680, which this
description rightly does not list once 682 sits on PR 680's branch. Link the stack before marking it ready.

## Wording

Wording: Impacts: "" -> "The \"after\" images were taken at `a760cc0` and hold at `da6104c`: the restack since then changed no source file."
Wording: Test plan: "`just preflight` passed at `a760cc0`" -> "`just preflight` passed at `a760cc0`, carried to `da6104c` (the restack changed no source file; CI `static`, `static-windows` and `security` pass at `da6104c`)"
Wording: Test plan: "approved, committed as `a760cc0`" -> "approved, committed as `a760cc0`, carried to `da6104c` (restack: only `CHANGELOG.md` lines were resolved by hand, the rest of the patch is unchanged)"
Wording: Test plan: "CI green at `a760cc0`" -> "CI green at `da6104c`"

VERIFIED
