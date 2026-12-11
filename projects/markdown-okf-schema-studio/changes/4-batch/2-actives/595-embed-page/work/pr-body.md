## Summary

A web application must be able to show the Studio's editor page the way it shows any other widget: in an `iframe sandbox="allow-scripts"` (no `allow-same-origin`) filled through `srcdoc`, with no second page to serve and no file loaded by URL. From that opaque origin the browser refuses ES modules, `import()`, `fetch`, fonts and workers by URL, so everything the page runs or shows has to arrive as text written into the page.

This is the second of four changes that make the Studio embeddable (context: issue #413). It makes the page able to live in that frame and builds every asset as a text module. The web host that uses them and the public API come in the next change. The VS Code extension does not change: same page, same CSP, same files in the VSIX.

## Deliverables

The page picks its transport, and a pure assembler turns the page shell into a self-contained document:

```mermaid
flowchart LR
  B[buildPreviewWebviewHtml<br/>inline mode] -->|placeholders| A[assembleStandalonePage]
  M[out/embed/page/index.js<br/>one module per asset] -->|asset text| A
  A -->|srcdoc| F[sandboxed iframe<br/>standalone CSP]
  F -->|studio-page envelope| P[window.parent]
```

- A frame transport (`createFrameTransport`): posts to the parent in an envelope `{ channel: "studio-page", kind, payload }`, hears only messages whose source is the parent frame, and hands its saved state to the parent. `main.ts` uses it when `acquireVsCodeApi` is absent.
- An inline mode of `AssetResolver`: the builders write an inert placeholder (same marker attribute as today) where they write a bundle URL, and `assembleStandalonePage` replaces each with an inline nonce `<script>` or `<style>`.
- `scripts/embed-page-assets.mjs` writes ES modules under `out/embed/page/`, one per asset (`runtime`, `styles`, `katex`, `mermaid`, `plantuml`, `vega`, `excalidraw`, `drawio`, `render-worker`), an index that imports each lazily, and the list of bundled npm packages next to each.
- A standalone CSP (nonce-only scripts and styles, `data:` fonts and images, everything else `'none'`, no `eval`, no WebAssembly compilation).
- Chromium tests that run every engine in a sandboxed `srcdoc` frame under a host policy, with no request leaving the frame.

Sizes of the asset modules, as printed by the new Chromium test (bytes, gzip):

| asset | bytes | gzip |
| --- | --- | --- |
| runtime | 573913 | 188471 |
| styles | 240153 | 41816 |
| katex | 368894 | 264108 |
| mermaid | 5564639 | 1608611 |
| plantuml | 3344241 | 1029641 |
| vega | 894708 | 306828 |
| excalidraw | 1652953 | 744056 |
| drawio | 9242411 | 4168069 |
| render-worker | 3962025 | 748134 |

## Changes

- `src/page/frameTransport.ts`, `src/core/protocol/framePage.ts` (channel and state-element constants), `src/page/main.ts`.
- `src/host-api/assetResolver.ts` (`inlineBundles`), `src/session/webview.ts`, `webviewScripts.ts`, `src/core/render/mathRenderer.ts`, and the three status-page call sites (`pageDocument.ts`, `rendering.ts`, `sessionFactory.ts`).
- `src/core/preview/standalonePage.ts`: the pure assembler. It replaces only placeholders that carry the page nonce, escapes `</script`, `<!--` and `</style` in asset text, and puts the engines after the runtime (inline scripts cannot defer).
- `src/core/security/csp.ts`: `createStandaloneContentSecurityPolicy`.
- `src/page/modules/drawioPrologue.ts`, `drawioPreview.ts`: an in-memory storage stand-in installed only when reading the real storage throws, and given back afterwards.
- `esbuild.mjs`, `scripts/drawio-bundle.mjs`, `scripts/embed-page-assets.mjs`, `.vscodeignore` (`out/embed/**`), `scripts/visual-scope-paths.txt`.
- Requirements: new SwRS TRUST-096, TRUST-097, DIAG-144 and MYST-103 (status `proposed`, under existing StRS), with their markers, and a log entry.

## Impacts

No visual change in VS Code and no user-facing change: the VS Code page HTML holds no placeholder and no page-state element, and the VSIX keeps the same files. The standalone page has no host yet; the theme contract (light and dark token sets, theme change without reload) is the next commit of this change.

## Blast radius

Grade: 2. The builders and the draw.io prologue are shared with the VS Code page, so a regression would show there; the inline branch is taken only when the resolver sets `inlineBundles`, and a revert restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code): frame transport, assembler and inline builders, draw.io prologue, `.vscodeignore` contract, visual scope, and the Chromium sandboxed-frame test (added to `test:breakout`)
- [ ] Requirements: four SwRS added, markers in code and tests, `just requirements-update` run
- [x] Changelog: No user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Internal references

Part 2 of 4 of the embeddable Studio request. Overlap with the Copilot canvas item on the `package.json` test lists (`test:breakout`): whichever lands second rebases.
