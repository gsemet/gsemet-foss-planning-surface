# Conflicts: CR-635 restacked on CR-634 (368b450)

Command: `git rebase --onto chantier/batch-36/cr-634-every-web-board-page-works-on-a-narrow-s 4933875a` (old head 38cb499, new head 189e68b9).

## skills/chantier/scripts/cli/src/chantier/clients/web/DESIGN.md (one hunk)
- Base side: new "## Layout organisation" section (CR-634). CR side: "- **Links.**" bullet (CR-635).
- Choice: kept both, unchanged. The Links bullet goes after the language-button bullet (it continues that bullet list), then a blank line, then the Layout organisation section. No text edited, no BOM (file starts "# T" as before).

Other files (css/components.css, css/views/overview.css, js/views/batch.js, costs-history.js, costs-receipt.js) auto-merged with no conflict.

## Fast gate
`just check-changed chantier/batch-36/cr-634-every-web-board-page-works-on-a-narrow-s`: passed (ruff format and check, mypy, uv lock, biome, 352 tests passed in 28 of 245 selected files, release-notes check ok). No failing lines.
