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

## 8. Description pass on the body as posted (12e930c)

Command: `gh pr view 569 --json headRefOid,body` (head 12e930c), against `git diff origin/main...HEAD`, claims 1-7, `$CHANTIER log CR-574` and `help verifier-description`. No code probe, no gate rerun.

Holds:
- Review box: log note `r2 approved at 181d203c, committed as 3d22ef86`; `git range-diff 3d22ef86~1..3d22ef86 12e930c~1..12e930c` prints `1: 3d22ef86 = 1: 12e930cc`.
- `just check` 3740 passed, 39 skipped: `gh run view 47208403757 --log`, `just check (windows-latest)` prints that line. `just mod` 132 pass: `work/mod.log`. Dry run 35 of 35: `work/eval-dry-run.log`.
- CI green: `gh pr checks 569`, five jobs pass.
- Audit tests fail on the previous code: `git grep -c allowed_write 6152bb78 -- evals/kit/audit.py` finds nothing (exit 1), and the new tests call it or expect the new shell sighting (read, not run).
- Table cells "Audit before" are now narrowed (the remark of claim 7). No image; no STALE mark.

Fails:
- The audit's reach is overstated. The table row "script ... Audit now: fails" and Changes "a script fails, shell writes included" are unqualified; Known gaps names only `cp`. Command: `sed -n 251,262p evals/kit/audit.py` shows `SHELL_WRITES` holds three patterns only: `Set-Content|Add-Content|Out-File`, `[IO.File]::Write*/Append*`, and `>`/`>>`. So a scratchpad script made by `tee`, `sed -i`, `mv`, `Copy-Item`, `Move-Item`, `Rename-Item` or `New-Item`, which the guard now refuses (claim 1 and the diff's tests), is not seen by the audit. `git diff origin/main...HEAD -- evals/kit/audit.py` leaves `SHELL_WRITES` unchanged.
- Fix (description only): replace the gap "The audit does not see `cp`." with "In the shell, the audit sees only `>`/`>>`, `Set-Content`, `Add-Content`, `Out-File` and `[IO.File]` writes: a script made by `cp`, `mv`, `tee`, `sed -i`, `Copy-Item`, `Move-Item`, `Rename-Item` or `New-Item` is not seen", and say "those shell writes" under Changes.

The code claims 1-6 stand as judged at 12e930c.

NOT VERIFIED

## 9. Second description pass, on the body posted again (12e930c)

Command: `gh pr view 569 --json headRefOid,body` (head 12e930ccc71d2ee4e149fb47805c560cad6bd2de), `gh pr checks 569`, `sed -n 905,940p evals/kit/audit.py`. No code probe, no gate rerun.

Holds:
- The failure of section 8 is fixed: the table says "by the shell writes the audit sees (see Known gaps)", Known gaps names the three shell forms the audit sees and those it misses, Changes says "those shell writes".
- `gh pr checks 569`: five jobs pass. Review, gates and test boxes as in section 8. The CI and Verified boxes are ticked; Verified rests on this pass.

Fails:
- The audit's reach is still overstated for one driving agent. The table is headed "Audit before/now (read-only or driving agents)" and says a scratchpad script fails by file edit. `DRIVERS` includes `release-driver` (line 135), and the "writes no code itself" check keeps a release-driver's write only when `re.search(r"[/\](src|tests)[/\]", w)` matches (line 931). `release-driver` is not in `READ_ONLY | reviews` (lines 136, 853). So a release-driver's scratchpad script (`.../scratchpad/fetch.py`) passes the audit, before and now. Claim 4 probed verifier, inspector and cr-driver only. Judged by reading the source.
- Fix (description only): add to Known gaps "The audit does not flag a Release driver's scratchpad script unless its path holds `src/` or `tests/` (unchanged)".

The code claims 1-6 stand as judged at 12e930c.

NOT VERIFIED

## 10. Third description pass, whole body (12e930c)

Command: `gh pr view 569 --json headRefOid,body` (head 12e930ccc71d2ee4e149fb47805c560cad6bd2de, base main), `git diff origin/main...HEAD`, the `write-guard` row of `skills/chantier/references/hosts/{claude-code,t3code,copilot}.json`, `grep -n "name:\|writes:" skills/chantier/roles.yaml`, `evals/results/real-foreman-2026-12-03-run8.md` lines 1 and 105-111. No code probe, no gate rerun.

Holds: the audit gaps of sections 8 and 9 are now in Known gaps; extension list, shell forms, Autonomous decisions, Known gaps, Blast radius, Changes, Human decisions and Test plan agree with the diff and claims 1-6.

Fails (one defect, three places): the write guard's reach is overstated.
- Impacts says "An agent that tries to write a script in its scratchpad is now refused and told where to write." Summary and the "Guard now: refused" column carry no limit, and Known gaps names none.
- `t3code.json` write-guard: "T3 Code has no chantier PreToolUse hook: no guard refuses a write outside the `writes:` folders." `copilot.json`: "Copilot has no hook".
- `claude-code.json`: "Not guarded: the main session, the Release, stack and QA drivers, the Spec agents, the Griller, the Demo explorer, any agent with no `writes:` line." roles.yaml gives `writes: none` to the release, stack and QA drivers and the demo explorer, whose cards (but the main session's) this PR changes or whose scratchpad writes the audit reads.
- The defect's own case, run 8, ran on T3 Code: there this change's guard refuses nothing.
Fix (description only): Impacts: "On Claude Code, a worker or CR Driver that tries to write a script in its scratchpad is now refused and told where to write." Known gaps: "The write guard runs on Claude Code only, for the workers and the CR Driver: on T3 Code (where run 8 found the case) and Copilot, and for the release, stack and QA drivers and the main session, only the card's rule applies."

Remark, not a failure: the first table row's "Audit before: fails by file edit" does not hold for the release driver outside `src/` and `tests/` (same `release-driver` filter as the known gap).

The code claims 1-6 stand as judged at 12e930c.

NOT VERIFIED

## 11. Fourth description pass, on the body posted again (12e930c)

Command: `gh pr view 569 --json headRefOid,body` (head 12e930ccc71d2ee4e149fb47805c560cad6bd2de), `gh pr view 569 --json body -q .body | diff --strip-trailing-cr - work/pr-body.md` (one trailing blank line only), `gh pr checks 569`, `help verifier-description`. No code probe, no gate rerun.

- The failure of section 10 is fixed: Impacts reads "On Claude Code, a worker or CR Driver that tries to write a script in its scratchpad is now refused"; the first Known gaps bullet limits the guard to Claude Code, the workers and the CR Driver, and names T3 Code, Copilot, the release, stack and QA drivers and the main session. This agrees with the `write-guard` rows cited in section 10. The Summary and the table's "Guard now" column are read with that bullet.
- The audit gaps of sections 8 and 9 remain in Known gaps. The remark of section 10 (release driver in "Audit before") is covered by the known gap marked "(unchanged)".
- `gh pr checks 569`: just check (ubuntu, macos, windows), just eval-dry-run and just scenario (ubuntu) pass at this head.
- Review, gates and test boxes as in section 8. No image, no STALE mark; role names appear only as what the change affects.
- Claims 1-6 carried from 12e930c: same head, nothing moved.

VERIFIED
