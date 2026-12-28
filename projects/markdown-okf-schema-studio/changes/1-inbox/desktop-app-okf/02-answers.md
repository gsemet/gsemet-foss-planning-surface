# Answers

Short name: `desk`

Grill in French, recorded in English.

## Series 1 (2026-12-28)

1. desk-Q1 (audience), owner's own words, translated: "The app must work when I open a bundle, or a
   folder holding one or several bundles, or no bundle. It must let one open one or several Markdown
   files and navigate in them. The app is the first step towards what I call a planning and thinking
   surface based on Markdown files. Mac, Windows and Linux support must be assured."
2. desk-Q2 (agent): **integrated chat over ACP** (not the recommended file-only option).
3. desk-Q3 (navigation): tree, search, links, front matter, **plus backlinks and filters by `type`
   and fields**.
4. desk-Q4 (home): **this repository**, `apps/desktop`, built from the sources.

## Series 2 (2026-12-28)

5. desk-Q5 (agents): **generic ACP client** with a configurable command, proved with Claude Code and
   Copilot CLI. The agent is already installed and signed in; the app handles no key.
6. desk-Q6 (agent edits): **free writing**: the agent writes under its own permission settings, the
   app reloads the file. No in-app approval flow and no change marks in v1.
7. desk-Q7 (webview risk): **Tauri in any case**; the Studio is adapted to WebKit if needed.
8. desk-Q8 (signing): macOS signed and notarized from the first version; Windows through SignPath
   once accepted, unsigned until then; Linux AppImage and deb.
