# CR-613 rebase onto CR-616 (1ee02132)

Old head 6ccad22a; new head a80a694e (86504611 feat, a80a694e fix). No merge commit.

## Commit 1 (feat)

- `docs/proofs/{claude-code,copilot,t3code}.md`: kept both sections, `start-study-reviewer` (base) then `start-issue-griller` (ours).
- `references/hosts/{claude-code,copilot,t3code}.json`: kept both rows, same order; each keeps its own means and mark.
- `commands/brief.py`: imports of both sides (`brief_folder.cr_folder` of the base; `brief_issue` and `brief_parts` of ours).
- `tests/test_brief.py`: `ROLE_COUNT` 21 (18, plus 2 of the base and 1 of ours); both the `study-reviewer` and `issue-griller` roles in the spec-folder loop; the prompt length counts the session title (ours) and the study Driver's extra line (base).
- `tests/test_brief_bytes.py`: both history sentences; `issue-griller` 5700, `griller` 6600 and `foreman` 7600 (base), `chief-of-staff` 11300 (base 11100 plus our 200).
- `tests/test_help_topics.py`: per topic, the side that changed it: `where-cr-goes`, `writer`, `griller-offline`, `board`, `no-pr-accept`, `factory`, `pr-template`, `pr-audit` from the base; `ticket-summary`, `titles`, `issues` from ours. The base's shorter `CUT_FROM` stayed.
- `tests/test_roles_data.py`: 21 roles, 17 wrappers, `issue-griller` in `STEERING`.

## Fixes with no conflict marker (in commit 1)

- `tests/test_host_rows.py`: `KNOWN` 56 -> 57 (each side added one row and wrote 56).
- `tests/test_brief.py`: two lines folded; both sides' additions made it 402 lines, over the 400 limit.

## Commit 2 (fix)

- `tests/test_help_topics.py`: base's figures with `issues=5689` (ours).

## Fast gate

`just check-changed origin/chantier/batch-35/cr-616-the-cr-driver-s-path-in-one-page`, run on a80a694e: passed, exit 0 (4215 passed, 39 skipped; release-notes ok). No failing line.
