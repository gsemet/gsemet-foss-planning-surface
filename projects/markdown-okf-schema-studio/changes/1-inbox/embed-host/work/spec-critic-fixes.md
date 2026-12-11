# Spec-critic fixes (apply each, or say why not; never against 02-answers.md)

1. `limited`: the session refuses the edit-mode messages (R4); Evidence 1 matches.
2. `dispose()` follows embed-Q15; the flush runs whatever has the focus (do not rely on `runSaveCommand` needing a focused preview).
3. Ctrl/Cmd+S follows embed-Q16.
4. Edit button absent in `limited` and `readonly` (embed-Q17), also in the matrix.
5. The worker source module comes from part 2 (R1); consume it.
6. Add `src/host-web/` to the browser check; state the build step and asset lookup the Chromium tests and part 4 share.
7. Add `src/host-web/` and `test/host-web/` to `scripts/visual-scope-paths.txt`, and the new Chromium tests to `test:breakout`.
8. StRS and SwRS are created `proposed`, never `draft` (R6).
9. Name the StRS acceptance and the bench-rule change (`ACCEPTANCE_OUTSIDE_VSCODE`, "Benches"), approved in embed-Q14 (R6).
10. Match part 1 on `schemaFiles` and `paths` (R2); state what `canonicalPath`, `sourceExists` (true for the shown document), `userName` and a file's `stat` answer in the web host.
11. Clipboard: add copy and paste checks to Evidence 2, reading included (R5).
12. Keys: drop "unchanged" (a re-sent `keydown` is synthetic); add a browser-shortcut case to the key test.
13. Evidence 1: a `.comments.json` path is never passed to `read` or `list`.
14. Note the overlap with backlog item 544 on `HOSTS` and the `test:unit` glob (R10).
