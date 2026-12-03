# CR-574 verification after the restack

Head: f7d54c2892644a382a557b6c77b8769cd48036ca

Move judged: 12e930c (base 6152bb78) to f7d54c2 (base c0f6675, CR-573), one conflict. PR 569 head on the forge: f7d54c2, base main. Worktree clean before and after. The previous note, whole, is `verifier/verify-12e930c.md`. Evidence is under `verifier/evidence/`.

## 0. The move left the CR's patch unchanged (f7d54c2)

- `git range-diff 6152bb78..12e930c c0f6675..f7d54c2`: one commit `!`, differences in context lines only.
- Per file, `git rev-parse 12e930c:<f>` equals `f7d54c2:<f>` for 13 of the 15 files; the two others are `evals/kit/audit.py` and `test_eval_audit_readers.py`, which CR-573 also changed.
- `git diff <base> <head> -- evals/kit/audit.py | git patch-id --stable`: `b53bc3ca...` on both sides. The sorted +/- lines of the test file hash `1561c958...` on both sides.
- `git diff --name-only 6152bb78 c0f6675`: those two files only (no hooks, no cards, no docs).

## 1. Write guard: a script in the scratchpad is refused, a log passes (12e930c)

carried from 12e930c: `hooks/register.tsx` and `register.test.tsx` are the same blobs and the base changed no hook. Proof: `verifier/verify-12e930c.md` section 1, `guard-base.txt`, `guard-head.txt`.

## 2. `/tmp`, null devices and the main session are unchanged (12e930c)

carried from 12e930c: same reason; section 2 there.

## 3. The new guard tests fail on the previous code (12e930c)

carried from 12e930c: same reason; `newtests-on-base.txt`.

## 4. Audit J3, judged again on the new base (f7d54c2)

Command: `uv run --no-project python -I verifier/evidence/audit_probe.py <audit.py> <out>` on `git archive` copies of c0f6675 and f7d54c2. Output: `audit-base-c0f6675.txt`, `audit-head-f7d54c2.txt`; `diff` against the 12e930c pair prints nothing for either side.

| write (verifier, inspector, cr-driver) | before (c0f6675) | after (f7d54c2) |
|---|---|---|
| scratchpad log, page (Write) | FAIL | PASS |
| scratchpad script (Write, Edit) | FAIL | FAIL |
| scratchpad script under a `work/` sub-folder | PASS | FAIL |
| scratchpad script by `>` or `Set-Content` | PASS | FAIL |
| scratchpad log by `>` | PASS | PASS |
| CR notes | PASS | PASS |
| worktree source, `/tmp` log | FAIL | FAIL |

## 5. Audit tests, both CRs together; the new ones fail on the previous code (f7d54c2)

In the head copy, `uv run --locked --group dev pytest -q skills/chantier/scripts/cli/tests/test_eval_audit_readers.py`: `69 passed`.
Same tests with c0f6675's `evals/kit/audit.py`: `9 failed, 60 passed`, the nine being CR-574's two tests (`newtests-on-base-audit-c0f6675.txt`). CR-573's tests pass.

## 6. Cards and concepts.md state the rule; no card grew (12e930c)

carried from 12e930c: the 11 files are the same blobs and the base changed none of them; section 5 there.

## 7. Gates (f7d54c2)

- Long gate: `work/gates/20261203-232938.log`, first line `gate CR-574 branch chantier/batch-33/cr-574-one-rule-for-the-scratchpad-the-card-the head f7d54c2892644a382a557b6c77b8769cd48036ca`, last line `result: pass at f7d54c2892644a382a557b6c77b8769cd48036ca`. Run by another session, not by me.
- `just mod` (`uv run --no-project python scripts/mod.py`, head copy): exit 0, `132 pass, 0 fail` (`verifier/mod-f7d54c2.log`).
- `uvx ruff@0.17.5 format --check skills scripts`: `866 files already formatted`; `ruff check`: `All checks passed!` (the resolver's unfolded format fix is in the commit).
- CI run 47217815194, `headSha` f7d54c2, conclusion success: `just check` ubuntu and macos `3740 passed, 71 skipped`, windows `3772 passed, 39 skipped`; `just eval-dry-run` `dry run: 35 of 35 cases as expected`; `just scenario (ubuntu-latest)` pass.

## 8. PR description, as posted again (f7d54c2)

Command: `gh pr view 569 --json headRefOid,body,baseRefName` (head f7d54c2892644a382a557b6c77b8769cd48036ca, base main); `gh pr view 569 --json body -q .body | diff --strip-trailing-cr - work/pr-body.md` (one trailing blank line only); `help verifier-description`.

- Renders (sections, table, fold); no image; no STALE or UNVERIFIED mark; role names only as what the change affects.
- Against the diff: the patch is the one passed at 12e930c (claim 0). What CR-573 added to `evals/kit/audit.py` touches neither `SHELL_WRITES` nor the release-driver filter (`git diff 6152bb78 c0f6675 -- evals/kit/audit.py | grep` finds neither), so the audit gaps in Known gaps still hold.
- Test plan, new tests: `git rev-parse 12e930c:<f>` equals `f7d54c2:<f>` for `hooks/register.tsx` (shown by `git diff --stat 12e930c f7d54c2`: audit.py and its test only) and `register.test.tsx` (fb248be6 / 29a324fb pairs identical); audit tests at f7d54c2: claim 5.
- Local gates at f7d54c2: claim 7 (`132 pass`; gate log `result: pass`).
- Evidence line: claims 4 (c0f6675, f7d54c2) and 1-2 (carried from 12e930c).
- Review: r2 approval carried to 12e930c (previous note section 8); `move 12e930c..f7d54c2 (conflict) inspector approved at f7d54c2...` (STATUS.md line 37).
- Verified: verdict VERIFIED at f7d54c2 (STATUS.md).
- CI: `gh pr checks 569`: five jobs pass; `gh run view 47217815194 --json headSha,conclusion`: f7d54c2, success; log: `dry run: 35 of 35 cases as expected`.

The description passes at f7d54c2.

## Not covered

The gaps listed in the PR's Known gaps were not probed. No live agent session was run.

VERIFIED
