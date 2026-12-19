# CR-625 before and after

Before: detached worktree of `b7f196e99a2d4317231e62d0e2b5e17df6463571` (origin/main, the base). After: pushed head `4bffc555ac0fd545699f68e401d87ee1da79bded`.
Window 1128 px, Chromium (playwright-core), file:// pages written by the real `writeRequirementsViewer` of each head from the real okfreq report of that head, then a clip of the element (example: `article.req-example`; diagram: `.req-diagram`) on a full-page capture (the sticky header stays out of the clip).

| Pair | Before (b7f196e9) | After (4bffc555) | Shows |
| --- | --- | --- | --- |
| Example | `before-b7f196e9-example-1128.png` | `after-4bffc555-example-1128.png` | before: checkbox requirement, plain code, sentence "The marker could not be read from this file when the site was built." under the test; after: radio requirement, two coloured excerpts, a band and a red bar on the marker line, the file's line numbers, no sentence |
| Diagram | `before-b7f196e9-diagram-1128.png` | `after-4bffc555-diagram-1128.png` | before: boxes at uneven tops, one arrow looping round the left side; after: three rows with the labels Requirements, Code, Tests, six straight arrows |

Reproduce (at each head, in a worktree with `node_modules` and the report from `okfreq generate-report requirements --output-json out/reports/requirements/requirements-report.json`):
`node --import ./scripts/register-myst-patches.mjs -e` calling `writeRequirementsViewer(<out>, REQUIREMENTS_REPORT_PATH(EXTENSION_ROOT), EXTENSION_ROOT)` from `out/test/site/requirementsViewer/write.js`, after `tsc -p .`. The before report was generated with the after worktree's okfreq run in the before worktree (its own requirements files).

The look: each of the four images opened once; none shows a username, a home folder or a drive path (only repository-relative paths such as `src/core/render/radioGroups.ts`).
