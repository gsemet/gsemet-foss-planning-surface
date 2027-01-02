# CR-692: before and after

Before: `83f57f8fe298db765050e7d49d326e81dbb22570` (base). After: `ae49ff1ce9419deb9342c338cce8dfaf773abbeb` (head).
The change is not visible to the writer, so there is no screenshot: the pairs are counts and page positions.
Reproduce with a detached worktree of the base and one of the head, both compiled (`tsc -p .`, `npm run bundle:web-host`).

| Pair | Files | What it shows | How to reproduce |
| --- | --- | --- | --- |
| Counted tests | `counted-red-base-83f57f8.log`, `counted-green-head-ae49ff1.log` | Three tests fail on the base (counts grow with the runs) and pass on the head | Copy the head's `test/page/runtimeBlankLinesContainers.test.ts` to the base, compile, `node --test --test-reporter=spec --test-name-pattern "page scans\|front matter lookups" out/test/page/runtimeBlankLinesContainers.test.js` in each |
| Specification table | `counts-base-83f57f8-head-ae49ff1.txt` | Page scans per placement and per content render, 5 and 50 runs, seven rows | `node ../count-scans.js <head root> <base root>` |
| Positions, embedded Studio | `positions-base-83f57f8-vs-head-ae49ff1.txt` | 491 steps each; blank-line blocks in the same places | `node ../probe-positions.js <build root> <root with node_modules> <out.json>` for each, then compare the trees |
| Positions, built page | `positions-built-page-base-83f57f8-vs-head-ae49ff1.txt` | Open editor detached by a patch, then delta patches: no difference | `node --import ./scripts/register-myst-patches.mjs <probe-detached.js or probe-patches.js> <build root> <root with node_modules> <out.json>`, from the head root |
