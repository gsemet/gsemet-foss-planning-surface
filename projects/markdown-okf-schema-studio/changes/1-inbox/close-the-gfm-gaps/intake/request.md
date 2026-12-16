# Close the GFM gaps: rendering, slash commands and icons

Asked by the owner on 2026-12-16, during the grill of `annotatable-markdown-flavour-spec` (the CFM specification):

> fait une CR pour combler le manques du GFM, en y incluant les slash command, icones ... cette CR comblera les écarts identifié juste apres. donc on déclare les écarts et il ne faudra pas oublier de combler apres

> attention je crois qu une partie de l implementation est deja partie il faudra que cette CR fasse peut etre les corrections directement

In short: CFM 0.1 declares where the Studio differs from GFM; this change closes those gaps right after, in the code, and completes what the edit palette and the `/` menu offer for GFM (commands and icons).

## Rendering gaps (measured on 2026-12-15 for CR-623, build of `d1e5b131`)

| Written | GFM 0.29 | Studio |
| --- | --- | --- |
| bare `a@b.org`, `mailto:`, `xmpp:` | a link | plain text |
| `~x~` | struck | literal |
| `~~~x~~~` inside a sentence | not struck | struck, one tilde left on each side |
| `www.site.org` | link to `http://` | link to `https://` |
| disallowed HTML (`<script>`, `<title>`...) | shown as text | removed |
| a tight task list item | no `<p>` | content in a `<p>` |

## Palette and `/` menu gaps (first look at `src/core/palette/paletteActions.ts`, to complete)

- Headings 1 to 5 only: no Heading 6.
- No inline code action found.

## State of the related work on 2026-12-16

- CR-620, CR-621 (batch-15) are merged: the `gfm` scope is already restructured and its requirements already state some deviations as wanted (GFM-013, GFM-014, GFM-017), so closing a gap changes them.
- CR-623 (GFM spec examples as evidence) is queued in batch-15, not started. It only records the deviations in `deviations.json`, and its test fails when a listed deviation starts to match: this change removes the entries it closes.
- The CFM specification lists the same deviations: this change updates that page too.
