# CR-557 verification (after the restack onto CR-550)

Head: 40c9f4a7ad9b47db53e566c6c4cd617d3bb7fc0d

Base: CR-550 head 0210e91 (its PR 613, open, on main 73b10426). PR 624: draft, base main, mergeable, head on the forge the same SHA. Local host: Windows; Linux: CI job `static`.
Previous judgment: `verifier/verify-cf6b9e6.md` (VERIFIED at cf6b9e6).
All claims below are judged at 40c9f4a unless they say `carried from`.
Evidence: `verifier/evidence/v4-*`. Probes are the earlier ones, run again: `verifier/flows.sh`, `verifier/retire.sh`, `verifier/v2/limits.sh`, `verifier/v2/crlf.py`. My scratch (`work/scratch/v4`) is removed.

## The move

- `git range-diff 73b10426..cf6b9e6 0210e91..40c9f4a`: commit 2 `=`, commit 3 `=`, commit 1 `!` in one context line of `AGENTS.md` (the base's `integration (1)`, `(2)` and `(3)`).
- `diff` of the `+`/`-` lines of `git diff 73b10426..cf6b9e6` and `git diff 0210e91..40c9f4a`: no difference (exit 0); both 12 files, 748 insertions, 15 deletions.
- `git rev-parse` at both heads: same blobs for `.gitattributes`, the two scripts, the two new test files and `test_check_runner.py`.
- The base brought 26 files (`git diff --stat 73b10426 0210e91`), among them `justfile`, `AGENTS.md`, `docs/how-we-test.md`, `requirements/tiers/log.md` and `test/build/test_ci_parts.py`: what the proofs run changed, so the claims were run again.

## Claims

1. Goal 1 and its control. `bash verifier/flows.sh <worktree> <scratch>` (`v4-flows.log`, okfreq warning lines removed): same new date and both orders of two new dates: `rebase exit 0`, `conflict markers: 0`, `--check before exit 1`, `--check after exit 0`, `okfreq lint --check after exit 0`, `removed lines: 0`. Without the attribute: `CONFLICT (content): Merge conflict in requirements/tiers/log.md`, `rebase exit 1`.
2. Goal 2, same run: the CR-528/CR-535 case and the forge-style test merge fail naming `origin/chantier/b/y`; different ids `passed (1 ids added, 1 refs compared)`; stacked and cherry-picked `passed (1 ids added, 3 refs compared)`; upper branch `2 refs compared`; `origin/nowhere` fails with the fetch hint; an id already on main fails naming `origin/main`.
3. `okfreq retire` on Windows, then the log check (F2 of the first judgment). `bash verifier/retire.sh ...` (`v4-retire.log`): `CRLF lines 3124, bare LF lines 0`, `requirements-log: passed`, `okfreq lint --check exit 0`, write mode `unchanged`. `python -I verifier/v2/crlf.py ...` (`v4-crlf.log`): good LF and CRLF copies not written; a missing blank line is named at `line 4` and fixed with the endings kept; a mixed copy becomes all CRLF.
4. Identical lines (F1, a named limit). `bash verifier/v2/limits.sh ...` (`v4-limits.log`): `shared-tail` rebases with exit 0 and keeps `- No requirement changes.` once; `shared-block-in-the-middle` interleaves the two entries. Behaviour unchanged; the texts that name the limit are in the unchanged patch.
5. Requirements commands, in the worktree:
   - `just requirements-update`: exit 0, `requirements-log: unchanged`; `git hash-object requirements/tiers/log.md` e88db955 before and after; `git status --porcelain` empty;
   - `just requirements-lint` (a step of `check` in preflight, `out/reports/check/requirements-lint.log`): `requirements-log: passed`, `1257 requirements, 0 errors, 41 warnings`;
   - `okfreq validate requirements --check-links --project-root .`: `0 errors`, exit 0;
   - `just requirements-ids-check` (after `git fetch origin`), with the default base and with the CR-550 branch as base: `passed (0 ids added, 20 refs compared)`, exit 0.
6. Local gate. No `chantier gate` name exists for this project (`chantier handoff CR-557`: `none in chantier.yaml`), so I ran `just preflight` at the head: exit 0 (`v4-preflight.log`, first line `rm -rf out .artifacts`): `check: passed`, `ci-static: passed`, `security-scan: passed for commit 40c9f4a7...` (blocking findings 0, failures 0). `out/reports/check/`: release tests `603 passed`; unit `pass 6013`, `fail 0`, `skipped 8`. Windows skips the visual, viewer-graph, integration, acceptance, perf, report and gallery stages. `git status --porcelain` empty afterwards.
7. Tests: `pytest -n auto` on `test_requirements_log.py`, `test_check_requirement_ids.py`, `test_check_runner.py`, `test_guideline_isolation.py`, `test_ci_parts.py`, `test_select_e2e_run.py`: `115 passed`.
8. New on this base: `git cat-file -e 0210e91:scripts/requirements_log.py` and `...check_requirement_ids.py` fail (absent); `requirements-ids-check` and `merge=union` count 0 in the base's `justfile` and `.gitattributes`.
9. Normaliser's first run, on the new base's log (`git show 0210e91:requirements/tiers/log.md`): `fixed 0 repeated dates, 0 moved, 1 blank lines`, giving blob e88db955, the head's log.
10. New tests fail against d48bfef's script (`4 failed`): carried from cf6b9e6: script and test blobs unchanged, d48bfef unchanged.
11. CI at 40c9f4a. `gh pr checks 624`: `static`, `static-windows`, `security`, `viewer-graph`, `visual` 1 to 4, `visual-scope`, `report`, `checks` pass; heavy, release and pages jobs skipping. Job logs of both static jobs (`v4-ci-static.log`, `v4-ci-static-windows.log`): `Merge 40c9f4a7... into 73b10426...`, `check-no-merge-commits: passed (5 commits since origin/main, no merge commit)`, `check-requirement-ids: passed (0 ids added, 8 refs compared)`, `check: passed`, `ci-static: passed`.
12. Review: `chantier handoff CR-557` notes: `move cf6b9e6..40c9f4a (restack) inspector approved at 40c9f4a`.

## Description pass (PR 624, posted body, judged at 40c9f4a)

Only the description was judged; claims 1 to 12 stand as judged above, none run again. Body judged: `verifier/evidence/v5-posted-body.md`.

D1. State. `gh pr view 624 --json headRefOid,baseRefName,baseRefOid,isDraft,title`: head `40c9f4a7ad9b47db53e566c6c4cd617d3bb7fc0d`, base `chantier/batch-12/cr-550-heavy-integration-job-in-three-parts` at `0210e91d`, draft `true`, title `ci: stop requirements log conflicts and catch id collisions early`.
D2. Renders. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/624 -H "Accept: application/vnd.github.html+json" --jq .body_html`: headings, the two text blocks, lists and six checked boxes render; the SHAs link to 40c9f4a; no image, no fold (the project's template has none).
D3. Matches the diff. `gh pr view 624 --json files,commits` and `git diff --stat 0210e91..40c9f4a`: 3 commits, 12 files, 748 insertions, 15 deletions; each file is named or covered in Changes. `git diff 0210e91..40c9f4a` on the non-script files agrees with the text, the Known gaps' "The requirements guideline does not name this limit yet" (stale copied commits) included.
D4. Test plan figures match claims 5 and 6 (603 release tests; 6013 unit passed, 8 skipped; 0 ids added, 20 refs; log unchanged). All SHAs are 40c9f4a; no `STALE`, no `UNVERIFIED`, no older SHA.
D5. Review box. `chantier log CR-557`: `driver note note=move cf6b9e6..40c9f4a (restack) inspector approved at 40c9f4a`.
D6. CI box. `gh pr checks 624`: static, static-windows, security, viewer-graph, visual 1-4, visual-scope, report, checks pass; the rest skipping. `gh run list --branch <CR branch>`: run 47711157864, `headSha 40c9f4a7...`, `success`. That run started before the retarget (claim 11: merge into main 73b10426).
D7. Sections: the project's template sections are all there, plus Autonomous decisions and Known gaps (a labelled list under Blast radius, visible). No `issue:` line in the specification, so no ticket line; `02-answers.md` holds no answer of the owner, so no Human decisions. No CR, batch or round id and no role name in title or body.
D8. `diff --strip-trailing-cr` of the posted body and `work/pr-body.md`: one trailing blank line only.

## Open (not failures)

- Not run: heavy CI jobs (skipped on a pull request), `okfreq retire` on Linux.
- The earlier two open points are closed: the body names 40c9f4a with the new figures, and the PR is based on CR-550's branch, so the forge shows only this change's 12 files.

VERIFIED
