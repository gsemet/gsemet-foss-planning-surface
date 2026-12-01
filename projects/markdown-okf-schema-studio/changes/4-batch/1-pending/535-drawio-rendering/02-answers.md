# Answers

Short name: `drawio`

- 2026-12-01, owner: put this CR in batch-11 ("drawio seconde partie"), as the second part of
  CR-527 (`4-batch/2-actives/527-excalidraw-drawio-rendering`), built on its common diagram renderer.
- The choices already made in CR-527's grill hold: diagrams-native-Q3 (the official static viewer,
  Apache 2, in an on-demand bundle, checked first to run with no network under the webview's CSP,
  else back to the owner), Q4 (it follows the preview theme), Q5 (`drawio` fence holding the XML),
  Q6 (image links `![x](a.drawio)`), Q7 (`.drawio.svg` / `.drawio.png` stay plain images), Q8 (the
  `{drawio}` directive), Q11 (options per kind).
- 2026-12-01, Chief of Staff, shown to the owner with no objection: a file with several pages
  shows its first page; `:page:` picks another one, by name or by number (1-based). The CR is
  ordered after CR-527.
- 2026-12-01, owner, `drawio-Q1`: "Yes, with stencils". The bundle includes `viewer-static.min.js`
  and `stencils.min.js` (about 9.3 MB, loaded only on pages with a draw.io diagram).
- 2026-12-01, owner, `drawio-Q2`: "Vendored in git". The files go in `vendor/drawio/` unedited, with
  `SOURCE.json` sha256 sums checked at build time and `just update-drawio TAG`.
- 2026-12-01, Chief of Staff, rulings on the specification's other open points:
  - Step 0 stays a stop: if it fails, the Driver stops and the owner chooses.
  - `.dio` files stay out.
  - The theme route is the Coder's choice from step 0 (draw.io's adaptive colours, else the invert
    filter of CR-527), written in the PR.
  - `vendor/drawio/` is excluded from CR-529's security scans by its allowance or exclusion
    mechanism, with the reason "unedited third-party files checked by sha256".
  - The closing comment for #557 is proposed in the PR. The Chief of Staff gets the owner's
    approval before anything is posted, and the Driver posts nothing.
- 2026-12-01, Chief of Staff, ruling on critic-1 finding 1 (theme): a file set to
  `adaptiveColors="none"` keeps the author's colours exactly. In a dark preview it is drawn on a
  light panel, the page's light background colour with the same padding as the figure, so its black
  lines stay readable; the HTML export does the same. `auto` and `simple` follow the viewer's own
  dark variants. Step 0 chooses the route with a pixel check on `auto`, `simple` and `none` files.
- 2026-12-01, Chief of Staff, ruling on critic-2 B1: the light panel behind an
  `adaptiveColors="none"` drawing in a dark preview is a fixed `#ffffff` (draw.io's own page
  colour), not a colour read from the theme. Its padding is the border `getSvg` adds around the
  drawing, so check 8 and AC6 measure it from the SVG.
