# CR-758 rebase
result: done, one commit fa32268e0728e362844637a6aca4bf93034598f6 on 6911c05b5 (CR-761 branch, over main 8ac1a7054); tree clean, not pushed
fast gate: `just check` not run (forbidden by the launch prompt: the Driver runs the checks, memory low)
locks: regenerated from 6911c05b5's copies, identical to the commit; only specification packages move
open: none

## Steps
- 2da4168 onto f2d560309: one conflict (CHANGELOG.md). Then `rebase --onto 6911c05b5 f2d560309` after the base moved: no conflict, same tree as the first result.

## CHANGELOG.md, `## Unreleased`
- Both sides added a first bullet. Kept both: the base's CR-759 Vega line, then the CR-758 KaTeX line.

## Lock files
- package-lock.json auto-merged at the first rebase: that merge was thrown away, the base's lock taken and `fnm exec -- npm install --package-lock-only --ignore-scripts --registry https://registry.npmjs.org/` rerun.
- After the base moved, all three were reset to 6911c05b5's and rerun: that command, the same with `--prefix .github/release-tools`, and `uv lock --upgrade-package docutils`. `git status` stayed empty.

## Package moves against 6911c05b5
- package-lock.json: katex 0.19.4 -> 0.19.8; minimatch 10.2.6 -> 11.0.33; brace-expansion 5.0.12 -> 5.1.6; @isaacs/nonrecursive-glob-match 1.1.15 added; removed: nested katex 0.16.47, its commander 8.3.0, langium's lodash-es 4.17.21; root entry: katex range only.
- .github/release-tools/package-lock.json: minimatch 10.2.6 -> 11.0.33; brace-expansion 5.0.12 -> 5.1.6; @isaacs/nonrecursive-glob-match 1.1.15 added.
- uv.lock: docutils 0.22.4 -> 0.23.2, and the manifest `overrides` line for docutils. mcp and wcmatch unmoved (overrides stay dropped).
- Vega 6.4.6 and vega-interpreter 2.3.6 stay as the base has them.

## Checked from the locks only (no `npm ci`)
- At the first rebase result (same tree): `npm ls katex lodash-es minimatch --package-lock-only --all` exit 0, only katex 0.19.8, lodash-es 4.18.1, minimatch 11.0.33; `npm ls minimatch` for the release tools exit 0, only 11.0.33.
