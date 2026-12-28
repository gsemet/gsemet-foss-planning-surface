# Before and after (CR-712, product fixes)

Before: `src/` of the base `7f437c17c60ebf99e5430b9cfe04c77fce412e35`, tests of the head.
After: the head `071b7e3f58809168820e159d8d2f544941442c56`.
Both run on a detached worktree, in the walk bench (built page in Chromium, real host logic in memory), not in a VS Code window.

| Pair | Shows |
| --- | --- |
| `link-0-start.png` | Starting point: the keyboard is on the `b.md` link, its tooltip open (same before and after). |
| `link-after-edit-before.png` / `link-after-edit-after.png` | Another value changes in the text (`c.md` to `d.md`). Before: the focus ring and the tooltip are gone. After: both stay. |
| `scrolled-link-before.png` / `scrolled-link-after.png` | A link out of view receives the focus and the page scrolls to it. Before: the tooltip closes. After: it stays. |
| `walks-before.txt` / `walks-head.txt` | The walks. Before: FM-001 S2 (the page is loaded again, the window mark is lost), the kept link, the Escape case and the out-of-view link fail. After: 16 of 16 pass. |

The page reload has no picture: the proof is the window mark in `walks-before.txt`, and in `breaks.txt` (`fm001s2-fix-swapped`).
The Escape case fails before on the lost focus, not on a tooltip coming back.

Reproduce: `git worktree add --detach <path> 071b7e3f`; for the before, `git checkout 7f437c17 -- src` there; then
`node node_modules/typescript/bin/tsc -p .`, `node esbuild.mjs`, and, with `STUDIO_REQUIRE_CHROMIUM=1`,
`node --import ./scripts/register-myst-patches.mjs --test --test-concurrency=1 out/test/walks/frontmatter.test.js`.
The screenshots come from `capture-tail.ts`, appended to a copy of `test/walks/frontmatter.test.ts` (run with
`CAPTURE_OUT=<folder>` and `--test-name-pattern=CAPTURE`).

Look: the five images were opened; none shows a user name or a home folder.
