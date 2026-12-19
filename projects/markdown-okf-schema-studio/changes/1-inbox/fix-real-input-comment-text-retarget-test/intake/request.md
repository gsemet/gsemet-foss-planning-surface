# Fix the red heavy integration test real-input/comment-text-retarget on main

Found 2026-12-19 by CR-640's Driver: the heavy run 50434753742 (workflow_dispatch at 19f3293, PR #752) is red only on `integration (2)`: `real-input/comment-text-retarget`, red twice; the other heavy jobs and the light CI are green. The CI runs of `ci.yml` on `main` show failure at every push since 2026-12-18 15:12Z (7eb5b696, 7405bdf6, c108dff8, 4d98eed4, 531ed6eb); the run before (6216f60f, 14:08Z) was green. So it is not CR-640's or the release's.

Diagnosis of the Driver (not proved by the CoS; work/diagnosis.md of CR-640): a test bug, a frame-relative target given to `page.mouse.move` in `test/integration/realInput/codeRetarget.ts:153-171`, red on every push to main since 7fa2f0ca ("feat(render): drag the start or end of a comment on text").

Wanted: a test-only fix (no source change) that makes `real-input/comment-text-retarget` green on main, proved by a heavy run (`gh workflow run ci.yml --ref <branch> -f heavy=true`) on the CR's branch; confirm the diagnosis first (is the test wrong or the product?). If the product is wrong, say so and stop at the diagnosis: do not change the behaviour here.
The PR is based on `main` and goes under CR-645 in the chain (#750 ← #751 ← #752 are rebased on it); owner's goal: a mergeable stack with release 1.18.0 by the morning of 2026-12-19. Small, fast.
