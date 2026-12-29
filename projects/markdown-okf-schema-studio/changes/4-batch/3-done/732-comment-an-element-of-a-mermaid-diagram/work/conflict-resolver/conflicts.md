# CR-732 on f2b88ee27: log blank line restored after the stack driver's rebase

result: done, not pushed; ee1fcf962 -> 9aef60d46, 2ab44dd8b -> 093a49ffb, d62e40f7a -> 2e9ff2a8d (HEAD); same base, 3 commits, no merge commit; tree clean.
fast gate: the rules name none; `just check` not run (order: low memory). Checks run are listed below.
open: none

## requirements/tiers/log.md, line 22 (no conflict: the auto-merge dropped a blank line)

- Cause: no blank line before CR-732's `###` heading; the log check failed at line 22 on d62e40f7a.
- Choice: one blank line added in commit 1, every entry kept (`rebase -i f2b88ee27` with `edit` on commit 1, then `--continue`).
- range-diff: commits 2 and 3 identical; d62e40f7a..HEAD is that one line.

## Checks at 2e9ff2a8d (raw files in `work/gates/`, `conflict-resolver-*-2e9ff2a8d.txt`)

- `requirements_log.py --check`: passed. `just check-limits` (file size): passed. `just compile`: exit 0.
- `just requirements-lint`: exit 0; tree still clean.

# Earlier: CR-732 on e272a68b2: log blank line restored after the stack driver's rebase

result: done, not pushed; 8b9dd7fb4 -> 6d9c6e7c1, dfed55afb -> 7d4e33169, 265dfbdd8 -> 02a68e6a8 (HEAD); same base, 3 commits, no merge commit; tree clean.
fast gate: the rules name none; `just check` not run (order: low memory). Checks run are listed below.
open: none

## requirements/tiers/log.md, line 13 (no conflict: the auto-merge dropped a blank line)

- Cause: no blank line before CR-732's `###` heading; the log check failed at line 13 on 265dfbdd8.
- Choice: one blank line added in commit 1, every entry kept (`rebase -i` with `edit` on commit 1, then `--continue`).
- range-diff: commits 2 and 3 identical; 265dfbdd8..HEAD is that one line.

## Checks at 02a68e6a8 (raw files in `work/gates/`, `conflict-resolver-*-02a68e6a8.txt`)

- `requirements_log.py --check`: passed. `just check-limits` (file size): passed. `just compile`: exit 0.
- `just requirements-lint`: exit 0; 755 requirements, 0 errors, 44 warnings; 0 files would change.

# Earlier: CR-732 stacked on CR-743 (b1933ed0a): `git rebase --onto b1933ed0a 27cd6f626`

result: done, not pushed; 5d8a01f13 -> 3171cd7d1, 9e2b53e3f -> 3e6643074, c9b03f5e4 -> da7124984 (HEAD); no merge commit; tree clean.
fast gate: the rules name none; `just check` not run (order: low memory). Checks run are listed below.
open: none

## CHANGELOG.md, "Unreleased" (only conflict, commit 1)

- Sides: the base added the CR-743 entry at the place where the commit adds the CR-732 entry.
- Choice: both kept, CR-732 above CR-743; the other entries as on the base.

## Checks at da7124984 (raw files in `work/gates/`, `conflict-resolver-*-da7124984.txt`)

- range-diff: commits 2 and 3 identical; commit 1 differs only in CHANGELOG.md context.
- Files changed on both sides: CHANGELOG.md, `requirements/tiers/log.md`, `src/core/protocol/pageToHostMessages.ts` (CR-743 `dropId`, CR-732 comment of the box-open message: both kept).
- `requirements_log.py --check`: passed; a blank line before and after every `##`/`###` heading of the log.
- `just requirements-lint`: exit 0, refuses nothing. 755 requirements, 0 errors, 44 validate warnings; title-length warnings on EDIT-139 and EDIT-140 (not this CR's).
- `just check-limits` (file size): passed, 0 on the baseline. `just compile` (`tsc -p .`): passed.
- `node scripts/node-test.mjs narrow` on diagramFileComments, commentWorkerHosts, commentBoxes, dropFiles.requirements, diagramTarget, diagramKindsNested, runtimeFileDrop, e2eGroups: 109/109.
- Same, `narrow-chromium`, on diagramPickInChromium and dropNoticeInChromium (after `npm run bundle` and `bundle:web-host`): 22/22, 0 skipped.

# Earlier rebase onto origin/main 27cd6f626 (CR-724 merged), the three commits of ea11446b..8a2942a7

result: done, not pushed; 639a10b4 -> 5d8a01f13, 6b9af567 -> 9e2b53e3f, 8a2942a7 -> c9b03f5e4 (HEAD); no merge commit; tree clean.
fast gate: the rules name none; no test run (order: low memory). Checks run are listed below.
open: none

## CHANGELOG.md, "Unreleased" (only conflict, commit 1)

- Sides: main added the two CR-724 entries at the place where the commit adds the CR-732 entry.
- Choice: all kept; CR-732 first, then main's two CR-724 entries in main's wording, then the rest as on main.

## Checks at c9b03f5e4

- `requirements/tiers/log.md` auto-merged: `scripts/requirements_log.py --check` passed; against origin/main it only adds CR-732's `###` section under `## 2026-12-29`.
- `just requirements-lint`: exit 0, "0 files would change", tree still clean; warnings only. Raw: `work/gates/conflict-resolver-requirements-lint-c9b03f5e4.txt`.
- range-diff against 8d767cda's commits: commits 2 and 3 identical; commit 1 differs only in CHANGELOG.md context (main's reworded CR-724 line).

# Earlier rebase onto origin/main ea11446b, own commits only (a3626473..8d767cda)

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
