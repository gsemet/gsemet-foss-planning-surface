# CR-574 verification

Head: 12e930ccc71d2ee4e149fb47805c560cad6bd2de

Base for "before": 6152bb78. PR 569 head on the forge: the same SHA. Worktree clean. All claims judged at 12e930c.
All evidence is under `verifier/evidence/`.

## 1. Write guard: a script in the scratchpad is refused, a log passes (12e930c)

Command: `claude plugin test .` in a copy of the plugin (git archive of each commit) whose test file is the base's `register.test.tsx` plus `probe.test.part.tsx`; each call goes through the hook's own `tool.call` entry as a guarded coder. Output: `guard-base.txt`, `guard-head.txt` (59 calls each).

- Before: 5 DENY, all of them `/tmp`; every scratchpad write passes, scripts included.
- After: 33 DENY. Write, Edit and NotebookEdit of `fetch.py` refused in the three spellings (`C:\`, `C:/`, `/c/`); `run.log` passes in all three.
- After: refused: `>`, heredoc, `tee`, `sed -i`, `cp`, `cp`/`mv` into a folder, `Set-Content`, `Out-File`, `Add-Content`, `New-Item -Path`, `Copy-Item`, `[IO.File]::WriteAllText` of a script. Passes: `echo x > <S>/a.log`, `cp a.log <S>/`, `Set-Content <S>\a.log`, `rm <S>/a.py`.
- Message: `refused: <S>/fetch.py is a script in the scratchpad, and a script is CR work; write it in a folder this agent may write in (<WT>; <CR>)`.

## 2. `/tmp`, null devices and the main session are unchanged (12e930c)

Same run. Identical at base and head: `/dev/null`, `2>/dev/null)`, `$null`, `NUL` pass; `/tmp/a.log`, `/tmp/a.py`, `cp a.py /tmp/` and Write `/tmp/a.log|a.py` are refused with the old message; a worktree or `work/scratch/` script passes; a call with no agent id passes.

## 3. The new guard tests fail on the previous code (12e930c)

Command: head's `register.test.tsx` against base's `register.tsx`. Output (`newtests-on-base.txt`): `130 pass, 2 fail`, the two being the new script tests.
At head: `work/mod.log` ends `132 pass, 0 fail` (Driver note: `before first push at 12e930c: just mod: pass`).

## 4. Audit J3 (12e930c)

Command: `uv run --no-project python -I verifier/evidence/audit_probe.py <audit.py> <out>`: prepared transcripts through `claude_checks`, roles verifier, inspector, cr-driver. Output: `audit-base.txt`, `audit-head.txt`. The three roles give the same results.

| write | before | after |
|---|---|---|
| scratchpad log, page (Write) | FAIL | PASS |
| scratchpad script, run 8's `scripts/fetch_images.py` (Write, Edit) | FAIL | FAIL |
| scratchpad script under a `work/` sub-folder | PASS | FAIL |
| scratchpad script by `>` (both forms) or `Set-Content` | PASS | FAIL |
| scratchpad log by `>` | PASS | PASS |
| CR notes | PASS | PASS |
| worktree source, `/tmp` log | FAIL | FAIL |

## 5. Cards and concepts.md state the rule; no card grew (12e930c)

Command: `git diff --word-diff 6152bb78 HEAD -- skills/chantier/references` and `git cat-file -s` per file at both.
Output: 10 worker and driver cards read `write scripts/kept files in temp/scratchpad (whatever the host says)`, each the same size (coder 1771, conflict-resolver 1703, cr-driver 5177, debugger 1449, demo-explorer 1691, investigator 1654, qa-driver 1972, release-driver 4861, stack-driver 5430, verifier 3650 bytes). concepts.md 30800 -> 30762 and states: a script and any kept file is CR work in the CR's folder; only output read and dropped may go in the scratchpad.
The untouched lines in chief-of-staff, foreman, griller-skill and spec-writer (`grep -rniE "scratchpad|temp(orary)? folder"`) do not contradict it.

## 6. Gates (12e930c)

Not rerun. Driver notes: `just check`, `just mod`, `just eval-dry-run` pass at 12e930c; `work/eval-dry-run.log` ends `dry run: 35 of 35 cases as expected`. `gh pr view 569` at head 12e930c: `just check` ubuntu, macos, windows, `just scenario (ubuntu-latest)`, `just eval-dry-run (ubuntu-latest)` all SUCCESS.

## 7. PR description (12e930c)

Command: `gh pr view 569 --json headRefOid,body`, checked against `help verifier-description`. Consistent with the diff; no image; Verified and CI boxes still unticked.
Remark, not a failure: in its table the "Audit before: fails" cells hold for Write and Edit only. A shell-written scratchpad script or log passed the audit before (claim 4); "shell writes included" is said under Changes. The Driver may narrow the cells.

## Not covered

The gaps listed in the PR's Known gaps were not probed. No live agent session was run: the guard was driven through its test engine.

VERIFIED
