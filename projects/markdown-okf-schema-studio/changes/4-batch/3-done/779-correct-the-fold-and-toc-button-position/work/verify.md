# CR-779 verification

Result: VERIFIED
Head: f5957b74dec2b7e7bf10463ceb2073984fd0513a
open: none
CI at this head was still pending when this was written (visual-scope passed); no claim rests on it.

## The head moved during the pass

- Judged at: f5957b74dec2b7e7bf10463ceb2073984fd0513a. The pass started at 85ad488ba; the branch was then rebased on CR-775 (07a9a35c7).
- `git range-diff 76eab682b..85ad488ba HEAD~1..HEAD` -> `1: 85ad488ba = 1: f5957b74d` (the CR's commit is unchanged).
- `git diff --stat 85ad488ba HEAD` -> 8 files, none of them `docs/user/**` or `src/core/preview/previewToolbar.ts`; one page source, `src/page/features/frontmatterValueEditor.ts`. So the bundle was rebuilt and the toolbar drawn again at f5957b74. Nothing is carried.

## The built toolbar has four rows; Fold is in the third, TOC in the fourth

- Judged at: f5957b74d.
- `npm run bundle` in the worktree, then `node work/verifier/toolbar-probe.js <worktree> <temp> <png>`: the extension's page builder (`out/src/session/webview.js`, compiled tsc output; its source and `previewToolbar.ts` are unchanged since it was compiled) with the shipped `out/bundle/preview.js`, in Chromium, 900x500, cream theme. The document body is given as HTML, not rendered from Markdown; no VS Code window.
- Output (rows read from the drawn positions, not from the markup):

```text
collapse expanded at load: false
visual rows: 4
row 1 (y=16): Refresh preview | Toggle edit mode | Export to HTML | Hide view controls
row 2 (y=48): Anchor preview to text editor | Preview theme: Cream theme | Back | Next
row 3 (y=80): Width: Margin | Fold all sections | Zoom out | Zoom in
row 4 (y=112): Show table of contents | Show side-by-side changes since last commit | Hide changes since last commit | Hide comments
Fold row: 3 TOC row: 4 Width row: 3 Theme row: 2
```

- Image: `work/verifier/evidence/toolbar-at-f5957b7.png`. Look: four rows of four buttons, Fold (the two chevrons) second on row 3, TOC (the list icon) first on row 4; only toolbar buttons and page background, no user name or path.

## docs/user/folding.md and docs/user/settings.md say so

- Judged at: f5957b74d.
- `git grep -n -E "(third|fourth|fifth|second) (toolbar )?row|next to it shows" HEAD -- docs/user README.md skills`:
  - `folding.md:21` "the Fold button in the third row"
  - `settings.md:12` "The Width button on the third toolbar row"
  - `settings.md:17` "The TOC button on the fourth toolbar row shows or hides"
  - `themes-and-motion.md:3` "The theme button on the second toolbar row"
- At `HEAD~1`: `folding.md:21` said "fifth row" and `settings.md:17` said "The TOC button next to it". Both are gone at the head.

## No other user guide statement contradicts these positions

- Judged at: f5957b74d (the user guide is unchanged since 85ad488ba).
- Searched `docs/user/**`, the root `*.md`, `skills/**` and `package.json` for row and position statements on Fold, TOC and the toolbar, across line breaks.
- `docs/user/toolbar.md:12-14` lists View (row 3) as Width, Fold, Zoom out, Zoom in, and Review (row 4) as Table of contents, Side-by-side, Diff, Comments: same order as drawn. `toolbar.md:3` and `docs/user/README.md:9` say four rows. Width (third) and Theme (second) match the drawing.
- Older `CHANGELOG.md` entries (lines 1317-1339) name earlier layouts: release history, not the user guide.

## Documentation only; no test or SwRS

- Judged at: f5957b74d.
- `git diff --name-only HEAD~1 HEAD` -> `docs/user/folding.md`, `docs/user/settings.md`. No source, test or requirement file, as the specification expects. `git status --short` is empty.

## Checks cited, not run here

- `before first push at 85ad488: just check: pass` (Driver's note; `work/gates/check.log`, first line `check: format passed (0.4 s)`, last line `check: passed`). It predates the rebase.
- `gh pr checks 946` at f5957b74: `visual-scope` pass; the other run jobs pending; none failed.
- No long gate pass at this head; none was run by this pass.
