# CR-575 investigation (read only, base 7449e854)

## Map
- Host entry: `src/host-vscode/activation.ts` `start()` (l.101, 534 lines). Only tab listener today is `onDidChangeTabs` (l.173, diff follower); `groupLock.ts:33` and `previewPanel.ts:30` use `onDidChangeTabGroups`. `openAsText` (l.273) is private and closes the Studio tab after `showTextDocument`: factor its body into a shared helper (SwRS LIFE-177).
- Link path: `vscodeHost.ts:285 createVscodeNavigation.showDocument` picks `viewColumn` = group of an existing TEXT tab else ViewColumn.One, then `StudioLines.openFromStudioTab` (`studioTabs.ts:88`) which calls `findStudioTab` (any group) -> `openStudioAt` reveals the Studio tab in ITS group. That is the live bug. Fix = pass the pair's Studio column when the calling preview is in the pair (needs the caller's panel column; `ShowDocumentOptions` in `host-api/navigation.ts` gets a field, or the host asks the pair module). Back/Next (`session/features/history.ts:173`) and links (`links.ts:312`) both go through it.
- Anchor: host copy is `preview.configuration.scrollPreviewWithEditor`, set in `session/features/scrollSync.ts:82` (`previewAnchorModeChanged`). This is the pair link; the pair module reads it from the Studio pane's session (`manager.latest(p => p.inStudioTab && p.panel.column === studioColumn)`, as `giveLineToLiveStudioTab` does).
- Button: `src/page/features/anchorMode.ts` `applyPairing` disables the button when `pairedTextEditor` false (host: `scrollSync.ts:417/435`, `rendering.ts:212`, `visibleEditorFor`). In the pair's Studio pane the host must send a new flag (e.g. `sourceStudioPair: true` on `previewPairing` and in the boot context `core/protocol/bootContext.ts:45`; `hostToPage.ts:312`; fixture `test/core/protocol/hostToPage.test.ts:52`, `test/page/runtimeHarness.ts:602`, `pageMessages.test.ts:102`). Page uses it for enabled state and the two tooltips.
- Settings: `settingsRegistry.ts:159` description, regenerate `package.json` (`just generate-settings`); `test/security/package-contract.test.ts:186` reads the key.
- Docs: `docs/user/settings.md:62`, `toolbar.md:8`, `open-studio.md:19`; glossary `.agents/glossary/common.md`.
- Workspace state: `context.workspaceState` already passed to `manager.choices.load`; no KeyValueStore wrapper for a new key yet (`associationMigration.ts:32` has the port type to reuse).
- Tests: `test/integration/openAtLineStudio.test.ts` is the model (registered `trusted-suite.ts:57`, `test/shared/e2eGroups.ts:71`, group lifecycle-sync); reload steps in `test/integration/reload-suite.ts`; real input in `test/integration/realInput/` (run.ts registers; `previewWindow.ts:206` already clicks `.editor-actions` codicons). Harness has NO Explorer helper (grep: none in harness.ts/common.ts): to build.
- Existing probe: `work/reproduce-host.cjs` + `host-probe-result.json` (VS Code 1.149.0, ext 1.15.1) reproduces the bug at API level only; it does NOT yet cover the Q20 openings.

## Smallest change
1. Pure module `src/session/sourceStudioPair.ts` (decisions: isSplit(signal), roles, follow/ignore, tab kind, restore/drop, end) + unit tests.
2. Host `src/host-vscode/sourceStudioPair.ts`: tab listeners, replace left Studio tab by text (shared with openAsText), follow, record in workspaceState, route link opens to the Studio pane.
3. `previewPairing`/boot flag + page anchor button; setting description; docs; glossary; requirements; tests.
Estimate: activation.ts stays well under 800 lines if the module is separate.

## Risks
- Q20 gate: it is unproven that a split differs from Open to the Side / openWith beside. Both create a new group with a Studio tab while the previous group's active tab is a Studio tab of the same file. Candidates to probe, nothing verified: `Tab.isPreview` / `isPinned`, group arrival order, whether `explorer.openToSide` leaves the previous group text/active, `window.activeTextEditor` gaps, and for a custom text editor whether a split fires `resolveCustomTextEditor` (it may not for a clone: the webview is serialized) versus a fresh open which does. A signal from the resolve path (new panel for a document that already has a live Studio tab in the active group, panel created in a new group) is the likeliest, but unproven. Note the spec says `resolveCustomEditor`/`CustomDocument`; the code registers `resolveCustomTextEditor` (activation.ts:137), so probe that.
- Group identity: `viewColumn` renumbers when groups close/move; the pair and the record by `viewColumn` (spec 5) can point at the wrong group after a layout change. Prefer re-deriving the columns from the tabs at each event; the record only seeds the restore.
- Event storm: the replacement (open text then close Studio tab) emits tab events the listener must not read as a split or a following (spec says the pair's own document is ignored; guard with an in-flight flag).
- Tab kind: `showTextDocument` and `vscode.openWith` both take `preview`; a replacement that closes the arrived tab loses the preview slot: check order (open then close) keeps italic behaviour.
- Existing values to re-check: `scrollPreviewWithEditor` description is duplicated in `package.json` and `docs/user/settings.md`; the "No text editor shows this file" tooltip string (grep tests); `viewColumn ?? ViewColumn.One` fallback in `showDocument` is outside-pair behaviour that must stay.
- Constitution: 800-line ratchet, no new dependency-cruiser exception, requirement markers move with code, `just requirements-update`.
- Real-window tests: Windows runs only static and security stages locally; the integration/real-input tests run in CI heavy (`gh workflow run ci.yml -f heavy=true`) so evidence 1-3 cannot be shown by `just preflight` on this machine, but the probe and `just e2e`-style runs may work locally.

## Questions only the user can answer
- None blocking. Spec question 1 (who runs the probe) is for the Chief of Staff: my recommendation is the Driver's coder runs it first, as the spec says; this investigation could not run it (read only).
- If the probe finds no signal, the owner must choose: accept Open to the Side making a pair too (simplest, contradicts Q20 B), or drop Q20.

## Evidence plan
Kind: behaviour change in a real VS Code window with some UI.
- Before: `work/host-probe-result.json` (bug reproduced) plus a real-input run on the base showing two Studio tabs after Split and one pane moving.
- After: (0) new probe JSON with the Q20 signal; (1) real-input scenario `test/integration/realInput/sourceStudioPair.ts` with per-step `tabGroups` snapshot and screenshots (Split button, link click, Explorer row click; harness builds the Explorer click; no username/home in images, use a short temp fixture folder); (2) `sourceStudioPair.test.ts` integration; (3) reload-suite steps; (4) unit + page tests; (5) package-contract; (6) `just check`, `just requirements-lint`, `just preflight` output.
- Cannot be shown: Windows local run of CI-only real-window jobs (use heavy workflow); scroll-sync visual smoothness (only asserted by positions); macOS/Linux behaviour of Explorer click.
