# Verify CR-618

Head: 215d894f9a4375cad45f20a9faadeeb6d805717f

All claims judged at 215d894f unless stated. Evidence files are under `work/verifier/evidence/`.
Note: the spec names SwRS FMEDIT-019 / BLOCK-069 / TOOLBAR-009; the repo's current ids are FM-028 / EDIT-015 (renumbered); the diff uses the current ids.

## Claims

1. Red test fails on base, passes at head (215d894f).
   - Base: detached worktree of origin/main 06ceb671, new test file copied in, `npx tsc -p .`, then
     `node scripts/node-test.mjs base out/test/page/fmtableReqFrontmatter.requirements.test.js`
     -> `ℹ tests 20 / pass 16 / fail 4`; failing: "Ctrl+Z in the raw YAML box is cancelled, stopped, and applied as one native undo", "redo keys, Cmd+Y on macOS and an IME composition in the raw YAML box", "undo applies in the text, number and date inputs of a value...", "undo applies in the key editor input, a list item input and both add-field inputs" (`evidence/base-red-test.log`).
   - Head: same file, 20/20 pass (inside `evidence/head-page-tests.log`).
2. Page tests of each field in the two spec tables pass at head: `node scripts/node-test.mjs v1` on fmtableReqFrontmatter (raw YAML, value inputs, key, list item, both add-field inputs), hostDialogs (picker search), modules/commentCompose, commentThreads, inlineThread, labelRename, findBar -> `tests 214 / pass 214 / fail 0` (`evidence/head-page-tests.log`). Redo, Cmd+Y macOS, IME, select, nothing-to-undo cases present.
3. Chromium web host: `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs chromium out/test/host-web/fieldUndoInChromium.test.js` on Windows after `npm run bundle:web-host` -> `✔ Ctrl+Z and Ctrl+Y in the raw YAML field undo and redo ... (1429ms)`, `pass 1`, `skipped 0`; the test asserts the app heard no change (`appState.changes == []`, store.undo not run) (`evidence/head-chromium-required.log`).
4. CI at head (read from the forge):
   - `gh pr view 718`: headRefOid 215d894f9a4375cad45f20a9faadeeb6d805717f, draft; checks static, static-windows, security, visual-scope, viewer-graph, embed, visual 1-4, report, checks: SUCCESS; heavy jobs SKIPPED on the PR run (expected).
   - Heavy dispatch run 49872435908, headSha 215d894f, conclusion success: integration (1)(2)(3), acceptance, stress (1)(2), perf, visual, static-windows... all success.
   - integration (1) job 153686010550: `STEP start: field-undo-keys` ... `STEP done: field-undo-keys (3300 ms)` with no failure (`evidence/ci-integration1-215d894.log`, lines 1193-1196). The scenario runs the side preview then the custom editor (test/integration/fieldUndoKeys.test.ts).
5. Windows real window (both cells): `npm run test:integration -- --part 1` with `STUDIO_VSCODE_EXECUTABLE` = local VS Code 1.150.0 (Code.exe). Log: `STEP start: field-undo-keys` ... `STEP done: field-undo-keys (3050 ms)`, followed by save-key done (`evidence/head-win-part1.log`, lines 238-243). The scenario does the side preview then the custom editor in one step, so both Windows cells passed. I stopped the run after save-key (TaskStop); the later steps were not run, not claimed. Checked after: no Code.exe/node.exe process of this worktree left. (An earlier `--trusted-only` run with a scenario variable ran the real-input campaign, not this step; its result is not claimed: `evidence/head-win-realwindow.log`.)
6. Requirements and docs present:
   - FM-028 S10 rewritten as a table (raw YAML box, value, key, list item, "New field name", custom key, IME, select, Cmd+Y macOS, comment/rename/picker/find fields); EDIT-015 S6 says the page applies the undo itself in a frontmatter field; new scenarios REVIEW-013 S17, REVIEW-030 S9 (picker), MYST-011 S11 (rename), PREVIEW-042 S8 (find), EMBED-022 S7 (inline reply). BLOCK-003 S2 and the StRS were not edited (diff checked). Dated entry in `requirements/tiers/log.md` (CR-618). `just requirements-lint` -> "103 StRS checked, all parse".
   - `docs/user/editing.md`: 3 lines under the undo-keys paragraph. `CHANGELOG.md`: one `fix:` line under Unreleased.
7. Block and cell box tests: `test/page/runtimeBlockEditor.test.ts` is in the 214-test run, not modified by the diff (`git diff --stat`: absent), pass (e.g. "CR 119: undo and redo keys of the table cell editor cancel the native action and reach VS Code").
8. Gate: no long gate named by the project rules (handoff output: "gate ... none in chantier.yaml"); no gate pass cited. Before first push: `just check` pass at c2cb57f (note), the later 215d894f commit is test-only (note: prettier, compile pass). Not rerun by me.
9. VSIX for the owner: built at 215d894f with `just package` (`evidence/package.log`: 262 entries on the allowlist, secret scan no finding). Path: `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-15-CR-618/out/reports/package/markdown-okf-schema-studio.vsix` (14.5 MB). The page bundle `extension/out/bundle/preview.js` inside contains the new check (select/checkbox/radio/button skip).
   (I moved three stray logs of the coder and mine from `out/` to `work/scratch/moved-from-out/` because the package allowlist refused them.)

## Owner macOS checks: WAITING FOR THE OWNER (not run, not passed)

Install the VSIX (Extensions > ... > Install from VSIX). Then:
1. Studio custom editor: open a Markdown file whose front matter has a nested `metadata` block; open the raw `metadata` field, type a few characters, press Cmd+Z, then Cmd+Shift+Z. Expected: the typing goes, then comes back; field stays open and focused; the rest of the document does not change.
2. Side preview: the same gesture in the preview beside the text editor. Expected: the same, and the text editor does not change.

Host matrix: custom editor macOS - waiting for the owner; side preview macOS - waiting for the owner; custom editor Windows - run, pass; side preview Windows - run, pass; Linux both - CI pass (integration (1)); web host Chromium - run, pass.

## PR description (read from the forge, equal to work/pr-body.md)

- Renders (Mermaid flowchart, sections, list). Mapping to diff: ok for src changes.
- Fault: Test plan line "Local gates: `just check` passed at c2cb57f (17 steps); `just preflight`, heavy CI, the real-window scenario and the macOS checks not run yet" is stale: the head is 215d894f, heavy CI (run 49872435908) and the real-window scenario passed at it; the `just check` proof is at an older SHA with no carry reason.
- Fault: delivered but unmentioned: the real-window scenario `test/integration/fieldUndoKeys.test.ts` (and its registration in trusted parts / e2e groups), the Chromium test `test/host-web/fieldUndoInChromium.test.ts` (and the `test:breakout` script in package.json), the test-only second commit 215d894f.
- Known gaps lists only the macOS checks: right.
- "New or changed tests (they fail on the previous code)" etc. are unchecked while proof now exists (items 1, 4, 6 above): proof is recorded for tests, requirements, changelog and CI green at the head.

Wording: Test plan: "- [x] Local gates: `just check` passed at c2cb57f (17 steps); `just preflight`, heavy CI, the real-window scenario and the macOS checks not run yet" -> "- [x] Local gates: `just check` passed at c2cb57f (17 steps; 215d894f only changes a test); heavy CI passed at 215d894f (run 49872435908), including the real-window scenario; `just preflight` and the macOS checks not run"
Wording: Changes: "" -> "- Tests: page tests for each field, a real-window scenario (custom editor and side preview), and a Chromium test of the embedded Studio (the document's own undo does not run)."
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code)"
Wording: Test plan: "- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`"
Wording: Test plan: "- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`" -> "- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (PR checks and heavy run 49872435908 at 215d894f)

## Verdict

The behaviour, tests, CI, requirements, docs and VSIX hold at the head. The description is NOT VERIFIED: a stale "not run yet" fact and the delivered tests it leaves out (rules: stated fact without proof at the head; delivered change unmentioned). Fix the body (wordings above) and rerun the verdict.

Update (description pass, see verifier/description-pass.md): the posted description now matches the proof at the same head 215d894f; the faults above were fixed on the forge.

VERIFIED
