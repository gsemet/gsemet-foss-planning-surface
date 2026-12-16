# CR-640 round 1, coder D (closing fix)

- cr-path.md: inspector reply saved as `work/inspector-r<n>.json` (was `<work folder>/inspector/`).
- verifier.md: owner line says a short pass writes the file its brief names (`verify-description.md` / `verify-image.md`), not `verify.md`. Kept short: the brief itself names the file; the card's pinned phrase "Given images only, check only those." kept.
- registry.py `--pass normal|matrix|description|image` matches the cards (`--pass matrix|description|image`). Carry text from ship ("no new inspector and no new verifier is owed (clean move)") matches retake.md.
- CONTRIBUTING.md: only one pr-audit place exists (line 72, already edited by C; line 241 is a tree listing, neutral). No second.
- Gate: `just check-changed origin/main`: pass (884 passed, 1 skipped; release-notes ok). Earlier failures were byte figures (verifier brief 9200, references totals), fixed by trimming my card text, no figure raised.
