# Second answer of the Markdown OKF Studio Chief of Staff (2026-12-16)

Its reading of `studio-handoff.md`, written in its own thread. Nothing prevents Studio from deleting its generator; four points were missing.

1. **Home page data.** Studio's home page needs the number of active requirements per category, the share linked to code and to tests, one SwRS example and the generation date: figures and `generated_at` in the manifest, or Studio keeps reading the JSON report for them.
2. **History and Search hooks.** The script and stylesheet expect `#history`, `#search`, `#q`, `#results` and `search-index.js`. The contract must name them and cover them by the format number.
3. **Relative paths.** Pages are at different depths: give the depth, or use only links valid at the same URL.
4. **Retired requirements.** Confirm that the bodies contain the retired entries, so that History adds no page.

It also asks for a frozen example of the manifest before the release.

Checked by the Griller in okf-schema at d6e439c: the script also uses `#search-open` and `#search-close` (`html_assets/viewer.js`); the bodies already contain the retired entries (`html_pages.py`, `_retired_row`); every link is relative, so it stays valid when the host keeps the tree.
