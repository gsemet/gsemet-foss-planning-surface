# CR-596 verification

Head: c9d7510a71502f82d66b1ee82470c9d4094fa20e

PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/686 (draft, base main, head c9d7510a, state OPEN: `gh pr view 686`, `evidence/pr-686.json`).
Judged SHA of every claim below: c9d7510a71502f82d66b1ee82470c9d4094fa20e unless stated. Worktree clean at that head (`git status --short`: empty). Base: origin/main = a6f4e9fe (merge base of the head; one commit on top).
Commands ran in the CR worktree after `npm run compile`, `npm run bundle`, `npm run bundle:web-host` (logs in `verifier/evidence/`). No background task or probe server was started by me (the Chromium tests start and stop their own local `node:http` server inside the test process); nothing to stop.

## Claim 1 (Evidence 1): the unit tests of the web host, the mode gate and the protocol pass

Command: `node scripts/node-test.mjs unit "out/test/host-web/*.test.js" out/test/session/modeGate.test.js out/test/session/studioBoot.test.js out/test/session/checkboxRefusal.test.js out/test/page/{studioMode,hostDialogs,hostHandBack,readonlyControls}.test.js out/test/core/protocol/studioMessages.test.js out/test/build/{hostWebBoundary,visualScope,checkMarkers}.test.js`
Output (evidence/unit-new.log): `ℹ tests 177 / pass 177 / fail 0 / cancelled 0 / skipped 0`.
Covered by name in that log: store undo/redo and one step per `applyEdits`, redo dropped after a new edit, history cleared by `setText`; files adapter never asking a path outside the root or a `.comments.json`; `find` and one `list` of the document's folder; `localStorage` working, throwing, full and missing; `createStudio` entry loading nothing; `dispose` emitting the last change, rejecting after the bound and keeping the instance; two Studios not hearing each other's flush; keys (Ctrl+Z/Y taken, readonly undo does nothing and is not handed back, Ctrl+S flushes then hands back, other keys handed back); shared worker (first instance starts it, last stops it); `modeGate.test.ts` classification, table and per-mode sessions.

## Claim 2 (Evidence 1): the new tests fail on the previous code

- Base lacks the code the tests import: `git ls-tree -r --name-only origin/main -- src/host-web src/session/modeGate.ts src/session/studioController.ts src/core/protocol/studioMode.ts test/session/modeGate.test.ts` printed nothing for each path (checked one by one). So every test of `test/host-web/`, `test/session/modeGate.test.ts` (flush, mode gate) and the shared-worker tests cannot run on the base: they fail to load.
- The unclassified-type test is meaningful and shown by probe: `node evidence/unclassified-type-probe.cjs <worktree>` (output `evidence/unclassified-type-probe.out`): `before: every registered type is classified: pass`, then after adding one validator type to `PAGE_TO_HOST_VALIDATORS` with no entry in `PAGE_MESSAGE_MODE_CLASSES`: `FAIL as intended: one class per validator`. Same assertion as the first test of `modeGate.test.ts`. The table is also typed by the protocol union (`{ [T in PageToHostType]: ModeClass }`), so it does not compile either.
- I did not run each new test one by one against a mutated source: UNVERIFIED for "each test fails on the base" beyond the two facts above (module absent; unclassified-type probe).

## Claim 3 (Evidence 2): the Chromium tests pass against `out/embed/host/` built at the head

Commands: `npm run compile`, `npm run bundle`, `npm run bundle:web-host` (logs `bundle*.log`, `compile.log`: exit 0, "Web host built: out/embed/host/"), then `STUDIO_REQUIRE_CHROMIUM=1 npm run test:breakout` (the script itself runs `bundle:web-host` first).
Output (evidence/breakout.log): `ℹ tests 58 / pass 58 / fail 0 / cancelled 0 / skipped 0`. The ten tests of `test/host-web/` all show `✔` (lines 10 to 19): links (file with line, https, out of root), image second URL and CSP, keys, clipboard allowed, clipboard refused, preference after reload, S1, S2, S3, S4.
I read both test files against the evidence plan:
- S1 `@accepts_req StRS-MDOKFSTUDIO-LIFE-025#S1`: open, edit a block, `onChange` with the whole text, second autosave = second step, Ctrl+Z then Ctrl+Y outside the text box reported (1 then 2 then 3 then 4 changes).
- S2: same text = no change and no `onChange`; change elsewhere = no notice, editor stays open and the edit lands below the new text; change in the open block = notice with Reload, typed text kept; Reload shows the held text, closes the editor, Ctrl+Z after Reload changes nothing.
- S3: typed text in an open block, `setMode("limited")`: text in `onChange` before the promise resolves; Edit button hidden, checkbox toggles, comment added in the Markdown with the `userName`; `readonly`: Edit button hidden, `e` key does nothing, no text box, Comment button and checkbox disabled, text unchanged.
- S4: `dispose()` last `onChange` has the typed text, frame removed, a new `createStudio` in the same container edits.
- onOpen `{file:"notes/a.md", line:3}`, `{url}`, a link out of the root is `blocked`, calls nothing and does not navigate the frame or window; image first URL fails, second loads, `urlCalls` has two entries, CSP lists the origin and has no `'self'`; F8 and Ctrl+P reach a `keydown` listener on the container with same key and modifiers, `trusted` false, and `defaultPrevented` false in the frame; Ctrl+S gives `change` then `key:s`; copy button fills `navigator.clipboard`, paste in text box inserts, refused permissions give "Could not copy."; the theme mode survives `page.reload()`.
- The test page is served over `http://127.0.0.1:<port>` by a `node:http` server and loads `out/embed/host/` (`hostPage.ts` lines 3 and 20, 141, 155).
- Sandbox attribute: asserted in `webPanel.test.ts` (`sandbox` equals `allow-scripts`); in Chromium `frame.url()` is `about:srcdoc`. Not asserted separately in Chromium: stated, not a fault.

## Claim 4 (Evidence 3): the VS Code extension is unchanged

- VSIX file list. Built `npm run package` at the head and at a detached worktree of origin/main a6f4e9fe (own, removed afterwards; node_modules junction removed first). Both: `Packaged ... (263 files, 13.82 MB)`, `package secret scan: no finding in 263 files`, `package content check: 263 entries checked, all on the allowlist` (`package-head.log`, `package-base.log`). `evidence/vsix-compare.py` output (`vsix-compare.out`): `files base: 263 head: 263`, `names differ after hash normalisation: {}` both ways, `unhashed names identical: True`. Differences are only the content hashes of the `mermaid-chunks/*` file names, and the content of `extension.js`, `mermaidPreview.js`, `preview.css`, `preview.js`, `package.json`.
- `extension/package.json` differs only in `scripts` (adds `bundle:web-host`); `contributes` and `activationEvents` are equal (script in session, output not kept as a file).
- No new visible control in the VS Code page: the files that build the toolbar and page HTML (`src/core/preview/previewToolbar.ts`, `src/session/webview.ts`) are not in the diff; `studioBoot.test.ts` "a read-write session with no hidden control adds nothing to the boot context: the VS Code page is unchanged" passes (claim 1); the only CSS added to the VS Code page is the web host's dialog styles and `[data-sphinx-preview-toolbar] button[hidden] { display: none }`. I read the code that sets `hidden` on buttons in the page (`editPalette.ts`, `codeCopy.ts`): none is a toolbar button at the base, so the rule changes nothing there. I did not diff a rendered VS Code page before and after: that comparison is by reading, not a run.
- Existing tests: of the existing test files this CR touches, the only changed assertion is the gate-table count `51` to `57` in `test/session/previewManager.test.ts` (six new web-only message types, with a comment and a `webHostOnly` skip); every other change is an added line.
- UNVERIFIED: the existing integration (real VS Code), acceptance, perf and stress suites pass at this head. They are CI jobs that did not run on this pull request (`gh pr checks 686`: `integration`, `acceptance`, `perf`, `stress` all `skipping`) and are not mine to run. The PR body lists this gap. Rule 13 of `ci.guidelines.md` asks for a heavy run before merging a change to the webview; the Driver has to dispatch it (`gh workflow run ci.yml --ref <branch> -f heavy=true`) before ready.

## Claim 5 (section 8): requirements and bench exception

- New StRS `StRS-MDOKFSTUDIO-LIFE-025` "Embed the Studio in a web application", `scope: lifecycle-sync`, `req_lifecycle: proposed`, scenarios S1 to S4 (titles match the spec); new SwRS LIFE-204 to 211, TRUST-098 to 101, BLOCK-287 to 289, REVIEW-256, CORE-102 to 104, TOOLBAR-139 (git diff file list).
- Bench exception, `scripts/check-marker-companions.mjs`: `ACCEPTANCE_OUTSIDE_VSCODE` has `LIFE-025`; `ACCEPTANCE_OUTSIDE_DIRS` has `test/host-web`; rule 5 doc comment names it. `requirements/guidelines/project.guidelines.md` "Benches" and the later list name LIFE-025 and `test/host-web` (same commit: one commit on the base). `@accepts_req StRS-MDOKFSTUDIO-LIFE-025#S1..#S4` sit one per test in `studioInChromium.test.ts` (lines 53, 87, 141, 199).
- `just requirements-lint`: exit 0, `1320 requirements, 0 errors, 41 warnings`, `0 indexes would change`, `0 files would change`, `main paths: 102 StRS checked`, `use case diagrams: 100 StRS checked, all parse` (`req-lint.log`). The 41 warnings are broken cross-links; none of the CR's new files is named in them (grep of the log for the new ids: empty).
- `just check-markers`: exit 0, `check-markers: 14 companion file(s), 545 in-force SwRS marked` (`markers.log`).
- `just requirements-ids-check`: exit 0, `check-requirement-ids: passed (21 ids added, 49 refs compared)` (`ids.log`).
- Dated entry in `requirements/tiers/log.md` (two `### CR-596` entries under 2026-12-11); glossary terms (Web host, Read-only, Limited, Read-write, Hand back a key, Shared render worker) and the `src/host-web/` row of the CONTRIBUTING layer table are in the diff.

## Claim 6 (section 1 and 10): layer boundary, browser check, build

- `npm run check:boundaries`: `no dependency violations found (585 modules, 1733 dependencies cruised)`, `check-boundaries: passed`. The diff of `.dependency-cruiser.cjs` adds `host-web` to `HOSTS`, three rules (`host-web-layers`, `host-web-no-node-builtins`, `host-web-is-a-leaf`) and the host-vscode rule's target; the `NODE_DEBT` exception list is not in the diff (`git diff ... | grep -c NODE_DEBT` = 0). The one other change is the hygiene rule `not-to-unresolvable` gaining `pathNot: "^@studio/embed-page-assets$"` (a build alias, disclosed in the PR "Changes" and in the rule comment): not a layer exception.
- `just check-browser`: exit 0, `Browser bundles built` (`check-browser.log`); `scripts/check-browser-build.mjs` and `scripts/tsconfig.browser.json` are in the diff for `src/host-web/`.
- File sizes: largest new file `src/host-web/webPanel.ts` 351 lines (under 800).
- `scripts/web-host-bundle.mjs` exports `webHostBundleOptions`, output `out/embed/host/`; `package.json` has `bundle:web-host`, `host-web` in the `test:unit` glob and the two new files in `test:breakout`; `scripts/visual-scope-paths.txt` adds `src/host-web/`, `test/host-web/`, `scripts/web-host-bundle.mjs`.

## Claim 7: gates and CI

- Long gate: none configured for the batch (handoff: "none in chantier.yaml"); not run, not mine. `$CHANTIER handoff CR-596`: head c9d7510, gates `[ ] long gate` / `[ ] verdict` open.
- Pre-push: `$CHANTIER log CR-596`: `driver note note=before first push at c9d7510: just check: pass` (2026-12-11T22:44:55Z); cited, not rerun.
- CI at the head: `gh pr checks 686`: `checks`, `report`, `security`, `static`, `static-windows`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope` all `pass`; `integration`, `acceptance`, `perf`, `stress`, `release-check`, `toc-loop`, `gallery`, `pages`, `release`, `tag-release` `skipping`. The head the PR shows is c9d7510a71502f82d66b1ee82470c9d4094fa20e (`evidence/pr-686.json`).

## The PR description, as posted

- Renders: sections, a mermaid flowchart and a table, a `<details>` fold; no image.
- Matches the diff: the Deliverables, Changes and Impacts bullets each correspond to files of the diff (host-web, session gate, protocol messages, scripts, dependency-cruiser, requirements); the mode table matches the Evidence 2 behaviour (claim 3). No change is unmentioned (the `testHooks.ts` one-line follow-up of `storedEditModeForTests` is internal).
- Stated facts with proof: `just check` after the rebase (pre-push note, above); requirements-lint and the Chromium tests at the head (claims 3 and 5, mine); CI green (claim 7). "earlier at the pre-rebase head ... `just preflight` static and security stages" rests on the Coder's round-3 note (`work/coder/r3.md`, "ci-static: passed, ci-security: passed"), with no SHA in that note; not rerun by me and not required to be (a Driver or CI check): UNVERIFIED by me, disclosed as an earlier run in the body.
- Gaps disclosed: Firefox and Safari; Chromium tests skip in `just check` when the bundle is absent; the image-drawing entry in `readonly`; the CI-only jobs UNVERIFIED. None is left out.
- Review box unchecked (no approved pass recorded at this head for the PR as such: the log has the r3 Inspector approval at f959e14c, committed as dfaf021c, then a rebase to c9d7510a); not claimed approved.
- Decisions: Human decisions match the specification (three modes, `.comments.json` not shown, mode change and `dispose` flush first and reject, `setText` clears history, experimental API, `localStorage`, Ctrl/Cmd+S). No `issue:` line is expected (embed-Q2).
- No image, so no image look needed; none of my evidence is an image.

Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code)"
Wording: Test plan: "- [ ] Requirements: new StRS and SwRS, markers in code and tests, `just requirements-update` run" -> "- [x] Requirements: new StRS and SwRS, markers in code and tests, `just requirements-update` run"
Wording: Test plan: "- [ ] Changelog: no user-facing line; the feature is announced by the package part" -> "- [x] Changelog: no user-facing line; the feature is announced by the package part"
Wording: Test plan: "- [ ] Local gates at `c9d7510`: `just check` passed after the rebase; earlier at the pre-rebase head, `just requirements-lint`, Chromium tests, `just preflight` static and security stages, 10 Chromium tests" -> "- [x] Local gates at `c9d7510`: `just check` passed after the rebase; at the pre-rebase head `f959e14c`: `just requirements-lint`, the Chromium tests (10 new ones), and the static and security stages of `just preflight`"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at `c9d7510`"
Wording: Known gaps: "the CI-only jobs (integration, acceptance, perf, stress) were not run locally on Windows." -> "the integration, acceptance, perf and stress jobs did not run on this head (skipped in the pull request CI, not run locally on Windows)."

UNVERIFIED claims, summary: each new test fails on the base, one by one (claim 2, beyond module absence and the classification probe); the existing integration, acceptance, perf and stress suites pass at this head (claim 4); the pre-rebase `just preflight` stages (claim 7); a before and after diff of a rendered VS Code page (claim 4, by reading only). None of them is an assertion of the PR beyond its listed gap, and none contradicts a spec requirement I could run.

VERIFIED
