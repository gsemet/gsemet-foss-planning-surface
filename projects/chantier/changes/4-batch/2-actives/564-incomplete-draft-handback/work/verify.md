Head: 28c98f51e5e050a9f44d46738b1bc4be18947623

# CR-564 verification, second judgment

Head `28c98f51e5e050a9f44d46738b1bc4be18947623` (`git rev-parse HEAD` in the worktree; `gh pr view 555 --json
headRefOid` gives the same). New base `33a8fb0f` (head of PR 556), old base `0abd6260`. Previous judgment, at
`3964965854f22564d949b5efc48bad84abad5023`: `verifier/verify-3964965.md`.

Result: the code, cards, rails list and scenario texts stand. The diagram now renders. One claim fails: the
posted description names the wrong stack under this branch (claim 6). It needs no code change and no push.

## 0. The move left the CR's commit unchanged: PASS (28c98f5)

`verifier/evidence/move-28c98f5.txt`.

- `git range-diff 0abd6260..3964965 33a8fb0f..28c98f51` -> `1:  39649658 = 1:  28c98f51`.
- `git show <sha> | git patch-id --stable` -> `61228a0582689e17acf6337a760708773cf4fa6d` for both.
- `git diff --name-only 0abd6260 33a8fb0f`: no `driver.py`, `driver_checks.py`, `handback_text.py`,
  `cr-handback.md`, `handback-refused.md` or `SCORECARD.md`. The CLI source it changes is `brief`,
  `brief_points`, `orders*` and `declare/brief.py`; `git grep` finds no import of them in `driver.py`,
  `driver_checks.py` or `handback_text.py`.
- The one file changed on both sides is `scenario/run_scenario.py`; the base's lines there add no `handback`
  call (0 added lines naming `handback` in `scenario/` and `tests/`).

So the base did not touch the hand-back code: the real-command flows are carried, not run again.

Tests at 28c98f5 (`verifier/evidence/tests-28c98f5.txt`): `.venv/Scripts/python.exe -m pytest
-p no:cacheprovider -q test_handback_text.py test_gate_waiver_handback.py test_next_advice.py
test_batch_end_routes.py` -> `106 passed in 24.61s`; `chantier.__file__` is under the worktree's `src`.

## 1. Run 7's CR-104 shape, before and after: PASS (3964965)

carried from 3964965: same patch-id, and the new base touched no code the flow runs (claim 0).

`.venv/Scripts/python.exe -I work/verifier/harness.py flow`; `verifier/evidence/flow-before.txt` and
`flow-after.txt`.

Before (0abd6260), link only:

    exit: 0
    record: CR-102 status=ready ... handback events: 1; note: <link>
    (corrected text) error: CR-102 is ready: no Driver holds it until the steering session takes it back ... exit: 2

After (3964965), link only:

    stderr: error: refused: <link> is a draft on chantier/batch-01/cr-101-cr-a: the hand-back text names it: handback CR-102 ready <link> draft on chantier/batch-01/cr-101-cr-a: waits for <what>
    stderr: refused: work/pr-body.md's Known gaps is not "None": the hand-back text ends with gaps: <gap>; <gap> (each bullet's first sentence, in order)
    exit: 2
    record: CR-102 status=working lease={'n': 1, ... 'ended': None}
    handback events: 0
    planning files changed by that call: none (of 24 hashed)

Then `<link> draft on <branch>: waits for CR-101; gaps: No Linux run: none at hand.` with `--lease 1`:
exit 0, status ready, 1 `handback` event holding that text.

## 2. Each cause alone, and where nothing is refused: PASS (3964965)

carried from 3964965: same reason as claim 1.

`harness.py variants`; summary at the end of `verifier/evidence/variants-after.txt` (base: `variants-before.txt`).

    draft cause alone: exit 2 causes ['draft'] status working wrote False | complete text: exit 0 status ready
    draft cause alone, empty <what> before gaps: exit 2 causes ['draft'] ... | complete text: exit 0
    gaps cause alone, on the default branch: exit 2 causes ['gaps'] ... | complete text: exit 0
    gaps cause alone, PR out of draft on another base: exit 2 causes ['gaps'] ... | complete text: exit 0
    nothing: draft on the default branch: exit 0
    nothing: pr_draft false on another base: exit 0
    nothing: out of draft on main, Known gaps None.: exit 0
    nothing: Known gaps None as a bullet: exit 0
    nothing: no pr-body.md: exit 0
    nothing: the shipped PR template untouched: exit 0
    the shipped PR template with one gap bullet: exit 2 causes ['gaps'] ... | complete text: exit 0
    nothing: ship could not read the forge (after an earlier read of a draft): exit 0 (record pr_draft=None pr_base=None)
    --no-gate changes nothing: exit 2 causes ['draft', 'gaps'] ... | complete text: exit 0
    with another cause (dirty tree): one line each: exit 2 causes ['dirty', 'draft', 'gaps'] status working wrote False
    a blocked CR's Driver hands back ready directly: exit 2 causes ['draft', 'gaps'] status blocked wrote False | complete text: exit 0 status ready
    a blocked hand-back is not checked: exit 0 status blocked

The printed lines of the "nothing" cases are identical on base and head.

## 3. The new refusal cases fail on the previous code, through behaviour: PASS (3964965)

carried from 3964965: same reason as claim 1; the tests of the change pass again at 28c98f5 (claim 0).

`harness.py matrix`; `verifier/evidence/matrix.txt`:

    cases: 37; refusal cases: 19; refusal cases the base accepted (exit 0): 19
    head differs from wanted, or base refused: none

## 4. Cards, rails list, scenario texts: PASS (3964965)

carried from 3964965: the commit is unchanged and the base changed none of these cards or the rails list; its
`run_scenario.py` lines add no hand-back (claim 0).

- `harness.py cards`, `verifier/evidence/cards-help.txt`: `help cr-handback` names both causes and the remedy
  "no new `ship`, gate or `verifier`"; `help handback-refused` has the one bullet with both refusal texts as the
  CLI prints them.
- `evals/SCORECARD.md` C7 matches `commands/handback_text.py` and the matrix.
- `scenario/run_scenario.py`: four hand-backs changed (cases 3, 9, 11, 15), each `<pr> draft on <branch>: waits
  for <what>`; no `check(...)` condition changed by this commit.

## 5. Gates and CI: cited, not judged again

- carried from 3964965 (patch unchanged): `work/just-check.log` ends `3631 passed, 39 skipped`;
  `work/eval-dry-run.log` ends `dry run: 34 of 34 cases as expected`.
- CI at 28c98f5 was in progress when read (`gh pr view 555 --json statusCheckRollup`: five jobs `IN_PROGRESS`);
  not waited for, as briefed. The description leaves "Verified" and "CI green" unchecked.
- The long gate was not run here. No Windows run of `scenario` was made by me.

## 6. PR description against the diff at the pushed head: FAIL (28c98f5)

The posted body equals `work/pr-body.md` (`diff`: one trailing blank line). `verifier/evidence/stack-28c98f5.txt`.

The Summary says: "This branch sits on top of #556, which sits on #553. Until they are merged, the diff against
`main` also shows their commits; only the last commit is this change."

PR 554 (CR-567's) is missing. #556 does not sit on #553: its base is #554's branch, and #554's base is #553's.

    $ git log --format="%h %s" origin/main..HEAD
    28c98f51 fix(cli): refuse a ready hand-back that lacks the draft or gaps text      <- #555
    33a8fb0f fix(build): a checkout's plugin build runs the code the checkout holds    <- #556
    c5844541 fix(brief): give the retro critic the retro's points, numbered            <- #554, not named
    5f9ac1c1 fix(cli): a repeated `order merged` records nothing                       <- #553
    $ gh pr view <n>
    #553 OPEN head 5f9ac1c ...cr-563... -> base main
    #554 OPEN head c584454 ...cr-567... -> base ...cr-563...
    #556 OPEN head 33a8fb0 ...cr-568... -> base ...cr-567...

#556 was retargeted at 2026-12-03T09:49:17Z, before the body was posted at this head. A reader would think that
merging #553 then #556 leaves only this change, while #554's commit (`brief --points`) is in the diff too and is
neither this change nor "theirs".

Fix (description only): name the three, for example "This branch sits on top of #556, which sits on #554, which
sits on #553." No code change, no push; only the description needs judging again.

The rest agrees with the diff: the before/after table matches claim 1; Changes, Autonomous decisions and Known
gaps agree with the unchanged commit; "two older test files follow the new signature" matches the diff stat.
Proof marks read `at 28c98f5 (carried from 3964965)`, valid after this clean rebase (claim 0); "before at
`0abd626`" stands, the new base not touching the hand-back code. No `STALE` mark, no image.

## 7. PR description renders: PASS (28c98f5)

`verifier/evidence/pr-render-28c98f5.txt`. The one Mermaid block of the posted body, rendered with Mermaid
11.17.2, securityLevel `strict`, in headless Chrome (not GitHub's own renderer):

    NODE handback ready (driver.py)
    NODE handback_refusals (driver_checks.py)
    NODE text_missing (handback_text.py, new)
    NODE draft on another base: needs 'draft on <base>: waits for <what>'
    NODE Known gaps lists one: needs 'gaps: ...'

GitHub's rendered HTML (`gh api repos/gsemet/chantier/pulls/555`, `application/vnd.github.full+json`): 10
headings, 1 table, 1 fold opened and closed, 1 Mermaid block, 6 task boxes, no image.

## Not a failure, for the Driver

`references/topics/closing.md` step 4 says `handback ready <pr link>` with the gaps, and does not name the draft
text for a PR kept a draft. The description's first Known gap says so.

NOT VERIFIED
