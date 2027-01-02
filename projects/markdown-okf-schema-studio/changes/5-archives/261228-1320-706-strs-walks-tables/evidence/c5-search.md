# C5: no walk posts a page message, sets a hook, or calls a controller or a session

Files: every test file with a table 'Tested by' or 'Accepted by' marker.

    grep -rnE "postMessage|dispatchMessage|__test|testHook|acquireVsCodeApi|\.controller|Controller\b|session\.|Session\b|executeCommand|__okf|window\.__" <files>

- test/integration/acceptance/table-editing.acceptance.ts
- test/integration/realInput/blockKeys.ts
- test/integration/realInput/editorWidgets.ts
- test/integration/realInput/tableInContainer.ts
- test/integration/realInput/tableInsertSlash.ts
- test/integration/tableMoves.ts
- test/integration/tableStructureReal.ts
- test/walks/tables.test.ts

Matches:
none
