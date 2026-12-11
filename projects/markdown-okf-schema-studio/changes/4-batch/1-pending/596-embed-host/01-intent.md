# Embeddable Studio 3/4: web host, createStudio and three modes

Part 3 of 4 of "Make the Studio embeddable in a web application".

## Goal

A complete browser host and the public API: `createStudio(container, options)` displays and edits one Markdown file, text in, changes out. The consuming application implements no port, provides no settings and does not speak the page protocol.

## In this part

- A web host (starting from `src/host-memory`, partial today) over the application's `files` (`read`, `list`, `url`, optional `find`), with no file write.
- The API and contract of the request: `setText`, `setTheme`, `refresh`, `dispose`, `onChange`, `onOpen`, keys handed back, no path outside the root, no input lost, conflicts never overwritten silently.
- Three modes instead of the request's `readOnly` boolean (answers embed-Q5 and embed-Q9): `readonly`, `limited`, `readwrite`, changeable at run time.
- Undo and redo, which VS Code provides today.
- Browser answers for `workspace.findFiles`, `ui.pickFile`, `ui.confirm`, `ui.showWarning` and the clipboard, or the related buttons are hidden.
- Comments stored in the Markdown; `.comments.json` threads are not shown (embed-Q4).
- Preferences kept in the host page's `localStorage` (embed-Q7).

## Not in this part

The installable package, its release and the sample application (part 4).

## Out of scope for the first version

Pasting an image, Git, PlantUML with Java, side-by-side source and preview, HTML export.

## Shared by the four parts

The full request is [intake/original-request.md](intake/original-request.md); the owner's decisions are in [02-answers.md](02-answers.md).
The four parts form one stack, in this order: `embed-core`, `embed-page`, `embed-host`, `make-the-studio-embeddable-in-a-web-appl` (package and sample application).
Every part keeps the behaviour of the VS Code extension unchanged and passes review on its own.
While specifying, run no build, test or browser: this machine is being measured by the performance study.
