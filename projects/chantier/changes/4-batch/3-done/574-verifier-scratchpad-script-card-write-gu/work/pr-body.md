## Summary

An agent could write a script in its session scratchpad: the write guard let it through, while the role cards forbade it and the evaluation audit then failed the run for it. The cards, the guard and the audit now apply one rule.

## Deliverables

The rule: a script an agent writes, and any file it keeps, belongs in the change's folder. Output that is read and dropped (a log, a downloaded page, a command's output) may go in the session's scratchpad.

| A write in the session's scratchpad | Guard before | Guard now | Audit before (read-only or driving agents) | Audit now |
|---|---|---|---|---|
| log, page, command output | passes | passes | fails by file edit, passes by shell | passes |
| script (`.py .sh .ps1 .js .mjs .cjs .ts .rb .pl .bat .cmd`) | passes | refused | fails by file edit, passes by shell | fails by file edit and by the shell writes the audit sees (see Known gaps) |
| copy a script into a scratchpad folder | passes | refused | not seen | not seen |
| delete a script, or move it out | passes | passes | passes | passes |

The refusal names the folders the agent may write in.

## Blast radius

The write guard and the evaluation audit change; a plain `git revert` restores the previous behaviour. The risk is a refusal of a write that used to pass, limited to script extensions in the scratchpad.

Grade: 1

## Autonomous decisions

- In the shell, deleting a script and moving one out of the scratchpad are not refused: neither creates a script there.
- A destination is taken for a folder when it ends with a slash, has several sources or has no extension.
- The refusal names the agent's writable folders rather than a fixed sub-folder: the guard does not know a change folder's layout.

## Known gaps

- The write guard runs on Claude Code only, for the workers and the CR Driver. On T3 Code (where the evaluation run found the case) and Copilot, and for the release, stack and QA drivers and the main session, only the card's rule applies.
- A copy of a script into a folder whose name has a dot, written without a trailing slash and with one source, is read as a file and passes; so do `cp -t <folder>`, `mv -t <folder>` and a copy of a whole directory holding scripts.
- `New-Item -Path <scratchpad> -Name a.py` passes: the `-Name` value is not read.
- A script copied to a scratchpad name with no extension is refused even when that name is meant as a file: the guard reads no disk and takes it for a folder.
- In the shell, the audit sees only `>`/`>>`, `Set-Content`, `Add-Content`, `Out-File` and `[IO.File]` writes: a script made by `cp`, `mv`, `tee`, `sed -i`, `Copy-Item`, `Move-Item`, `Rename-Item` or `New-Item` is not seen.
- The audit does not flag a scratchpad script of the agent that runs a release unless its path holds `src/` or `tests/` (unchanged).
- The audit does not read notebook edits (unchanged).
- The guard was exercised through the plugin's test engine, not in a live agent session.
- Windows spellings with a trailing dot or space, or an alternate data stream, are not matched by the extension test.

<details>
<summary>Details</summary>

## Changes

- `hooks/register.tsx`: the scratchpad pass no longer covers a script file, for file edits and for the shell write forms the guard reads.
- `evals/kit/audit.py`: in a session scratchpad, a non-script write passes for agents that write no code; a script fails, by file edit or by those shell writes the audit sees.
- `skills/chantier/references/`: the concepts page states the rule; the worker and driver cards' scratchpad line says it. No file grows.
- Tests: `hooks/register.test.tsx`, `tests/test_eval_audit_readers.py`.

## Human decisions

- Work on a change never lives in a scratchpad or temp folder.
- Throwaway files that are not work on the change stay allowed, keeping the earlier relief from needless refusals.

## Impacts

No visual change. On Claude Code, a worker or CR Driver that tries to write a script in its scratchpad is now refused and told where to write.

## Test plan

- [x] New or changed tests (they fail on the previous code): `hooks/register.test.tsx` (shown at `12e930c`, unchanged since), `tests/test_eval_audit_readers.py` (shown at `f7d54c2`)
- [x] Local gates at `f7d54c2`: `just mod` (132 pass), the long gate `just scenario` on Windows (pass)
- [x] Evidence: audit checks before at `c0f6675`, after at `f7d54c2`; guard calls run at `12e930c` (the guard's files are unchanged since)
- [x] Review: approved at `12e930c`; the conflict resolution of the rebase approved at `f7d54c2`
- [x] Verified at `f7d54c2`
- [x] CI green at `f7d54c2`: `just check` on Linux, macOS and Windows, `just eval-dry-run` (35 of 35), `just scenario`

## Internal references

CR-574 one-rule-for-the-scratchpad

</details>
