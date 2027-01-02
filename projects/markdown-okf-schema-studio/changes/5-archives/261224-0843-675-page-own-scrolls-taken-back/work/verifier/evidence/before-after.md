# CR-675 before and after

Before: 7d73b50fd81f29d8c802af00940552a810166f0f (origin/main, detached worktree `verify-675-base`).
After: 6cb2f6251e48afe9460bb1ae00270937e1431b5f.
No screenshots: the change is where the page rests after a scroll, not how it is drawn.

| Before | After | What it shows |
|---|---|---|
| `base-chromium.log` (0 of 3 pass) | `head-chromium-10.log` (10 runs of 10, 30 of 30) | Height change in the same frame, real page in headless Chromium: next find match, folded-section match, contents-column heading |
| `base-ownScroll.log` (4 of 20 pass) | `head-page-tests.log` (153 of 153) | Each caller of the helper and each row of the specification's section 1 table |
| `../../gates/base-findInPreview.log` (Coder's run, step failed) | `../../scratch/ci/integration-159005535046.log` (CI heavy run, step done) | The find scenario in a real VS Code window |

Reproduce, in a worktree of each SHA after `just dev` and `npm run compile` (on the base, with the head's
`test/page/ownScroll.test.ts`, `ownScrollInChromium.test.ts` and `scrollProbe.ts` copied in):

```
node scripts/node-test.mjs breakout out/test/page/ownScrollInChromium.test.js
node scripts/node-test.mjs breakout out/test/page/ownScroll.test.js
```

`highlight-alone.log`: the one test that failed in the local gate, run alone 3 times at the after SHA (8 of 8 each).
