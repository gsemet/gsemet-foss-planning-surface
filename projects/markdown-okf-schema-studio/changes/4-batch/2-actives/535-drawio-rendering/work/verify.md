# Verification of CR-535: draw.io diagrams drawn natively in the preview

Head: 43a29b4dd0af68f0233374d7144d564173917298

Judged at 43a29b4 (the pushed head of PR #570, draft). Before side: 7140d14f (CR-527's branch, the PR's base).
Worktree: `<worktree>` (`batch-11-CR-535`). Evidence folder: `work/verifier/evidence/` (logs and 8 screenshots, personal
paths scrubbed to `<worktree>` and `<home>`). Every claim below was judged at 43a29b4 unless it says otherwise.

Command that gave the head: `git rev-parse HEAD` in the worktree printed `43a29b4dd0af68f0233374d7144d564173917298`.
`gh pr view 570 --json headRefOid,isDraft,state` printed `headRefOid 43a29b4dd0af68f0233374d7144d564173917298, isDraft true, state OPEN`.
Unit and page tests below ran on the compiled `out/` of the worktree at that head (the project's runner:
`node --import ./scripts/register-myst-patches.mjs --test out/test/<file>.test.js`).

## AC0: step 0 first, vendored bytes equal upstream's (43a29b4)

- The step 0 test is in the PR: `test/page/drawioCsp.test.ts` (402 lines, added by f8d8cf32). The round 1 report
  `work/r1.md` records its first green run, the measured facts and the route of check 8 (route A).
- Fresh clone of the pushed head into an empty folder (a node_modules junction only, for the later build test), then:

```text
$ git rev-parse HEAD
43a29b4dd0af68f0233374d7144d564173917298
$ sha256sum vendor/drawio/*.js
c9beaba2221993dcb398802078b7d44222edaa2cfa09b9b1541aa2c846ee948c *vendor/drawio/stencils.min.js
b17e28a0ba1c598698123eadd2cfeecfd961c1f2678a6ade6f5ddff5f055d5f9 *vendor/drawio/viewer-static.min.js
$ cat vendor/drawio/SOURCE.json     (tag v32.7.10, commit 7afea0175e310a1d0ac2dad8ccc3b4ada0b01b38)
  viewer-static.min.js  5320668 bytes  sha256 b17e28a0ba1c598698123eadd2cfeecfd961c1f2678a6ade6f5ddff5f055d5f9
  stencils.min.js       3914246 bytes  sha256 c9beaba2221993dcb398802078b7d44222edaa2cfa09b9b1541aa2c846ee948c
  LICENSE                 11356 bytes  sha256 43070e2d4e532684de521b885f385d0841030efa2b1a20bafb76133a5e1379c1
$ git check-attr text diff linguist-vendored -- vendor/drawio/viewer-static.min.js
vendor/drawio/viewer-static.min.js: text: unset
vendor/drawio/viewer-static.min.js: diff: unset
vendor/drawio/viewer-static.min.js: linguist-vendored: set
```

- The same three files downloaded again from upstream at tag v32.7.10 (raw files), `sha256sum`:

```text
43070e2d4e532684de521b885f385d0841030efa2b1a20bafb76133a5e1379c1 *LICENSE
c9beaba2221993dcb398802078b7d44222edaa2cfa09b9b1541aa2c846ee948c *stencils.min.js
b17e28a0ba1c598698123eadd2cfeecfd961c1f2678a6ade6f5ddff5f055d5f9 *viewer-static.min.js
```

The three sums equal the clone's and `SOURCE.json`'s. `.gitattributes:134` is `vendor/** -text -diff linguist-vendored`,
`.vscodeignore:19` is `vendor/**`. PASS.

## AC1 to AC3: the kind, the image link, `:page:` (43a29b4)

`node --import ./scripts/register-myst-patches.mjs --test out/test/core/render/drawioForms.test.js`:

```text
✔ a drawio fence is a figure with the common markup, its XML as text and an XML source panel
✔ a {drawio} directive takes its diagram from its body or from a file, and the file is a dependency
✔ an image link to a .drawio file alone in its paragraph is drawn, with the link text as its alternative
✔ an image link to a .drawio file inside a sentence stays a link and warns, once per link
✔ .drawio.svg and .drawio.png are plain images, exactly as without the kind, and .dio stays a plain link
✔ a {figure} and an {image} of a draw.io file are one figure each, with the shared options of the base
✔ the :page: option of a {drawio} directive is kept as written, by name or by number, next to the shared options
✔ an empty :page: of a {drawio} directive warns and is ignored, in the body form and the option form
✔ a {figure} and an {image} take no :page: (the first page shows) and an unknown option of {drawio} warns
✔ a file that is missing, refused or an empty directive give the draw.io texts
ℹ tests 10  ℹ pass 10  ℹ fail 0
```

`diagramKinds.test.js`: 9 tests, 9 pass (registry, class stem, per-kind attributes kept by the sanitizer,
`MYSTMD_DIAGRAM_DIRECTIVES` follows the shipped kinds). `diagramFigures.test.js`: 29 tests, 29 pass, among them
"a kind's own option with no `values`, written with no value, warns and is dropped" (the new test) and "the plain image
suffixes of a kind render exactly as they do without the kind" (base output compared). The page side of AC3 (name,
number, name before number, unknown page listing the pages, different page is a different cache key, first page for a
fence and a link) is `test/page/drawioPage.test.ts`, run in AC7. PASS.

## AC4: refusals and redraw with the label draw.io (43a29b4)

`drawioForms.test.js` last case "a file that is missing, refused or an empty directive give the draw.io texts" passes
(output above). The redraw on a theme switch and a return to the first theme is the `drawioPage` case in AC6/AC7. PASS.

## AC5: step 0 checks 1 to 4 under the real CSP, final bundle (43a29b4)

Log `work/verifier/evidence/run-drawioCsp.log` (`node ... --test out/test/page/drawioCsp.test.js`):

```text
drawio step 0 facts: bundle 9241861 bytes, script load 122 ms, three pages drawn in 129 ms, window names added: 924
✔ step 0: the draw.io viewer draws the fixtures under the page's policy, requests nothing and runs nothing
✔ step 0: the names the bundle adds to the window overwrite none the page runtime or another bundle defined
✔ step 0: a page that is not there, a file that is not draw.io and an empty page are errors with their reason
✔ step 0: the adaptive colours of a drawing show in pixels, dark and light (route A, color-scheme on the SVG)
ℹ tests 4  ℹ pass 4  ℹ fail 0
```

The test file asserts no policy violation, no worker or WebAssembly, no eval, no fetch or XHR, nothing added to the
document, only own-page requests, a refused-timer control (the detector can fail), the stencil shapes drawn and a
hostile fixture inert. The sibling Excalidraw and Vega page tests still pass with the shared `chartPage.ts`
(`run-excalidrawCsp.log`: 2 of 2; `run-chartCsp.log`: 16 of 16). PASS.

## AC6: theme (43a29b4)

Same log: `drawio step 0 theme route A facts: auto: dark look 388 light / 6038 dark of 6527; simple: dark look 388 light /
6038 dark of 6527; none: margin 8.0`. The test "the adaptive colours of a drawing show in pixels, dark and light" passes;
the `none` panel `rect` is `#ffffff`, equals the viewBox, margin 8 (the `getSvg` border); a light preview keeps the
light look with no panel. `run-drawioPage.log`: "the drawing follows the page's theme and a return to the first theme
shows the first picture again" and "a background the file declares is not drawn: the picture is transparent in every
theme" pass (15 of 15). The visual scenarios v27 to v30 (AC15) show it. PASS.

## AC7: errors and unavailable (43a29b4)

`run-drawioPage.log` (`out/test/page/drawioPage.test.js`): 15 tests, 15 pass, no timer. One case each for text that is
not XML, XML that is not closed, an end tag that closes nothing, XML of another root, an mxfile with no page, a page
that does not exist, a page number out of range, a compressed page that cannot be read, a page with no cell, and "when
the drawer script is missing, empty or not served, the figure is unavailable with its source shown". Each error case
checks `div.myst-diagram-error` and the source panel beside a figure that is drawn. Also "a page stored compressed
(deflate and base64) is drawn like a plain one" and "a bare mxGraphModel is drawn as one page". PASS.

## AC8: the script loads only with a draw.io figure (43a29b4)

`node ... --test out/test/session/drawioScript.test.js`:

```text
✔ a page holding a draw.io fence, directive or image link loads the draw.io script once, as a classic deferred script
✔ a page without a drawing loads no draw.io script, even when it speaks of one
✔ an Excalidraw figure loads no draw.io script, and a draw.io figure no Excalidraw one
ℹ tests 3  ℹ pass 3  ℹ fail 0
```

`out/test/page/modules/drawioStructure.test.js`: 3 of 3 pass. PASS.

## AC9: the HTML export (43a29b4)

`run-drawioExport.log`:

```text
✔ the HTML export keeps a drawn draw.io figure as its picture, in the page's look, and a failed one with its source (light page)
✔ the HTML export keeps a drawn draw.io figure as its picture, in the page's look, and a failed one with its source (dark page)
ℹ tests 2  ℹ pass 2  ℹ fail 0
```

The test file asserts a data: SVG with no reference outside the file, `color-scheme: dark` on the root from a dark
preview and not from a light one, and the `theme-none.drawio` panel `rect` with `fill="#ffffff"` covering the viewBox
from a dark preview only. PASS.

## AC10: a click on a file drawing (43a29b4)

`run-drawioClick.log`:

```text
✔ reading mode: a click on a draw.io drawing of a file follows its link, one of the document reveals its lines
✔ edit mode: Ctrl+click on a draw.io drawing of a file follows its link and opens no editor
✔ edit mode: a plain click on a draw.io drawing of a file edits its block and opens nothing
✔ edit mode: a plain click on a draw.io drawing written in the document edits its block
ℹ tests 4  ℹ pass 4  ℹ fail 0
```

NOT SHOWN (said as asked): the spec's "real-window scenario of the `diagrams` group" in a real VS Code window. None
exists in the PR; the heavy run's acceptance and integration jobs ran at the head (AC16) but hold no draw.io click
scenario. The click behaviour is proved on the simulated host only. This does not change the verdict (the base spec's
click tests, the part the spec says "gain a draw.io case", pass).

## AC11: the bundle (43a29b4)

```text
$ ls -l out/bundle/drawioPreview.js out/bundle/drawio/LICENSE out/bundle/plantumlPreview.js
9241861 out/bundle/drawioPreview.js
  15103 out/bundle/drawio/LICENSE
3442567 out/bundle/plantumlPreview.js
```

`node ... --test out/test/build/bundleSplit.test.js out/test/build/drawioBundle.test.js out/test/page/modules/drawioStructure.test.js`:

```text
✔ the page runtime holds nothing of the draw.io viewer: the viewer is a script loaded on a page with a draw.io figure
✔ vendor/drawio/ holds the files SOURCE.json records, and the bundle holds the two scripts verbatim in their order
✔ a vendored file that differs from SOURCE.json stops the build, whichever file and whatever the change
✔ the build reads the vendored files from the repository, not from the working directory
✔ the common page bundle holds nothing of the viewer: it loads only on a page with a draw.io figure
ℹ tests 12  ℹ pass 12  ℹ fail 0
```

By hand, with the real build script, one byte appended to `vendor/drawio/stencils.min.js` (the file restored after;
`sha256sum` printed `c9beaba2...ee948c *vendor/drawio/stencils.min.js` again) (`evidence/build-vendor-check.log`):

```text
$ node esbuild.mjs
exit=1
Error: vendor/drawio/stencils.min.js does not match SOURCE.json (expected 3914246 bytes, sha256 c9beaba2221993dcb398802078b7d44222edaa2cfa09b9b1541aa2c846ee948c; found 3914247 bytes, sha256 8c94c7b1c7c1402e9eecefc06002a2bfc5ece83ea04d657631c7898272895583). The vendored files are never edited: restore them, or run `just update-drawio TAG`.
```

Other working directory: `readDrawioVendor` called with cwd = the user temp folder read the three files
(`read ok, cwd=<home>\AppData\Local\Temp, files=viewer-static.min.js,stencils.min.js,LICENSE`). A whole `node esbuild.mjs`
from another cwd fails on `src/extension.ts`, which is the same on the base (`esbuild.mjs` resolves `src/` from the cwd;
not a draw.io path); the test "the build reads the vendored files from the repository, not from the working directory"
covers the draw.io part. `test/security/builtPackage.test.ts` lists `drawioPreview.js` and `drawio/LICENSE` in
`LOADED_BUNDLES` and checks the licence names draw.io, DOMPurify, pako, spin.js, regenerator-runtime, rough.js, Apache
2.0, MIT and zlib and ends with the vendored LICENSE; `security/builtPackage` 1 of 1 pass (`evidence/unit-run.log`).
The size is written in the PR body ("9,241,861 bytes (limit 10 MB)"), equal to the file above. VSIX growth, measured by
me: `drawioPreview.js` 4,180,666 bytes deflated (zip deflate level 9), plus 5,587 for the LICENSE (the PR body says
"to be measured": see the description section). PASS.

## AC12: no regression (43a29b4)

- The whole unit suite at the head, in the Driver's gate: `work/gates/preflight-43a29b4d.log` line 6011 to 6016:
  `ℹ tests 5760  ℹ pass 5752  ℹ fail 0  ℹ skipped 8`; the log's last line of the static stage is `ci-static: passed`.
  The 8 skipped (`grep -c` of the skip mark on that log prints 8): 4 hang-watchdog tests ("which Windows lacks" ps),
  3 process-group tests ("process groups are POSIX only") and 1 requirements-report map test ("no requirements report
  here"); none is a draw.io test.
- `git diff --stat 7140d14f..HEAD -- test/`: 29 files, 1710 insertions, 8 deletions. The deleted lines, each listed with
  its replacement (`git diff -U0 7140d14f..HEAD -- test/`): in `writingSkill.test.ts` the fence regexp gained `|drawio`;
  in `chartPage.ts` the runtime type gained `| "drawio"`, a doc comment gained "and draw.io", `if (runtime === "excalidraw")`
  became `=== "excalidraw" || runtime === "drawio"` and the write picks the drawio drawer; in `slashSyntaxCoverage.test.ts`
  the expected fence list gained `"drawio"`; in `test/shared/e2eGroups.ts` the group scope text gained the draw.io
  wording; in `test/site/e2eGroups.test.ts` the count message of scenarios gained the draw.io count (534 to 538 with the
  four new scenarios). No assertion is removed or weakened: every deletion is an extension of the same line.
- The Excalidraw, Vega and Mermaid page tests that share `chartPage.ts` pass at the head: `run-excalidrawCsp.log` 2 of 2,
  `run-chartCsp.log` 16 of 16.
PASS.

## AC13: requirements (43a29b4)

`evidence/requirements.log` (head line `43a29b4dd0af68f0233374d7144d564173917298`):

```text
## just requirements-lint        -> 0 indexes would change; 0 requirement OKF projections would change; 0 files would change;
                                    main paths: 99 StRS checked, 648 SwRS citations, all valid;
                                    use case diagrams: 97 StRS checked, all parse (Mermaid 12.2.0); exit=0
## just requirements-update      -> 0 indexes updated; 0 requirement OKF projections updated; exit=0
## git status after update       -> (empty: no diff after it)
## okfreq validate --check-links --project-root .   -> exit=0
```

(The W2 "Broken cross-link" warnings on the palette-slash SwRS files print on the base too and are not from this CR.)
`git diff --name-status 7140d14f..HEAD -- requirements`: adds StRS DIAG-018 and SwRS DIAG-138 to DIAG-142; modifies
DIAG-128, 129, 133, 134, 135, 136, 137, the two indexes and `tiers/log.md`; 16 files, 575 insertions, 17 deletions. No
file under an approved StRS changed: the only StRS file touched is the new DIAG-018, and the status of the new records is
`proposed` (as the PR body says). PASS.

## AC14: the writing skill (43a29b4)

`wc -l skills/writing-for-markdown-okf-schema-studio/SKILL.md` printed `159` (limit 160).
`out/test/core/render/writingSkill.test.js` 5 of 5 pass (`evidence/unit-run.log`), with draw.io rows "draw.io" (fence) and
"draw.io directive with options" checked against the rendered HTML. PASS.

## AC15: visual proof, before and after (43a29b4 and 7140d14f)

Scenarios `diagrams/v27` to `v30` (`test/visual/drawioScenarios.ts`, fixtures `102-drawio.md`, `103-drawio-broken.md`,
`drawio/{pages,theme-none,broken}.drawio`), captured with `npm run visual:render` and `test/visual/capture.py`, 900 px
pane. All eight images were opened and checked: none shows a username or the home folder. In `work/verifier/evidence/`:

| Scenario | Before (7140d14f, a detached worktree, scenarios without assertions) | After (43a29b4) |
| --- | --- | --- |
| v27 cream, five drawings | `before-v27-drawio-cream-900.png`: five plain code blocks | `after-v27-drawio-cream-900.png`: five drawn pictures |
| v28 dark, five drawings | `before-v28-drawio-dark-900.png`: code blocks | `after-v28-drawio-dark-900.png`: light strokes on the dark page, the `none` file on a white panel |
| v29 cream, two errors | `before-v29-drawio-broken-cream-900.png`: code blocks | `after-v29-drawio-broken-cream-900.png`: two errors with reasons, source panels shown |
| v30 dark, two errors | `before-v30-drawio-broken-dark-900.png`: code blocks | `after-v30-drawio-broken-dark-900.png`: same in the dark theme |

The after captures passed their content assertions (five pictures, the caption, Start/Begin/Router per page, shapes
drawn, float right at 40 %, dark marker on the default-colour pictures only, white panel for `none`, "Its pages:
Overview, Flow, Network.", the source panel `display: block`). The before capture of v27 printed one generic
"forced cream blockBackground" failure on the base (plain code blocks): expected on a page that does not draw the kind;
the screenshot was still produced. The CI `visual` and `visual-2` jobs at the head pass (AC16). PASS.

## AC16: gates (43a29b4)

- `just preflight` (static stage on Windows), log `work/gates/preflight-43a29b4d.log`: its first lines name the head;
  `check-no-merge-commits: passed (6 commits since origin/main, no merge commit)`, `check-boundaries: passed (435
  modules)`, `check-limits: passed (1467 files, 0 on the size baseline)`, `check-settings: passed (21 settings)`, unit
  `tests 5760, pass 5752, fail 0, skipped 8`, `ci-static: passed`; the last lines say the visual, viewer-graph,
  integration, acceptance, report and gallery stages are skipped on Windows (CI runs them), `real 9m52.655s`.
  `work/gates/check-f8d8cf32.log` is the `just check` at f8d8cf32 (before the two-line round 3 commit); the preflight
  at 43a29b4 contains the same `check` steps.
- `gh pr checks 570` (at the head, run 46799071692), run by me:

```text
static pass 5m32s; static-windows pass 12m32s; visual pass 7m50s; visual-2 pass 7m18s; viewer-graph pass 2m14s;
report pass 54s; checks pass 2s; integration, acceptance, stress, gallery, perf-547, toc-loop, release-check, pages,
release, tag-release: skipping (the PR path runs the simulated jobs only)
```

- Heavy run: `gh run view 46799080438 --json conclusion,headSha,status,event` printed
  `{"conclusion":"success","event":"workflow_dispatch","headSha":"43a29b4dd0af68f0233374d7144d564173917298","status":"completed"}`.
- Security scan: the spec's CR-529 scan exclusions are deliberately not in this PR (the brief says not to fail on them);
  I did not run a separate `just security-scan`; the `security/builtPackage` test (AC11) and the static jobs above are what I ran or read.
PASS (with that said).

## The PR description (read from the forge, at the head, `updatedAt 2026-12-02T02:58:20Z`)

Checked against `verifier-description` and the template: it renders (sections Summary, Deliverables, Changes, Impacts,
Blast radius, Test plan, Owner decisions, Autonomous decisions, Known gaps, Tools that read `vendor/`, Proposed closing
comment, Internal references); a Mermaid diagram and a worked directive show the result; `Fixes #557` names an open
issue ("Add native Excalidraw and draw.io diagram rendering"); role names appear only under Internal references. The
numbers it states match my evidence: bundle 9,241,861 bytes, `plantumlPreview.js` 3.44 MB (3,442,567), 921 to 924 added
window names (r1: 921, my run: 924), load 76 to 124 ms (my run: 122 ms), drawing 101 to 162 ms (my run: 129 ms), 388 light
against 6038 dark pixels, margin 8 px, `docs/user/drawio.md`, `just update-drawio TAG` and
`scripts/update-drawio-viewer.mjs` exist, `vendor/**` is in `.vscodeignore` and `.gitattributes`.

Follow-ups for the Driver before ready (none is a false claim, and none changes the verdict; each is honest as written):

1. Impacts still holds the template placeholder "_Screenshots ...: to be added by the verification step._": name the
   eight screenshots of `work/verifier/evidence/` (or the heavy run's artefacts).
2. "VSIX growth | _to be measured_" and Known gaps "The VSIX size is not measured yet": my measurement is above (about
   4.19 MB: 4,180,666 bytes for `drawioPreview.js` deflated plus 5,587 for the LICENSE).
3. Test plan: the "Local gates" line says `just preflight`: _pending_ and its boxes are unchecked; the preflight passed at
   43a29b4 (log above) and CI is green.
4. The proposed closing comment says `PR #<n>`: it is #570.
5. The Changelog box says the PR number is added once the PR is opened: it is open (#570).

## Not shown

- A real VS Code window click scenario for a draw.io drawing (AC10), see AC10.
- The CR-529 scan exclusions: out of this PR by decision.
- A separate `just security-scan` run: I did not run it (see AC16).

VERIFIED
