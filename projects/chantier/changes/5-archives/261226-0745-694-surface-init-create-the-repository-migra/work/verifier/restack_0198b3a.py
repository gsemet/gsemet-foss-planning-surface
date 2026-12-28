"""Rewrite ../verify.md for the restack head: new head block and restack section, claims carried."""

import pathlib
import re

path = pathlib.Path(__file__).resolve().parent.parent / "verify.md"
old = path.read_text(encoding="utf-8")

HEAD = """# CR-694 verification: VERIFIED

Result: VERIFIED, C1 to C15; restack onto CR-693 judged, every claim carried from ed1b0cd.
Head: 0198b3a03de6cdb889f9259959f3239396cd65db
open: none
CI at this head: the six jobs were still pending when read. Long gate at this head: not run by the Verifier.
Not run for real: a forge repository creation, `glab`, a second drive (C12 is simulated).

## Restack (judged at 0198b3a03de6cdb889f9259959f3239396cd65db)

- `git rev-parse HEAD` gives that SHA, `git status --porcelain` is empty, and `gh pr view 754 --json headRefOid,state,baseRefName` gives the same SHA, `OPEN`, base `chantier/batch-37/cr-693-native-spec-writer-and-critics-on-t3-cod`.
- `git range-diff 12993046..ed1b0cd3 d46ebab5..0198b3a0`: one commit, one differing hunk, in `tests/test_help_topics.py` (the two ceilings and their comment).
- `git diff --stat ed1b0cd3 0198b3a0` lists the same 15 files as `git diff --stat 12993046 d46ebab5` (CR-693's cards, `hosts/t3code.json`, docs and two tests): no CLI source.
- `git diff --quiet ed1b0cd3 0198b3a0 -- <cli>/src roles.yaml pyproject.toml uv.lock CONSTITUTION.md docs/planning-modes.md references/init.md references/topics/session-start-surface.md tests/test_migrate*.py tests/test_store_reads.py`: `diff exit 0`.
- Resolved conflict: committed blob sizes (`git ls-tree -r -l`, summed; the measure `test_the_cards_stay_within_their_totals` takes) against the ceilings. Base d46ebab: topics 396437, references 752658. Head 0198b3a: topics 396624 <= `TOPICS_TOTAL` 396_700, references 753978 <= `REFERENCES_TOTAL` 754_000, each the next hundred, as the test's message asks. CR-693's two comment lines are kept, CR-694's follows. The test itself was not run.
- CR-693 changes when `work/specifying` is written (before the start, the id added when the host gives it): the marker C10 relies on still exists while a specification is being written.
- `gh pr checks 754`, read twice: `pending` for all six (`just check` ubuntu and windows 1/2 and 2/2, `just eval-dry-run` ubuntu and windows, `just scenario` ubuntu), run 51908379580. No pass is claimed for this head.

## Basis of the carried claims

"""

basis = old.index("- Every claim below was judged at")
text = HEAD + old[basis:]
reason = "carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above)."
text, count = re.subn(r"(?m)^(C\d+): VERIFIED at ed1b0cd3(?:\.| (\([^)]*\))\.)", lambda m: f"{m[1]}: VERIFIED, {reason}" + (f" {m[2]}." if m[2] else ""), text)
assert count == 15, count
text = text.replace(
    "## Wording\n\n",
    "## Wording\n\nFrom the description pass at ed1b0cd; the description is not judged in this pass.\n\n",
)
path.write_text(text, encoding="utf-8", newline="\n")
print("claims carried:", count)
