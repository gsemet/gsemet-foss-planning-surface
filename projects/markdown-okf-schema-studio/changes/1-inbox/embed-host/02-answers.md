# Answers

Short name: `embed-host`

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
