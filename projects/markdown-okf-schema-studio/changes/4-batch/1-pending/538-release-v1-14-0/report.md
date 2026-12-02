# Progress report, batch-11 (Chief of Staff, 2026-12-02)

Batch-11 delivered eleven change requests, all merged by the owner by rebase, in four stacks. Spent: about $65 of $180.

- **Diagrams:** Excalidraw drawn natively in the preview on a common diagram renderer (CR-527); draw.io drawn natively with the official viewer bundled, loaded only on pages with a draw.io diagram (CR-535, issue #557); the integration of Mermaid, PlantUML and Vega aligned: a directive naming a file, an image link that draws the diagram, and the options `:alt:`, `:width:`, `:align:`, `:caption:`, `:name:` (CR-528); charts and diagrams take the theme's colours in light and dark, including Sankey and treemap labels (CR-536).
- **Reading:** the reader's scroll is kept after a layout change such as an image loading (CR-532). A known rest: a scroll the page makes itself in the frame of a height change (the find bar's next match) is still taken back; filed as an inbox item.
- **Rendering fixes:** a PlantUML `!include` resolves next to the diagram's own file (CR-526); a code block caption given as an inline option with Markdown shows once (CR-537).
- **Security:** a security scan CI job and the HOL scan findings fixed: `SECURITY.md`, the Dependabot configuration, `.codexignore`, a Codex plugin manifest (CR-529, issue #556). Owner actions in the repository settings: private vulnerability reporting (still off), Dependabot security updates and secret scanning with push protection (on).
- **CI and tooling:** the heavy CI jobs split in parts and the visual jobs run on a pull request only when they change their input (CR-530); the independent steps of `just check` run at the same time and the local dev judges (CR-534); the requirement tooling on okf-schema 0.19.0 (CR-533).
- **Dependencies:** the npm, Python and GitHub Actions updates of eight Dependabot pull requests taken by hand in one change (CR-537); `@types/node` majors and `@types/vscode` ranges held out of Dependabot.
- **Site:** six retouches to the published site pages.

State of `main` at 635af780: the CI run of the push shows all heavy jobs green except the `visual` part 1 job (`readerScrollInChromium`, a key reached the page after the hold started), re-run once on 2026-12-02. Known gaps carried by the pull requests: the click on a drawing is proved in headless Chromium only; the local `npm run test:integration` and `npm run test:acceptance` fail on the author's Windows machine, on `main` too (inbox item).
