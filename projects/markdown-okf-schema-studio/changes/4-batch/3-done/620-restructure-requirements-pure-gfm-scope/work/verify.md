# CR-620 verification

Head: 4ddfa499770d6a3934d7482cbd8384c5026bcb37

Judged at 4ddfa49 (PR #713 head). Previous: verify-6e9fbcd.md (NOT VERIFIED), verify-a194f7b.md. Traces in `work/scratch/v5-base-trace.json` (clean base ea868515, the CR-614 worktree) and `v5-head-trace.json`.

1. Old scope text gone, judged 4ddfa49: `git grep -i "GitHub extensions"` outside docs/releases-notes: no match; `git grep "extensions to the"` only matches the unrelated vsce token rule text. markdown-extensions is described by the Studio's own additions in `requirements/guidelines/project.guidelines.md:191`, `test/site/requirementsViewer/scopes.ts:19`, `scripts/requirements_renumber.py:105,635`; the PR body (lines 9, 11, 67, 79) says the same (StRS-MDEXT-001 reworded to legacy bold alert markers and coloured spans, owner re-approval before merge).
2. Generated open point equals the committed one, judged 4ddfa49: `requirements_renumber.py:635` and `requirements/id-mapping-2026-12.md:759-763` carry the same three open points (same MDEXT-001 sentence).
3. Re-run at 4ddfa49:
   - `scripts/requirements_renumber.py --check v5-base-trace.json v5-head-trace.json requirements/id-mapping-2026-12.csv --base-ref ea868515`: "665 in force at the base, 671 at the head, 6 part(s) of splits; marker lines 9536 / 9556; 1976 files, 13418 occurrences, 52 hand change(s) matched; requirements renumber check: passed".
   - `check_requirement_wording.py requirements`: "671 requirements checked, 683 warnings (advisory)", exit 0.
   - `pytest test/build/test_requirements_renumber.py test/build/test_check_requirement_wording.py`: 24 passed.
   - `tsc -p .` then `node --test out/test/site/requirementsViewer/*.test.js`: 80 tests, 79 pass, 0 fail, 1 skipped.
   - `just requirements-lint`: exit 0 (102 StRS diagrams parse).
4. CI at 4ddfa49: `gh pr checks 713`: 12 pass, 10 skipping (the heavy jobs a PR does not run), 0 fail. Driver note "CI: gh pr checks 713 at 4ddfa49: all pass".
5. PR body vs diff: 1,337 = 672 + 665 (line 10); 671 in force; MDEXT-001 reworded and the owner's re-approval listed (lines 67, 79). Review box: log "r5 approved at 6e9fbcd, committed as 4ddfa499" (the approved pass is recorded, the move only changed the committed SHA). Boxes proved by me: New or changed tests (item 3 pytest and node pass at this head), Requirements (item 3 renumber check, lint). Local gates box stays the Driver's (carried line, not run by me).

Wording: Review: "inspector approved at `4ddfa49` (r5 committed as `4ddfa49`)" -> "inspector approved at `6e9fbcd`, committed as `4ddfa49`"

VERIFIED
