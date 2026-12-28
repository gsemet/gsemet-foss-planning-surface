# CR-722 description check (PR 864, as posted)

Result: NOT VERIFIED (one stated fact of "Summary" has no proof, and the code says it is false)
Head: d8d5c6856a85dcd51b154a221c2e05193121d848
Failed: D1
Passed: D2 to D7
Wording: 3, at the end.

## Failed

D1: "a disguised path (an encoded `..`, a network path written without a host) or a workspace link leading outside could make it read a Markdown file outside the workspace."
The `..` and the link are proven (verify.md C2, C3, C5). The network path is not: verify.md C1 proves only that `droppedFilePath` now refuses it, never that the previous code read such a file. By the code at 954f4eea it did not:
- A document in a workspace folder: `handleDropFiles` asks `host.workspace.folderOf` (`vscode.Uri.file` in `vscodeHost.ts`) before any read. `node -e` with `vscode-uri`: `URI.file("//server/share/a.md")` gives authority `server`; `URI.file("C:\\ws")` gives authority empty. No local folder holds it, so it is refused. A workspace folder on that server is refused earlier for a host-written address, and a file under it is inside the workspace; leaving it needs a `..` or a link.
- Any other document: `restrictedReads = workspaceFolder === undefined || !trusted` (`previewManager.ts`), so no file is read.
Not run in a VS Code window.
To post: "The extension checked the dropped address too late: a disguised path (an encoded `..`) or a workspace link leading outside could make it read a Markdown file outside the workspace." The refusal of network paths stays stated under "Changes" and in the diagram.

## Passed

D2 (renders): the forge's `body_html` has the seven sections, the mermaid block, both images and six checked boxes; no fold. The posted diagram renders in headless Chromium with the project's `mermaid`: 6 nodes, edges yes/no. Both image URLs answer 200 `image/png`, and their SHA-256 equals `evidence/before-outside.png` (9b0633f6...) and `evidence/after-outside.png` (46d66b17...), on branch `...cr-722-...-assets` at 7801c530.

D3 (look): both images opened. Source lines and preview only; no user name, no home folder. Before shows the "Outside heading" link on line 7, after does not, as the captions say.

D4 (diff, `954f4eea..d8d5c685`, 10 files): each delivered change is mentioned (path normalization and network refusal, real-path check, `..` segment rule, SwRS, CHANGELOG, tests); no claimed change is missing. No `issue:` line, no decision invented or dropped. "Known gaps" holds the two gaps of verify.md "Observations"; the two named checks are in `resource-policy.ts:104` and `previewNavigator.ts:191` (`git grep` at the head).

D5 (`..drafts` and shared callers): `node -e`, root `/w`, file `/w/..drafts/a.md`: base rule `inside=false`, head `inside=true`. That rule gates the preview (`previewManager.sourceAvailable`), image paste (`hostRequests.ts:317`), the image picker (`:272`) and restored panels (`activation.ts:517`). "showed no preview and refused a pasted image" rests on these call sites, not on a window run.

D6 (gates, CI): `gh pr checks 864` at d8d5c68: every run job `pass`, the rest `skipping`. `gh run view 52347446279` (head d8d5c685, attempt 2): the only failures are `acceptance (layout-width)` and its consequences `report`, `checks`. The same test on `main` at db8e5200: verify.md C6. `out/just-check.log` has `check: passed`, with the Driver's note at d8d5c685. Head not moved.

D7 (boxes): tests (verify.md C1 to C5, `coder/r1-base-fail.log`), `requirements-update` (`coder/r1.md` item 4), CHANGELOG (in the diff), local gates and CI (D6), Review (log: `r2 approved at 954f4eea, committed as d8d5c685`).

## Wording

Wording: Deliverables: "A dropped file is now kept only when both its normalized path and its real path are inside a workspace folder." -> "For a document in a workspace folder, a dropped file is now kept only when both its normalized path and its real path are inside a workspace folder."
Wording: Deliverables: "Without the fix, the same drop in a real VS Code window writes a link to the outside file" -> "Without the fix, a drop of such an address in a real VS Code window writes a link to the outside file"
Wording: Test plan: "New or changed tests (they fail on the previous code)." -> "New or changed tests: those of the fix fail on the previous code; the embedded Studio one passes on both, to show its drops still work."
