# Embeddable Studio 2/4: a standalone, self-contained editor page

Part 2 of 4 of "Make the Studio embeddable in a web application".

## Goal

The editor page runs outside a VS Code webview, in an iframe `sandbox="allow-scripts"` without `allow-same-origin`, filled through `srcdoc`, and loads no file by URL.

## In this part

- `src/page/main.ts` no longer hard-wires `acquireVsCodeApi()` (`HostTransport` is already injectable).
- Page code, styles, fonts (as `data:`) and every diagram engine (Mermaid, KaTeX, Vega, built-in PlantUML, draw.io, Excalidraw) are available as JavaScript that a host injects (inline scripts with a nonce, or a `blob:` worker); Mermaid's split modules and the KaTeX font URLs go. Each engine is loaded only when the document needs it.
- A theme contract for a host that is not VS Code (`--studio-*` variables, `vscode-*` classes), light and dark.
- Works under the CSP of the request (no `eval`, no `'self'`).
- Engines that expect an origin (storage, workers, fonts by URL) work in the opaque origin; draw.io is the one to prove first.

## Not in this part

Core and session portability (part 1), the web host and public API (part 3), the package and sample application (part 4).

## Shared by the four parts

The full request is [intake/original-request.md](intake/original-request.md); the owner's decisions are in [02-answers.md](02-answers.md).
The four parts form one stack, in this order: `embed-core`, `embed-page`, `embed-host`, `make-the-studio-embeddable-in-a-web-appl` (package and sample application).
Every part keeps the behaviour of the VS Code extension unchanged and passes review on its own.
While specifying, run no build, test or browser: this machine is being measured by the performance study.
