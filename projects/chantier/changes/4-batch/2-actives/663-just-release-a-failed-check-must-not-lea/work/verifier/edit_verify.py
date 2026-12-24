"""Replace verify.md's head block and add the delta pass's claims; the earlier claims stay as written."""

import sys
from pathlib import Path

work = Path(sys.argv[1])
path = work / "verify.md"
text = path.read_bytes().decode("utf-8").replace("\r\n", "\n")
start = text.index("## 1. New tests")
end = text.index("## Observations")

head = """# CR-663 verification

Result: VERIFIED
Head: 50db1c3cbf215b74339f7e7fc530338cce27c5a1
open: none
Delta pass: claims D1 to D4 judged at `50db1c3`; claims 1 to 10 carried from 3def993: clean rebases
(`range-diff` `=`) and one added commit that changes only `test_help_topics.py`.
CI at this head: 8 jobs pending (the Driver's check, not judged here).
Wording: 2, at "Wording". Notes, no claim failed: see "Observations".

"""

delta = """## D1. The added commit touches the byte figure only

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1.

- `git diff 181a0fa 50db1c3`: one file, `skills/chantier/scripts/cli/tests/test_help_topics.py`, 2
  insertions and 1 deletion: the comment `# CR-663 raised REFERENCES_TOTAL by its line in
  release-driver.md.` and `REFERENCES_TOTAL = 722_800` -> `723_000`.
- `git range-diff 19ec4d0..0a63aab 48bf917..50db1c3`: `1: 0a63aab = 1: 181a0fa`, `2: 50db1c3` added.
- The files changed by the base (`19ec4d0..48bf917`) and by the CR (`48bf917..181a0fa`): no file in
  both (`comm -12` empty).
- `git status --short` after the runs: empty; `HEAD` is `50db1c3`.

## D2. The test passes at the head

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1. Run although tests are CI's: the commit changes what
this check covers.

`uv run --no-sync --project <worktree> pytest .../test_help_topics.py -q -p no:cacheprovider` ->
`29 passed in 5.49s`.

## D3. It failed without the commit

SHA 181a0fafbda3292b55db9a06beeea1531f6367c0 against 50db1c3.

- `verifier/figure.py <worktree>`: `git ls-tree -r -l` sums `references/` to 722908 bytes at both
  `181a0fa` and `50db1c3` (`references/topics` 382792 at both). The head's test function with
  181a0fa's figure: `REFERENCES_TOTAL=722800: FAILED: references: 722,908 bytes, past its figure
  722,800`; with the head's: `REFERENCES_TOTAL=723000: passed`.
- The forge at `181a0fa` (run 51486180099), jobs `just check (ubuntu-latest)` (159110483950: `1
  failed, 4875 passed, 71 skipped`) and `just check (windows-latest, 1/2)` (159110484048: `1 failed,
  2454 passed, 19 skipped`): in each, the one failure is
  `test_help_topics.py::test_the_cards_stay_within_their_totals`, with that message.

## D4. The description's changed lines, as posted

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1.

- `gh api .../pulls/703`: head `50db1c3`, base CR-660's branch at `48bf917`, draft. The posted body
  equals `work/pr-body.md` but for one trailing newline of the output.
- `git`-style `diff` against the last checked body (`scratch/pr-body.checked-2.md`): the `Changes`
  bullet, the Local gates, Review, Verified and CI lines, and the base CR in "Internal references".
  `body_html` renders them as written.
- "723,000; ... 722,908 bytes": D1 and D3. "stacked on CR-660's branch": the base above.
- Review box: `chantier log CR-663` has `r1 inspector approved at 4430b71b`, `carry head=0a63aab`
  and `r2 inspector approved at 181a0fa, committed as 50db1c3`.
- Local gates: the project's rules make the PR's CI the pre-push gate. Verified and CI: unchecked.
- "New or changed tests (they fail on the previous code)": claim 1 and D3.

## Wording

Wording: Test plan: "- [x] Evidence: before at `40216bd`, after at `0a63aab` (carried from `3def993`: clean rebase)" -> "- [x] Evidence: before at `40216bd`, after at `3def993` (carried to `50db1c3`: clean rebases and one test-figure commit)"
Wording: Test plan: "- [x] Review: approved at `0a63aab` (carried from `4430b71`, the reviewed uncommitted diff); the figure change on top committed as `50db1c3`" -> "- [x] Review: approved at `50db1c3` (first round at `4430b71`, carried by clean rebases; the figure change approved on `181a0fa` and committed as `50db1c3`)"

# Claims carried from 3def993

Claims 1 to 10 and the Gates section below, carried from 3def993: clean rebases, and the commit on
top changes a byte figure that none of their proofs exercises. All runs of that pass: Windows 11,
throwaway clones `<tmp>/*` outside the project, never the worktree or the main checkout, nothing
pushed. Scripts in `verifier/` (`prep.py`, `flow.py`, `commit.py`, `ctrlc.py`), pairs in
`verifier/evidence/before-after.md`.

"""

gates = """## Gates at the head

SHA 50db1c3cbf215b74339f7e7fc530338cce27c5a1.

`gh pr checks 703`: the 8 jobs of run 51492597708 (`just check` ubuntu, macOS 1/2 and 2/2, Windows
1/2 and 2/2, `just eval-dry-run` ubuntu and Windows, `just scenario (ubuntu-latest)`): all `pending`.
No local long gate: the project's long gate is the `just scenario (ubuntu-latest)` job, still owed
at this head before ready to merge.

"""

observations = text[end:].rstrip("\n") + "\n"
path.write_bytes((head + delta + text[start:end] + gates + observations).encode("utf-8"))
