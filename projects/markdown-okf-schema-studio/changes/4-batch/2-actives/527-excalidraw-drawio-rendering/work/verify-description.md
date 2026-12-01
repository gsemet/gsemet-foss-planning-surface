# CR-527 description pass (second, short)

Head: d5c211ce65ccb68104b84e52927bfa7227319328

Judged at d5c211ce: `git rev-parse HEAD` in the worktree and `gh pr view 561 -R gsemet/markdown-okf-schema-studio --json headRefOid` give the same SHA; base main, draft. The code was verified in `verify.md` at the same head; this pass checks the posted body only.

## The four earlier failures, re-checked

1. Internal references: `grep -n -i -E "\bCR\b|CR-|batch|round|inspector|verifier|driver|foreman|coder|chantier|work/|\bAC[0-9]|verify\.md|gaeta|Users"` on the posted body: one hit, line 80, `canvas-roundrect-polyfill` (a package name, not a round number). No CR number, batch, role name, work path, acceptance id or home folder. "Part of #557" is the GitHub issue (open, "Add native Excalidraw and draw.io diagram rendering"). Fixed.
2. Commit count: `git log --oneline origin/main..HEAD` gives 1d051819, 08518b9c, d5c211ce (three); the body says "the third proves the broken-scene source display and fixes the examples" and "revert the three commits". Fixed.
3. Impacts screenshots: four `user-attachments/assets/...` links in a table (cream/dark, drawn/broken). Each downloaded (HTTP 200) and its sha256 equals, in order, `verifier/evidence/v23-excalidraw-cream-900.png` (21d440df...), `v24-...dark` (6511e55f...), `v25-...broken-cream` (b3f5fdcf...), `v26-...broken-dark` (51f8c615...). Images not opened again (username/home folder were checked on the evidence earlier). Fixed.
4. Known gaps: the two added minors are true at the head: `test/core/render/writingSkill.test.ts:50` has `?"@startuml` (no space after `?`); `src/page/modules/diagramRuntime.ts:96` has a `// @implements_req` comment at column 0 inside the indented block. Fixed.

## Other factual claims (at d5c211ce)

- Bundle sizes, 5698 unit tests, pinned dependencies, SwRS/StRS list and markers, Changes file list, CHANGELOG and glossary: as held in the first pass (unchanged text, same head).
- CI: `gh pr checks 561`: checks, report, static, static-windows, viewer-graph, visual, visual-2 pass; the others skipping (run 46760296073, headSha d5c211ce..., success). Heavy run 46762232666 (`gh run view --json headSha,conclusion,jobs`): headSha d5c211ce65ccb68104b84e52927bfa7227319328, success; integration, stress, gallery, `acceptance (trust-security)`, static, static-windows, visual, visual-2, viewer-graph, report, checks success; toc-loop, perf-547, release-check, tag-release, release, pages skipped. The body's CI line and the Known gaps "acceptance shard was `trust-security` only" match.
- Known gaps minors: the other five (DIAG-133 note names the cream scenario only, platform patches across the awaited build, DIAG-131 method line names bundleSplit, licences file lacks transitive packages, `hrefOf` returns the request unescaped at diagramFigures.ts:257-259) hold; DIAG-133/131 and licences re-read in the first pass, the rest from the review's notes and the source above.
- "Review: approved at d5c211c": the last review approved the content committed as d5c211ce; accepted.
- `just check` and `just preflight` (static stage on Windows): recorded fact, not re-run in this pass.

## Not checked

- Behavioural statements (one shell reload on the first Excalidraw figure, CSP neutralisation wording) rest on `verify.md`, not re-run.

VERIFIED
