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

## Series 3 (2026-12-28)

9. desk-Q9 (chat): chat; selection or open document sent as context; "ask the agent" on a comment;
   **plus the agent told automatically of each new comment**.
10. desk-Q10 (planning surface): **not decided yet**; v1 anticipates nothing.
11. desk-Q11 (embed gaps in v1): **image paste** and **HTML export**. No Git change bars, no
    PlantUML with Java.
12. desk-Q12 (machines): the owner can try the app on Windows, a Mac and a Linux.

## Owner's addition (2026-12-28/29, unprompted, translated)

13. Performance is a challenge to meet: "the current sport is reimplementing in Rust or Blood
    (https://github.com/anomalyco/blood). So the app must be small, use little RAM (under 100 MB),
    cold start under 1 s", with "instant editing: a virtualized live-preview editor draws only visible
    lines; a 20,000-line note stays responsive" (wording of the Bloodnote README). Not yet settled:
    how these weigh against reusing the Studio (desk-Q13 restatement is no longer final).

## Facts read (2026-12-29)

- Studio renders the whole document in the DOM; no virtualization found in `src/page`. On a 2 MB
  document in VS Code: first readable content about 1 s, all diagrams 8.6 s, block open 213 ms
  (`docs/performance/2026-12-19-performance-analysis.md`).
- Blood: pre-alpha language; desktop UI draws on the GPU, no webview found; macOS Apple Silicon
  only, Windows experimental.
- WebView2 alone is reported near 80 MB (one project's trials, not a clean measure).
14. Owner (2026-12-29), translated: "I have no opinion on Tauri, you are free to do the
    optimizations you want; you may even rewrite the whole renderer in Rust if you wish." This lifts
    desk-Q7 ("Tauri in any case"): the technology is the team's choice. The performance targets of
    point 13 stand.
15. Owner (2026-12-29), translated: "OK, you will do the measurements later. For now, note these
    hard performance criteria." Points 13 are hard criteria. No study or CR is started. The
    definitions and budgets proposed in desk-Q15 are not confirmed.
