# Local runs of round 1 (Windows 11, installed VS Code, worktree on base chantier/batch-12/cr-558, uncommitted)

Paths are written `<worktree>`.

## Guard, red against the unchanged checkboxToggle.test.ts

`fnm exec -- node --test out/test/build/checkboxToggleRenderWait.test.js` (after `npm run compile`):

```text
✖ CR-564: checkbox-toggle waits for the page to show its render, not only the host
  AssertionError [ERR_ASSERTION]: the render wait asks that the page reported ready
    actual: 'async function waitForCheckboxRender(document: vscode.TextDocument): Promise<void> {\n  await waitForRender(document, (html) => html.includes("myst-checkbox"));\n}'
    expected: /&& preview\.webviewReady\b/u
ℹ tests 1
ℹ pass 0
ℹ fail 1
```

## Real window: which renders are content patches

`npm run test:integration -- --trusted-only` with `STUDIO_REAL_INPUT_SCENARIO=stress`,
`STUDIO_STRESS_SCENARIOS=checkbox-toggle`, `STUDIO_STRESS_REPEAT=3`, and a temporary log line of
`previewState()` after each of the four waits (removed afterwards). Round 1, fields kept:

```text
wait 1: requestId 2, shownRequestId 2, webviewReady true, htmlAssignments 4, contentPatches 0
wait 2: requestId 3, shownRequestId 3, webviewReady true, htmlAssignments 4, contentPatches 1
wait 3: requestId 4, shownRequestId 4, webviewReady true, htmlAssignments 4, contentPatches 2
wait 4: requestId 5, shownRequestId 5, webviewReady true, htmlAssignments 4, contentPatches 3
```

Rounds 2 and 3 show the same pattern. `stress: 3 round(s) passed`.

## Real window: the timeout of the first wait

Same command, 1 round, with the wait's HTML condition temporarily made never true (reverted):

```text
STEP failed: real-input (30391 ms): stress round 1/1, scenario checkbox-toggle: Error: Timed out waiting for the page to show the checkboxes of the current document version. Host reports: {"documentUri":"file:///<worktree>/test/integration/fixtures/checkbox-e2e-UuFio3/tasks.md","phase":"ready","status":"success","documentVersion":1,"requestId":2,"shownRequestId":2,"webviewReady":true,"deferredWorkPending":false,"htmlAssignments":4,"contentPatches":0,"expectedVersion":1,"panelActive":true}
```

## Real window: final code

Same command, `STUDIO_STRESS_REPEAT=5`, no temporary edit:

```text
PASS stress 1/5 checkbox-toggle (1665 ms)
PASS stress 2/5 checkbox-toggle (1199 ms)
PASS stress 3/5 checkbox-toggle (1253 ms)
PASS stress 4/5 checkbox-toggle (1322 ms)
PASS stress 5/5 checkbox-toggle (1314 ms)
stress: 5 round(s) passed
```

These local rounds are not the proof of the flake fix: the 30 stress rounds on CI are.
