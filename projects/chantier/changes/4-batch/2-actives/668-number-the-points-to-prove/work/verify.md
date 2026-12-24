# CR-668 verification: delta pass after the restack, PR 712

VERIFIED
Head: 6d6ee44dc83d56528f5a0aa62ec9f6bd01fd40b7
open: C8, macOS part only: the two `just check (macos-latest)` jobs were still queued at 04:31Z (the project's rules: macOS never fails the run)
Not blocking: fence and code-block limits of the reader, under "Fence edge cases"

## The move

`git range-diff 19ec4d0..ecf11ff ff87bc1..6d6ee44`: one commit on each side, and the only differences are in two test figures files: `test_help_topics.py` now raises `REFERENCES_TOTAL` 726_900 -> 727_300 with its reason in the comment (the conflict), and `test_brief_bytes.py` differs by context only (the CR's own lines are the same). `git rev-parse` gives the same blob at ecf11ff and 6d6ee44 for `commands/delivery.py`, `lifecycle/links.py`, `spec-writer.md` and `verifier.md`. Judged again at 6d6ee44: C6 to C9. Carried: C1 to C5.

## Claims

C1 to C4 as judged ran before = base 19ec4d0, after = ecf11ff, by the real flow on a scratch repository (`file`, `open`, `take`, its worktree, then `verdict`): `verifier/tools/cases.py`, full output in `verifier/evidence/verdict-before-after.txt`.

C1: carried from ecf11ff: `delivery.py` and `links.py` are the same blobs. Proof: spec numbers C1, C2, C3, `verify.md` names the head and answers C1 only. `verdict CR-101 VERIFIED` -> exit 2, verdict events +0, `error: CR-101: verdict VERIFIED needs a line in <project>/.agents/changes/4-batch/2-actives/101-note-one/work/verify.md for each point of 03-change-spec.md; none for C2, C3: start a line with the id, then its proof, ...`. `verdict CR-101 "NOT VERIFIED"` in the same state -> exit 0, +1. Base: `VERIFIED` -> exit 0, +1.

C2: carried from ecf11ff: same blobs. Proof: lines `C1: proved at ...`, `C2: carried from 5d6e7f8: not touched`, `C3: UNVERIFIED: no macOS here` -> `verdict CR-101 VERIFIED at 20f085b` (the scratch head), exit 0, +1; same output as the base.

C3: carried from ecf11ff: same blobs. Proof: with no line at all in `verify.md` but `Head:`, each of these records `VERIFIED` (exit 0, +1, output identical to the base's): no ids; no evidence section; no specification file; ids only outside the evidence section (`C6` before it, `C11` after); ids only in a fenced block of the section.

C4: carried from ecf11ff: same blobs. Proof: spec C1, C10 and a note with `C10:` only -> exit 2, `none for C1`. Note with `As C1: says` mid-line, `C2:` inside a top-level fenced block and a real `C3:` line -> exit 2, `none for C1, C2`. Base: both recorded. "Code block" is read as the spec's section 2 defines it (fenced); limits below.

C5: carried from ecf11ff: both cards are the same blobs. Proof: `spec-writer.md:7` holds "Under `## Evidence`, each point to prove is a list item starting with its id (`- **C1**: ...`), and an id is never renumbered or reused."; `verifier.md:7` holds "Each id of the specification (`C1`) has its own line starting with it, carried and `UNVERIFIED` ones too, or `VERIFIED` is refused." `verifier/tools/probe.py` on the shipped example: `card example: - **C1**: ... -> points {1}`.

C6: proved at 6d6ee44: `git rev-parse ff87bc1:skills/chantier/references/spec-critic.md 6d6ee44:...` -> the same blob `445cbbdd...` twice. `git diff --stat ff87bc1 6d6ee44 -- skills/chantier/references agents com.github.copilot skills/chantier/roles.yaml` -> only `spec-writer.md` and `verifier.md`.

C7: proved at 6d6ee44: `just scenario (ubuntu-latest)`, run 51502235159, job 159163377378, success; its log: `gates (github): 179/179 checks`, all nine units `ok`. The run checked out the merge of 6d6ee44 into 19ec4d0, an ancestor of 6d6ee44 (`git merge-base --is-ancestor` -> 0), so the tree is the head's. The two checks are in `scenario/run_scenario.py` at 6d6ee44, lines 7581 and 7588. Their labels, carried from ecf11ff (the CR's patch on the scenario is unchanged): the job log prints counts only, and the case `handback_proofs` run alone gave 39/39 with the refusal (`none for C2`) and then the accepted verdict (`verifier/evidence/scenario-verdict.txt`).

C8: proved at 6d6ee44, macOS UNVERIFIED: `gh pr checks 712` with `headRefOid` 6d6ee44: pass for `just check (ubuntu-latest)` (17m44s), `just check (windows-latest, 1/2)` (13m17s) and `(2/2)` (22m58s), `just eval-dry-run (ubuntu-latest)` and `(windows-latest)`; `just check (macos-latest, 1/2)` and `(2/2)` pending. The card byte tests are in `just check`, so the raised figures (`BRIEF_BYTES["spec-writer"]` 3_600, `REFERENCES_TOTAL` 727_300) hold on the new base.

C9: proved at 6d6ee44: `just scenario (ubuntu-latest)` pass (9m26s) at the PR's head. No local Windows long gate is owed: stack batch with CR-669, CR-670, CR-672 (PRs 711, 713, 714) and CR-671 above it (`status`), so CR-668 is not the top (`AGENTS.md`: only the top of the stack owes it), and `status` lists no long gate owed for CR-668.

## Also checked

- `docs/gates.md`, `evals/SCORECARD.md` line C6 and `scenario/README.md`: carried from ecf11ff, the range-diff shows the CR's lines on them unchanged.
- False positives on the project's existing specifications (`probe.py`, 571 read): carried from ecf11ff: only this CR's own has points (C1 to C9).
- The PR's description is not judged here; `handoff` shows it last posted against ecf11ff.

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
