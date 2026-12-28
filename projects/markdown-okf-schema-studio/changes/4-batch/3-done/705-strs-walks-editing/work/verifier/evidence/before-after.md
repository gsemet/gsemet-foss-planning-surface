# CR-705 before and after

Base `1b846272f3541fd998c7fa98ca5a767a62d4823f`, head `8b1b9ce08979895dfac65c97b627a048ca82d1ca`.
The change cannot be seen on screen (no rendering or interface is touched), so there is no screenshot pair.

## One Undo after a block editor session saved twice (real VS Code 1.151.x, Windows, CRLF document)

Scenario `typing-undo-grouping`, its CRLF round: type, wait for the autosave, type more, Ctrl+Enter, one Undo in the text editor.

| Sources | Result |
| --- | --- |
| the four `src/` files as on the base | `failed: real-input/typing-undo-grouping: Timed out waiting for one undo to restore the CRLF document.` |
| head | `passed: real-input/typing-undo-grouping (7142 ms)` |

Reproduce: in a copy of the head, list `typing-undo-grouping` among the single scenarios of
`test/integration/realInput/run.ts`, compile and bundle, then run
`node out/test/integration/run-tests.js --trusted-only` with `STUDIO_REAL_INPUT_SCENARIO=typing-undo-grouping`.
For "before", put the base version of each file of `git diff --name-only 1b846272 8b1b9ce0 -- src` in the copy.

## Undo boundaries at the head (probe added to the same round, in the copy only)

Session A, then session B with two autosaves, then `zz` typed in the text editor, then three Undos:
the first removed `zz` only, the second the whole of session B only, the third session A
(`PROBE: undo boundaries held`).

## Requirement paths (editing scope)

| Count | Base | Head |
| --- | --- | --- |
| Declared paths | 33 | 33 |
| With `@tests_req` outside `test/integration/` | 0 | 33 |
| With `@accepts_req` | 4 | 33 |
| All scopes without "Tested by" | 137 | 104 |
| All scopes without "Accepted by" | 124 | 95 |
