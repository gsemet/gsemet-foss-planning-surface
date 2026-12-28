# Desktop app: browse an OKF bundle and edit Markdown with your agent

Type: feat. Filed 2026-12-28 at the owner's request. Request: [intake](intake/request.md).

## Intent

A complete Tauri application on Windows, macOS and Linux to open an OKF bundle, view and navigate
it, and edit a Markdown document together with one's own agent. Later: a planning surface.

Wanted as the next batch; nothing joins the running batch-16.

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
