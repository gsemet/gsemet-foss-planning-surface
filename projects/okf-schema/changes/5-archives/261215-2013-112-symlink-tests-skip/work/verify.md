# Verify CR-112

Head: ee89e266467ac742db8f28461eb6ff60fa3be426

Environment: Windows, `uv sync --python 3.12 --all-groups` in the worktree. Evidence in `verifier/evidence/`.

## Claims (all judged at ee89e266467ac742db8f28461eb6ff60fa3be426)

1. Refusing host (simulated, spec plugin in scratch, PYTHONPATH + PYTEST_ADDOPTS="-p refuse_symlinks"), `just test`, no -r: exit 0, "1857 passed, 88 skipped", "Required test coverage of 95% reached. Total coverage: 96.02%", summary line `SKIPPED [76] tests\symlink_support.py:67: This host refuses to create symbolic links (WinError 1314: A required privilege is not held by the client). On Windows, enable Developer Mode or run the tests from an elevated (administrator) session.` in full; the 12 acceptance skips print their reason. PROVEN. Log: verifier/evidence/check1-refusing.log
   Directory-link tests of tests/test_okf03_boundary.py under the plugin (`pytest --no-cov -v`): 74 passed, 28 skipped; `...[backlinks-dir-with-markdown] PASSED`, `[...-dir-without-markdown] PASSED`, `[...-schema-dir] PASSED`; file-link ones SKIPPED. PROVEN. Log: verifier/evidence/check1b-boundary.log
2. Allowing host, `just test`, no plugin: exit 0, "1933 passed, 12 skipped", coverage 96.19%; only the 12 `Acceptance tests run the installed POSIX console scripts` skips printed; `grep -c "refuses to create"` = 0. PROVEN. Log: verifier/evidence/check2-allowing.log
3. `git grep -nE "symlink_to\(|os\.symlink" HEAD -- tests` lists only `tests/symlink_support.py:46` and `:81`. PROVEN.
4. `git diff --name-only 3075753..HEAD`: CHANGELOG.md, pyproject.toml, and tests/ files only (acceptance_support, conftest, symlink_support, test_api, test_cli_core, test_file_links, test_kb_install, test_okf03_boundary, test_okfreq_boundary, test_skill_installer, test_skill_resources, test_symlink_support). pyproject.toml diff: only `+    "-rfEs",`. CHANGELOG.md diff: +5 lines, the Python 3.10/3.11 breaking entry of base commit 3075753. PROVEN.
5. Failures still listed: out-of-repo file with failing test, raising fixture, `pytest.skip("host refuses")`; `uv run --no-sync -- pytest -c pyproject.toml --no-cov <file>` without -r: summary has `FAILED ::test_fails - assert 1 == 2`, `ERROR ::test_errors - RuntimeError: fixture boom`, `SKIPPED [1] ...test_c5.py:14: host refuses`. PROVEN. Log: verifier/evidence/check5.log
6. Long gate: gate log work/gates/20261215-201144.log, first line `gate CR-112 branch ... head ee89e266467ac742db8f28461eb6ff60fa3be426`, result pass (handback facts). PROVEN.
7. CI: no check listed at the head (Driver's note, known gap; not mine to fix). Not proven.

## PR description (gh pr view 85, posted)

- Renders, matches the diff for the listed changes, the checked boxes are proven above at ee89e26 (preflight pass: gate log).
- FAIL: `Review: approved at ee89e26 (carried from fd626db)` is checked, but `$CHANTIER log CR-112` holds only `r1 inspector approved at 272e3a0...` and `r1 approved at 272e3a0, committed as fd626db`. No Driver note carries the approval to ee89e26 (head moved by rebase onto 3075753 and a regenerated changelog commit).
- FAIL: "Before the restack the whole suite also passed with the refusing plugin: 1560 passed, 72 skipped, 0 failed." No proof in verify.md, gates or evidence (at the head: 1857 passed, 88 skipped, 0 failed). "21 failures to none" is the spec's figure at ced5465, not proven at the head either; the head's own figure is the proven one.
- FAIL: a gap is left out of "Known gaps": no CI check runs at the head (ci.yml runs only for PRs to main; this PR's base is the CR-111 branch), so the Linux/macOS/Windows claim "the probe succeeds and the tests keep running" there is not proven.

Wording: Related Issues: "None." -> "" (remove the empty section)
Wording: Test plan: "- [ ] Evidence: pending" -> "- [x] Evidence: refusing and allowing host runs, scope and failure-listing checks at ee89e26" (after this pass is recorded)
Wording: Known gaps: "" -> "- No CI check runs at ee89e26: ci.yml runs only for pull requests to main, and this one targets the previous change's branch."
Wording: Test plan: "Before the restack the whole suite also passed with the refusing plugin: 1560 passed, 72 skipped, 0 failed." -> "On a simulated refusing host the whole suite passes at ee89e26: 1857 passed, 88 skipped, 0 failed."
Wording: Test plan: "approved at `ee89e26` (carried from `fd626db`)" -> "approved at `272e3a0`, committed as `fd626db`" (or the Driver records the carry to ee89e26)

## PR description, second pass (gh pr view 85, posted, headRefOid ee89e266467ac742db8f28461eb6ff60fa3be426)

Judged at ee89e266467ac742db8f28461eb6ff60fa3be426, code unchanged since claims 1-6; no suite re-run.
- Refusing-host figure "1857 passed, 88 skipped, 0 failed": claim 1. PROVEN.
- "21 failures to none": the 21 is the baseline recorded in 03-change-spec.md line 32 (before the change, simulated refusing host); "none" is proven by claim 1 (exit 0, 0 failed). Accepted.
- Helper, hook, every symlink_to through the helper, scope (tests, pyproject -rfEs only): claims 3 and 4. PROVEN. "-rfEs" keeps FAILED/ERROR lines: claim 5. PROVEN.
- Allowing host keeps running the tests: claim 2. PROVEN.
- Preflight box at ee89e26: gate log 20261215-201144.log, pass at the head (claim 6). PROVEN.
- Review box "approved at 272e3a0, committed as fd626db (restacked as 32da8e6)": `log CR-112` holds "r1 inspector approved at 272e3a0..." and "r1 approved at 272e3a0, committed as fd626db". The wording cites exactly those. PROVEN.
- Known gaps now name the missing CI at the head (claim 7), the simulated refusal, the skipped acceptance tests, the okfreq junction defect. No gap left out. Verified and CI boxes unchecked.
- Renders (sections, fold). No image. No internal reference outside the record.
- Earlier failures and Wording lines are all applied in the posted body.

Wording: 0

VERIFIED
