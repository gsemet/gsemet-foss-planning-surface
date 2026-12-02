# Progress report, batch-11 (Chief of Staff, 2026-12-02)

Batch-11 delivered eleven change requests and the release v1.14.0, and now carries a fix and the patch release v1.14.1.

- **v1.14.0 (CR-538, abandoned for v1.14.1):** tag `v1.14.0` on `afe15734`, GitHub release, VS Code Marketplace and Pages published; Open VSX refused the package: "Potential secret found in extension/out/bundle/excalidrawPreview.js:1 (rule: gcp-api-key)", a public Firebase key that `@excalidraw/excalidraw` carries and the bundle inlines. Open VSX had also been in read-only mode earlier the same day. The registries are out of step: Open VSX stays at 1.13.0.
- **The fix (CR-539, in progress):** the Firebase config removed from the Excalidraw bundle at bundling time, and a guard that scans the whole VSIX with gitleaks rules before the tag (`npm run package`, `just check`). The owner merges its pull request.
- **Diagrams (in v1.14.0):** Excalidraw and draw.io drawn natively; Mermaid, PlantUML and Vega kept in external files; PlantUML `!include`; chart colours that follow the theme.
- **Other items of v1.14.0:** the reader's scroll kept after a layout change, a code block caption shown once, the security scan CI job and the HOL findings fixed, split heavy CI jobs, the Dependabot updates, six site retouches.
- **Next:** a gitleaks set-up on the repository and on the built VSIX (P1 in the backlog); two feature clips (draw.io and Excalidraw from a file; Mermaid, PlantUML and Vega from files) filed in the inbox; a flaky visual test (`readerScrollInChromium`) filed; the find bar's scroll rest filed; the local integration and acceptance runs on Windows filed.

State of `main`: `afe15734`, CI green. Owner actions: private vulnerability reporting is still off in the repository settings (the `SECURITY.md` report link does not work until it is on); the announcement thread stays the owner's.
