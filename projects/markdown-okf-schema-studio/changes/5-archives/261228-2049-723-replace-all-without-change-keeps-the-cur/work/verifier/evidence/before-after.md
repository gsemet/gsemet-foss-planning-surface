# Before and after: Replace all that changes nothing

- Before: base `68d0e1045010882f313f5ce72fad5379985dcfa8` (`origin/main`).
- After: head `4a0406b66b98317f2b1cbb25eaa05bb3b0a031da`.
- Embedded Studio (web host bundle) in a headless Chromium, the same probe on both sides.

| Before | After | Shows |
| --- | --- | --- |
| `before-short-1-before-replace-all.png` | `after-short-1-before-replace-all.png` | Three matches, "2 of 3" |
| `before-short-2-after-replace-all.png` | `after-short-2-after-replace-all.png` | Replace all by "zebra": before stays "2 of 3"; after is "1 of 3", first match painted |
| `before-folded-1-before-replace-all.png` | `after-folded-1-before-replace-all.png` | First match in a folded section, "2 of 3" |
| `before-folded-2-after-replace-all.png` | `after-folded-2-after-replace-all.png` | After is "1 of 3", the section still folded |

Text logs: `probe-base.txt` (before), `probe-head.txt` (after), with scroll position, note, painted match
and number of text changes at each step; also `$&` with the regex option and a move before the answer.

## Reproduce

From the worktree root, after `npm run compile`:

1. After: `npm run bundle`, `npm run bundle:web-host`, then `node <work>/verifier/probe.cjs . after <folder>`.
2. Before: copy `out/src` and `out/test` to `out/verify-base/out/`, extract the base into `out/verify-base/`
   (`git archive origin/main -- . ':(exclude)docs' ':(exclude)test' ':(exclude)requirements'`), link the
   worktree's `node_modules` there, build the same two bundles in it, then
   `node <work>/verifier/probe.cjs out/verify-base before <folder>`. Remove the link first, then the folder.
