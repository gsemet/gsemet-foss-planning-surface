# Support the Studio editor in GitHub Copilot App Canvas

issue: https://github.com/gsemet/markdown-okf-schema-studio/issues/605

The owner, 2026-12-03 (Chief of Staff session), verbatim: "J'ai ouvert 2 tickets: 605 et 604. On va les griller pour les implémenter directement. La 605 a une branche qui va arriver dans quelques minutes où le dev est presque fini"

## Goal

Open and edit a workspace Markdown document inside a GitHub Copilot App Canvas with the actual Studio editor, not a static HTML export. Reuse the existing page and session code so the canvas has the same block editor, floating toolbar, themes and diagram rendering.

## Prototype evidence

A session-scoped Windows prototype has exercised the real editor, inline and external Vega-Lite, Draw.io, Mermaid, on-disk synchronization for external saves, and a review comment that wakes the Copilot conversation and receives an attributed reply in the same Studio thread. The prototype is not yet a supported installation or a general-purpose document picker.

## Expected behavior

- Document how to build, enable and open the canvas without private session files or machine-specific paths. State the supported platforms and minimum Copilot App/SDK versions.
- Render and edit through Studio and persist edits to the selected workspace file. Refresh from external Markdown and diagram saves; never overwrite a concurrent external change silently. Unsaved buffers in other editors are out of scope.
- Keep file access workspace-scoped, serve only necessary assets, and validate page messages. Establish how the provider behaves for untrusted workspaces and what may leave the workspace.
- Deliver persisted review comment notifications to the owning conversation and support an attributed reply in the same thread when directed to Copilot. Treat comment text and author labels as untrusted; avoid duplicate delivery or reply loops.
- Add reproducible tests for a real edit, external synchronization, and comment delivery/reply. Document limitations of the first supported version before marking the draft ready.

## Separate follow-up

This issue does not require changing the review comment storage format. See https://github.com/gsemet/markdown-okf-schema-studio/issues/604 for Markdown-native anchored threads.

