# Description of PR 732, CR-681

Result: VERIFIED (description only; the criteria are in `verify.md`, C14 `UNVERIFIED` there and in the body)
Head: accfcaadd01bc73e9f8ea52e801c91d6d0cc1c85
open: none

## As posted (accfcaa)

- `gh pr view 732 --json body`: equals `work/pr-body.md` but for a trailing newline; head `accfcaad`, base the CR-679 branch.
- Renders: sections, one `<details>` fold, the mermaid diagram (rendered with mermaid 11 at `securityLevel: strict` in headless Chrome; `<name>` is kept). Capture `verifier/evidence/mermaid-accfcaa.png`; look: no user name, no path. The PR carries no image.
- Checked boxes:
  - tests fail on the previous code: head tests copied onto a detached `68cc7eb` worktree (removed after): `7 failed, 79 passed, 23 errors`; none of the four new files passes a test there (`verifier/evidence/base-tests-68cc7eb.txt`). `test_help_topics.py`, a byte-budget figure, is the changed file with no failure there.
  - no before capture: `git grep -e --environment 68cc7eb -- skills/chantier/scripts/cli/src` finds nothing.
  - long gate: `work/gates/20261225-053025.log`, first line names `accfcaad`, result pass.
  - review: `inspector-r3.json` APPROVE at `ccf4106a`; Driver's note `committed as accfcaad` (`log CR-681`).
  - verified: `verdict` VERIFIED at `accfcaad` in the log. CI: `gh pr checks 732`, 6 of 6 pass.
- Stated facts not spelled out in `verify.md`, read at accfcaa:
  - carried files saved before the command's own checks: `commands/carried.py`, `prepare` calls `_save` last, before the command runs.
  - `note --draft` outside the files folder goes to `work/<name>`: `clients/upload.py`, `_draft`.
  - `status` and `next` show `on <name>`: `commands/batch_status_rows.py` (`places.tail`), `commands/next_advice.py` (`_cr_next`).
  - older build cannot read a profile with a name: at `68cc7eb` `clients/profiles.py` does `Profile(**raw)` with no unknown-key filter.
  - reviewed copies and carried drafts stay on the Driver's machine: `clients/held.py`, `review_copies.lines(..., work)`; `work/` is not refreshed.
- Gaps: C14 is marked `UNVERIFIED`; the three minor findings of `inspector-r3.json` on the help topic and `board/files.py` and the two notes of `verify.md` are all listed.
- Decisions: the Human decisions match `02-answers.md` Q1, Q12, Q48, Q49, Q52.1. No `issue:` line, so no ticket is owed.
- Internal references stay in their section.
