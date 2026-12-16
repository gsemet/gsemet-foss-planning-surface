# Before and after (CR-116)

Before = detached worktree of the base `f9d4df906b14a4cb8f7c67c0bf2613d3bd686b89` (origin/main).
After = detached worktree of the pushed head `324415a1d290613d7538c33fbb08e53b83c4280b`.
Each had its own `uv sync --all-groups --python 3.13` environment; the same bundle was copied and run with each `okfreq`.

| Pair | What it shows | Reproduce | Captured |
|---|---|---|---|
| `case2-base-vs-head.txt` | A configured bundle (4 scopes, 6 requirements, none described): JSON, Markdown and the 11 site pages and the search index are identical dates aside; `single.html`, `r.schema.json`, `viewer.css`, `viewer.js` differ (new optional schema keys, stylesheet rules for the description cell, search over the description) | `okfreq generate-report . --output-json out/r.json --output-summary-md out/r.md --html-single out/single.html --html-site out/site` with each CLI, then compare with the dates replaced | yes (text) |
| Browser screenshots of the home page and an area page at about 1200 px and 390 px, before and after | not captured | the preview_* browser tools are not available to this Verifier (not in its tool list) | NO: case 7 stays UNVERIFIED |
