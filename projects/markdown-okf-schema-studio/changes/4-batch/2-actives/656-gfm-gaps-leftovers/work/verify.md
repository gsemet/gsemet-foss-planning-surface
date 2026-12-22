# Verify CR-656 (normal pass)

Result: VERIFIED. Evidence 1 to 7 of the specification hold; no failed or UNVERIFIED claim of mine.
Head: e2a55caf951f5d653b3b9b0975b3511ec716b17e
open: none
Wording: 1 (see end). Known gap carried from the PR: macOS Cmd+E is simulation-only (stated, accepted by spec).

## 1. Button (judged at e2a55ca)
- `npm run compile` (tsc) ok; `node scripts/node-test.mjs verify <6 targeted test files>` at the head: 111 tests, 0 fail. Includes "the strikethrough button turns single tildes glued to the text into pairs, so the text is struck" (rows `5~1|0~20`, `5~[10]~20`, `5[~10~]20`, `a~|b~c`, `1~2~3|~4`, `~x|~y`, `a~[x]~ b`, block and cell scope, each rendered to one del) and "... a second press removes the pairs it made" (`say ~fo|o~ now` -> `say fo|o now`, `5~~1|0~~20` -> `51|020`).
- Before: detached worktree at the head with `inlineEditActions.ts` from e4516b2a, compiled: toggleStrikethrough.test.js gives 3 pass, 1 fail (the new glued-tilde test). Worktree removed after.
## 2. Renderer rows
- strikethrough.test.ts (both paths) rows `~x~y`, `a~x~ b`, `x~y~` literal, `~x~ b` struck; cellInlineMarkdown and rawCopyTildes tests pass (same run, 0 fail).
## 3. disallowedHtml
- Run above: "removed container written in a sentence or cut by a blank line ... the limit" (eight containers, nine tags) and "SVG picture cut by a blank line" pass. PREVIEW-012 S7 diff has the limit row, the svg blank-line row, and the old "not tested" note replaced.
## 4. Ctrl+E
- Scenario `table-cell-inline-code` in blockKeys.ts, run.ts, realInputNames.ts (102), captureRegistry.ts (group table-editing).
- Local Windows: `STUDIO_REAL_INPUT_SCENARIO=table-cell-inline-code npm run test:integration -- --trusted-only` exit 0, log line `passed: real-input/table-cell-inline-code (2821 ms)` (log in scratch/ve.log).
- Forge: heavy run 51013709293, headSha e2a55caf..., conclusion success; integration (1)(2)(3), acceptance, perf, stress (1)(2) success; log line `passed: real-input/table-cell-inline-code (2617 ms)` in integration (2).
## 5. CFM page
- Diff: the address row holds `ana@163.com` and `x@1password.com`; table keeps three rows; `git diff --stat origin/main...HEAD -- test/core/render/cfm-spec-examples` empty (0.1.json unchanged); cfmSpecExamples passes in the run above.
## 6. Requirements
- `just requirements-lint` passes (use case diagrams step reached, exit ok). Log entry under 2026-12-21 exists. EDIT-129 S4 rows, GFM-014 S3 rows and criteria, PREVIEW-012 S7, TABLE-012 note match spec section 6 (read from the diff).
## 7. Changelog, CI, PR
- CHANGELOG line names PR #764. Head contains origin/main (merge-base check). `gh pr checks 764`: every non-skipped check pass (skips are the heavy jobs, covered by run 51013709293 at the same head). release-tests and test/site browser tests not run locally (known; CI static/static-windows green).
- PR body read from the forge: renders; matches the diff; unchecked boxes (Review, Verified, CI green) are not claimed. Local-gates line says the Windows scenario passes: proven above.
- Wording: Test plan: "Changelog: one `fix:` line under `## Unreleased` (its PR number is added once the PR exists)" -> "Changelog: one `fix:` line under `## Unreleased`, naming PR #764"
