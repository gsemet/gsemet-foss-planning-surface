# Desktop app: browse an OKF bundle and edit Markdown with your agent

Type: feat. Filed 2026-12-28 at the owner's request. Request: [intake](intake/request.md).

## Intent

A complete desktop application on Windows, macOS and Linux to open an OKF bundle, view and navigate
it, and edit a Markdown document together with one's own agent. Later: a planning surface. The
request named Tauri; the owner has since left the technology to the team (answer 14).

Wanted as the next batch; nothing joins the running batch-16.

## Hard performance criteria (owner, 2026-12-29)

A version that misses one of them is not done.

| Criterion | Target |
| --- | --- |
| Memory | under 100 MB of RAM |
| Cold start | under 1 s |
| Long documents | a 20,000-line note stays responsive; a virtualized live-preview editor draws only the visible lines; editing is instant |
| Size | the application is small (no figure given) |

Measurements come later; nothing is measured yet, and the architecture is not chosen.

Definitions proposed by the Griller, **not yet confirmed** by the owner:

- Memory: all the application's processes, webview included, the agent excluded, one 20,000-line
  text document open; with diagrams, measured and reported.
- Cold start: up to the first readable text.
- Responsive: a keystroke shows in under 50 ms.
- Options to measure: the current Studio as it is in Tauri (baseline); the Studio with virtualized
  rendering; a Rust core with a CodeMirror 6 editor; a text-only native Rust trial.

## What already exists (read on 2026-12-28)

- The embeddable Studio (`createStudio`, `src/host-web/`, `docs/embed/README.md`): rendering, block
  editing, comments stored in the Markdown, undo; text in, `onChange` out. The application does the
  reading and saving.
- Left out of the embed: Git change bar and diffs, image paste, PlantUML with Java, side-by-side,
  HTML export, `.comments.json` threads.
- A file-based loop with an agent: the `review` skill (watch and reply in comment threads) and the
  Copilot canvas (`src/node-services/copilotCanvas/`: revision check, merge of outside edits,
  drafts).
- Not there: open a folder, tree, search, bundle navigation, file watching and writing, agent link,
  installers.

## Risks

- Only Chromium is proved. Tauri uses WKWebView (macOS) and WebKitGTK (Linux); the Studio page is a
  `srcdoc` iframe, and the canvas saw macOS WKWebView cancel `about:srcdoc` navigation.
- No Rust toolchain on the owner's machine.
- The Studio renders the whole document in the DOM: no virtualization found in `src/page`. On a 2 MB
  document in VS Code, block open took 213 ms and all diagrams 8.6 s
  (`docs/performance/2026-12-19-performance-analysis.md`).
