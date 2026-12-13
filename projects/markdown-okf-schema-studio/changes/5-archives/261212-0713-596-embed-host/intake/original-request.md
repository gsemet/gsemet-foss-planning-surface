# Make the Studio embeddable in a web application

Relayed by T3 thread dee8fde1-2ea1-4500-9d54-1400bc73b663, on the owner's behalf (the session that will do the integration). Scheduling it asks for: right after the performance tests, and before any rework that may follow them.

## Need

A web application (React and Vite, also shipped as an Electron app) must be able to display and edit a Markdown file with the Studio, as it would with any text editor: text in, changes out. The files live on a remote server and are read asynchronously. The VS Code extension must not change behaviour.

## Expected API (names are free)

```ts
const studio = await createStudio(container, {
  path: "docs/guide.md",          // POSIX, relative to the project root
  text,
  readOnly: false,
  theme: "dark",                  // "light" | "dark"
  userName: "Ada",                // optional: comment author, else "Anonymous"
  files: {
    read(path): Promise<string | null>,
    list(dir): Promise<{ name: string; type: "file" | "directory" }[]>,
    url(path): Promise<string | null>,                     // image or media
    find?(pattern: string, limit: number): Promise<string[]>,
  },
  onChange(text),                 // full text; the host saves it itself
  onOpen(target),                 // link click: { file, line? } or { url }
});

studio.setText(text);             // the file changed elsewhere
studio.setTheme(theme);
studio.setReadOnly(value);
studio.refresh();                 // re-reads images, schemas and linked files
await studio.dispose();           // emits the last onChange, then resolves
```

Everything else is internal to the Studio: host, session, page, iframe, rendering, schemas, undo, keyboard shortcuts, preferences. The consuming application implements no `HostServices` port, provides no settings and does not speak the page protocol.

## Contract

- `read` resolves `null` when the file does not exist, and rejects when it exists but cannot be read as text (binary, too large, refused). The Studio never reads bytes.
- The Studio never asks for a path outside the root; a link that leaves it is unavailable.
- Without `find`, the Studio searches only the document's folder. It never crawls the whole project with `list`.
- `url` returns a short-lived `http(s)` or `data:` URL: it is used only in `img`, `video` and `audio` (no `fetch`), and the Studio asks again when loading fails.
- `setText` with the current text does nothing. On a conflict with an edit in progress, the edit is kept and a notice offers to reload: nothing is overwritten silently.
- No input is lost: `dispose()` emits the block being edited before it resolves.
- The Studio shows its own messages, confirmations and file pickers (built on `list` and `find`), or hides the related buttons.
- Keys the Studio does not handle are handed back to the host.

## Conditions it must work under

- Host CSP (desktop app): `script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval'` (no `eval`), `font-src 'self' data:`, `worker-src 'self' blob:`, `style-src 'self' 'unsafe-inline'`. The web version may have none.
- Host files are served without CORS headers.
- Editor page isolated: `sandbox="allow-scripts"` without `allow-same-origin`, content provided through `srcdoc`, no separate page to serve.
- **The package loads no file by URL.** From that isolated origin, the host's ES modules, `import()`, `fetch`, fonts and workers are refused. Page code, styles, fonts (as `data:`) and diagram engines live in the package's JS, loaded by the host with `import()`, then injected into the page (inline scripts with a nonce) or into a `blob:` worker.
- The page's own CSP does not use `'self'` (it designates nothing there); it allows the origins of the URLs returned by `url()`.
- Standard Vite build, no plugin or configuration.
- Nothing is loaded before the first `createStudio`. Mermaid, KaTeX, Vega and PlantUML only when the document contains them. Several instances share one engine, and MyST rendering runs in a worker.

## What it touches in the Studio (observed on `main` 170f3d3d)

1. A complete browser host, starting from `host-memory` (partial: its test builds it with `as unknown as HostServices`), with undo and redo, which VS Code provides today.
2. `SchemaFiles` and `paths` are synchronous: preload or make them asynchronous.
3. Browser build. Trial: the session and the MyST engine compile with `platform: "browser"` (1.65 MB, 515 KB gzipped) when `node:path` is replaced as `core/path/hostPath.ts` intends. Uses of `process.env`, `process.platform` and `Buffer.from` remain. Limit: trial without the MyST patches and with one unresolved module set aside (stale local `node_modules`).
4. The page: `src/page/main.ts` hard-wires `acquireVsCodeApi()` (`HostTransport` is already injectable); Mermaid ships as split ES modules; KaTeX fonts are loaded by URL; theme (`--studio-*`, `vscode-*` classes).
5. The session: `workspace.findFiles` (links by name, `.bib` files), `ui.pickFile`, `ui.confirm`, `ui.showWarning` and the clipboard need a browser answer.
6. A package installable from a GitHub release (ESM, `.d.ts`, licences).

## Expected proof

A sample application built with Vite, served with the CSP above and without CORS, with in-memory files and latency: open, edit, `onChange`, undo, copy and paste, relative image, expired image URL, KaTeX formula, Mermaid, front matter schema, `setText` during an edit, `dispose` then recreate. With the measured package size.

## Out of scope for the first version

Pasting an image, Git, PlantUML with Java, side-by-side source and preview, HTML export.

## To decide on the Studio side

draw.io, Excalidraw and the built-in PlantUML (3.3 MB on its own) in the first version?
