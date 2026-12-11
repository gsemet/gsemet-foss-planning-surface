# Spec-critic fixes (apply each, or say why not; never against 02-answers.md)

1. Section 9, last bullet: shipping the worker as a text module is part 2's work (R1); say what part 1 produces and where, and keep the sibling specifications consistent.
2. Sections 7 and 8: state what part 3 must do (omit `schemaFiles` or not, what `HostPaths` it implements), matching R2 and the embed-host specification.
3. Section 7: without `mtimeMs`, a changed schema shows at `refresh()` (R2); fix the "seen at the next prepare" claim.
4. Section 7: a `$ref` to an existing file outside the schema folder is refused as with Node (R2), including under the preload.
5. Evidence 4 and 5: name the browser bundle's output path, which step or test builds it in `check` and in the visual job, and add the new test to `test:breakout`.
6. Section 10: add `scripts/check-browser-build.mjs` and `tsconfig.browser.json` to `scripts/visual-scope-paths.txt`.
7. Section 3: `PlantUmlProcesses` gains `environment` and `platform` too.
8. Section 9: the worker's `FileSystem` carries the host's `homeFolder` and `caseInsensitivePaths`.
9. Commits: `build` is a type, not a scope; state the commit types and the CHANGELOG line per the guidelines (R9).
10. Section 7: a host that wants no schemas needs a way to say so, or note backlog item 544 for update.
11. Delete or explain "No new CI job (brief extra)" and "a host matrix or a default matrix".
