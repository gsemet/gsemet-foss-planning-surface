# CR-133 description pass: PR 117 as posted (short pass)

Result: VERIFIED (the two failed items are fixed, both Wording lines are applied)
Head: 1a84ec77a74fdf4ec44736ad90351ac3c24aafea
open: none

Judged SHA of every claim below: 1a84ec77a74fdf4ec44736ad90351ac3c24aafea. `verify.md` (the full pass) is unchanged.

## The posted text

- `gh pr view 117 --json title,body,headRefOid,baseRefName,state,isDraft`: head `1a84ec77…` (the same as the worktree's `git rev-parse HEAD`), base `main`, open, draft, title unchanged.
- Posted body against `work/pr-body.md`: `git diff --no-index --ignore-space-at-eol --ignore-blank-lines` shows no difference. Copy: `scratch/pr117-body.posted-3.md`.
- Change since the last check: `git diff --no-index scratch/pr-body.checked-1.md pr-body.md` holds the four edits below and nothing else.
- Rendering (`gh api repos/gsemet/okf-schema/pulls/117`, `Accept: application/vnd.github.full+json`): headings, table, lists, check boxes and `Closes #77` render. No image, no fold, no `STALE` mark, no Review box. No user name or home folder in the text.

## The failed items

- Human decisions: the `sed -i` bullet is now the first of Autonomous decisions, and Human decisions keeps only what `02-answers.md` records. Fixed.
- Known gaps, C15: the posted line reads "**UNVERIFIED:** the maintainer has not yet been shown the three clips; that is due before the merge." It matches `verify.md` `C15 UNVERIFIED`; `log CR-133` holds no later record that the user saw them (O-19 records the Chief of Staff watching them). Fixed.

## Wording lines of the last pass

- Description: "…is removed, and `/` separates the rest of that path." Applied (`verify.md` C4).
- Known gaps: "…are skipped, so those two clips were never run on macOS." Applied (macOS job log, `scratch/ci-161341647751.log`).

## Carried

- The other claims of the posted text, carried from 1a84ec7: same head, text unchanged since `scratch/pr-body.checked-1.md`. `gh pr checks 117` read again: preflight 3.12, preflight 3.13, windows, macos pass (`publish-requirements-site`, `tag-release` skipped).
