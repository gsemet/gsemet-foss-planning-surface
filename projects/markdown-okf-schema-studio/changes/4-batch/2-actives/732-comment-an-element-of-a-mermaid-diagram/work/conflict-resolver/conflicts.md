# CR-732 rebase onto origin/main ea11446b, own commits only (a3626473..8d767cda)

result: done, not pushed; 5976ef33 -> 639a10b4, bbec3457 -> 6b9af567, 8d767cda -> 8a2942a7 (HEAD); no merge commit; tree clean.
fast gate: the rules name none; `just check` not run (order: low memory). Checks run are listed below.
open: none

## CHANGELOG.md, "Unreleased" (only conflict, commit 1)

- Sides: main has no line at this place; the commit's side held the CR-732 entry plus the two CR-724 entries of its old base.
- Choice: kept the CR-732 entry, first; left the two CR-724 entries out (not on main, left out by the Foreman's order). Main's entries are unchanged.

## Nothing of CR-724

- `git diff 8d767cda HEAD --name-only` lists exactly the files of CR-724's three commits; CHANGELOG.md and the requirements log are the only ones this CR also touches.
- Against origin/main: 57 files, no added line names CR-724, no difference in CR-724's own files.
- range-diff: commits 2 and 3 identical; commit 1 differs only by the two CR-724 changelog lines.

## Checks at 8a2942a7

- `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed (CR-732 entry is a `###` under `## 2026-12-29`).
- `just requirements-lint`: exit 0, coverage files not stale, so no `just requirements-update` and no extra commit. Title-length warnings on EDIT-139 and EDIT-140 (not this CR's). Raw: `work/gates/conflict-resolver-requirements-lint-8a2942a7.txt`.
- check-types not run: no source file conflicted or merged (origin/main's tree equals the old base without CR-724, whose only `src/` file this CR does not touch).

## Earlier rebase, onto a3626473 (from 980b9446), for history

- 291ae105 -> 5976ef33, a66b6209 -> bbec3457. Only conflict: CHANGELOG.md, all entries kept.
- `src/core/render/renderPipeline.ts` auto-merged: CR-726 chunked `html` getter and CR-732 `diagramFiles` both kept.
