# CR-667 verification, round 2 (delta)

Result: VERIFIED
Head: 6a58d6569673dba4abcba02faaa15b4e5c254755
Claims 1 to 3 (diff, brief, size ceilings): proved at this head.
CI and the long gate: not judged (the Driver's).
PR description: not judged in this pass.
open: none

## Claim 1: the diff against the base is the card's sentence, plus the references figure and its comment line

Judged at 6a58d65. Base `chantier/batch-37/cr-662-watcher-wake-checks-of-the-scenario-hold` = e5b6738d91bba9396fc461f81cf2d149cbcdc3a0 (local branch; the PR's `baseRefName` is that branch). The PR's `headRefOid` is this head, and the worktree was clean.

`git diff --stat e5b6738d..HEAD`:

```text
 skills/chantier/references/inspector.md               | 2 +-
 skills/chantier/scripts/cli/tests/test_help_topics.py | 3 ++-
 2 files changed, 3 insertions(+), 2 deletions(-)
```

- `inspector.md`: the first paragraph keeps its text and gets, after "your reply is the output.", the specification's sentence word for word: "Your job is to refute the change, not to confirm it: look for what is wrong, and `APPROVE` when you have looked and found nothing `blocking`."
- `test_help_topics.py`: `REFERENCES_TOTAL = 726_900` -> `727_000`, and the comment line "# CR-667 raised `REFERENCES_TOTAL` by the Inspector card's rule to try to refute the change."

The second file is what the specification's evidence 3 asks for when another CR has used up the room ("raise the figure in this PR, with its line in the comment above it"), which its evidence 1 ("no other file changed") did not foresee.

`git range-diff 19ec4d0d..26689cd4 e5b6738d..6a58d656`: `26689cd4 = ff87bc10` (the card commit, unchanged), and one added commit, 6a58d656 (the figure).

## Claim 2: the brief written by `chantier brief inspector` at the head opens with a card holding the sentence

Judged at 6a58d65, run again because the new base changed `commands/brief.py`. Throwaway repository under `work/scratch/verifier-delta` (local bare `origin`), with `uv run --no-sync --project <worktree> --directory <throwaway> chantier`: `file Probe`, `open .agents/changes/1-inbox/probe --default-branch main`, `brief inspector CR-101 --batch 1`. Read from the brief file written:

```text
occurrences of the sentence: 1
brief starts with the head card: True
```

The card part is kept in `verifier/evidence/brief-inspector-card-6a58d65.txt`. The throwaway was removed; no board or watcher was started.

On the way, two refusals, neither worked around by another means: `file Probe` with `--project <throwaway>` (a folder inside the planning surface) exit 2, "the planning sync is not running: nothing written", so the scratch help's other form was used (the throwaway as working folder, no `--project`); `open` exit 2, "missing Change Specification", so a two-line probe specification was written in the throwaway.

## Claim 3: the size ceilings hold, with `REFERENCES_TOTAL` raised as the specification allows

Judged at 6a58d65. The two named tests, run alone (the way out in my card: the CR changes what they read; no suite, no fast gate):

```text
test_help_topics.py::test_the_cards_stay_within_their_totals PASSED
test_brief_bytes.py::test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[inspector] brief-bytes role=inspector bytes=5418
PASSED
2 passed in 3.27s
```

- `references/` summed from `git ls-tree -r -l`: 726,848 bytes at the base e5b6738, 726,990 at the head (+142). The old figure 726,900 would be passed by 90 bytes; 727_000 leaves 10.
- `inspector.md`: 2,841 -> 2,983 bytes. Inspector's brief: 5,418 bytes, ceiling `"inspector": 5_700`, not raised by this CR.

## The forge's check list at the head (cited, not judged)

`gh pr checks 709`, head 6a58d6569673dba4abcba02faaa15b4e5c254755, last read in this pass: all eight jobs pending (the five `just check`, the two `just eval-dry-run`, `just scenario (ubuntu-latest)`). No pass is claimed for any of them.

## For the Driver's next description (not judged)

The body posted on PR 709 still names 26689cd and says the diff "changes no other file" and fits "within the existing size ceilings"; at this head the figure is raised in `test_help_topics.py`.
