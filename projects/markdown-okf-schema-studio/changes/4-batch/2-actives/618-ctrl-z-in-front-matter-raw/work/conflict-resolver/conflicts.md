# CR-618 conflicts (rebase onto origin/main, single commit now c2cb57f5)

Id check: origin/main still names the files FM-028, MYST-011, PREVIEW-042 (the FMEDIT-019 / BLOCK-069 names are not on main), so no marker or text moved.

- FM-028, S10 and Verification notes (auto-merged): kept the CR's table for S10 and its two Method lines; kept main's moved "Known issues" / "Related requirements" at the end.
- FM-028, Criteria hunk: main moved Known issues / Related after Verification; the CR rewrote the Criteria line. Kept main's layout (Detail, Known issues, Related requirements) and replaced the Criteria line with the CR's (stopPropagation and preventDefault, execCommand undo/redo, Cmd+Y/IME/select exception).
- MYST-011: main moved "Related requirements" after Verification notes; the CR added scenario S11 before Verification. Kept the CR's S11 and main's Related block in its new place (the CR's duplicate Related block dropped); the CR's Method line kept.
- PREVIEW-042: main added two Criteria bullets, the CR one Method line; kept both (main's bullets, then the CR's Method line).

No BOM added (files start with `---`).

Gates:
- `just requirements-update`: 0 indexes updated, 0 projections updated (W2 cross-link warnings only, in files not touched by this CR).
- `just requirements-lint`: passes; 409 advisory wording warnings, none new from this CR (not individually checked).
- `fnm exec -- npm run compile` (tsc -p .): pass.
- `node --test` on out/test/page of findBar, hostDialogs, commentCompose, commentThreads, inlineThread, labelRename, fmtableReqFrontmatter.requirements: 152 tests, 152 pass, 0 fail.
