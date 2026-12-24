# CR-668 verification: full pass, PR 712

VERIFIED
Head: ecf11ff7b348c0a33902eccfaf01695ac25738b6
open: C8, macOS part only: the two `just check (macos-latest)` jobs were still pending (the project's rules: macOS never fails the run)
Not blocking: fence and code-block limits of the reader, under "Fence edge cases"

## Claims

Before = base 19ec4d0, after = head ecf11ff (worktree clean, `git rev-parse HEAD` and the PR's `headRefOid` both ecf11ff). C1 to C4 ran by the real flow on a scratch repository (`file`, `open`, `take`, its worktree, then `verdict`): `verifier/tools/cases.py`, full output in `verifier/evidence/verdict-before-after.txt`.

C1: proved at ecf11ff: spec numbers C1, C2, C3, `verify.md` names the head and answers C1 only. `verdict CR-101 VERIFIED` -> exit 2, verdict events +0, `error: CR-101: verdict VERIFIED needs a line in <project>/.agents/changes/4-batch/2-actives/101-note-one/work/verify.md for each point of 03-change-spec.md; none for C2, C3: start a line with the id, then its proof, ...`. `verdict CR-101 "NOT VERIFIED"` in the same state -> exit 0, +1. Base: `VERIFIED` -> exit 0, +1.

C2: proved at ecf11ff: lines `C1: proved at ...`, `C2: carried from 5d6e7f8: not touched`, `C3: UNVERIFIED: no macOS here` -> `verdict CR-101 VERIFIED at 20f085b` (the scratch head), exit 0, +1; same output as the base.

C3: proved at ecf11ff: with no line at all in `verify.md` but `Head:`, each of these records `VERIFIED` (exit 0, +1, output identical to the base's): no ids; no evidence section; no specification file; ids only outside the evidence section (`C6` before it, `C11` after); ids only in a fenced block of the section.

C4: proved at ecf11ff: spec C1, C10 and a note with `C10:` only -> exit 2, `none for C1`. Note with `As C1: says` mid-line, `C2:` inside a top-level fenced block and a real `C3:` line -> exit 2, `none for C1, C2`. Base: both recorded. "Code block" is read as the spec's section 2 defines it (fenced); limits below.

C5: proved at ecf11ff: `grep` on the shipped cards: `spec-writer.md:7` holds "Under `## Evidence`, each point to prove is a list item starting with its id (`- **C1**: ...`), and an id is never renumbered or reused."; `verifier.md:7` holds "Each id of the specification (`C1`) has its own line starting with it, carried and `UNVERIFIED` ones too, or `VERIFIED` is refused." `verifier/tools/probe.py` on the shipped example: `card example: - **C1**: ... -> points {1}`.

C6: proved at ecf11ff: `git rev-parse 19ec4d0:.../spec-critic.md ecf11ff:.../spec-critic.md` -> the same blob `445cbbdd...` twice. `git diff --stat 19ec4d0 ecf11ff -- skills/chantier/references agents com.github.copilot skills/chantier/roles.yaml` -> only `spec-writer.md` and `verifier.md`.

C7: proved at ecf11ff: CI job `just scenario (ubuntu-latest)` (job 159135229109): `gates (github): 179/179 checks`, against `177/177` on the base's run (PR 697, job 158976176478): the two new checks ran and passed. The job log prints counts, not labels, so the one changed case (`handback_proofs`, this CR adds its checks) also ran alone, 39/39: `[x] verdict VERIFIED with a numbered point that has no line in work/verify.md is refused, naming its id, and logs no event` (`none for C2`), then `[x] with a line for each point, an UNVERIFIED one included, verdict VERIFIED is accepted`. See `verifier/evidence/scenario-verdict.txt`.

C8: proved at ecf11ff, macOS UNVERIFIED: `gh pr checks 712`: pass for `just check (ubuntu-latest)`, `just check (windows-latest, 1/2)` and `(2/2)`, `just eval-dry-run (ubuntu-latest)` and `(windows-latest)`; `just check (macos-latest, 1/2)` and `(2/2)` pending at the last read. The card byte tests are in `just check`; `BRIEF_BYTES["spec-writer"]` is raised 3_400 to 3_600 with its reason in the module's text (diff of `test_brief_bytes.py`).

C9: proved at ecf11ff: `just scenario (ubuntu-latest)` pass (10m0s) at the PR's head. No local Windows long gate is owed: stack batch, and `batch.json` orders CR-668 10th with CR-669 to CR-672 above it, so it is not the top (`AGENTS.md`: only the top of the stack owes it).

## Also checked

- `docs/gates.md`, `evals/SCORECARD.md` line C6 and `scenario/README.md` carry the change the spec's section 4 lists (diff 19ec4d0..ecf11ff, read at ecf11ff).
- False positives on the project's existing specifications (`probe.py`, 571 read): only this CR's own has points (C1 to C9).

## Fence edge cases (ecf11ff, head only; the review's two notes)

Indented fence (`lifecycle/links.py`, `FENCE` allows 0 to 3 spaces; the reading is the one `validate` already used):

- 2 spaces (under a list item): skipped. A `C2:` quoted there does not answer C2 (exit 2).
- 4 spaces (nested list item): not skipped. A `C2:` quoted there answers C2: `VERIFIED` recorded with no line of its own.
- Indented code block with no fence (4 spaces): same, the quoted `C2:` answers it.
- In the specification: a `- C7: an example` inside a 4-space fence under a point adds C7 (refused until `verify.md` has a `C7` line; an `UNVERIFIED` line is enough).

A fence line with an info string (```` ```text ````) inside an open ```` ``` ```` fence closes it, where Markdown keeps the block open:

- A real `C2:` line after the block is then hidden: `VERIFIED` refused, `none for C2`, although the line is there. Way out: a longer outer fence (four backticks), which reads correctly (accepted), or the line moved above the block; the message does not name the fence.
- A `C2:` quoted after that inner line, still inside the outer block, answers C2: `VERIFIED` recorded.

None of these is a shape C3 or C4 names, and the check only guides (the CLI does not judge a line), so none changes the verdict.
