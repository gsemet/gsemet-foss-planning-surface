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
- A theme contract for a host that is not VS Code: light and dark `--studio-*` token sets (Light Modern and Dark Modern values), a body class and theme kind put on the page in inline mode, and a `themeChanged` message that switches all three with no reload; the forced modes keep working on top. It is written down in `CONTRIBUTING.md`, "The theme of a page".
- A standalone CSP (nonce-only scripts and styles, `data:` fonts and images, everything else `'none'`, no `eval`, no WebAssembly compilation).
- Chromium tests that run every engine in a sandboxed `srcdoc` frame under a host policy, with no request leaving the frame.

Sizes of the asset modules, as printed by the new Chromium test (bytes, gzip):

| asset | bytes | gzip |
| --- | --- | --- |
| runtime | 577884 | 189471 |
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
- `src/page/modules/drawioPrologue.ts`, `drawioPreview.ts` (and the marker files `drawioBundle.markers.ts`, `excalidrawBundle.markers.ts`, moved to the new `esbuild.mjs` lines): an in-memory storage stand-in installed only when reading the real storage throws, and given back afterwards.
- `src/core/preview/themeTokens.ts`, `standaloneTheme.ts`, `src/page/features/themeMode.ts`, `src/core/preview/contentPatch.ts` (the theme element and body theme class are out of the shell key, so a theme change still patches in place), `src/core/preview/pageBuildEntry.ts` (standalone KaTeX stylesheet).
- `esbuild.mjs`, `scripts/drawio-bundle.mjs`, `scripts/embed-page-assets.mjs`, `.vscodeignore` (`out/embed/**`), `scripts/visual-scope-paths.txt`.
- `package.json` and `test/build/test_workflows.py`: the new Chromium tests join `test:breakout`.
- Requirements: new SwRS TRUST-096, TRUST-097, DIAG-144, MYST-103, THEME-057 and THEME-058 (status `proposed`, under existing StRS), with their markers, and a log entry.

## Impacts

The standalone page in a sandboxed `srcdoc` frame, built from the head `f959e14` (the base has no such page, so there is no "before"; the VS Code page HTML is byte-identical at the base `f74dea2` and at the head):

| Light | Dark | Forced cream |
| --- | --- | --- |
| ![light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/32cda1b848d358969b806ad2a9dab96970d076e7/theme-light.png) | ![dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/32cda1b848d358969b806ad2a9dab96970d076e7/theme-dark.png) | ![cream](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/32cda1b848d358969b806ad2a9dab96970d076e7/theme-cream.png) |

| Mermaid | Vega | Excalidraw | draw.io | PlantUML |
| --- | --- | --- | --- | --- |
| ![mermaid](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/32cda1b848d358969b806ad2a9dab96970d076e7/mermaid-dark.png) | ![vega](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/32cda1b848d358969b806ad2a9dab96970d076e7/vega-dark.png) | ![excalidraw](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/32cda1b848d358969b806ad2a9dab96970d076e7/excalidraw-dark.png) | ![drawio](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/32cda1b848d358969b806ad2a9dab96970d076e7/drawio-light.png) | ![plantuml](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/32cda1b848d358969b806ad2a9dab96970d076e7/plantuml-light.png) |

No visual change in VS Code and no user-facing change: the VS Code page HTML holds no placeholder and no page-state element, and the VSIX keeps the same files. The standalone page has no host yet: the web host that fills the frame comes in a later change.

## Blast radius

Grade: 2. The builders and the draw.io prologue are shared with the VS Code page, so a regression would show there; the inline branch is taken only when the resolver sets `inlineBundles`, and a revert restores the previous behaviour.

## Autonomous decisions

- The new SwRS are `proposed`, as the project guideline says, not "draft".
- A missing asset shows what each kind shows today: Excalidraw and draw.io show "renderer is not available", Mermaid, PlantUML and Vega keep their source, KaTeX leaves the formula unstyled.
- The inlined engines are placed after the runtime: inline scripts cannot defer, and an engine running first would miss the runtime's listener.
- The token sets sit in their own nonce `<style>` element written in inline mode, not in `preview.css`, so the VS Code page and the export are unchanged; the theme kinds high contrast and high contrast light map to dark and light; the theme element and body theme class are left out of the content-patch shell key.
- The Chromium tests build the asset modules in a temporary folder from the sources at the head under test, rather than reading a possibly stale `out/embed/page/`.
- The Chromium tests allow the known `style-src` inline violations for Mermaid and PlantUML only (they also occur under VS Code's policy); no other engine may report one.

## Known gaps

- The status pages (pending, missing source, failure) are not themed in standalone mode: their call sites pass no theme kind, so they use the unthemed fallback colours.
- The frame logs an `unload` listener warning from the link navigation code, left as is to keep the VS Code behaviour unchanged.
- A click on an in-page anchor inside the frame is neither specified nor tested; the web host change handles links.
- The visual stage and the real-window stages were not run locally (`just preflight` skips them on Windows); CI runs them.

## Test plan

- [x] New or changed tests (they fail on the previous code): frame transport, assembler and inline builders, draw.io prologue, `.vscodeignore` contract, visual scope, and the Chromium sandboxed-frame test (added to `test:breakout`)
- [x] Requirements: six SwRS added, markers in code and tests, `just requirements-update` run
- [x] Changelog: No user-facing change
- [x] Local gates at `f959e14`: `just check` and `just preflight` (static and security stages on Windows) passed; earlier at the same tree: `tsc`, the unit tests of the touched areas and the full unit glob (6455 pass, 0 fail), the three standalone Chromium test files with Chromium required (13 of 13), `just requirements-lint`, `just check`
- [x] Review: approved at `77370537`, committed as `0cbe6dd8` (same tree as `f959e14`)
- [x] Verified at `f959e14`
- [x] CI green at `f959e14`: every listed check passes (static, static-windows, security, visual x4, viewer-graph), and the heavy run at the same head

## Internal references

Part 2 of 4 of the embeddable Studio request. Overlap with the Copilot canvas item on the `package.json` test lists (`test:breakout`): whichever lands second rebases.
