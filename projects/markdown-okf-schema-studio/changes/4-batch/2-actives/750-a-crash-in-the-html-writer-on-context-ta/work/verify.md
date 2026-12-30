# CR-750 verification

Result: VERIFIED
Head: 3fe8b9afa886428d0a5259515571e8b1ef0374d3
open:
- C6 (pull request CI): UNVERIFIED for the CI half only: the checks were still pending; the Driver reads them.

## Claims

Judged head for every claim: 3fe8b9afa886428d0a5259515571e8b1ef0374d3, on `origin/main` 9108e58b3 (`git ls-remote origin` shows the same two commits). Tests ran on the `out/` compiled at 21:19:45, after the head commit (21:19:27), with no file of `src/` or `test/*.ts` changed since.

C1: VERIFIED. The context tag tests pass at the head and fail with the limit and the "context tag depth" pass both removed. The statement is MYST-005 S11 (the specification still says S8).

- Head: `node --import ./scripts/register-myst-patches.mjs --test-reporter=spec out/test/core/render/contextTagDepth.test.js`: exit 0, tests 6, pass 6, fail 0; "context tag document A renders without an error" and "context tag document A2 renders without an error" pass.
- Removed: the same command with `--import file:///<work>/verifier/mutate.mjs?m=context` (both removed at load time, no file written; it prints "mutated in memory" for `mystContextTags.js` and `mystRenderer.js`): exit 1, tests 6, pass 3, fail 3. A and A2 fail with "RangeError: Maximum call stack size exceeded", in the HTML writer's handlers. The third failure is the older test of the same limit.
- The test inputs are those of the private folder under the same names (compared by reading).

C2: VERIFIED. The wikilink tests pass at the head, fail without the early return and fail on `ea11446b2`; the wikilinks are still links.

- Head: `node --import ./scripts/register-myst-patches.mjs --test-reporter=spec out/test/core/render/mystFeatures.test.js`: exit 0, tests 49, pass 49; "wikilink document B renders without an error" and "B2" pass, and each asserts the `wiki:` link of its own document.
- Without the early return (`verifier/mutate.mjs?m=wiki`, the form `expandWikiLinks` had at `ea11446b2`): exit 1, pass 47, fail 2: B and B2 only, "TypeError: Cannot read properties of undefined (reading 'length')", from `fastMystToHtml.js`.
- On the sources of `ea11446b2` (`verifier/at-ea11446b2.mjs` loads each `src/` module from that commit, in memory), `--test-name-pattern="wikilink document"`: exit 1, tests 2, pass 0, fail 2, the same error.
- The early return on the base comes from `fe8faaf1a`, in no release tag; its `## Unreleased` line of `CHANGELOG.md` covers it, so this change adds no line.

C3: VERIFIED. No assertion changed, and the render and security tests passed at this head.

- `git diff --numstat origin/main...HEAD`: 52 lines added, 0 removed, in `requirements/tiers/log.md`, the MYST-005 and PREVIEW-004 files, `contextTagDepth.test.ts` and `mystFeatures.test.ts`; nothing under `src/` or `test/security/`.
- Before first push at 3fe8b9afa: `just check`: pass (`work/gates/just-check.log`: "unit passed", "security passed", "check: passed"). The whole folders were not run again by me.

C4: VERIFIED.

- `just requirements-lint`: not run again; it passed inside the same `just check` at 3fe8b9afa (`work/gates/just-check.log`: "requirements-lint passed").
- `just requirements-update` (run by me, as the change adds what it covers): exit 0, "0 indexes updated", "0 requirement OKF projections updated"; then `git status --porcelain` is empty.

C5: VERIFIED. No published file holds an input, a size or a way to trigger.

- Read: `intake/request.md`, `summary.json`, `work/coder/r1.md` and `r2.md`, `work/commit-msg.txt`, both inspector results, `work/pr-body.md`, the specification and answers; the posted title and body of PR 911 (no review comment, no issue comment); the added requirement rows, log entry and test names. Names only.
- A search of the CR folder (without `work/scratch`, `work/verifier`, `work/gates`) for the inputs' parts and sizes finds none; the same for the inputs' parts in `work/gates/`.
- `work/scratch/` holds diffs with the test source, and my raw logs; `changes/.gitignore` keeps it out of the repository.

C6: UNVERIFIED (CI half). `just check` passed on the rebased head; CI had not finished.

- Before first push at 3fe8b9afa: `just check`: pass (`work/gates/just-check.log`).
- `gh pr checks 911 --repo gsemet/markdown-okf-schema-studio` at 21:53: embed, security, static, static-unit, static-windows, static-windows-unit, viewer-graph and visual-scope pending; the real VS Code jobs skipped. `just preflight` was not run.

## Notes (not part of the verdict)

- The PR body says "one more row in an existing context tag scenario"; the diff adds a new scenario, MYST-005 S11. The description is not judged in this pass.
- The worktree is clean at the head; no background task was started.
