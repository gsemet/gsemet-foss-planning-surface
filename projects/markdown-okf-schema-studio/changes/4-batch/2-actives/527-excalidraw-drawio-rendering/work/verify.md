# CR-527 verification

Head: d5c211ce65ccb68104b84e52927bfa7227319328

Worktree `markdown-okf-schema-studio.worktrees/batch-11-CR-527`, branch `chantier/batch-11/cr-527-a-common-diagram-renderer-and-excalidraw`,
base `origin/main` = merge-base `0e7bcf5f`. Every claim below was judged at d5c211ce (full SHA above); `git status --short` was empty
after every command (no file touched in the worktree). Logs are in `verifier/evidence/` (named per claim). Windows host, no Java.

Build used for all runs: `just compile` (tsc, exit 0) then `fnm exec -- npm.cmd run bundle`:
`out/bundle/excalidrawPreview.js` 1,653,346 bytes (PR body says 1,653,346).

## Claims

AC1. fence / `{excalidraw}` body / `{excalidraw} file` give the figure markup. d5c211ce.
Command: `node scripts/node-test.mjs ac out/test/core/render/{excalidrawForms,diagramFigures,diagramFiles,diagramKinds}.test.js ...` (exit 0, log `evidence/ac-targeted.log`).
Output: pass, e.g. "an excalidraw fence is a figure with the common markup, its scene as text and a JSON source panel", "an {excalidraw} directive takes its scene from its body or from a file, and the file is a dependency", "a drawing written in an admonition or in a raw details block is drawn, and its file there says it could not be read", "a diagram directive with a body is drawn in a version admonition and in a raw details block".
Real renderer probe (`renderPreviewDocument` through `renderWithKinds` with the shipped `diagramKinds()`, log `evidence/render-sample.html.txt`):
fence gives `<figure class="myst-diagram-figure myst-excalidraw-figure" data-line="3" data-end-line="5"><div class="myst-diagram myst-excalidraw-diagram" data-diagram-kind="excalidraw" aria-label="Excalidraw diagram">{scene}</div><details class="myst-diagram-source myst-excalidraw-source">` with no `data-render-state`.
PASS.

AC2. image link alone is drawn, inside a sentence stays a link with a diagnostic, `.excalidraw.svg` plain, `{figure}` / `{image}`. d5c211ce.
Probe output: `![Link alt](a.excalidraw)` gives `<figure class="myst-diagram-figure myst-excalidraw-figure"><a class="myst-diagram-file" href="a.excalidraw"><div ... data-diagram-alt="Link alt" data-diagram-file="a.excalidraw">`;
`Inside a sentence ![inline](a.excalidraw) stays a link.` gives `<p>... <a href="a.excalidraw">inline</a> ...</p>` and the diagnostic "An Excalidraw image link is drawn only when it is alone in its paragraph.";
`![plain](a.excalidraw.svg)` gives `<p><img src="a.excalidraw.svg" alt="plain"></p>`.
Tests (ac-targeted.log): "an image link to a .excalidraw file alone in its paragraph is drawn...", "...inside a sentence stays a link and warns once...", ".excalidraw.svg and .excalidraw.png are plain images, exactly as they render without the kind", "a {figure} of an Excalidraw file is one figure with its number, caption, identifier, alignment and width", "an {image} of an Excalidraw file gives its figure its identifier and alignment, without a number" all pass.
PASS.

AC3. options. d5c211ce.
Probe: `{excalidraw} a.excalidraw` with `:alt: A flow :width: 40% :align: right :caption: The flow :label: fig-flow` gives `<figure id="fig-flow" class="myst-diagram-figure myst-excalidraw-figure align-right">` with `data-diagram-alt="A flow" data-okf-width="40%"`, `<figcaption><p><span class="caption-number">Figure 1</span>The flow</p>`; `{numref}\`fig-flow\`` resolves to `<a href="#fig-flow">Figure 1</a>`.
Tests (ac-targeted.log): "the shared options of an {excalidraw} directive reach its figure: alt, width, align, caption, label and name", "an option the {excalidraw} directive does not have warns and is ignored, and :label: wins over :name:", page tests "a floated Excalidraw figure takes its :width: and the picture fills it", runtime "a drawn diagram takes its width: on the figure when it floats, on the picture otherwise", "an inline svg in a floating figure takes the width on the figure, as a drawn picture does" all pass.
PASS.

AC4. refusals, redraw, Restricted Mode. d5c211ce.
Probe: `{excalidraw} ../outside.excalidraw` (absent) gives `<div class="myst-diagram-file-error myst-excalidraw-file-error"><p class="myst-diagram-file-message">Excalidraw file not found: ../outside.excalidraw.</p>`.
Tests: "a file that is missing or refused, an absolute path and an empty directive give the Excalidraw texts", "a file larger than 5 MiB is refused; a file of exactly 5 MiB is read", "in Restricted Mode only the document's folder is read", "a diagram file that is a symbolic link out of the folders is refused", "the include budget spent before or by the read of a diagram file leaves the text, with one budget warning", "an Excalidraw file created after a failed render is drawn by the next render, and a changed file shows its new text" pass; the PlantUML DIAG-068 tests are in the full unit run, 0 failures (AC13).
PASS.

AC5. CSP, nothing fetched, no Worker / WebAssembly. d5c211ce.
Command: `node scripts/node-test.mjs ac out/test/page/excalidrawCsp.test.js ...` (Chromium, built bundle, real CSP).
Output: "✔ an Excalidraw fence and file are drawn under the page's policy with nothing fetched and no worker or WebAssembly"; the test asserts the policy has no `unsafe-eval|unsafe-inline|wasm-unsafe-eval`, `workers === 0`, `wasm === 0`, no request but the page's own document and scripts, and a control that the page really refuses a Worker and eval.
PASS.

AC6. bundled font applies inside the data: SVG. d5c211ce.
Output: "✔ the bundled fonts apply inside the data: SVG image: the same scene without its font rules looks different".
Visual: `evidence/v23-excalidraw-cream-900.png` shows "Write, then review" in the handwritten Excalifont and "Merge" in the monospaced Cascadia face, both drawn.
PASS.

AC7. theme. d5c211ce.
Output: "✔ a drawing follows the page's theme, is transparent, and a return to the first theme shows the first picture again"; runtime "a theme change draws a drawing again with the new theme, and nothing else does".
Visual capture: `uv run --no-sync --group docs python test/visual/capture.py --scenario diagrams/v23-excalidraw-cream-900 --scenario diagrams/v24-excalidraw-dark-900 --scenario diagrams/v25-excalidraw-broken-cream-900 --scenario diagrams/v26-excalidraw-broken-dark-900` gives `passed:` x4, `{"status": "passed", "scenario_count": 4, "screenshot_count": 4}` (`evidence/visual-capture.log`). I opened the four images: cream shows dark strokes on a light blue fill, dark shows the inverted drawing (light strokes, deep blue fill) on the dark page, both with a transparent background, fonts and caption "A drawing with its caption"; no username or home folder in any of them (page content and toolbar only).
PASS.

AC8. errors, `unavailable` from events, broken scene visual. d5c211ce.
Output: "a scene that cannot be drawn leaves its figure in the error state with the reason and the source shown, beside one that is drawn", "a scene the engine throws on is an error figure, and the figures after it are still drawn", "when the drawer script is missing, empty or not served, the figure is unavailable with its source shown", runtime "with no drawer, the failure of the kind's script says the renderer is not available, and a late drawer draws", "the end of the page load without a drawer says the renderer is not available", "an Excalidraw file that cannot be drawn shows its error, and its source panel is shown after the link of the file" pass. `grep setTimeout|waitForTimeout` in the page/runtime tests: none in the unavailable or error cases (only click tests wait, and the CSP control).
Visual: `v25-excalidraw-broken-cream-900.png` and `v26-excalidraw-broken-dark-900.png` (both opened, both `passed:`) show "Unable to render Excalidraw diagram. Its source remains available below.", a "Show the error" disclosure, a "Diagram source" disclosure and the following text, in cream and dark.
PASS.

AC9. script loads only with an Excalidraw figure. d5c211ce.
Output: "a page holding an Excalidraw fence, directive or image link loads the Excalidraw script once, as a classic deferred script", "a page without a drawing loads no Excalidraw script, even when it speaks of one", "two kinds that share a bundle give one script element on a page holding both" pass.
PASS.

AC10. HTML export. d5c211ce.
Output: "the HTML export keeps a drawn Excalidraw figure as its picture and a failed one with its source (light page)" and "(dark page)" pass.
PASS.

AC11. click on a file drawing. d5c211ce.
Page tests pass: "reading mode: a click on an Excalidraw drawing of a file follows its link, one of the document reveals its lines", "edit mode: Ctrl+click ... follows its link and opens no editor", "edit mode: a plain click ... edits its block and opens nothing", "edit mode: a plain click on an Excalidraw drawing written in the document edits its block", `diagramFileClick.test.js` x3.
The real-VS-Code-window scenario is out of my scope (Driver judges heavy CI run 46762232666, `gh run view` at the time of this note: status in_progress at head d5c211ce): UNVERIFIED here, not counted in the verdict.
PASS for the page tests; real-window part UNVERIFIED (out of scope).

AC12. bundle. d5c211ce.
Command: `ls out/bundle/excalidraw/LICENSE` gives the file (11179 bytes); "✔ the Excalidraw drawer is one classic script within its size budget without Mermaid, locales or the font subsetter" (`bundleSplit.test.js`); `node -e` deflate of `excalidrawPreview.js`: 1653346 bytes, 743477 bytes deflated (PR body: about 0.75 MB compressed, consistent). PR body states the size.
PASS.

AC13. no regression, no assertion removed or weakened. d5c211ce.
Command: `fnm exec -- node scripts/node-test.mjs unit "out/test/{build,core,host,host-memory,host-vscode,node-services,page,session,site}/**/*.test.js"`:
`ℹ tests 5698 ℹ pass 5691 ℹ fail 0 ℹ skipped 7` (`evidence/unit-full.log`; the skips shown carry their own reasons, "the hang watchdog reads the process list with ps, which Windows lacks" and "process groups are POSIX only"; none is a test of this CR: every Excalidraw test ran, see the lists above).
Command: `git diff origin/main..HEAD -- test/ | grep -E '^-[^-]'`, read hunk by hunk: removed lines are only (a) `writingSkill.test.ts` regex widened with `|excalidraw`, (b) `chartPage.ts` esbuild import widened and `runtime` type widened, (c) `runtimeHarness.ts` selectors widened with `.myst-diagram`, (d) `slashSyntaxCoverage.test.ts` `deepEqual` list gains `"excalidraw"`, (e) e2eGroups scope text and scenario count 530 to 534 (4 new scenarios), (f) `capture_support.py` selector gains `:not(.myst-diagram-figure)`. No `assert` removed or loosened.
PASS.

AC14. registry is the only list; fake-kind tests. d5c211ce.
`grep -rli excalidraw src` lists only `diagramKinds.ts` and the page modules `excalidraw*.ts`.
Tests (ac-targeted.log): "the shipped registry is the one list and a test registers its own kinds for a while", "a kind's cosmetic fields reach the host markup: stem, summary, refusal class", "a per-kind step's attributes are merged onto the diagram element and the sanitizer keeps those with a rule", "withoutMystDirectives removes a directive by its name or by an alias, and nothing else", "a kind whose directive mystmd defines too reads it in the main parse, an included file and a nested parse", "MYSTMD_DIAGRAM_DIRECTIVES follows the directives of the shipped kinds", "a module kind's script waits for its condition and is a module for both of its markers", "a kind with its own page module is left alone: no queue, no state, no unavailable, no error", "the kind's options reach draw and change the cache key; a same key draws once", "two kinds that share a bundle must agree on its attribute, type and condition" pass.
PASS.

AC15. requirements. d5c211ce.
`just requirements-lint` exit 0: "1241 requirements, 0 errors, 26 warnings" (the warnings are broken-link notes in older BLOCK/GFM/PALETTE SwRS, none in a DIAG file: `grep -c DIAG evidence/okfreq-validate.log` = 0), "main paths: 98 StRS checked, 641 SwRS citations, all valid", "use case diagrams: 96 StRS checked".
`uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .` exit 0, same counts.
`just requirements-update` exit 0, "0 indexes updated, 0 requirement OKF projections updated", `git status --short | wc -l` = 0 afterwards (no diff).
`git diff --stat origin/main..HEAD -- requirements | grep DIAG-00[16]` empty: StRS DIAG-001 and DIAG-006 untouched.
PASS.

AC16. writing skill. d5c211ce.
`wc -l skills/writing-for-markdown-okf-schema-studio/SKILL.md` = 159 (limit 160). `writingSkill.test.js`: "every example of the writing skill renders without a diagnostic or an unresolved directive", "the examples of the writing skill cover every syntax family it lists, each rendered as its own element" pass; the `examples.md` fence example is a non-empty rectangle and text scene and "the fence example of the writing skill and of the user guide really draws" passes.
PASS.

AC17. gates. d5c211ce.
`just check` exit 0 (`evidence/just-check.log`): check-boundaries "passed (430 modules)", check-limits "passed (1443 files, 0 on the size baseline)", 5698 unit tests 0 fail, security 116 tests, requirements lint.
`just check-no-merge-commits`: "passed (3 commits since origin/main, no merge commit)". `just --unstable --fmt --check`, `just audit` ("found 0 vulnerabilities"), `just sphinx-check`, `just requirements-report` all exit 0 (ci-static's parts, logs `evidence/ci-static-*.log`).
CI at the head: `gh run view 46760296073` headSha d5c211ce65ccb68104b84e52927bfa7227319328, conclusion success; `gh pr checks 561`: checks, report, static, static-windows, viewer-graph, visual, visual-2 pass; integration, acceptance, stress and others skipping (heavy jobs).
Heavy CI run 46762232666 at the head: in_progress when checked; judged by the Driver: UNVERIFIED here, out of scope.
No `chantier gate` was run: the brief's gates list says none in chantier.yaml / project rules; the checks above were run directly. `just preflight` itself not re-run: its static stage is ci-static whose parts are cited above; its other stages are skipped on Windows.
PASS for what is mine; heavy CI UNVERIFIED (Driver).

PR description. `gh pr view 561` at head d5c211ce65ccb68104b84e52927bfa7227319328 (draft, open): the size 1,653,346 bytes, the test count 5698, the three forms, "Part of #557", the SwRS list DIAG-130..137 and the declared Known gaps all match what I ran. "Before/after screenshots follow from the verification": the four screenshots are in `verifier/evidence/`.
PASS.

## Not covered, stated

- Real VS Code window scenario of AC11 and heavy CI (AC17): not run by me, Driver's.
- The four Windows-without-Java PlantUML visual scenarios and the full 534-scenario visual campaign: not run by me (CI `visual` and `visual-2` pass at the head); I ran only the four Excalidraw scenarios.
- The Minors the PR lists as Known gaps (DIAG-133 note does not name the dark twin, platform patches across await build, DIAG-131 method line, licences transitive packages, `hrefOf` escaping) are declared and non-blocking by the specification's acceptance table.

VERIFIED
