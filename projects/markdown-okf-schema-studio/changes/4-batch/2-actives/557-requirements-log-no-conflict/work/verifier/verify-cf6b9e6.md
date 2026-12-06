# CR-557 verification (second)

Head: cf6b9e6230b0226476adf1da42fcafd1c8e387a8

Base: origin/main 73b10426. PR 624 (draft, base main), head on the forge: the same SHA. Local host: Windows; Linux: CI job `static`.
Previous judgment: `verifier/verify-d48bfef.md` (NOT VERIFIED at d48bfef, F1 and F2).
Move judged: `git range-diff 0f18d935..d48bfef6 73b10426..cf6b9e62`: commit 1 differs only in the `release-tests` line, commit 2 `=`, commit 3 (cf6b9e62) added.
Probes: `verifier/v2/limits.sh`, `verifier/v2/crlf.py`, `verifier/retire.sh`, `verifier/flows.sh` (arguments: worktree, scratch folder). Outputs: `verifier/evidence/v2-*`. My scratch (`work/scratch/v2`) removed.

All claims below are judged at cf6b9e6 unless they say otherwise.

## Failed claims of the previous judgment

### F1. Identical lines can be kept only once: answered by naming the limit. Holds.

`bash verifier/v2/limits.sh <worktree> <scratch>` (`evidence/v2-limits.log`), head's `.gitattributes` and log, real `git rebase`, flow `shared-tail`:

```text
rebase exit 0
requirements-log: passed
### Split A (CR-A)
- Moved: markers of A.
### Split B (CR-B)
- Moved: markers of B.
- No requirement changes.
```

The behaviour is unchanged (spec D6: no detection). `git show cf6b9e62`: the `.gitattributes` comment and "Log headings" of `project.guidelines.md` now say identical lines "can be kept only once, with no message" and to read the new entries against both branches; the posted Known gaps has the same bullet. The "keeps both sides' lines" wording is gone from those two texts and from the body ("takes both sides' added lines ... (limits under Known gaps)").

Observation, not failed: the same probe, flow `shared-block-in-the-middle` (two entries with five identical bullets in the middle), shows the entries can also be interleaved: the common block once, under B, and A's own line `- Code: src/a.ts.` under `### Fix B`; `--check` passes. The texts do not name this move of non-identical lines; their instruction (read the new entries against both branches, fix by hand) covers finding it. Contrived input; its frequency in real entries was not measured.

### F2. `okfreq retire` on Windows, then the log check: fixed. Holds.

`bash verifier/retire.sh <worktree> <scratch>` (`evidence/v2-retire.log`):

```text
Retired SwRS-MDOKFSTUDIO-DIAG-144; its number will not be reused
CRLF lines 3115, bare LF lines 0
requirements-log: passed          (--check)
okfreq lint --check exit 0
requirements-log: unchanged       (write mode)
CRLF lines 3115, bare LF lines 0
```

`python -I verifier/v2/crlf.py <worktree> <scratch>` (`evidence/v2-crlf.log`), copies of the shipped log:
- good LF and good CRLF: `--check` `passed`, write `unchanged`, not written;
- one missing blank line, LF and CRLF: `--check` names `line 4`, write `fixed 0 repeated dates, 0 moved, 1 blank lines`, endings kept (3114 CRLF, 0 LF for the CRLF copy), text equal to the shipped log;
- mixed (2000 CRLF, 1113 LF) with the fault: rewritten all CRLF (the majority), as the script's docstring says.

The new tests guard it: head's `test_requirements_log.py` against d48bfef's script, `-k 'crlf or end_of_the_file'`: `4 failed, 5 deselected` (`evidence/v2-old-script-tests.log`).
Not run: `okfreq retire` on Linux.

## Other claims

1. Goal 1 and its control. `bash verifier/flows.sh <worktree> <scratch>` (`evidence/v2-flows.log`): same new date and both orders of two new dates: `rebase exit 0`, `conflict markers: 0`, `--check` exit 1 before and 0 after the normaliser, `okfreq lint --check after exit 0`, `removed lines: 0`; without the attribute: `CONFLICT (content): Merge conflict in requirements/tiers/log.md`, `rebase exit 1`.
2. Goal 2, same run: the CR-528/CR-535 case and the forge-style test merge fail naming `origin/chantier/b/y`; different ids `passed (1 ids added, 1 refs compared)`; stacked and cherry-picked `passed (1 ids added, 3 refs compared)`, upper branch `2 refs`; `origin/nowhere` fails with the fetch hint; id already on main fails naming `origin/main`.
3. In the worktree at the head:
   - `just requirements-lint`: exit 0, `1257 requirements, 0 errors, 41 warnings`, `requirements-log: passed`;
   - `just requirements-update`: exit 0, `requirements-log: unchanged`; `git hash-object requirements/tiers/log.md` 94ab8b86 before and after; `git status --porcelain` empty;
   - `git fetch origin`, `just requirements-ids-check`: `passed (0 ids added, 21 refs compared)`, exit 0;
   - `okfreq validate requirements --check-links --project-root .`: exit 0;
   - `pytest -n auto` on `test_requirements_log.py`, `test_check_requirement_ids.py`, `test_check_runner.py`, `test_guideline_isolation.py`, `test_perf_workflows.py`: `58 passed`.
4. Rebase resolution: `git diff origin/main..HEAD -- justfile`: `release-tests` keeps main's list, `test_perf_workflows.py` included, and adds the two new files; `ci-static` runs `requirements-ids-check` after `check-no-merge-commits` in both scopes (full and `windows`).
5. Evidence 7, CI at cf6b9e6: `gh pr checks 624`: `static`, `static-windows`, `security`, `viewer-graph`, `visual` 1 to 4, `visual-scope`, `report`, `checks` pass; heavy and release jobs skipping. Job logs (`evidence/v2-ci-static.log`, `v2-ci-static-windows.log`), both: `HEAD is now at d3e846a7 Merge cf6b9e62... into 73b10426...`, `check-no-merge-commits: passed (3 commits since origin/main, no merge commit)`, `check-requirement-ids: passed (0 ids added, 9 refs compared)`, `check: passed`, `ci-static: passed`.
6. Local gate: not rerun. No `chantier gate` log exists (`chantier handoff CR-557`: `long gate passed` unchecked). The Driver's `work/preflight-main.log` (first line `rm -rf out .artifacts`; its security line names cf6b9e62...): `check: passed`, `ci-static: passed`, `security-scan: passed for commit cf6b9e6230b0226476adf1da42fcafd1c8e387a8`; `out/reports/check/`: `596 passed` (release tests), `pass 6008`, `fail 0`, `skipped 8`.
7. Posted description (`evidence/v2-pr-body.md`) against the diff: the 12 files of `git diff --stat origin/main..HEAD` match Changes; no images; no `STALE` mark.
   - First run of the normaliser: on origin/main's log it prints `fixed 0 repeated dates, 0 moved, 1 blank lines` and gives blob 94ab8b86, the head's log; the one added line is before `### Restricted Mode shows images`.
   - Known gaps "the requirements guideline does not name this limit yet" (stacked-branch false report): true, the diff of `project.guidelines.md` does not name it.
   - Test plan "22 refs compared": no log holds that run (preflight and my run print 21). It is what the ref state between 23:07:57 (cr-519's first push, reflog) and 23:08:54 (this head's push) gives, the body being written at 23:08:48. Reproduced in a scratch clone with those refs and the own remote branch at c684cda3: `passed (0 ids added, 22 refs compared)` (`evidence/v2-ids-22.log`).
   - "Review at cf6b9e6": `chantier log CR-557`: `move c684cda..cf6b9e6 (conflict) inspector approved at cf6b9e6230b0226476adf1da42fcafd1c8e387a8`.
   - The "CI green" box is unchecked although CI is now green at the head: to update, not a failure.
8. "Tests fail on the previous code" for the two scripts and `ci-static`: carried from d48bfef: both scripts and the target are still absent from the base (`git diff origin/main..HEAD` adds them).

## Description pass (posted body, judged at cf6b9e6)

Only the posted description was checked; no test or build was run. Head unchanged: `git rev-parse HEAD` and `headRefOid` are cf6b9e6230b0226476adf1da42fcafd1c8e387a8; base origin/main 73b10426; `git status --porcelain` empty.

- `diff --strip-trailing-cr verifier/evidence/v2-pr-body.md <(gh pr view 624 --json body -q .body)`: besides the saved file's title line, one line differs, the CI box: `- [x] CI green at cf6b9e6 (`requirements-ids-check` passes in the Linux and Windows static jobs; heavy jobs skipped on a pull request)`. Copy: `verifier/evidence/v3-pr-body.md`. Claim 7 above is carried for the rest: same body, same head.
- CI box: `gh pr checks 624`: `checks`, `report`, `security`, `static`, `static-windows`, `viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope` pass; `acceptance`, `integration`, `stress`, `perf`, `toc-loop`, release and gallery jobs skipping.
- `gh run view --job <id> --log` for `static` (146267746786) and `static-windows` (146267747134): both `HEAD is now at d3e846a7 Merge cf6b9e62... into 73b10426...`, `check-requirement-ids: passed (0 ids added, 9 refs compared)`, `ci-static: passed`.
- `git diff --stat origin/main..HEAD`: the same 12 files as claim 7.
- Body grep for images, folds, `STALE`, `UNVERIFIED` and role names: no match.
- Review box: `chantier log CR-557`: `move c684cda..cf6b9e6 (conflict) inspector approved at cf6b9e6230b0226476adf1da42fcafd1c8e387a8`.

## Open

Nothing pending on the forge. Not run: heavy CI jobs (skipped on a pull request), `just requirements-report` on its own (part of the green `static` job).

VERIFIED
