# CR-668 verification: delta pass after the second restack, PR 712

VERIFIED
Head: 97484affd9b355fd7d8736e1cb02ee75dad7f529
open, C8 (UNVERIFIED at 97484af): `just check` jobs of ubuntu, windows 1/2 and 2/2, macOS 1/2 and 2/2 pending at 05:34Z
Not blocking: fence and code-block limits of the reader, under "Fence edge cases"

## The move

`git range-diff ff87bc1..6d6ee44 6a58d65..97484af`: one commit on each side. The base gained one commit, `git diff ff87bc1 6a58d65`: `test_help_topics.py` only (CR-667's comment line, `REFERENCES_TOTAL` 726_900 -> 727_000). `git diff 6d6ee44 97484af`: one file, one added line, that same comment in `test_help_topics.py`; the figure stays `727_300`. So the code, cards, scenario and docs of the two heads are identical. Judged again at 97484af: C6 to C9. Carried: C1 to C5.

## Claims

C1 to C4 as judged ran before = base 19ec4d0, after = ecf11ff, by the real flow on a scratch repository (`file`, `open`, `take`, its worktree, then `verdict`): `verifier/tools/cases.py`, full output in `verifier/evidence/verdict-before-after.txt`.

C1: carried from ecf11ff: `delivery.py` and `links.py` untouched since. Proof: spec numbers C1, C2, C3, `verify.md` names the head and answers C1 only. `verdict CR-101 VERIFIED` -> exit 2, verdict events +0, `error: CR-101: verdict VERIFIED needs a line in <project>/.agents/changes/4-batch/2-actives/101-note-one/work/verify.md for each point of 03-change-spec.md; none for C2, C3: start a line with the id, then its proof, ...`. `verdict CR-101 "NOT VERIFIED"` in the same state -> exit 0, +1. Base: `VERIFIED` -> exit 0, +1.

C2: carried from ecf11ff: same code. Proof: lines `C1: proved at ...`, `C2: carried from 5d6e7f8: not touched`, `C3: UNVERIFIED: no macOS here` -> `verdict CR-101 VERIFIED at 20f085b` (the scratch head), exit 0, +1; same output as the base.

C3: carried from ecf11ff: same code. Proof: with no line at all in `verify.md` but `Head:`, each of these records `VERIFIED` (exit 0, +1, output identical to the base's): no ids; no evidence section; no specification file; ids only outside the evidence section (`C6` before it, `C11` after); ids only in a fenced block of the section.

C4: carried from ecf11ff: same code. Proof: spec C1, C10 and a note with `C10:` only -> exit 2, `none for C1`. Note with `As C1: says` mid-line, `C2:` inside a top-level fenced block and a real `C3:` line -> exit 2, `none for C1, C2`. Base: both recorded. "Code block" is read as the spec's section 2 defines it (fenced); limits below.

C5: carried from ecf11ff: `git rev-parse 6d6ee44:<card> 97484af:<card>` gives one blob each (`spec-writer.md` c7ca9d3, `verifier.md` 2d9152d). `spec-writer.md:7` holds "Under `## Evidence`, each point to prove is a list item starting with its id (`- **C1**: ...`), and an id is never renumbered or reused."; `verifier.md:7` holds "Each id of the specification (`C1`) has its own line starting with it, carried and `UNVERIFIED` ones too, or `VERIFIED` is refused." `verifier/tools/probe.py` on the shipped example: `card example: - **C1**: ... -> points {1}`.

C6: proved at 97484af: `git rev-parse 6a58d65:skills/chantier/references/spec-critic.md 97484af:...` -> the same blob `445cbbd` twice. `git diff --stat 6a58d65 97484af -- skills/chantier/references agents com.github.copilot skills/chantier/roles.yaml` -> only `spec-writer.md` and `verifier.md`.

C7: proved at 97484af: `just scenario (ubuntu-latest)` at this head, run 51517314429, job 159212600775, success (9m6s); its log (`scratch/ci-scenario-97484aff.log`): `HEAD is now at 98d2802 Merge 97484aff... into 334968c...`, `ok gates (github): 179/179 checks`, all nine units `ok`. `git rev-parse 97484af^{tree}` and `gh api .../git/commits/98d2802 --jq .tree.sha` -> the same tree `59ae063`, so the run tested the head's tree. The log prints counts only: the refusal (`none for C2`) and then the accepted verdict were read at ecf11ff, case `handback_proofs` run alone, 39/39 (`verifier/evidence/scenario-verdict.txt`); `scenario/run_scenario.py` is the same blob `670acec` at 6d6ee44 and 97484af.

C8: UNVERIFIED at 97484af in part: `gh pr checks 712` with `headRefOid` 97484af, at 05:34Z: pass for `just eval-dry-run (ubuntu-latest)` (2m30s) and `(windows-latest)` (7m9s); pending for `just check (ubuntu-latest)`, `(windows-latest, 1/2)`, `(windows-latest, 2/2)`, `(macos-latest, 1/2)`, `(macos-latest, 2/2)` (run 51517314429). Carried from 6d6ee44, where the ubuntu and both windows `just check` jobs passed: the trees differ by one comment line. The card byte figures on the new base: `python -I verifier/tools/sizes.py <worktree>` at 97484af -> `references/topics: 385,055` (figure 385_100), `references: 727,259` (figure 727_300). The Conflict resolver's note (`conflict-resolver/conflicts.md`, at 97484af): byte tests 54 passed, `just check-changed 6a58d656` passed (850 tests).

C9: proved at 97484af: `just scenario (ubuntu-latest)` pass (9m6s) at the PR's head (`gh pr checks 712`, `headRefOid` 97484af; job 159212600775). No local Windows long gate is owed: stack batch, with `gh pr list` showing PRs 711, 713, 714, 718 above PR 712, so CR-668 is not the top (`AGENTS.md`: only the top of the stack owes it).

## Also checked

- `docs/gates.md`, `evals/SCORECARD.md` line C6 and `scenario/README.md`: carried from ecf11ff, the range-diffs show the CR's lines on them unchanged.
- False positives on the project's existing specifications (`probe.py`, 571 read): carried from ecf11ff: only this CR's own has points (C1 to C9).
- The PR's description is not judged here.

## Fence edge cases (carried from ecf11ff: `links.py` is the same blob)

Indented fence (`lifecycle/links.py`, `FENCE` allows 0 to 3 spaces; the reading is the one `validate` already used):

- 2 spaces (under a list item): skipped. A `C2:` quoted there does not answer C2 (exit 2).
- 4 spaces (nested list item): not skipped. A `C2:` quoted there answers C2: `VERIFIED` recorded with no line of its own.
- Indented code block with no fence (4 spaces): same, the quoted `C2:` answers it.
- In the specification: a `- C7: an example` inside a 4-space fence under a point adds C7 (refused until `verify.md` has a `C7` line; an `UNVERIFIED` line is enough).

A fence line with an info string (```` ```text ````) inside an open ```` ``` ```` fence closes it, where Markdown keeps the block open:

- A real `C2:` line after the block is then hidden: `VERIFIED` refused, `none for C2`, although the line is there. Way out: a longer outer fence (four backticks), which reads correctly (accepted), or the line moved above the block; the message does not name the fence.
- A `C2:` quoted after that inner line, still inside the outer block, answers C2: `VERIFIED` recorded.

None of these is a shape C3 or C4 names, and the check only guides (the CLI does not judge a line), so none changes the verdict.
