# Investigation CR-600 (round 1), read at worktree base 197c7f40

## Files and entry points (all confirmed present)
- Protocol: `src/core/protocol/pageToHostMessages.ts` (interfaces; `PageStateMessageUnion`; `PAGE_STATE_MESSAGE_TYPES` set) and `src/core/protocol/pageToHost.ts` (`PAGE_TO_HOST_VALIDATORS`, `stateMessage(type)`). `blockEditOpen` is validated only for `previewReady`; the two new types carry no extra field, so `stateMessage("previewContentPatchReceived")` is enough.
- Gate: `src/session/pageMessages.ts` `PAGE_MESSAGE_GATES` (typed by the union: compile error until both types are added) -> "page-state"; also `src/session/modeGate.ts` has a per-type table (`previewReady: "read"`): the two types must be added there too (not named in the spec).
- Host handling: `handlePageState` in `pageMessages.ts` handles `previewReady` for an earlier request (re-arms 2 s). New receipt/failed handling goes there, before `matchesCurrent` (which would drop a receipt whose request is not the newest). `rendering.ts` `onReady` sets `readyRequestId`; `rendering.ts:344` posts then `armContentPatchFallback`.
- Host state/timers: `src/session/features/pageDocument.ts` (`postContentPatch`, `armContentPatchFallback`, `clearContentPatchTimer`, `assignWebviewHtml` which clears per-document fields) and `pageLoadState.ts` (`PageLoadState`, `CONTENT_PATCH_ACK_TIMEOUT_MS`). Needs: `receivedRequestId` (cleared in `assignWebviewHtml`), a chain notion (`patchedRequestId` is the newest; the chain's earlier ids are not stored: a receipt "for any patch of the chain" needs the set/first id of the chain, to be added), apply-guard timer (can reuse `contentPatchTimer` or a second field; "never running together").
- Page: `src/page/features/contentPatch.ts` `applyContentPatch` (return at no container; then the synchronous work; `postPreviewReady` at its end); caller `hostHandlers.ts:20`; uncaught error path in `src/page/hostMessages.ts`. Post the receipt right after the container check, wrap the rest in try/catch rethrow. Page posts through `host.postMessage` as `postPreviewReady` does.
- Web host: `src/host-web/webPanel.ts` forwards every payload not in `WEB_ONLY_TYPES` through `received.fire`: no list of page types, nothing to add. Shared session code, so E1 covers it unless a host-web harness test exists (`test/host-web/webStudio.test.ts` exists: E4 possible, to check).
- Probe: `src/session/previewSession.ts` (`htmlAssignments`, `contentPatches`), exposed in `src/host-vscode/testHooks.ts` (~l.101, 185-194): add per-patch post/receipt/ready times there.
- Campaign: `test/integration/perfCampaign.ts` (args: `--document --journey --launches --rest-seconds`, default rest 120 s), `perfLaunch.ts`, `perfComplex.ts`, `perfCampaignReport.ts`, `performanceProbe.ts`; unit tests `test/build/perfCampaign.test.ts`, `runnerArgs.test.ts`, `perfComplexDocument.test.ts`. `just perf-campaign` is in the justfile (l.794) and CONTRIBUTING.md "Performance campaign" documents it (the spec says CR-593 added it: it is present). Existing tests: `test/host/previewTiming.test.ts` (S6 at l.97-139, `host.tick`), `test/page/runtimeContentPatch.test.ts`.
- Requirements: `requirements/tiers/swrs/lifecycle-sync/SwRS-MDOKFSTUDIO-LIFE-071.md` (S6 l.93 boundary; note a S5 "refusal: not ready" exists) and `LIFE-069.md` (S5 l.95). Glossary `.agents/glossary/common.md:54` ("Content patch").

## Smallest change
Spec sections 1 to 3 as written; sections 5-6 for evidence/docs. Order per spec: protocol + page + receipt recording + probe timings, E0 in a real window, stop if it fails.

## Risks
- Core E0 risk: in a webview the page's postMessage during a long synchronous task may be delivered to the host only when the renderer is free (or queued behind the task); the receipt may then arrive with the ready report. This is exactly what E0 decides; build the probe first.
- A second table keyed by message type exists in `modeGate.ts`; the spec lists only `PAGE_MESSAGE_GATES`. Also check `check-marker-companions`, file-size baseline (`scripts/file-size-baseline.json`) and unused-exports on `pageMessages.ts`/`pageDocument.ts` (large files).
- Searching for the old value: `CONTENT_PATCH_ACK_TIMEOUT_MS` is used only in `pageDocument.ts` (1 use) and defined in `pageLoadState.ts`; "2000"/"2 s" appear in the S6 tests, LIFE-071 text, StRS-LIFE-005, CONTRIBUTING/docs: the value stays, only wording of the S6 rows changes. The `previewReady` early-chain branch (`pageMessages.ts` ~l.355) is replaced by the new rule.
- `readyRequestId` equality in the timer (`readyRequestId === stage.requestId`) must stay as the "cleared" test; `preview.stage !== stage` guard must also apply to the 30 s guard (a newer stage with a new patch must restart, not be reloaded by an old guard).
- Receipt for the non-newest patch is dropped today by `matchesCurrent`; the handler must check the chain before that gate.
- Disposed/hidden panel: a discarded page that reloads on show (`previewManager.ts:297`) must clear both timers: `assignWebviewHtml` does.
- Added messages need no validator exemption in web host's write table: not on this base (no table found by search of `src/host-web`); CR-596's table, if on the base, was not seen: re-check at implementation (`grep` "writes" in `webStudio.ts`).

## Questions for the user
None found.

## Evidence plan
Kind: performance/behaviour fix with no visible UI change; no screenshot applies (nothing to see in the UI). The project's rules for this (spec Evidence section) decide:
- E0 (before and after the rest): `just perf-campaign --document <2mb mixed> --journey <block commit, live keystroke> --launches 3` on the Windows PC, screen unlocked; output: the JSON/Markdown report in `out/reports/perf-campaign/` with the per-patch post/receipt/ready gaps. Quoted in the PR body; stop and report if it fails.
- E1 to E4: unit tests (`test/host/previewTiming.test.ts` fake timers, `test/page/runtimeContentPatch.test.ts`, `test/core/protocol/`, maybe `test/host-web`); E1 first test must fail on the old code (run it before the change and keep the failing log line).
- E5: before/after `just perf-campaign` with the reload count and, if absent, a no-rest parameter (`--rest-seconds 0` may already give "no wait at rest": check `perfCampaign.ts`/`perfLaunch.ts` before adding a new flag). "Before" = base + measuring part only.
- E6: `just check`, `just preflight` (static + security on Windows), `just requirements-update`, okfreq validate with `--check-links`.
- Cannot be shown: CI-only heavy jobs (integration, acceptance, perf run on main/heavy dispatch); load under 20 % is a condition of the machine, not controllable; the study's reloads under load are not reproduced on purpose; no image.
