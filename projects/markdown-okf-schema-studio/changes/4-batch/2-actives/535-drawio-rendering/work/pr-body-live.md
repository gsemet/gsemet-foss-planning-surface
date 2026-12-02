## Summary

A writer who keeps draw.io diagrams next to their Markdown had to export them to an image first. This change draws draw.io
diagrams natively in the preview, in three forms, with nothing fetched and nothing sent out of the page: a `drawio` fence
holding the draw.io XML, a `{drawio} file.drawio` directive (or a `{drawio}` directive with the XML in its body), and an
image link `![alt](file.drawio)` alone in its paragraph or as the picture of `{figure}` / `{image}`. It runs on the common
diagram renderer that the Excalidraw change introduced, so the options, the error display, the redraw on a file change,
the click on a file drawing and the export behave as they do for Excalidraw.

Fixes #557

## Deliverables

What the reader gets, in one directive:

````markdown
{drawio} architecture.drawio
:page: Flow
:caption: The request flow
:width: 60%
````

```mermaid
flowchart LR
  md["Markdown: fence, directive, image link"] --> host["host: common diagram renderer<br/>(new kind: drawio)"]
  host -->|"figure + data-diagram-source<br/>+ script tag, only on a page with a drawing"| page["page: diagramRuntime"]
  page -->|"draw(source, {dark, options})"| drawer["drawioPreview.js<br/>prologue + draw.io viewer + stencils + drawer"]
  drawer -->|"data: SVG, in the preview theme"| img["img in the figure"]
```

- A file with several pages shows its first page; `:page:` on the directive picks another one, by name (exact) or by
  1-based number. An unknown page is an error that lists the pages.
- The drawing follows the preview theme through draw.io's own adaptive colours (`auto` and `simple`); a file saved with
  `adaptiveColors="none"` keeps its colours and shows on a white panel in a dark preview.
- `.drawio.svg` and `.drawio.png` stay plain images.
- Not drawn: images from a URL, web fonts, math labels (shown as their LaTeX text), stencils outside draw.io's bundled
  set; links and tooltips are not clickable; the page's background colour is dropped (the drawing is transparent).

## Changes

- **The viewer is vendored, never edited.** `vendor/drawio/` holds `viewer-static.min.js` and `stencils.min.js` from
  `jgraph/drawio` tag `v32.7.10` (Apache-2.0), their licence and `SOURCE.json` (tag, commit, bytes, sha256). No npm
  package exists for the viewer. `.gitattributes` marks `vendor/**` as `-text -diff linguist-vendored` so the bytes are
  the same on every checkout; `just update-drawio TAG` (`scripts/update-drawio-viewer.mjs`) re-downloads a tag.
- **The bundle** `out/bundle/drawioPreview.js` (9,241,861 bytes) is the concatenation of a prologue (only sets globals so
  the viewer asks for nothing), the two vendored files verbatim, and the drawer; `scripts/drawio-bundle.mjs` is the one
  helper that `esbuild.mjs` and the tests share. The build checks the sha256 of both files against `SOURCE.json` and
  fails on a mismatch; paths come from the script's own location, so it builds from any working directory.
  `out/bundle/drawio/LICENSE` carries the Apache-2.0 text and the notices of the third-party code found in the files.
  `vendor/**` is in `.vscodeignore`: only the bundle ships.
- **The page loads the bundle only for a draw.io figure.** `preview.js` holds no draw.io code (a test checks that
  `mxStencilRegistry` is not in it).
- **The drawer** (`src/page/modules/drawioPreview.ts`): parses the XML with `DOMParser`, picks the page, reads a
  compressed page with the viewer's own decompression, lays the graph out off screen, exports it with `getSvg`, makes
  the SVG inert (no script, no event attribute, no `javascript:` URL, no remote `src` or `href`), and serialises it.
- **The kind** is one descriptor in `SHIPPED_DIAGRAM_KINDS` (`:page:` is its only option). The common renderer's code
  changes in two small places, its contract does not: the article of the "image link … alone in its paragraph" warning
  ("A draw.io" / "An Excalidraw"), and a kind option with no list of values written with no value (`:page:`) is read as
  no value, so it warns and is dropped, as the renderer's rule for such an option says.
- **Requirements, skill, docs:** new StRS DIAG-018 and SwRS DIAG-138 to DIAG-142 (`proposed`), draw.io rows in SwRS
  DIAG-128, 129, 134, 135, 136 and 137, markers on code and tests; the writing skill and `docs/user/drawio.md`.

### How the page policy is met

The viewer was checked under the real page policy before any other work. Levers used, all inside the bundle's own code (the
prologue and the drawer): the viewer's path and URL globals set to `data:,`, resource and stylesheet loading off,
`onDrawioViewerLoad` a no-op so nothing scans the page, a detached `head` while the viewer loads, drawing through
`Graph.createOffscreenGraph`, math and web fonts off, a guard on the stencil loader (an unknown name returns no stencil
and no request), `style` attributes set through the CSSOM, `style` elements carrying the page's nonce, labels made quiet
(event attributes and remote `src` dropped), a remote `image=` removed from shape styles, the output sanitised, and a
scan for certain XML mistakes before `DOMParser` (Chromium's parse-error document carries inline styles that the policy
refuses). The policy itself is unchanged.

Measured by `test/page/drawioCsp.test.ts` (headless Chromium, the real policy, a refused-timer control that shows the
detector can fail): zero policy violations, zero requests other than the bundle, no `Worker`, no WebAssembly, no `eval`
that runs, no `script`, `link` or `style` element added to the document, no service worker; the Flowchart, Cisco and
AWS shapes are drawn from the bundled stencils; the hostile fixture leaves `window.__xss` undefined; 921 to 924 names are
added to `window` and none overwrites an existing one.

| Figure | Value |
| --- | --- |
| `drawioPreview.js` | 9,241,861 bytes (limit 10 MB; `plantumlPreview.js` 3.44 MB) |
| Script load, in the page test | 76 to 124 ms |
| First drawing of `pages.drawio` (its 3 pages, one after the other) | 101 to 162 ms |
| VSIX growth | about 4.17 MB (`drawioPreview.js` compressed in the package: 4,167,854 bytes; the package is 13.63 MB; `vendor/` is not packaged) |

The theme route is **A**: `color-scheme: dark | light` on the SVG root, produced by the viewer's own export, resolves
`light-dark()` in a data: SVG `img` and in the HTML export. Pixel check: in a dark preview, the default strokes and text
are light on `auto` and `simple` (388 light against 6038 dark pixels in the left third of the drawing); `none` keeps its
colours on a `#ffffff` panel that fills the `viewBox`, with the border `getSvg` added (8 px) as its margin.

## Impacts

Before and after, on the same document (three pages of one file through an image link, a page by name with a caption, a
page by number floated right, a fence, a file saved without adaptive colours) in the cream and the dark themes, and a
broken diagram that shows its error and its source:

| | Before | After |
| --- | --- | --- |
| Cream theme | ![before, cream](https://github.com/user-attachments/assets/bbd0e0f2-85e5-46ea-95fb-170ce186a4a1) | ![after, cream](https://github.com/user-attachments/assets/578e6ba6-aba3-47b9-b7e4-e3e16cebb22f) |
| Dark theme | ![before, dark](https://github.com/user-attachments/assets/2e3a5bb5-be45-475f-9da4-0b5f8a33e28b) | ![after, dark](https://github.com/user-attachments/assets/865af771-d4f8-4a39-a10e-7cd07d9c05ec) |
| Broken diagram | ![before, broken](https://github.com/user-attachments/assets/188bd0f8-bf5e-483d-b97a-b74033016d5a) | ![after, broken](https://github.com/user-attachments/assets/f25e6687-3e6c-4909-9e76-cd29e8aa1873) |

- New: draw.io diagrams in the preview, from a fence, a directive or an image link.
- The VSIX grows by the compressed size of the bundle (see Changes); the page loads it only when it holds a draw.io figure.
- Excalidraw, Mermaid, PlantUML and Vega are unchanged; their tests pass untouched.

## Blast radius

Grade: **3**. About 9 MB of third-party code now runs in the preview webview (loaded on demand, under a policy that is
not relaxed), a new build input (`vendor/`), a change to the render pipeline's kinds, and scan configuration that must
exclude the vendored files. Rollback: reverting the PR removes the kind and the vendored files; nothing else depends on
them. A later viewer update is one command and one sha256 change.

## Test plan

- [x] New or changed tests (they fail on the previous code): the page tests under the real policy, the host forms, the
      build and package tests, and the visual scenarios; verified by the Verifier (see CI and the Verifier's note at the pushed head)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update` (no diff afterwards)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`, naming this pull request
- [x] Local gates: `just check` passed at `b7f4082`; `just preflight` (static stage on Windows): passed at `b7f4082` (security scan included, exit 0)
- [x] Review: all four rounds approved by the Inspector; the last (the scan exclusions) approved before commit `b7f4082`
- [x] CI green: all checks of the pull request pass at `b7f4082` (security included); integration, acceptance and stress are skipped on the PR path

## Owner decisions

- The stencil libraries are bundled with the viewer, so Flowchart, BPMN, Cisco, AWS and the other stencil shapes draw
  offline (about 9.3 MB, on demand).
- The viewer is vendored in git, byte for byte, with its sha256 recorded, because it is not published on npm.

## Autonomous decisions

1. `:page:` picks the page whose name equals the value (exact, case-sensitive), else the page at that 1-based number;
   an unknown page is an error listing the pages.
2. `.dio` and `.xml` links stay plain links; only `.drawio` is drawn from an image link.
3. The theme route follows the pixel check described under Changes: route A (`color-scheme` on the SVG root); `adaptiveColors="none"`
   in a dark preview is drawn on a fixed `#ffffff` panel.
4. The page's background colour is dropped (the drawing is transparent), stated as a limit in the docs and the skill.
5. The pull request closes the issue it belongs to.

## Known gaps

- The sha256 guard of the vendored viewer (`readDrawioVendor`, tested by `test/build/drawioBundle.test.ts`) checks the files `SOURCE.json` lists. It does not check `SOURCE.json` itself, and a new file dropped into `vendor/drawio/` is checked by nothing while the secret scans skip the folder. A test that the folder holds exactly `SOURCE.json` and its listed files would close it; it is left to a follow-up (this change had its last round).
- A shared option written with no value (`:caption:`) still reads as the text `true`: the cause is the Markdown parser's
  fold of an option with no value, global to every unknown directive, so this change only handles it for `:page:`
  (the common renderer reads a bare value of an option without a list of values as no value).
- There is no real VS Code window scenario for a draw.io diagram (as for Excalidraw): the click on a file drawing is covered
  by a page test with the simulated host; the existing real-window scenarios pass unchanged in the heavy CI.

## Tools that read `vendor/`

| Tool | Reads it | What it got or will need |
| --- | --- | --- |
| `vsce package` | yes | `vendor/**` in `.vscodeignore` (done): only the bundle ships |
| git line-ending normalisation | yes | `vendor/** -text -diff linguist-vendored` in `.gitattributes` (done) |
| file-size, import-boundary, unused-export, marker and TypeScript checks, `just --fmt` | no | nothing |
| semgrep, detect-secrets, plugin-scanner, the Codex ignore list | yes | an exclusion each (done), reason "unedited third-party files checked by sha256": `vendor/drawio/` in `.semgrepignore`, `.codexignore` and the detect-secrets file filter of `.secrets.baseline`; one `HARDCODED_SECRET` entry for `vendor/drawio/viewer-static.min.js` in `.plugin-scanner-allowed.json`. The one detect-secrets hit outside the folder, the PNG signature in `test/page/pngPixels.ts`, has an inline allowlist pragma. Any edit of a vendored file fails `test/build/drawioBundle.test.ts` (sha256 against `SOURCE.json`, in `just check`) |

## Proposed closing comment for the issue

Proposed text, to be posted only once approved:

> draw.io diagrams now render natively in the preview (PR #570): a `drawio` fence, a `{drawio} file.drawio` directive
> (`:page:` picks a page by name or number), and an image link `![alt](file.drawio)`. The official draw.io viewer
> (Apache 2.0) is bundled and loaded only on pages with a draw.io diagram; nothing is fetched, and the drawing follows
> the preview theme. `.drawio.svg` / `.drawio.png` stay plain images. Editing is tracked separately. With the
> Excalidraw support of #561, this closes the issue.

## Internal references

- CR-535 drawio-rendering, batch-11, stacked on CR-527 (the common diagram renderer).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

