# Local just check ends on Windows, and no push for a single line

Split on 2026-12-23 from `normal-cr-in-40-minutes-to-green-ci` by the owner's answer to cycle-40-Q1 (A, two CRs). Measures: `evidence/measures.md` of that CR.

- On the owner's Windows machine a whole local `just check` never ends. Two causes, both reproduced: the scoop `node` shim breaks 10 tests of `release-tests`, and `cfmSpec.browser.test.js` never exits when the web host bundle is not built.
- Night of 2026-12-22 (Foreman): three local gates stayed stuck at `just unit`, the first for 171 minutes, with their Chromium children, and kept the machine at 100 %.
- Eight times in batch-16 a push and a whole CI run served one line only: the pull request number in the changelog, or a blank line in `requirements/tiers/log.md` after a restack.
- Owner's decision (cycle-40-Q3, A): the repaired `just check` once before the push, and the green pull request CI at the same commit counts as `just preflight`. He agrees to the change of section 4 of the constitution.
