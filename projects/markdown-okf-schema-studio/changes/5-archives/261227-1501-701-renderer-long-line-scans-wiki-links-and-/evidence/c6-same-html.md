# C6: same HTML before and after

2026-12-27, one Windows 11 machine. Every tracked Markdown file of the worktree (`git ls-files '*.md'`)
was rendered with `renderMyst` by the compiled code of commit 788afd91 (before) and by the change
(after), and the whole results (HTML and diagnostics) were compared byte for byte.

| Measure | Count |
| --- | --- |
| Markdown files rendered | 1155 |
| of them under `docs/`, `test/`, `tests/`, `skills/`, and `README.md`, `CHANGELOG.md` | 304 |
| files whose result differs | 0 |
| render errors | 0 |
| files that write `[[` | 17 |
| files that write `[@` or `@key` | 64 |
| files with a wiki link in the result | 6 |
| files with a citation in the result | 17 |

Scripts: `work/scratch/render-all.mjs` and `work/scratch/compare.mjs`.

Beside the committed comparison tests, `work/scratch/address-fuzz.mjs` compared the published and the
patched address check at each `@` and `[` of 1,000,000 random texts: 770,101 positions, 75,002 inside
an address, no difference.
