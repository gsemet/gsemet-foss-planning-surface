# CR-125 description pass: VERIFIED

Head: 74cae2f7118558e26c882d166124c9e5c23bbcf1
open: none
Posted body of PR 105 equals work/pr-body.md (apart from the final newline). Wording: 3, at the end.

## Checks (all at 74cae2f)

- Posted text and head: `gh pr view 105 --json body,headRefOid` against `work/pr-body.md`; `headRefOid` 74cae2f7..., no `STALE` mark.
- Renders: `bodyHTML` (GraphQL) has the sections, the table, the code block and the task lists; no image, so no image look. No login name or home folder in the text.
- Matches the diff: `git diff --stat d9831ec 74cae2f` (20 files). Command, `marker_counts`, docs, both skills, SwRS-021, showcase are there; scaffold, `DEFAULT_CONFIG`, `README.md`, both `okf-rec` pages and `CHANGELOG.md` are not.
- "what those pages say about `trace` stays true": they name `okfreq trace`, `trace --json` and `scenario_markers` (grep of `README.md`, `docs/spec/okf-rec.md`, `docs/source/specifications/okf-rec.md`); verify.md C2 shows all three unchanged.
- Result table, mapping, `marker_counts`, older trace, escaped output, decisions: verify.md C1 to C10 and C15; `mapped` counts `null` entries (`trace_compare.py`, `mapped=len(mapping)`; C3 "5 mapped").
- Checked boxes: preflight and tests: gate log `work/gates/20261226-213401.log` (`2540 passed, 16 skipped`, `result: pass at 74cae2f...`); documentation: verify.md C13 and Section 4.
- "no new warnings": same gate log, 0 lines matching `warnings summary`, `N warnings in`, `WARNING:` or `Warning:`; docs `build succeeded.`
- "New tests ... do not exist without this change": `work/verifier/evidence/v1-before-after.log`.
- "Review: approved": Driver's note `move ff623f8..74cae2f (conflict) inspector approved at 74cae2f` (`log CR-125`).
- "shells available on Windows": `host-git-bash.log`, `host-powershell-5.log`, and `cmd.exe`, not run by the full pass, run now.
  Command: `python verifier/mx_setup.py <okfreq>`, then `cmd.exe /d /c verifier\mx_cmd.cmd <okfreq> scratch\v\mx`.
  Output (`work/verifier/evidence/host-cmd.log`): `OK: 6 requirements before, 4 after, 4 mapped; ...` exit 0; lossy trace `tests: 3 markers before, 2 after`, `tests #S1: 2 markers before, 1 after`, `2 differences in 1 requirement.` exit 1. `pwsh`, `nu` and WSL are not there.
- "No CI": `gh pr checks 105`: `no checks reported`; `statusCheckRollup` `[]`.
- Known gaps: the two 0.22.0 entries are in the `marker_scan` docstring (`core.py`), from 74cae2f and cfd4270; `pwsh`, Linux and macOS not run (verify.md C9). No `UNVERIFIED` claim, uncaptured pair beyond that, or accepted failed claim.
- No `issue:` line, so no ticket to name. Not a version pull request, so no release notes are owed.

## Wording

Wording: Description: "| 0 | Nothing is lost |" -> "| 0 | Nothing is lost or gained |"
Wording: Description: "check out the earlier commit and trace it again." -> "check out the earlier commit and trace it again with this version."
Wording: Known gaps: "one from this change and one from the change below it." -> "one from this change and one from the junction refusal lower in the stack."
