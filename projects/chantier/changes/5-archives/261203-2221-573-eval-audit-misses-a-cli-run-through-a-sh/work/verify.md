# CR-573 verification

Head: b203573d6e4106cf16fcbd825a102b4744a089e4

All claims were judged at b203573. Before = base 6152bb7. Scripts and full output: `verifier/evidence/` (index: `before-after.md`). `F` below is run 8's shape, `C() { uvx --from "C:/p/chantier" chantier "$@"; }; `.

## Claims

All `probe.py` lines are from `python -B probe.py <base>/evals/kit <worktree>/evals/kit <temp dir>` (real `Agent` loading of a prepared transcript, then `claude_checks`), output `before-after.txt`.

1. **Run 8's shape passes J14** (b203573). `F C rules --batch batch-01`: before `J14=FAIL C9=PASS`, after `J14=PASS C9=PASS`, in foreman and direct mode.
2. **A call through the shape owes its epoch** (b203573). `F C take CR-1`: before `C9=PASS` (missed), after `C9=FAIL`. With `--epoch 2`: `C9=PASS` before and after. `pause` and `cancel` without epoch: PASS before, FAIL after. `status --refresh`: FAIL after in foreman mode, PASS in direct mode (the direct regex never asked it; unchanged rule).
3. **An unrelated function changes nothing** (b203573). `git` function used as `C rules; C take`, a `g` function beside a direct CLI call, with and without epoch, and a function fixing the command (`chantier status "$@"`): before and after identical on every line (3a to 3d).
4. **A definition in quoted text or a heredoc does not count** (b203573). Single quotes, double quotes, quoted heredoc, unquoted heredoc, PowerShell here-string (4a to 4e): J14 FAIL and C9 PASS before and after, so no use is counted.
5. **PowerShell function and alias are followed** (b203573). PowerShell `function C { … @args }` (rules; take with and without epoch), `alias C='…'` (rules, take), POSIX `function C`: J14 FAIL to PASS, C9 PASS to FAIL when the epoch is missing, PASS with it (5a to 5f).
6. **Out of scope kept** (b203573). A definition from an earlier shell call is not followed (case 6, unchanged). A help use through the name does not count (case 7).
7. **Run 8's own Foreman transcript** (b203573). `python -B run8.py …`, output `run8.txt`, 81 shell commands: J14 before FAIL (0 commands), after PASS (1). C9 PASS before and after; commands owing an epoch 12 to 19 (foreman regex), 12 to 18 (direct), 0 without.
8. **A use where a command starts counts** (b203573). `python -B extra.py …`, output `extra.txt`: after `&&`, `||`, `|`, `(`, `{`, `$(`, quoted `"$(`, `do`, `else`, newline, `&`: `take=True`; `echo C take`, `C2 take`, a use before the definition: `take=False`.
9. **Other rules not loosened** (b203573). `git diff 6152bb78..HEAD -- evals/kit/audit.py`: the regexes are unchanged; `followed()` is applied only at the C9 and J14 reads and returns the command plus added lines; `--epoch` is still looked for in the command as typed. `grep -rn "CLI_CALL\|RULES_COMMAND\|EPOCH_COMMANDS" evals`: no other rule built on them. `extra.txt` last line: `commands: 196024 | exceptions or rewritten input: 0 | with lines added: 2584 | slowest: 0.07s`.
10. **Tests fail on the previous code and pass at the head** (b203573). `pytest -q skills/chantier/scripts/cli/tests/test_eval_audit_readers.py`: head's test file on the base tree `31 failed, 28 passed`; at the head `59 passed`.
11. **Local gates** (b203573, carried: the Driver's runs, not rerun here as instructed). `handoff CR-573` notes: `before first push at b203573: just check: pass`, `just eval-dry-run: pass`. `work/just-check.log`: `3762 passed, 39 skipped`; `work/dry-run.log`: `dry run: 35 of 35 cases as expected`. The logs do not name the head themselves.
12. **Long gate**: not run. The diff is the eval kit and its test (`gh pr view 570`: `evals/kit/audit.py`, `skills/chantier/scripts/cli/tests/test_eval_audit_readers.py`); AGENTS.md asks it for a change to the CLI, the cards or the scenario.
13. **PR description** (b203573). `gh pr view 570 --json headRefOid,body,files`: head is b203573d6e4106cf16fcbd825a102b4744a089e4; body equals `work/pr-body.md` but for a trailing blank line. Files match Changes and Blast radius (nothing under the CLI's `src/`). Table rows: claims 1 to 3. Followed forms: claim 5. Autonomous decisions and Known gaps: `extra.txt`, `gaps.txt`, and the cases of the tests in claim 10; each stated gap reproduces as stated. Review box: `git range-diff 181d203c..3025d9c0 6152bb78..b203573d` prints `3025d9c0 = b203573d`, so the rebase left the committed change identical. Evidence, Verified and CI boxes are unchecked; CI was still in progress when read. No image; no `STALE` or `UNVERIFIED` mark.
14. **PR description, second pass** (b203573; description only, no gate and no probe run again; claims 1 to 12 stand as judged above at b203573).
    - `gh pr view 570 --json headRefOid,body,files`: head b203573d6e4106cf16fcbd825a102b4744a089e4; body equals `work/pr-body.md` but for a trailing blank line; files `evals/kit/audit.py` and `skills/chantier/scripts/cli/tests/test_eval_audit_readers.py`, as Changes says.
    - `gh api repos/gsemet/chantier/pulls/570` (full+json, `body_html`): sections, table, fold and checkboxes render; no image; no `STALE` or `UNVERIFIED` mark; no role named as doer.
    - Local gates box: `work/just-check.log` `3762 passed, 39 skipped`; `work/dry-run.log` `dry run: 35 of 35 cases as expected`; `chantier log CR-573`: `before first push at b203573: just check: pass`, `just eval-dry-run: pass`.
    - Evidence box: before 6152bb7, after b203573 (`verifier/evidence/before-after.md`); run 8 transcript J14 FAIL to PASS, C9 PASS both (claim 7).
    - Review box: `chantier log CR-573`: `r2 approved at 181d203 (uncommitted tree), committed`; `git range-diff 181d203c..3025d9c0 6152bb78..b203573d`: `3025d9c0 = b203573d`.
    - Verified box: `chantier log CR-573`: `verdict result=VERIFIED head=b203573d...`.
    - CI box: `gh pr checks 570`: `just check` (ubuntu, macos, windows), `just eval-dry-run`, `just scenario (ubuntu-latest)` all `pass`.

## Notes

- No background task started. No worktree created: the base was a temporary `git archive` export, removed. `git status --short` in the worktree is empty.

VERIFIED
