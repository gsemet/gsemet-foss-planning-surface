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
