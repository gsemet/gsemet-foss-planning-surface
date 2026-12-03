Head: 28c98f51e5e050a9f44d46738b1bc4be18947623

# CR-564 verification, third judgment (the posted description)

Head `28c98f51e5e050a9f44d46738b1bc4be18947623` (`git rev-parse HEAD` in the worktree, `git status --short`
empty; `gh pr view 555 --json headRefOid` gives the same). No code or head change since the second judgment
(`verifier/verify-28c98f5-second.md`), which failed claim 6 alone. Claims 0 to 4 are carried from it. Claims 5, 6
and 7 are judged now.

Result: every claim passes. The description now names the whole stack under this branch, and its "CI green"
box agrees with the forge.

## 0. The move left the CR's commit unchanged: PASS (28c98f5)

carried from 28c98f5: judged at this same head by the second judgment.

`verifier/evidence/move-28c98f5.txt`.

- `git range-diff 0abd6260..3964965 33a8fb0f..28c98f51` -> `1:  39649658 = 1:  28c98f51`.
- `git show <sha> | git patch-id --stable` -> `61228a0582689e17acf6337a760708773cf4fa6d` for both.
- `git diff --name-only 0abd6260 33a8fb0f`: no `driver.py`, `driver_checks.py`, `handback_text.py`,
  `cr-handback.md`, `handback-refused.md` or `SCORECARD.md`; `git grep` finds no import of the CLI files it does
  change in the three hand-back modules.
- The one file changed on both sides is `scenario/run_scenario.py`; the base's lines there add no `handback`
  call.

Tests at 28c98f5 (`verifier/evidence/tests-28c98f5.txt`): `.venv/Scripts/python.exe -m pytest
-p no:cacheprovider -q test_handback_text.py test_gate_waiver_handback.py test_next_advice.py
test_batch_end_routes.py` -> `106 passed in 24.61s`.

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

## 5. Gates and CI: PASS (28c98f5)

`verifier/evidence/description-28c98f5-third.txt`.

- `gh pr checks 555` -> exit 0: `just check` (ubuntu, macos, windows), `just eval-dry-run` and
  `just scenario (ubuntu-latest)` all `pass`; the PR's head is 28c98f5.
- Local gates, carried from 3964965 (patch unchanged, claim 0): `tail work/just-check.log` ->
  `3631 passed, 39 skipped`; `tail work/eval-dry-run.log` -> `dry run: 34 of 34 cases as expected`.
- The long gate was not run here, as briefed. No Windows run of `scenario` was made by me.

## 6. PR description against the diff at the pushed head: PASS (28c98f5)

`verifier/evidence/description-28c98f5-third.txt`.

- `gh pr view 555 --json body` against `work/pr-body.md` -> identical.
- The edit history (`userContentEdits`) shows two lines changed since the version judged second: the stack
  sentence and the "CI green" box. The rest is the text that judgment found to agree with the diff.
- Stack sentence, "on top of #556, which sits on #554, which sits on #553": `git log origin/main..HEAD` ->
  `28c98f51` on `33a8fb0f` (head of #556) on `c5844541` (head of #554) on `5f9ac1c1` (head of #553) on
  `0abd6260` (main). `gh pr view` -> #556's base is #554's branch, #554's base is #553's, #553's is `main`; none
  is merged. "Only the last commit is this change": true.
- "CI green at `28c98f5`", checked: agrees with `gh pr checks 555` (claim 5).
- "Review: approved at `28c98f5` (carried from `3964965`)": `chantier log CR-564` ->
  `r2 approved at 0abd6260..., committed as 3964965...`; the carry is the clean rebase of claim 0. This proves a
  review happened, not the code.
- "Verified" is unchecked, on purpose until this pass.
- No `STALE` mark, no image. The Known gaps bullet on the Windows long scenario still holds.
- `git diff --stat HEAD~1 HEAD` -> the 10 files that Changes lists.

## 7. PR description renders: PASS (28c98f5)

`gh api repos/gsemet/chantier/pulls/555` (`application/vnd.github.full+json`): 10 headings, 1 table, 1 fold
opened and closed, 1 Mermaid block, 6 task boxes (5 checked), no image; the three stack numbers are links.

The Mermaid block: carried from 28c98f5, the edit history shows it unchanged since the second judgment, which
rendered it with Mermaid 11.17.2, securityLevel `strict`, in headless Chrome (not GitHub's own renderer;
`verifier/evidence/pr-render-28c98f5.txt`):

    NODE handback ready (driver.py)
    NODE handback_refusals (driver_checks.py)
    NODE text_missing (handback_text.py, new)
    NODE draft on another base: needs 'draft on <base>: waits for <what>'
    NODE Known gaps lists one: needs 'gaps: ...'

## Not a failure, for the Driver

- The "Verified" box can now be checked at `28c98f5`.
- `references/topics/closing.md` step 4 says `handback ready <pr link>` with the gaps, and does not name the
  draft text for a PR kept a draft. The description's first Known gap says so.

VERIFIED
