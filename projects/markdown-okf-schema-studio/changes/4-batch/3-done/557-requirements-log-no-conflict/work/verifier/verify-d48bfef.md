# CR-557 verification (first)

Head: d48bfef6072da11ba036c9dbc0e1aff94b666d9b

Base: 0f18d935. PR 624, head on the forge: the same SHA. Local host: Windows. Linux: CI job `static`.
Probes: `verifier/flows.sh`, `verifier/shared_lines.sh`, `verifier/retire.sh`, `verifier/tails.py` (arguments: worktree, scratch folder). Outputs: `verifier/evidence/`. Scratch repositories removed.

## Failed claims

### F1. "a rebase keeps both sides' lines" is false when two entries end with the same line (judged at d48bfef)

Claimed by the PR body (Changes, `.gitattributes`), the `.gitattributes` comment and `requirements/guidelines/project.guidelines.md` ("a rebase keeps both sides' lines without a conflict").

Command: `bash shared_lines.sh <worktree> <scratch>`, flow `shared-tail`: branches a and b each add an entry under 2099-01-02 that ends with `- No requirement changes.`; `git rebase a b` with the head's `.gitattributes` and log.

Output (`evidence/shared_lines.log`, `evidence/shared_tail_raw.log`):

```text
rebase exit 0
requirements-log: fixed 0 repeated dates, 0 moved, 1 blank lines
### Split A (CR-A)
Reason: CR-A.
- Moved: markers of A.
                                  <- A's "- No requirement changes." is gone
### Split B (CR-B)
Reason: CR-B.
- Moved: markers of B.
- No requirement changes.
```

Each branch added that line once; the result holds it once, under B. The raw rebase result already lacks it (git's union, not the normaliser). No message, and the normaliser then leaves a log that looks right. D6 and "Known gaps" name only a line both branches edited. A shared line in the middle of two entries was kept (flow `shared-middle`).
How often: `python -I tails.py requirements/tiers/log.md`: `276 entries; 6 share their last line with another entry`.
Possible fix: name this limit in the three texts and in Known gaps, or detect it.

### F2. Goal 3, `okfreq retire`: on Windows `just requirements-lint` now fails after it (judged at d48bfef)

Command: `bash retire.sh <worktree> <scratch>` (`okfreq new swrs`, `okfreq retire`, then the checks). Output (`evidence/retire.log`):

```text
== checkout of the head's log
CRLF lines 0, bare LF lines 3104
requirements-log: passed
== okfreq new, then okfreq retire
Retired SwRS-MDOKFSTUDIO-DIAG-144; its number will not be reused
CRLF lines 3105, bare LF lines 0
== the second step of requirements-lint (new): log --check
requirements-log: line 1: the text differs from its normal form; run just requirements-update
requirements-log: FAILED
log --check exit 1
== the check that ran before this change: okfreq lint --check
okfreq lint --check exit 0
== the first step of requirements-update: the normaliser
requirements-log: fixed 0 repeated dates, 0 moved, 0 blank lines
CRLF lines 2795, bare LF lines 310
requirements-log: passed
```

`okfreq retire` rewrites the log with CRLF on Windows. `scripts/requirements_log.py` does not accept CRLF: `--check` fails naming line 1, which is not the line at fault; the write mode reports 0 changes of every kind while it rewrites the file to mixed line endings (specification: "changes no other text"). `just requirements-update` clears the failure; Git's `eol=lf` normalises at commit. Neither new test covers a CRLF log. Linux behaviour of `retire` not run.

## Claims that hold

All at d48bfef.

1. Goal 1, no conflict. `bash flows.sh <worktree> <scratch>` (`evidence/flows.log`), head's `.gitattributes` and `requirements/`, real `git rebase`:
   - same new date: `rebase exit 0`, `conflict markers: 0`, one `## 2099-01-02`; `--check before exit 1`, `requirements-log: fixed 0 repeated dates, 0 moved, 1 blank lines`, `--check after exit 0`, `okfreq lint --check after exit 0`;
   - two new dates, older first: `rebase exit 0`; `--check before exit 1`, `okfreq lint --check before exit 1`; `fixed 0 repeated dates, 2 moved, 1 blank lines`; both exit 0 after; 2099-01-03 above 2099-01-02;
   - two new dates, newer first: `rebase exit 0`, `--check` 1 then 0.
   - control without the attribute: `CONFLICT (content): Merge conflict in requirements/tiers/log.md`, `rebase exit 1`.
2. Goal 2, `scripts/check_requirement_ids.py` on a scratch repository with a bare `origin` (`evidence/flows.log`):
   - CR-528/CR-535 case: `SwRS-MDOKFSTUDIO-DIAG-138 is also added by origin/chantier/b/y (46d89f6); ...`, `FAILED`, exit 1; the same with a forge-style test merge as HEAD;
   - different ids: `passed (1 ids added, 1 refs compared)`;
   - stacked branch above and cherry-picked copy: `passed (1 ids added, 3 refs compared)`; from the upper branch of the stack: `passed (1 ids added, 2 refs compared)`;
   - `origin/nowhere`: `the base 'origin/nowhere' does not resolve; fetch the base and the full history: locally 'git fetch origin'; ...`, `FAILED`, exit 1;
   - id already on main: `is also added by origin/main (d57edac)`, exit 1.
3. At the head, in the worktree:
   - `just requirements-lint`: exit 0, `1256 requirements, 0 errors, 41 warnings`, `requirements-log: passed`;
   - `just requirements-update`: exit 0, `requirements-log: unchanged`; `git hash-object requirements/tiers/log.md` 3d9581c8 before and after; `git status --porcelain` empty;
   - `git fetch origin`, `just requirements-ids-check`: `passed (0 ids added, 19 refs compared)`, exit 0; the same with the PR's base;
   - `okfreq validate requirements --check-links --project-root .`: `0 errors`, exit 0;
   - `pytest -n auto test_requirements_log.py test_check_requirement_ids.py test_check_runner.py test_guideline_isolation.py`: `41 passed`.
4. Evidence 7, CI at d48bfef (`gh pr checks 624`: `static pass`, `static-windows pass`, `security`, `viewer-graph`, `visual` 1 to 4, `visual-scope`, `report`, `checks` pass; heavy jobs skipping). Job logs (`evidence/ci-static.log`, `evidence/ci-static-windows.log`), both: `HEAD is now at 8c47e65d Merge d48bfef... into 0f18d935...`, `check-requirement-ids: passed (0 ids added, 10 refs compared)` right after `check-no-merge-commits: passed`, `ci-static: passed`.
5. PR body against the diff: the 12 files of `git diff --stat 0f18d935..HEAD` match Changes. First run of the normaliser: on the base's log it prints `fixed 0 repeated dates, 0 moved, 1 blank lines` and gives blob 3d9581c8, the head's log. "Tests fail on the previous code": both scripts are absent at 0f18d935 and its justfile has 0 mentions of `requirements-ids-check` (checked by absence; the suite was not run at the base).
6. Local gate: not rerun. `chantier handoff CR-557` note `before first push at d48bfef: just preflight: pass` (no `chantier gate` log exists). `out/reports/check/` agrees with the body: `572 passed` (release tests), `pass 5990`, `skipped 8` (unit).
7. Review box: log note `move 776a367..d48bfef (conflict) inspector approved at d48bfef6072da11ba036c9dbc0e1aff94b666d9b`.
8. The body's CI box is unchecked although CI is now green at the head: to update, not a failure.

## Not covered

`okfreq new` and `okfreq retire` ran; `new` leaves the log alone. `just requirements-report` was not run on its own (it is part of the green `static` job).

NOT VERIFIED
