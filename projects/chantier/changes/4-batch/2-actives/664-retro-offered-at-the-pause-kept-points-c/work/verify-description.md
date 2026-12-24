# CR-664 description check: VERIFIED

Head: d8243f0282d6eae7536bbd7faa9832f4b2d474cc

open: none
Wording: 7 lines, below (none changes the verdict)

PR https://github.com/gsemet/chantier/pull/708, the posted text as read. `<work>` is the CR's `work/` folder, `<wt>` its worktree. The full pass is `verify.md`.

## 1. Posted text and rendering

Judged at d8243f0. `gh pr view 708 --json body` compared with `<work>/pr-body.md`, link targets masked: `text equal apart from link targets: True`. The posted body has the attached image addresses where the file has relative paths.

`gh api repos/gsemet/chantier/pulls/708` (HTML form): headings Summary, Deliverables, Blast radius, Autonomous decisions, Known gaps, Changes, Human decisions, Impacts, Test plan, Internal references, in the template's order; 14 images, 1 fold, 6 boxes (5 checked); Internal references after the fold. No empty section, no `STALE` mark, no `issue:` line.

## 2. Images and the look

Judged at d8243f0. The 14 images downloaded from the posted addresses (`<work>/scratch/desc-images/`) each answer `200 image/png` and have the same SHA-256 as the file of the same pair in `<work>/verifier/evidence/`.

carried from d8243f0: unchanged images, so the look of `verify.md` claim 7 stands (no login name, no home folder, no local path).

Pairs not captured (`before-after.md`): the three `how-chantier-works*.svg`. `git diff 19ec4d0..d8243f0 -- "docs/how-chantier-works*.svg"` changes `<desc>` lines only, so there is nothing to see and no gap to list.

## 3. Against the diff

Judged at d8243f0, `git diff 19ec4d0..d8243f0` (cards, docs, evals, scenario and CLI source read).

- Each Deliverables, Changes and Impacts statement is in the diff.
- "Printed text" and "No new command, flag or record key": `git diff --stat ... -- skills/chantier/scripts/cli/src` lists `commands/endpause.py`, `commands/retro.py` and `declare/retro.py` only, and their hunks change strings only.
- The four Autonomous decisions are the specification's Q1 to Q4; `02-answers.md` records each as a default of the Chief of Staff, as the body says.
- Known gaps holds the one claim not proved (a live session asks and waits) and the live card loading. No failed claim was accepted.

## 4. Checked boxes

Judged at d8243f0.

| Box | Proof |
|---|---|
| New or changed tests | `verify.md` claims 1, 2 and 6 |
| Local gates: none, the PR's CI is the pre-push gate | the project's `AGENTS.md`; the template's form |
| Evidence | `verify.md` claim 7; section 2 above |
| Review approved | `log CR-664`: `r2 inspector approved at 40216bdc...`, `r2 approved at 40216bd, committed as 79ffc86` |
| Verified | `log CR-664`: `verdict result=VERIFIED head=d8243f0...` |

The approval holds at the head: `git log --format="%H %P %T"` gives the tree `db1489e0...` for 79ffc86 and d8243f0 alike, `git diff --stat 79ffc86 d8243f0` is empty, and `git range-diff 40216bd..79ffc86 19ec4d0..d8243f0` prints `=`.

"CI green" is unchecked, rightly: `gh pr view 708 --json statusCheckRollup` at d8243f0 shows the four macOS and Windows `just check` shards still in progress; the other four checks succeeded. The head has not moved.

## Wording

Wording: Summary: "at every batch pause without being asked for" -> "at every batch pause (in a factory batch, at its close) without being asked for"
Wording: Deliverables: "which the steering session drafts from on a yes." -> "from which the retro is drafted on a yes."
Wording: Human decisions: "decided by the Chief of Staff and **not the owner's own answers**" -> "taken as defaults by an agent and **not the owner's own answers**"
Wording: Human decisions: "also by the Chief of Staff." -> "also by an agent."
Wording: Human decisions: "" -> "- The owner's own request: at the end of a batch the retro is offered, never run automatically; the kept points are shown with ideas, and only the user chooses what is filed."
Wording: Changes: "Byte figures raised in `test_help_topics.py`." -> "Byte figures raised in `test_help_topics.py`; the scenario's pause check follows the new line."
Wording: Test plan: "(carried from `40216bd`)" -> "(carried from `79ffc86`: rebased, same tree)"
