# CR-675 description pass: NOT VERIFIED

Head: 4a1f600250897e0157999ba131799065c336871e
PR: https://github.com/gsemet/chantier/pull/722 (draft), the description as posted.
Failed: "Autonomous decisions" drops D2, the `/chantier:configure` question.
open: the failed claim above

Only the posted text was judged. Nothing was built or run again but the reads below.

## Failed: a decision is dropped (4a1f600)

`02-answers.md`: "Chief of Staff, not the owner's answers [...]: the specification's defaults D1 to D5 are taken". `03-change-spec.md`: "The defaults below are the spec-writer's, to be reviewed at the PR."

The posted section opens "These defaults were not discussed with the owner and are to be reviewed here:" and lists D1 (the flag), D3 (Configuration page), D4 (copies) and D5 (no root file). D2 (`/chantier:configure` asks whether a change is for this project or for all, this one recommended) is not there. It appears under Deliverables only, as delivered behaviour, so the owner is not told it is a default to review. The project's audit list (`references/pr-audit.md`, item 7) asks that nothing be dropped.

Fix, one bullet added to "Autonomous decisions":

    - With an external planning surface, `/chantier:configure` asks once whether the changes are for this project (the recommendation) or for all the surface's projects.

## The rest holds (4a1f600)

- Posted text: `gh pr view 722 --json body` equals `work/pr-body.md` and `work/scratch/pr-body.checked-1.md` (`diff`: no difference, CR and blank lines aside). `headRefOid` and the worktree's `rev-parse HEAD` are 4a1f600: the head has not moved past a proof.
- Rendering: read as source; headings, lists, one `<details>` with a blank line after its summary; no image, so no look; no `STALE` or `UNVERIFIED` mark (`grep`: none).
- Summary, Deliverables: proved by `verify.md` points 1 to 6 and D2 (the card's text).
- Changes against the diff: `git diff --stat origin/main...HEAD` shows the four modules named, the two configuration cards, the six documents, `test_help_topics.py` and `test_models_command.py`; `playbook/edit_text.py` changes its docstring only. Nothing claimed is missing.
- Blast radius: `verify.md` D3 (board write path); `git diff --name-only` shows no `layers.py`, board or web client file.
- Known gaps: the lock and the board's page match `verify.md`; "card's text only" matches D2.
- Point 7 of `verify.md` was `UNVERIFIED` (jobs pending): `gh pr checks 722` now shows all six jobs `pass` (`just check` ubuntu and windows 1/2, 2/2; `just eval-dry-run` both; `just scenario` ubuntu). No gap to mark.
- Test plan, checked boxes: tests in the diff; the local gate at this head is recorded in `work/conflict-resolver/conflicts.md` ("one commit 4a1f6002 [...] gate: `just check-changed origin/main` passed"), not by `check-changed.log`, which is the run before the rebase; evidence is `verify.md`'s flow; review is the log's note "move 165b6c0..4a1f600 (conflict) inspector approved at 4a1f600"; verified is the log's `verdict result=VERIFIED head=4a1f600...`; CI as above.
- Title, Grade, Internal references: no fault.

## Wording

Wording: Autonomous decisions: "The flag is `--surface`; without it nothing changes." -> "The command is added although the per-project copies now repeat the shipped defaults, so that the next shared list is not copied again. The flag is `--surface`; without it nothing changes."
Wording: Impacts: "A setting meant for all projects of a surface can live in one file." -> "A role's model or escalation list meant for all projects of a surface can be written once, in one file."
