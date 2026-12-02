# Verification of CR-528 (PR #573)

Head: 0ba88fbe7bb5a5be59c1ec26bb5efaf286f220c2

All claims judged at 09a5db202e6c7f462a3bd5b42079b7aac9a70139 (worktree clean at that head, `git status --short` empty
after every run). Base for the before side and every diff: 5fe4ab77c2d1de5df785f2edc433d55059b13171, the head of CR-535
that the PR was opened on. Note: during this verification `origin/chantier/batch-11/cr-535-...` moved to b7f40827
(CR-535 pushed its secret-scan commit). Every diff below uses the SHA 5fe4ab77, not the moving ref.
`git diff --stat 5fe4ab77 HEAD | tail -1`: `95 files changed, 2523 insertions(+), 458 deletions(-)`.

Logs of my runs: `work/verifier/check-09a5db20.log`. Screenshots: `work/verifier/evidence/`.

## Claims

### AC16 `just check` (with check-limits, check-markers, requirements-lint, unit, contracts, security tests) - PROVED
- Command: `just check > work/verifier/check-09a5db20.log; echo exit $?` at 09a5db20.
- Output (last line `exit 0`): unit `ℹ tests 5859 / ℹ pass 5852 / ℹ fail 0 / ℹ skipped 7`; contracts `tests 116, pass 116`;
  `0` lines starting with `✖` in the log; requirements-lint and use-case diagrams ended `97 StRS checked, all parse (Mermaid 12.2.0)`.

### AC16 `just preflight`, heavy CI - PARTLY PROVED, rest UNVERIFIED
- Gate log (the Foreman's, first line `HEAD 09a5db202e6c7f462a3bd5b42079b7aac9a70139`), `work/gates/preflight-09a5db20-2.log`:
  `ci-static` passed in the first log (`preflight-09a5db20.log`: `ci-static: passed`); the second log's only failure is
  `security-scan: FAILED for commit 09a5db20... (blocking findings 214, failures 0)`. I counted the findings' paths:
  `205 vendor/drawio/stencils.min.js, 4 vendor/drawio/viewer-static.min.js, 4 vendor/drawio/SOURCE.json, 1 test/page/pngPixels.ts`.
  `git diff --name-only 5fe4ab77 HEAD | grep -cE "vendor/|pngPixels"` prints `0`: none of those files is touched by this CR; they
  are CR-535's content (red on its own PR #570), and the red is not the CR's.
- PR #573 CI at the head (`gh run view 46813560136 --json headSha` = `09a5db202e6c7f462a3bd5b42079b7aac9a70139`, conclusion failure):
  `static pass, static-windows pass, visual pass, visual-2 pass, viewer-graph pass, report pass, security fail, checks fail`
  (`checks` is the aggregate of `security`). Integration, acceptance, stress: `skipping` on a pull request.
- UNVERIFIED: integration and acceptance (real VS Code, `heavy=true` not run: not started by me), and a green `security`
  job (red only on CR-535's content). Not the Verifier's to start a heavy run; the `heavy` flag stays for the Driver.

### AC7 plantUmlBases removed from the normalizer; AC11 hand-written checks gone from webview.ts - PROVED
- `git grep -n plantUmlBases -- src/core/render/mystNormalize.ts; echo rc=$?` prints nothing, `rc=1`.
- `git grep -n -e injectMermaidRenderer -e "myst-mermaid-figure" -e "myst-plantuml-figure" -e "myst-vega-figure" -- src/session/webview.ts; echo rc=$?`
  prints nothing, `rc=1`.

### AC1, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, AC11, AC12 behaviour tests - PROVED
- Command: `node --import ./scripts/register-myst-patches.mjs --test out/test/core/render/diagramKindsShipped.test.js
  out/test/core/render/diagramKindsNested.test.js out/test/core/render/diagramFileLimits.test.js out/test/core/render/diagramFileJar.test.js
  out/test/core/render/diagramKinds.test.js out/test/core/render/diagramFiles.test.js out/test/core/render/plantUmlFile.test.js
  out/test/core/preview/diagramSourcePanelStyles.test.js out/test/page/diagramFileErrors.test.js out/test/page/diagramFileExport.test.js
  out/test/page/diagramFileClick.test.js out/test/page/mermaidTextLimit.test.js out/test/page/chartCsp.test.js
  out/test/page/modules/{diagramRuntime,plantumlDiagram,mermaidPreviewEntry,chartError}.test.js
  out/test/session/diagReq.{plantuml,webview}.requirements.test.js out/test/core/render/writingSkill.test.js`
- Output: `ℹ tests 174 / ℹ pass 174 / ℹ fail 0 / ℹ skipped 0`.
- Tests of the whole run in check-09a5db20.log that name the ACs (all `✔`): 4 extensions x forms (`a diagram image link that is alone in its
  paragraph is drawn, its text is the alternative`, `...inside a sentence... stay as they are`), `a file larger than 5 MiB is refused; a file of
  exactly 5 MiB is read`, `a .mmd file over Mermaid's 50,000 characters, under 5 MiB, reaches the page whole, as a fence of the same text does`,
  `a .puml file over 1 MiB ... gives each engine its limit message`, `the JAR picture of a .puml file takes the directive's alternative and width`
  and `...no alternative says "PlantUML diagram"`, `:label: wins over its alias :name: with a warning`, `a .puml image link alone, with no directive,
  writes the base of its includes and reports it in plantUmlBases`, `a PlantUML file reached by a directive or an image link makes its path the base
  of its includes, and the base is allowed`, `each engine script is asked for by a figure of its kind, whatever its form; the two chart kinds share one
  script`, `a file directive and an image link of each kind in {versionadded} / {deprecated} / a one-block raw details say the file could not be read`,
  `... in a raw details of several blocks are read and drawn`, `only the broken chart shows its Chart source section, closed ... the HTML export shows
  only the Chart source section of the broken chart`, `a file created after a failed render is drawn by the next render, a changed file shows its new
  text`, `the Mermaid, PlantUML and chart diagrams of a file follow the link on a reading click and edit their block on a plain click`.
- AC4 (source panel display, sizing): the sister-rule stylesheet test (`diagramSourcePanelStyles`, `chartError`: `the source panel of a file diagram shows too`)
  passes in the run above; the computed `display` is shown by the real-Chromium scenarios below.

### AC12 test diff: no assertion removed or weakened beyond the listed exceptions - PROVED
- Command: `git diff -U0 5fe4ab77..HEAD -- test | grep -E '^-[^-]'` and `git diff -U2` of every file with a removed line.
- Every removed line is one of: (a) an exact-markup assertion that gains `myst-diagram-figure` / `myst-diagram` /
  `data-diagram-kind` / `myst-diagram-error` (`chartRendering`, `diagReq.jar`, `writingSkill` FAMILIES, `diagReq.chart/plantuml/webview` fixtures,
  `renderFixtures.ts`), (b) the `chartKindOf` directive assertion, now `"vega-lite"` instead of `undefined` (listed in the PR body),
  (c) the `diagramKinds.test.ts` takeover test, which now saves the parser's pristine list and keeps the same "no figure without the takeover"
  assertion (listed), (d) the `resolvePlantUmlFile` test of `diagramFiles.test.ts`, replaced by the shared read (listed), (e) `rawCopy`, scenario count
  lock 542 to 546, `e2eGroups.ts` scope text, `capture_support.py` regexes, `diagramFileClick` helper made parametric (default arguments keep the old
  calls). The DIAG-068 S2 caption test only gains an assertion (`captions.length, 1`), the chart `details` open state is a new assertion
  (`hasAttribute("open"), false`) in `chartError.test.ts`. DIAG-068 S4/S5, DIAG-053 and DIAG-122/129 tests: no removed line in their files.

### AC13 requirements - PROVED
- `uv run --no-sync --group requirements okfreq validate --check-links --project-root .`: `rc=0` (only the W2 warnings of
  `PALETTE-217` and `PALETTE-264`, files this CR does not touch).
- `just requirements-update`: `0 indexes updated` / `0 requirement OKF projections updated`; `git status --short` and `git diff --stat` empty after it.
- `just requirements-lint` ran inside `just check` (log above): passed.
- `git diff 5fe4ab77 -- requirements/tiers/strs/diagrams/StRS-MDOKFSTUDIO-DIAG-001.md requirements/tiers/strs/diagrams/StRS-MDOKFSTUDIO-DIAG-006.md | wc -c` prints `0`.

### AC14 writing skill - PROVED
- `wc -l skills/writing-for-markdown-okf-schema-studio/SKILL.md` prints `159` (limit 160); `writingSkill.test.js` is in the 174 passing tests above
  (its FAMILIES now hold a Mermaid file directive, a chart file directive and a PlantUML image link).

### AC15 contract A1 to A10 - PROVED
- The Coder's report `work/coder/r1.md`, "A1 to A10", says `holds` for each, with one stated difference (A2: the steps live in `diagramKindSteps.ts`).
- Check against the sister's code at the base (a detached worktree of 5fe4ab77, since removed): `src/core/render/diagramKinds.ts` has the descriptor
  type with `ownPageModule: boolean`, `script: { bundle, attribute, type }`, and `export const MYSTMD_DIAGRAM_DIRECTIVES: readonly string[] = []`
  (the list this CR fills with `mermaid`); `src/page/modules/diagramRuntime.ts` has `export function sizeDrawnDiagram(diagram, drawn)` (line 34) and the
  `"unavailable"` state only for a kind with no drawer (lines 101, 140). That is the interface the claims rely on.

### AC8 / visible flow, real Chromium, cream and dark - PROVED for the new scenarios
- Command: `npm run visual:render` (exit 0) then `uv run --no-sync --group docs python test/visual/capture.py --group diagrams --workers 2`
  at 09a5db20 (Windows, Playwright Chromium, no username or home folder in the images, I opened all four).
- Output: `passed: diagrams/v35-diagram-files-cream-900`, `v36-diagram-files-dark-900`, `v37-diagram-file-errors-cream-900`,
  `v38-diagram-file-errors-dark-900` (they assert the drawn pictures, the numbered caption, the 60% width and alt of the Mermaid picture, the chart
  `aria-label`, the three `Mermaid / PlantUML / Chart file not found: ...` boxes with the shared error colour, and the computed display of each source
  panel). 34 of the 38 scenarios of the group passed (`passed:` and `failed:` lines of the run), including every draw.io, Excalidraw, chart-theme, Mermaid and built-in PlantUML scenario.
- Screenshots (evidence/): `v35-diagram-files-cream-900.png`, `v36-diagram-files-dark-900.png` (a Mermaid directive on a file with caption "Figure 1",
  a PlantUML image link, a chart directive with caption, a chart image link, three refused files, one broken chart fence with its source panel),
  `v37-diagram-file-errors-cream-900.png`, `v38-diagram-file-errors-dark-900.png` (a broken `.mmd`, `.puml` and `.vl.json` file next to the same three
  as fences: the same reason layout, the source panels shown and closed). The JSON next to each image holds the checks.
- Four scenarios of the group failed on my Windows machine: `v04-plantuml-success-light`, `v05-plantuml-success-dark` (`install PlantUML for success
  coverage`: no JAR here) and `v15-plantuml-include-light`, `v16-plantuml-include-dark` (the page shows `PlantUML file not found:
  plantuml/styles/common.puml`). I ran the same three scenarios in a detached worktree of the base 5fe4ab77: the same three failed there with the
  same messages. They are red on the base on this machine, not this CR's. On Linux CI at the head, `visual` and `visual-2` passed (all scenarios).
  The `!include` flow of a `.puml` link is covered by `diagReq.plantuml.requirements.test.ts` (`the include of a .puml image link is served from the base
  the render reported for the link`, in the 174 tests above).
- Gap: the visual fixtures show a Mermaid directive but no Mermaid image link, and no PlantUML directive drawn (only the link) and no fence of
  each kind in the same document; these forms are covered by the render tables (4 extensions x 4 cases) listed above, not by a screenshot.
  The page tests and render tests, not the screenshots, prove alt, `sizeDrawnDiagram` and the JAR `img`, as the investigation's section 7 says.

## Not proved / UNVERIFIED
- Integration and acceptance jobs in real VS Code (skipped on a PR).
- A green `security` job at this head (red only for CR-535's vendored files and `pngPixels.ts`, fixed by CR-535's b7f40827; this branch must be
  rebased onto it for `security` to go green).
- `just preflight` end to end on Windows (it stops at `security-scan` on CR-535's content; `ci-static` passed, and `just check` passes here).

## Round 5 at 41d24a5cbd1afac8dc119895899d6a5699bc8381 (the claims above, judged at 09a5db20, are carried from 09a5db2 for the code: see the diff below)

### One line changed since 7616b4f - PROVED at 41d24a5
- `git rev-parse HEAD` -> `41d24a5cbd1afac8dc119895899d6a5699bc8381`.
- `git diff --stat 7616b4f..41d24a5`: `CHANGELOG.md | 2 +-` (1 insertion, 1 deletion); the diff is `(CR-528 diagram-align, PR #568, issue #557)` ->
  `(CR-528 diagram-align, PR #573, issue #557)`; `grep -n "PR #568\|PR #573" CHANGELOG.md` -> only `11:  (CR-528 diagram-align, PR #573, issue #557)`.
  So the behaviour claims (directive, image link, shared options, one error layout) are carried from 09a5db2/7616b4f: only a changelog line changed.

## Round 6 at 0ba88fbe7bb5a5be59c1ec26bb5efaf286f220c2 (earlier claims carried: see each)

Note: the two "FAILED" claims of the run at 41d24a5 (head not containing origin/main; PR head moved) are superseded by this section.

### Branch, head, history - PROVED at 0ba88fbe
- `git rev-parse HEAD` and `git rev-parse origin/chantier/batch-11/cr-528-one-model-for-mermaid-plantuml-and-vega-` both print `0ba88fbe7bb5a5be59c1ec26bb5efaf286f220c2`; `git status --short` empty.
- `gh pr view 573 --json headRefOid,baseRefName` -> `{"baseRefName":"main","headRefOid":"0ba88fbe7bb5a5be59c1ec26bb5efaf286f220c2"}`.
- `git merge-base --is-ancestor origin/main HEAD && echo ancestor-ok` -> `ancestor-ok`.
- `git rev-list --merges origin/main..HEAD` -> empty. `git log --oneline origin/main..HEAD` -> exactly
  `0ba88fbe docs: name the pull request in the changelog line` and `078b7ab0 feat(render): show Mermaid, PlantUML and chart files like any diagram`.
- `git diff 41d24a5 0ba88fbe | wc -c` -> `0` (same tree as the head judged before the rebase).

### Changelog line - PROVED at 0ba88fbe
- `sed -n 11p CHANGELOG.md` -> `  (CR-528 diagram-align, PR #573, issue #557)`; `grep -n "PR #568" CHANGELOG.md` -> no output.
  `git show --stat 0ba88fbe` -> `CHANGELOG.md | 2 +-` only.

### CI at 0ba88fbe - PROVED
- `gh pr checks 573`: checks pass, report pass, security pass, static pass, static-windows pass, viewer-graph pass, visual pass, visual-2 pass
  (integration, acceptance, stress skipping on a PR run; gallery, pages, release, tag-release skipping).
- `gh run view 46826733738 --json headSha,conclusion,jobs`: `headSha 0ba88fbe7bb5a5be59c1ec26bb5efaf286f220c2`, `conclusion success`; jobs success:
  visual, viewer-graph, static-windows, visual-2, security, integration, stress, static, acceptance (trust-security), report, checks, gallery;
  skipped: toc-loop, perf-547, release-check, tag-release, release, pages.

### Gate preflight at 0ba88fbe - PROVED
- `work/gates/preflight-0ba88fbe.log`: first line `just preflight at 0ba88fbe7bb5a5be59c1ec26bb5efaf286f220c2`; last lines `security-scan: passed for commit 0ba88fbe... (blocking findings 0, failures 0)`,
  `ci-security: passed`, `preflight: visual, viewer-graph, integration, acceptance, report and gallery stages skipped on Windows; CI runs them`, `exit 0`.
  The skipped stages are covered by the green CI jobs above.

### Behaviour claims (directive, image link, shared options for Mermaid, PlantUML, Vega; one error layout; the `uml` caption) - carried from 09a5db2: same code
- `git cat-file -t 7616b4f6` -> `commit`; `git diff --stat 7616b4f6 0ba88fbe -- src test` -> empty (no src or test line differs);
  the only change since 7616b4f6 is `CHANGELOG.md` line 11. The code and tests are those proved at 09a5db2 (174 targeted tests pass, `just check` exit 0,
  real-Chromium scenarios v35 to v38, sections above) and again by `work/gates/check-41d24a5c.log` (same tree, exit 0). The visual and heavy jobs
  above ran that same code on Linux and in real VS Code at 0ba88fbe. I did not rerun `just check`: no doubt about the carry.

### PR description - PROVED at 0ba88fbe (re-checked after the body was applied)
- `gh pr view 573 --json headRefOid,isDraft,updatedAt` -> `headRefOid 0ba88fbe7bb5a5be59c1ec26bb5efaf286f220c2`, `isDraft true`, `updatedAt 2026-12-02T07:36:47Z`.
- `gh pr view 573 --json body --jq .body` diffed with `work/pr-body.md`: only a trailing blank line differs.
- Test plan: `- [x] Changelog: one user-facing line under ## Unreleased` (checked); `- [x] Local gates: just preflight ... passes at 0ba88fbe`;
  `- [x] CI green at 0ba88fbe: static, static-windows, security, visual, visual-2, viewer-graph, report, checks ... heavy run (... run 46826733738) green: integration, acceptance, stress`
  (all matching the log and runs proved above). The remaining `7616b4f` mentions say the review of the code was at 7616b4f carried from 09a5db2, which is true.
- `## Known gaps` now holds only the two gaps still true: no screenshot of a Mermaid image link or a PlantUML directive, and four older visual scenarios failing on Windows without a PlantUML JAR
  (both proved in the 09a5db2 sections above). `grep -n "PR #568"` on the body prints nothing; no "heavy CI has not run" line.

## Verdict
Every code, history, CI, gate and description claim holds at 0ba88fbe.

VERIFIED
