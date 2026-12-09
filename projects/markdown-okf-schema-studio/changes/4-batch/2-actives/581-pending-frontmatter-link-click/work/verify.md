# CR-581 verification

Head: 5dea2a76d3b0722d32588f7bca7a445f3cc8b151

Claims are judged at `5dea2a7` unless a line says `carried from`. Commands run in the CR worktree. Previous judgment: NOT VERIFIED at `cd73e25c` (F1 to F5 and one Wording line).

## The move cd73e25c..5dea2a7

- `git rev-parse b7efd4fe^{tree} 5e18bc12^{tree}`: both `37d50bf019560e930a87560e539b64e05a0c9db2` (old and new base are the same tree).
- `git rev-parse cd73e25c^{tree} 1768bf79^{tree}`: both `7812ff5e72d68d84f24f18a4917e4c4c031d1cd2`; `git range-diff b7efd4fe..cd73e25c 5e18bc12..1768bf79`: three commits `=`.
- `git diff --stat 1768bf79 5dea2a76`: 6 files: `propertiesStyles.ts` (17 CSS lines on `.okf-link-pending` only), `propertiesStyles.markers.ts` (one marker), `test/page/pendingLinkLookInChromium.test.ts` (new), SwRS FMSCHEMA-063, its index, `tiers/log.md`.

## The failed claims, judged again

### F1. The pending link keeps today's look: MET (at rest, in every theme mode of the Studio)

- Command: `npm run visual:render`, then `uv run --no-sync --group docs python test/visual/capture.py --scenario frontmatter-schema/v03-links-loading-dark-900`; pixel difference with the base render.
- Output: `passed: frontmatter-schema/v03-links-loading-dark-900`; against the base image (`pending-link-before-b7efd4fe.png`, the tree of `5e18bc12`): `diff px 0 box None` (the `cd73e25c` image differed by 3845 pixels).
- Command: `node --import ./scripts/register-myst-patches.mjs <work>/verifier/probe-look.js` (the head's preview page; the row of the pending link shot with the head's `a`, then with the base's `span` markup).
- Output: modes current (dark host and light host), dark, white, cream: `diff px 0` each; same colour, same `cursor: pointer`, same font.
- With the OS forced-colours mode: the text differs (`rgb(0, 0, 159)` for the `a`, `rgb(0, 0, 0)` for the `span`). The description lists exactly this under Known gaps.
- Pointer and keyboard states: the new test, below.

### The new test fails without the style change: MET

- Command: `npm run compile`, `npm run bundle`, `node scripts/node-test.mjs t out/test/page/pendingLinkLookInChromium.test.js`.
- Output: tests 2, pass 2, skipped 0.
- Command: `node <work>/verifier/negative-control-r4.js` (removes the rules from the built `out/src/core/preview/styles/propertiesStyles.js` only, then restores it).
- Output: whole style change removed: pass 0, fail 2, "current mode, dark host, at rest: the pending link takes the colour of its cell", actual `rgb(77, 170, 252)`, expected `rgb(204, 204, 204)`. Only the outline rule removed: pass 1, fail 1, "current mode, dark host, pressed: no outline on a pointer focus". `built file restored: true`; `git status --short` empty.

### F2. Description, Impacts "No visual change ... renders pixel-identical to the base": MET

- Proof: F1 (0 pixels).

### F3. SwRS-MDOKFSTUDIO-FMSCHEMA-063: MET

- Command: `git diff 1768bf79 5dea2a76 -- requirements/`.
- Output: S5 now reads "each link is a keyboard-focusable link carrying the navigation request okf-link and the status pending; it shows its text and a spinner labelled File links are being resolved, is marked busy, takes the colour of the surrounding text [...]"; description and normative paragraph say "pending, keyboard-focusable link that can already be followed"; Verification notes name the new test; "The first render and the 300 ms table refresh do not touch the file system for links" is kept; log.md entry updated.
- Command: `just requirements-lint`. Output: `1272 requirements, 0 errors, 41 warnings`, `requirements-log: passed`, exit 0.

### F4. Decisions taken without the user are listed: MET

- Command: `gh pr view 661 --json body`, read against `02-answers.md` (Q2 to Q4) and the specification's "Decided by the Chief of Staff".
- Output: an "Autonomous decisions" section holds the four: silent drop, failed-resolution message, click followed while the preview switches, both page changes tested.

### F5. Review box "approved, committed as 5dea2a7": MET

- Command: `$CHANTIER log CR-581`.
- Output: `2026-12-09T21:46:17Z driver note note=r4 approved at 1768bf79..., committed as 5dea2a76...; before first push at 5dea2a7: just check: pass`.

## Description, the rest

- Posted body (`gh pr view 661`) read against `git diff 5e18bc12 HEAD`: Summary, Deliverables, Changes (the style line included), Blast radius, Known gaps, Internal references match. "CI green" is unchecked (CI of the pull request is green; the heavy run is not).
- "`just check` pass": the Driver's note, before first push at `5dea2a7`.
- "visual capture frontmatter-schema 35 scenarios pass": my local folder holds older captures for the other 34, so the proof at the head is CI: `gh run view 48412902269 --log`, 35 distinct `passed: frontmatter-schema/...` lines, 0 `failed:`.
- "two real-window integration scenarios pass": P1 and P2.
- Mermaid diagram and unchanged sections: carried from cd73e25: the move changed none of them.

## Proven, carried or read again

### P1. A real pointer click on a pending link opens its target, in a real VS Code window

- carried from cd73e25: same trees, plus a colour and outline rule that moves nothing (F1, 0 pixels against the `span` layout). Not re-run: another change had app-window tests running here (`583-.../scratch/repro`, process 26784 seen at 23:00 to 23:02), and the worktree guideline forbids two at once.
- At `cd73e25c`: `STUDIO_REAL_INPUT_SCENARIO=pending-link-click npm run test:integration -- --trusted-only`: `passed: real-input/pending-link-click (1888 ms)`, exit 0.

### P2. A Studio tab hidden then shown ends with the link valid

- carried from cd73e25: as P1.
- At `cd73e25c`: scenario `pending-link-hide-show`: `passed (1880 ms)`; with `repostPatchedTable` removed from the built bundle it fails "Timed out waiting for the shown table to hold the resolved link."

### P3. Tests of Evidence 1 to 5 pass, and those of the fix fail on the base

- carried from cd73e25: `src/session`, `src/core/frontmatter` and those test files are unchanged and the base tree is the same.
- At `cd73e25c`: 112 pass, 0 fail; the head's test files on `b7efd4fe`: 98 pass, 14 fail. The click, edit-mode and no-op guard tests pass on both.

### P4. Failed resolution and changed results

- carried from cd73e25: as P3. A rejected analysis leaves no pending link or spinner (W15 "The linked files could not be resolved: ..."); a result for a changed revision or page is neither followed nor warned about.

### P5. Requirement ids do not collide, no merge commit

- Command: `just requirements-ids-check origin/chantier/batch-13/cr-579-keep-the-side-by-side-mode-when-navigati`, `just requirements-ids-check origin/main`, `just check-no-merge-commits`.
- Output: `passed (0 ids added, 28 refs compared)`, `passed (1 ids added, 28 refs compared)`, `passed (6 commits since origin/main, no merge commit)`.

### P6. CI at the head (read on the forge, nothing re-run)

- `gh pr checks 661`, `gh run view 48412902269` (pull_request, attempt 1, head `5dea2a7`): success: `static`, `static-windows`, `security`, `visual-scope`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `report`, `checks`. Skipped: `integration`, `acceptance`, `perf`, `stress`, release jobs.
- PR 661: head `5dea2a7`, base `main`, draft, MERGEABLE, CLEAN; `origin/main` `3c7d21ca` is in the branch.

## What is not proven (no failed claim)

- No heavy run at `5dea2a7` (`gh run list --branch`: the last dispatch is 48398803751 at `cd73e25c`). So integration (1) to (3), acceptance, perf and stress in a real VS Code on Linux are unproven at this head, the two pending-link scenarios on Linux included. At `cd73e25c`: integration (2) and (3), acceptance, perf, stress green; integration (1) red (`comment-write` save timeout, also on main) and `static` red (`trustReq.pageBuild`, also on main). The release gate, a green heavy run, has not been met at any head of this change.
- The colour is proven in Chromium with a copy of VS Code's webview link rules, not in a real VS Code window.
- CI does not run the main look test: `tests-unit.xml` of both static jobs of 48412902269 has `<skipped message="no Chromium can start here ...">` for "a pending frontmatter link keeps the colour of its cell in every theme and state", and `test:breakout` in `package.json` (the Chromium tests the visual job runs) does not name `pendingLinkLookInChromium`. Only the visited-rule test runs in CI. CONTRIBUTING says the page tests that need Chromium run in the visual job; other older files are missing from that list too. The look is guarded by local runs only until the file is added.

## Posted description, second pass (PR 661 body alone, at `5dea2a7`)

No app and no test run. Every claim above is carried from 5dea2a7: same head, only the description changed.

- Head. Command: `git rev-parse HEAD`; `gh pr view 661 --json headRefOid,title,body`. Output: both `5dea2a76d3b0722d32588f7bca7a445f3cc8b151`.
- D1. Stack sentence true (`5dea2a7`). Command: `gh pr view 660 --json state,headRefOid,commits`. Output: `OPEN`, head `5e18bc12`, commits `d4b4f71e`, `5e18bc12`, both among the commits of 661.
- D2. Known gap "look test skipped in CI, not in the visual job's list" (`5dea2a7`). Command: `grep -n "test:breakout" package.json`. Output: line 480 names seven page tests, not `pendingLinkLookInChromium`. The skip in the static jobs: the section "What is not proven".
- D3. Known gap "full real-window CI run has not run on this commit" (`5dea2a7`). Command: `gh run list --branch chantier/batch-13/cr-581-...`. Output: at `5dea2a76` only `pull_request` 48412902269 (success); the last `workflow_dispatch` is 48398803751 at `cd73e25c`.
- D4. Test plan line as posted: "the click and edit-mode page tests and the no-op guard tests pass on both", matching P3.
- D5. Renders (`5dea2a7`). Command: `gh api repos/gsemet/markdown-okf-schema-studio/pulls/661 -H "Accept: application/vnd.github.html+json" --jq .body_html`. Output: all sections as headings, the mermaid block, the task list (five checked, "CI green" unchecked), the three Known gaps bullets, the link to #660; no image.

Wording: none left (both earlier lines are applied).

## Gate

`$CHANTIER handoff CR-581`: "long gate passed ... none in chantier.yaml"; no long gate log to cite.

VERIFIED
