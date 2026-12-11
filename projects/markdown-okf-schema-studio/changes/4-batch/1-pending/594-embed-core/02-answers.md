# Answers

Short name: `embed-core`

Copied from the grill of the whole request (short name `embed`, folder of part 4), 2026-12-11. References `embed-Q<n>` are those answers.

While specifying, run no build, test or browser: this machine is being measured.
## Series 1 (2026-12-11)

1. embed-Q1: **Engines in v1.** All three: draw.io, Excalidraw and the built-in PlantUML, each a separate chunk of the consuming build.
2. embed-Q2: **Issue 413.** This CR absorbs `browser-capable-host` (https://github.com/gsemet/markdown-okf-schema-studio/issues/413); the old CR is closed. The standalone harness (web-host-Q2) becomes the Vite sample application.
3. embed-Q3: **Split.** Four stacked CRs: (1) core and session build for the browser; (2) standalone page (transport, theme, fonts, engines loaded without URL); (3) web host, `createStudio`, undo/redo; (4) package on the GitHub release and sample application under the CSP.
4. embed-Q4: **`.comments.json` threads.** Not shown ("Non affichés"): the web application ignores the sidecar file; the API gets no write.

## Series 2 (2026-12-11)

5. embed-Q5: **Three modes**, not a boolean (owner, verbatim): "il faut 3 etats: - readonly pur - limited (checkbox, radiobutton, comments) => bouton edition desactivé - readwrite => bouton edition activé". This replaces `readOnly` / `setReadOnly` of the request (names free).
6. embed-Q6: **Browsers.** Chromium (Electron, Chrome, Edge) is proved; Firefox and Safari are neither blocked nor claimed.
7. embed-Q7: **Preferences** survive a reload: the Studio keeps them in the host page's `localStorage`, with nothing asked of the application.
8. embed-Q8: **Support level.** Experimental, published with every release, same version number as the extension; the API may change between releases, breaks noted in the release notes.

## Series 3 (2026-12-11)

9. embed-Q9: **Limited mode** is VS Code's reading (preview) mode without the edit button: checkboxes, radio buttons, comments and every other write gesture reading mode already offers.

10. embed-Q10: **Enough grilled.** Specify, for the running batch ("Batch en cours (batch-14)").

Destination: running batch batch-14.

## Spec critic (2026-12-11)

Spec critic: yes, because the change spans several areas and fixes a public API and host behaviour.
Also check this specification against the three sibling parts (folders embed-core, embed-page, embed-host, make-the-studio-embeddable-in-a-web-appl, beside this one): work claimed twice, work no part claims, and promises one part makes about another that the other does not keep.
Run no build, test or browser: this machine is being measured.

## Series 4 (2026-12-11, on the specifications)

11. embed-Q11: **Mode change during an edit.** The Studio saves the typed text first, then changes mode.
12. embed-Q12: **Undo after `setText`.** The history is cleared: the application's text is the reference.
13. embed-Q13: **Undo step.** As in VS Code: one step per autosave.
14. embed-Q14: **StRS.** Approved: a new StRS "Embed the Studio in a web application", drafted by part 3 (`embed-host`) and proved by the sample application in Chromium (outside real VS Code, with the bench exception that needs).

## Series 5 (2026-12-11, on the spec critic's findings)

15. embed-Q15: **`dispose()` with an unresponsive page** (flush bound exceeded): `dispose()` rejects and the instance stays; nothing is lost silently.
16. embed-Q16: **Ctrl/Cmd+S**: the Studio writes the open block (`onChange`), then hands the key back to the application.
17. embed-Q17: **Edit button** in `limited` and `readonly`: absent.
18. embed-Q18: **KaTeX and the code highlighter** may sit in the render worker and load at the first `createStudio` in v1; the worker size is reported on its own line. KaTeX styles and fonts stay a lazy chunk.
19. embed-Q19: **Desktop application** loads its pages over http(s) or a scheme that behaves like it: Chromium over http is the proof.
20. embed-Q20: **Package name**: `markdown-okf-schema-studio-embed`.

## Griller's rulings on technical points (2026-12-11, open to the owner's change at review)

R1. The text module of the browser render worker is emitted by part 2 (a row of its asset table and index); part 1 makes the code build for the browser, part 3 puts it in a `blob:` worker, part 4 only packages it.
R2. `schemaFiles` and `paths`: preload approach; part 1 says exactly what the web host must provide or leave absent, and part 3 matches it. Without modification times, a changed schema shows at `refresh()`. A `$ref` to an existing file outside the schema folder is refused as in VS Code.
R3. The browser path module is written in the repository, no new dependency; one worker file is fine in part 1; part 1 adds no SwRS.
R4. In `limited`, the session also refuses the messages only edit mode sends, as it refuses writes in `readonly`.
R5. Unhandled keys are re-sent as a `keydown` on the container (a synthetic event: say so). Omitted `mode` means `readwrite`. A refused clipboard keeps the existing "Could not copy." message; part 3 or 4 proves copy and paste.
R6. The StRS and its SwRS are created `proposed` by part 3 in `lifecycle-sync`, with the bench exception in part 3, accepted by part 3's Chromium tests; part 4 moves or adds the acceptance to the sample-application scenarios. Part 2's SwRS take existing parents. Part 4 creates SwRS only for what is its own.
R7. Before the first `createStudio`, the application downloads a thin entry only; host, session and core load on the first call. Part 4 adds one smoke scenario under the Vite dev server. Part 4 measures sizes and enforces no maximum.
R8. `out/embed/**` in `.vscodeignore` belongs to part 2; `docs/embed/**` and `examples/**` to part 4. The VSIX keeps the same files.
R9. CHANGELOG, commit types and CI jobs follow the project's guidelines (`pull-request.guidelines.md`, `ci.guidelines.md`). Mermaid and KaTeX in the VSIX do not change. The page's saved state goes through the parent.
R10. Backlog item 544 (Copilot canvas) touches the same lines (`HOSTS`, the `test:unit` glob, CI): note the overlap; whichever lands second rebases.

## Series 6 (2026-12-11)

21. embed-Q21: **`setMode` with an unresponsive page** (leaving `readwrite`, flush bound exceeded): `setMode` rejects, the mode stays `readwrite`, the typed text is kept; same rule as `dispose()`.

## Griller's closing rulings

R11. The `embed` CI job (part 4) runs on every pull request, as its specification proposes.
R12. `noSchemaFiles` (part 1) stays: small, tested, and it answers backlog item 544.
R13. The comment on issue 413 is a draft in part 4: it is shown and posted by the Chief of Staff, with the owner's approval, once the stack merges. It is not a specification question.
