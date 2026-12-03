Head: 3964965854f22564d949b5efc48bad84abad5023

# CR-564 verification

Base `0abd6260f56d0dfb950978a7dd407309fe5732a6`, head `3964965854f22564d949b5efc48bad84abad5023`
(`git rev-parse HEAD` in the worktree; `gh pr view 555` gives the same head). All claims below were judged at 3964965.

Result: the code, cards, rails list and scenario texts do what the specification says. One claim fails: the
posted PR description's diagram does not render its two placeholders (claim 7). It needs no code change and no push.

Method: `work/verifier/harness.py` runs the real `chantier` command (subprocess) on throwaway repositories under
`work/scratch/v` (removed), never this batch's record. The forge is a fake `glab` on PATH; `ship`, `gate`
(`scenario: git --version` in the throwaway), `verdict` and `handback` are the real commands. The transcripts
check which code was loaded. Command: `.venv/Scripts/python.exe -I work/verifier/harness.py <mode>`.

## 1. Run 7's CR-104 shape, before and after: PASS (3964965)

`harness.py flow`; `verifier/evidence/flow-before.txt` and `flow-after.txt`.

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

The Driver's `evidence/handback-before.txt` agrees with mine on the behaviour (exit 0, one event). Its
`evidence/handback-after.txt` is stale: made before round 2, on uncommitted changes over 0abd6260, not at this
head. Its behaviour matches; `verifier/evidence/flow-after.txt` is the one at the pushed head.

## 2. Each cause alone, and where nothing is refused: PASS (3964965)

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

The printed lines of the "nothing" cases are identical on base and head (`diff` of their stdout, stderr, exit
and status lines: no difference).

## 3. The new refusal cases fail on the previous code, through behaviour: PASS (3964965)

`harness.py matrix`; `verifier/evidence/matrix.txt`: the 35 inputs of `test_handback_text.CASES` and 2 for a
configured default branch `develop`, each through the real `handback` command on both codes.

    cases: 37; refusal cases: 19; refusal cases the base accepted (exit 0): 19
    head differs from wanted, or base refused: none

At the head each refused case gives exit 2, the wanted causes, `working`, 0 events. No ImportError or
TypeError is involved. A release is covered here by setting `kind`, `pr_draft` and `pr_base` in the throwaway record.

Tests at the head: `.venv/Scripts/python.exe -m pytest -p no:cacheprovider -q test_handback_text.py
test_gate_waiver_handback.py test_next_advice.py` -> `91 passed in 8.15s`.

## 4. Cards, rails list, scenario texts: PASS (3964965)

- `harness.py cards`, `verifier/evidence/cards-help.txt`: `help cr-handback` names both causes and the remedy
  "no new `ship`, gate or `verifier`"; `help handback-refused` has the one bullet with both refusal texts as the
  CLI prints them. Both match claims 1 and 2 (nothing written, same lease accepted).
- `evals/SCORECARD.md` C7 (`git diff 0abd6260 HEAD`): draft text for a recorded draft off the default branch,
  `gaps:` when `work/pr-body.md` lists one, never for a release. Matches `commands/handback_text.py` and the matrix
  (`release, a draft` refused; `release, a gap in its body` accepted).
- `scenario/run_scenario.py`: four hand-backs changed (cases 3, 9, 11, 15), each `<pr> draft on <branch>: waits
  for <what>`, the branch being the base the case itself puts the PR on (`forge_base` or the `base=` of the PR).
  No `check(...)` condition changed in the diff.

## 5. Gates and CI: PASS (cited, 3964965)

- `gh pr view 555 --json statusCheckRollup`: `just check` (ubuntu, macos, windows), `just scenario
  (ubuntu-latest)`, `just eval-dry-run (ubuntu-latest)`: all SUCCESS at 3964965.
- Driver's logs: `work/just-check.log` ends `3631 passed, 39 skipped`; `work/eval-dry-run.log` ends
  `dry run: 34 of 34 cases as expected`. Their head is the Driver's note, the logs do not name it.
- The long gate was not run here (brief). No Windows run of `scenario` was made by me.

## 6. PR description against the diff: PASS apart from claim 7 (3964965)

Posted body equals `work/pr-body.md` (`diff`: only a trailing blank line). Before/after table matches claim 1;
Changes, Autonomous decisions and Known gaps agree with the diff and claim 3. No image attached. The Test plan
still has "tests fail on the previous code", "Evidence: before and after", "Verified" and "CI green" unchecked:
claims 3, 1 and 5 now prove the first, second and fourth.

## 7. PR description renders: FAIL (3964965)

The Deliverables diagram's node D has the source `needs 'draft on <base>: waits for <what>'`. Mermaid reads
`<base>` and `<what>` as HTML tags and removes them. Rendered with Mermaid 11.17.2, securityLevel `strict`, in
headless Chrome (`verifier/evidence/pr-diagram-render.txt`; not GitHub's own renderer):

    NODE draft on another base: needs 'draft on : waits for '

So the one place the description shows the required text shows it broken. Fix (description only): write them as
`#lt;base#gt;` and `#lt;what#gt;`; the same renderer then shows `needs 'draft on <base>: waits for <what>'`.
No code change, no push, no round of code: only the description needs judging again.

## Not a failure, for the Driver

`references/topics/closing.md` step 4 says `handback ready <pr link>` with the gaps, and does not name the draft
text for a PR kept a draft (its step 3). A Driver following it alone would be refused once, with the part to add.
The specification does not ask to change that card.

NOT VERIFIED
