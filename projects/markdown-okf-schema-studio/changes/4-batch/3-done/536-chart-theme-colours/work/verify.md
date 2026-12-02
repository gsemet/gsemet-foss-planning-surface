# CR-536 verification

Head: 566ab5b95f0f499b758ee5876926776890e00c9e

All claims below are judged at 566ab5b (`git rev-parse HEAD` in the worktree = that SHA, tree clean). Base of the
before/after: ee04d963 (the CR-533 branch tip, `git merge-base HEAD <base>` = ee04d963), in a detached worktree
(removed afterwards). Evidence in `work/verifier/evidence/`; the probe is `work/verifier/probe-mermaid.mjs`.

## Rows 1, 2, 4, 5, 6, 9, 11, 12: targeted tests at 566ab5b: PASS

Command (after `fnm exec -- npm run compile`, exit 0):
`fnm exec -- node scripts/node-test.mjs unit out/test/page/modules/vegaChart.test.js out/test/page/modules/chartTheme.test.js out/test/page/modules/mermaidTheme.test.js out/test/page/modules/mermaidPreviewEntry.test.js out/test/core/preview/themeTokens.test.js out/test/core/render/writingSkill.test.js out/test/page/chartCsp.test.js`
Output: exit 0, `ℹ tests 83 / ℹ pass 83 / ℹ fail 0 / ℹ skipped 0` (full log `evidence/unit-head-566ab5b.log`). Spec lines:
- row 1: `✔ heatmap and ramp go from the near-background colour to the accent, in light and dark`; `✔ rampLow mixes 10% of the accent into the background, and falls back when a colour cannot be read`; `✔ a Vega-Lite heatmap goes from the ramp's low end to the accent, and a spec's own range wins`; Chromium `✔ the exported heatmap legend gradient goes from the near-background colour to the accent, with a local reference`.
- row 2: `✔ the links and rules of a full Vega spec are muted, and Vega-Lite config is unchanged`.
- row 3 (unit part): `✔ a light page gives Mermaid the chart palette as its twelve scale colours, with a label colour for each`; `✔ a dark page gives Mermaid the dark palette (cScale1 is #f0a85c), and the accent token is cScale0`; `✔ a Mermaid treemap has its default labels in the foreground, its author's classDef keeps fill and colour, and no script or image is refused`.
- row 4: `✔ the label colour on each light palette colour is the best of white, foreground and background`; `✔ ... dark palette colour is the editor background`; `✔ every label reaches 4.5:1, with the fallback accents and with VS Code's default accents`.
- row 5: `✔ a Sankey takes the palette by Tableau10 index, ignoring case, in nodes, gradient stops and links`; `✔ a Sankey link is no longer multiplied, and its other styles stay`; Chromium `✔ a Mermaid Sankey is drawn in the chart palette, with no Tableau10 colour and links not multiplied, and no script or image is refused` (it asserts no violation but the style-src measuring ones).
- row 6: `✔ a change of the link colour alone draws the diagram again; the same tokens draw nothing`; `✔ Mermaid gets the treemap tints as its diagram style sheet`; `✔ the diagram style sheet sets the two treemap tints and has no !important` (row 12).
- row 9: `✔ the examples that show charts and diagrams in theme colours name no colour`; `✔ SKILL.md states the Sankey ASCII-only limit and points to the chart and diagram examples`; `✔ every example of the writing skill renders without a diagnostic or an unresolved directive`; `themeTokens`: `✔ every token the stylesheet or the Mermaid theme reads is in the token map`.
- row 11: `✔ a Sankey keeps a colour that is not Tableau10 (an author's nodeColors) and a gradient reference`; `✔ rewriteDefaultFills sets Mermaid's default fill and keeps the author's (the three styles of a drawing)`; `vegaChart`: `a spec's own range wins`; chartCsp treemap case keeps the author's section fill and label colour (below).
The three Chromium chartCsp cases are `✔`, not skipped (`skipped 0`).

## "A test that fails on the previous code" (constitution 3): PASS, reproduced

Detached worktree of ee04d963; I copied in only `test/page/chartCsp.test.ts` and `src/page/modules/chartTheme.ts` of the head (the test helper `chartCategories`; every code under test, `mermaidPreview`, `vegaChart`, no `mermaidTheme`, stays the base's), `tsc -p .` clean, then
`node scripts/node-test.mjs unit out/test/page/chartCsp.test.js` → exit 1, `ℹ tests 19 / pass 16 / fail 3`; the three failures are exactly the three new cases, for the right reasons (`evidence/chartCsp-on-base.log`):
- heatmap: `light: the first stop rgb(239, 249, 189) is the low end 230,239,248` (Vega default ramp at base);
- Sankey: `light: no #4e79a7 (Tableau10) left in the image`;
- treemap: `light: each section starts from a palette colour: rgb(179, 179, 179),rgb(184, 184, 184)` (grey sections at base).
The same file passes 19/19 at the head (it is in the 83 above).

## Rows 3 and 7: decoded drawn data, base vs head: PASS

Command (cwd = each compiled worktree): `node --import ./scripts/register-myst-patches.mjs work/verifier/probe-mermaid.mjs .`
draws a Mermaid treemap and a Sankey in the real Chromium chart page, light and dark, decodes the `data:` image the page shows, loads it as its own document and prints computed styles. Files: `evidence/mermaid-drawn-{BASE-ee04d96,HEAD-566ab5b}.json` and `.summary.txt`.

Dark theme (page background rgb(31,31,31)), treemap rect fill x opacity, composed over the page, relative luminance:

| Rect | Base ee04d96 | Head 566ab5b |
| --- | --- | --- |
| section (default) | fill rgb(0,0,0) opacity 0.6, composed 12,12,12, lum 0.0038 | fill rgb(77,170,252) (attr #4daafc) opacity 0.25, composed 43,66,86, lum 0.0505 |
| leaf (default) | rgb(0,0,0) opacity 0.3, lum 0.0079 | rgb(77,170,252) opacity 0.2, lum 0.0407 |
| leaf of 2nd branch | rgb(0,0,0) 0.3, lum 0.0079 | rgb(240,168,92) (#f0a85c) 0.2, lum 0.0465 |
| author classDef section / leaf | rgb(170,0,0) / rgb(0,170,0), kept | rgb(170,0,0) / rgb(0,170,0), kept (lum 0.0184 / 0.0338: the author's own colours) |

Base is near-black (lum under 0.008); head default rects are at 0.04 or more (no default rect under the 0.03 line). Default labels: fill rgb(204,204,204) (the page foreground) at head; contrast on the head dark section tint 6.51, on the leaf over its section 4.75 (at least 4.5); light: label rgb(59,59,59), 7.56 on the section, 5.82 on the leaf; opacities 0.25/0.2 at head against 0.6/0.3 at base. Author's section label (`Vegetables`) stays rgb(255,255,255) at head, both themes.

Sankey, dark and light (head vs base):
- dark node fills: head `#4daafc #f0a85c #6fcf97 #e57a93 #a78bda` (the dark palette) / base `#4e79a7 #f28e2c #e15759 #76b7b2 #59a14f` (Tableau10);
- light node fills: head `#005fb8 #d9822b #3f9a68 #b6455f #7a5ab8` / base Tableau10 as above;
- gradient stops at head are all palette colours (dark: `#4daafc #f0a85c #6fcf97 #f0a85c #f0a85c #e57a93 #f0a85c #a78bda`);
- links: head inline `mix-blend-mode: normal;`, shown blend `normal` x4 / base `mix-blend-mode: multiply;`, shown `multiply` x4.

## Rows 7 and 8, visual: PASS (local capture, and CI)

Local, at 566ab5b: `npm run visual:render` (exit 0), then
`uv run --no-sync --group docs python test/visual/capture.py --workers 1 --scenario diagrams/v27-chart-theme-light-900 --scenario diagrams/v28-chart-theme-dark-900 --scenario diagrams/v29-chart-theme-export-html-dark-900 --scenario diagrams/v30-chart-theme-restricted-light-900`
→ `passed:` for each of the four, `{"status": "passed", "scenario_count": 4, "screenshot_count": 4}`. (The short ids `diagrams/v27` etc. are refused: "unknown scenario ID(s)"; the full ids are the ones.) Each scenario asserts from the drawn SVG (no near-black treemap rect, no Tableau10 in the Sankey, heatmap cells between the endpoints, legend stops, muted tree links).
I opened v27 (light), v28 (dark), v29 `--export` (HTML export, dark) and v30 (Restricted Mode, light): the heatmap runs light to blue (light) and dark to blue (dark); the Vega treemap and tree take the palette; the Sankey is in palette colours and not multiplied; the Mermaid treemap is a readable blue/orange tint in both themes, labels legible; the export shows the same colours; Restricted Mode (v30) draws the Sankey and the treemap in palette colours. No username or home folder is visible in any of the four. I kept none of them (no before capture exists to pair them with; the decoded base/head data above is the proof).
Observation, outside the spec's rows: in the dark scenarios (v28, v29) the Vega tree's node labels are dark grey on the dark page and hard to read (the example's `text` mark gets no theme colour). Not in the CR's scope (text marks are untouched by the diff; I did not capture the base for it); worth a follow-up.
CI at 566ab5b: `gh pr checks 567` lists `checks, report, static, static-windows, viewer-graph, visual, visual-2` pass (acceptance, gallery, integration, stress, etc. `skipping` on the PR run); `gh pr view 567` head = 566ab5b95f0f499b758ee5876926776890e00c9e. Heavy run 46786569280: `gh run view` conclusion `success`, headSha 566ab5b9, jobs visual, visual-2, static, static-windows, viewer-graph, stress, acceptance (trust-security), integration, report, checks, gallery all `success`. (CI-only jobs: cited from the forge, not run here.)

## Row 10, requirements: PASS

`fnm exec -- just requirements-lint` (exit 0): `0 indexes would change`, `0 requirement OKF projections would change`, `okfreq update-coverage requirements --check` → `0 files would change`, `main paths: 98 StRS checked, 641 SwRS citations, all valid`, `use case diagrams: 96 StRS checked, all parse`. (W2 broken-link warnings on PALETTE-264 are pre-existing, a file this CR does not touch: `git diff --stat ee04d963 HEAD -- requirements` lists only log.md and DIAG-005, -009, -123, -128.) Log entry: `requirements/tiers/log.md` gains `### Charts and diagrams take the theme's colours (CR-536)` at the head.

## Row 13: PASS (cited)

`work/gates/preflight-566ab5b.log`: line 1 `head 566ab5b95f0f499b758ee5876926776890e00c9e`, `ci-static: passed`, last line `exit=0`; the log holds `ℹ tests 5747 / pass 5739 / fail 0`. (Visual, integration, acceptance, report and gallery stages skipped on Windows, as the spec allows; they are the CI jobs above.)
`just check-no-merge-commits origin/chantier/batch-11/cr-533-move-the-requirements-tooling-to-okf-sch` (run by me): `passed (5 commits since ..., no merge commit)`.

## Spec cross-checks: PASS

- `grep -ri "mermaid\|vega" sphinx/` → no output, exit 1.
- SKILL.md `split("\n").length` = 160.
- CHANGELOG added lines end `(CR-536 chart-theme, PR #567)`.
- `grep -n "important" src/page/modules/mermaidTheme.ts` → only comments (36, 75, 76) and the `!important` test in `rewriteDefaultFills` (80); `mermaidThemeCss` has none (also the test `the diagram style sheet sets the two treemap tints and has no !important` passes).

## Known issues named in the PR body: PASS

DIAG-005 "Known issues" (lines 134-137) holds: the Sankey author colour equal to a Tableau10 colour; more than 8 nodes repeat unevenly; the multiply rule stays in the diagram style sheet; the treemap leaf labels lose their inline style under the policy. Confirmed on the drawn data: at base and head the leaf label `Pear` (author `color:#ffffff`) draws rgb(59,59,59), so the author's label colour on a leaf does not win; the author's leaf and section fills, and the section label colour, do. The spec's row 11 and its chartCsp case cover the fill and the section label; the leaf label colour is a pre-existing limit, disclosed in the PR body.

## The PR description as posted on the forge, third pass (same head 566ab5b): PASS

First pass (body with v23-v26, 5630, screenshots "attached", stale changelog sentence): failed on those four points.
Second pass: `gh pr view 567 --repo gsemet/markdown-okf-schema-studio --json body,headRefOid,isDraft` → headRefOid 566ab5b95f0f499b758ee5876926776890e00c9e (= worktree HEAD), draft. Re-checked at that head:
- Fixed, v27-v30: body says `diagrams/v27`-`v30`; ids in `test/visual/chartThemeScenarios.ts` are v27-v30. OK.
- Fixed, changelog: body says the line "ends with its CR and pull request references"; CHANGELOG ends `(CR-536 chart-theme, PR #567)`. OK.
- Fixed, screenshots: the claim is now "screenshots are in the visual job's artifacts". `gh run download 46786561692 -n e2e-visual-attempt-1 -n e2e-visual-2-attempt-1` (to `work/scratch/artifacts-46786561692/`) holds `v27-chart-theme-light-900.png`, `v28-...dark`, `v29-...export-html-dark--export.png`, `v30-...restricted-light`. OK. (Artifact images not opened by me; the PR itself no longer carries any.)
- New before/after table, each number against `evidence/mermaid-drawn-*.summary.txt` (and the `.json`): page background rgb(31,31,31) OK; section before `rgb(0, 0, 0)` 0.6, lum 0.0038 ("0.004") OK; after `#4daafc` 0.25, lum 0.0505 ("0.05") OK; leaf before `rgb(0, 0, 0)` 0.3, lum 0.0079 ("0.008") OK; after `#4daafc` 0.2, lum 0.0407 ("0.04") OK; Sankey node fills before `#4e79a7 #f28e2c #e15759 #76b7b2 #59a14f`, after `#4daafc #f0a85c #6fcf97 #e57a93 #a78bda` OK; links `multiply` before, `normal` after OK.
- New Known gap, dark Vega tree labels: matches my observation of v28/v29 screenshots at 566ab5b. OK.
- Review box: "inspector approved at 566ab5b95f0f499b758ee5876926776890e00c9e" matches the CR notes (move fd0015c..566ab5b approved); "earlier rounds approved at 4ba47b91": STATUS.md "r3 approved at 4ba47b9177691fbf35edcde7ae28c9840b79d060" (a pre-rebase SHA, not an ancestor of HEAD; stated as earlier, accepted).
- CI box: matches `gh pr checks 567` and run 46786569280 `success` at 566ab5b9. OK. Gates: `just preflight` static stage exit 0 (`work/gates/preflight-566ab5b.log`, first line `head 566ab5b9...`, last `exit=0`). OK.
- Second pass found one failure, the unit count ("5747 pass" against 5747 tests, 5739 pass, 8 skipped). Third pass: `gh pr view 567 --repo gsemet/markdown-okf-schema-studio --json body,headRefOid` → headRefOid 566ab5b95f0f499b758ee5876926776890e00c9e (= worktree HEAD); `grep -n "unit 5"` on the body → line 80 `unit 5747 tests, 5739 pass, 8 skipped, 0 fail`, which equals `work/gates/preflight-566ab5b.log` lines 6002-6009 (`tests 5747 / pass 5739 / fail 0 / skipped 8`). OK. `diff` of the forge body with `work/pr-body.md`: only a trailing blank line differs. No `v23`, `5630` or "once the PR exists" left (grep: none).
The rest of the body matches the diff.

## Not run

- CI heavy jobs (integration, acceptance, stress) and the Linux visual baselines: cited from the forge only.
- The full `just check` / `just preflight`: cited from the gate log, not re-run (the targeted tests, requirements lint and no-merge-commits were run by me).
- No before-capture of the four visual scenarios (the base has no such scenarios); the before is the decoded base drawing above.
- The CI artifact screenshots were listed by file name, not opened.

VERIFIED
