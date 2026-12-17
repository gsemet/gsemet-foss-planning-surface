# CR-623 verification

Head: 5c7ea8f3171df4879309e3d6120d828a6953c864

All claims judged at 5ead340a. My local runs used a detached worktree at that SHA (removed afterwards, junctioned node_modules removed with rmdir, `git worktree list` no longer shows it).

1. Examples run (5ead340a). `fnm exec -- node scripts/node-test.mjs unit out/test/core/render/gfmSpecExamples.test.js out/test/site/requirementsViewer/gfmEvidence.test.js` -> `tests 23, pass 23, fail 0` (the guard test, 18 example tests, 4 site tests). Per section from examples.json: tables 6 (198,199,200,201,204,205), strikethrough 3 (491,492,493), autolinks 6 (622,623,624,629,630,633), task lists 2 (279,280), tagfilter 1 (657) = 18. deviations.json lists 10 (491,493,622,623,624,630,633,279,280,657). PASS.
2. List is exact (undone, `git checkout -- test` after each, status clean):
   - removed entry 630: `x GFM 0.29 example 630 (autolinks) does not match and is not in deviations.json` (pass 18 fail 1).
   - added matching example 492 to the list: `x GFM 0.29 example 492 (strikethrough) now matches the spec: remove it from deviations.json`.
   PASS.
3. Comparison sees differences (undone):
   - element: 198 `<th>fruit</th>` -> `<td>` in expected: fails "does not match", expected `<td>fruit</td>` vs rendered `<th>fruit</th>`.
   - link target: 629 expected href `http://example.org` -> `http://example.net`: fails, shows both.
   - checked state: 279 is a listed deviation, so changing only its expected HTML still passes (as the plan anticipated); changing the checked state in the deviation's recorded structure fails: `renders another structure than deviations.json records` (recorded without `checked`, rendered with it). PASS, with the note that checked state is seen through the recorded structure for task lists (no unlisted task example exists).
4. Spec comparison. Fetched https://github.github.com/gfm/ and read examples 198,199,200,201,204,205,279,280,491,492,493,622,623,624,629,630,633,657 against examples.json: each follows the same construct and expected structure (numbers correct; 198/199/279/280/491-493/622-624/629/657 same shape), with the project's own words and addresses (e.g. 657 "is filtered" vs spec "is disallowed"; 630 contact@example.org vs foo@bar.baz). No spec prose copied; the file carries the required notice. PASS.
5. Traceability. `just requirements-lint` exit 0 (2 warnings, 0 exceptions, not in this diff: EDIT-140 title-length); `just check-markers` exit 0 (613 in-force SwRS marked). `okfreq trace --json`: `tested` of GFM-013, GFM-014, GFM-016, GFM-020 each contains test/core/render/gfmSpecExamples.test.ts; warnings, missing_ids, duplicates empty. `git diff --name-status <base>...HEAD`: no added SwRS/StRS file; the four SwRS gain only a tested_in file and a Verification note. Markers use existing scenarios only (GFM-013 S1-S4, 014 S1-S2, 016 S1, 020 S1-S2); 200,201,204,205,492,493,657 carry none. PASS.
6. Conformance note vs deviations.json. project.guidelines.md "GFM conformance note" links deviations.json and lists six bullets covering all ten entries: e-mail/mailto/xmpp (013 S3, S4), www https (013 S1), single tilde (014 S2), triple tilde (no requirement), task `<p>` (no requirement), tagfilter (no requirement). Scopes-table `gfm` row also updated. No "presumed conformant" left (also asserted by gfmEvidence.test). PASS.
7. Site. gfmEvidence tests pass (see 1). Built the viewer from the report at this SHA: gfm area page lead says "...checked against representative examples of the GFM spec, known deviations listed." and a link `https://github.com/gsemet/markdown-okf-schema-studio/blob/5ead340a.../test/core/render/gfm-spec-examples/deviations.json`; home page has no deviations.json link. Screenshot: evidence/gfm-area-page.png in the CR folder; opened it once: shows the area title, lead, the link; no username, no home path. Look: PASS. CI viewer-graph pass at head (`gh pr checks 732`, run 50027559511, headSha 5ead340a). PASS.
8. No behaviour change. `git diff --name-only chantier/batch-15/cr-624-rewrite-requirement-texts-part-4-workspa...HEAD | grep -c '^src/'` -> 0. PASS.
9. Gate. Forge at head: static, static-windows, security, viewer-graph, embed, visual-scope, checks pass; others skipping. Driver note: before first push at 5ead340: just check: pass. Local preflight failure on requirements-ids-check is a collision with the unmerged cr-634 branch, not this CR (not re-run: owed to CI/Driver). PASS.

Not judged: PR description (not given for this pass). Long gate: none run by me.
No background task started; none running.

## Head moved during the pass: 5ead340a -> 5c7ea8f3 (rebase onto main)

Every claim above was proven at 5ead340a and is carried from 5ead340: reason, the rebase changed no tree. Proof: `git diff --quiet 5ead340a HEAD` -> exit 0 (TREE-IDENTICAL); `git range-diff 5ead340a~1...5ead340a 235de97b...5c7ea8f3` shows `1: 5ead340a = 1: 5c7ea8f3`. The PR base is now `main` (origin/main 235de97b is an ancestor of HEAD).
Claim 8 re-read at the new head: `git diff --name-only origin/main...HEAD | grep -c '^src/'` -> 0 (13 files, all under requirements/ and test/).
Claim 9 at the new head: forge checks of run 50030850915 are `pending` (static, static-windows, security, viewer-graph, embed) at 5c7ea8f3; the green list is that of 5ead340a (same tree). The Driver owns the wait for the green list at 5c7ea8f3 before ready.
