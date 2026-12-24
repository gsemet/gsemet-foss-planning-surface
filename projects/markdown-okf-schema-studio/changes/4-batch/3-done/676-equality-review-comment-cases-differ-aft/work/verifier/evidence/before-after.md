# CR-676: before and after

Before: base `2ad92058611a341eb5c810e127b5763cb5f01bc6`, a detached worktree (removed at the end), with the two test files of the head copied in.
After: head `11fe5be6a81bcaedbd7ea126f61e9a3a1c5dc7ae`.
No screenshot: the change is not visible (the bars that differed are below the view).

| Shows | Before | After | How to reproduce |
| --- | --- | --- | --- |
| Page test file | `base-page-test.log` (5 pass, 1 fail) | `head-page-test.log` (6 pass) | `node --import ./scripts/register-myst-patches.mjs --test out/test/page/editHandlesNearViewportInChromium.test.js` |
| Studio cases of review-comments.md | `base-studio-review-comments.log` (9 cases fail at "after undo") | CI job `equality (4)` of run 51599807316 (9 pass) | same runner, `--test-name-pattern="an edited Studio is the loaded Studio: docs/user/review-comments"`, `out/test/host-web/editEqualityInChromium.test.js` |
| Wheel scroll, then key `e` | `base-probe.log`, first toggle lines | `head-probe.log`, first toggle lines | `../../scratch/verifier-probe.cjs <tree>` |
| Off with the toolbar button, scroll, on again | `base-probe2.log` | `head-probe2.log` | `../../scratch/verifier-probe2.cjs <tree>` |

The "off, scroll, on again" lines of the two `*-probe.log` files are not an off and on cycle: the key `e` does not leave edit mode, so edit mode stayed on during that scroll. They show the accepted limit (a scroll with edit mode on measures nothing inside the zone). The real cycle is in the `*-probe2.log` files.
