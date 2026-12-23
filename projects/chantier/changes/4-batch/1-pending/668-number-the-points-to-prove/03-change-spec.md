# Number the points to prove; VERIFIED needs a line for each

Read at v0.19.0 (`1c951531`).

## Goal

Every point a specification asks to prove has an id (`C1`, `C2`, ...). A CR cannot be recorded `VERIFIED` while one of these points has no line in the Verifier's `verify.md`.

Today a forgotten point is not seen: `verdict <cr> VERIFIED` checks only that `work/verify.md` exists and that its `Head:` line names the worktree's head.

The check guides, it does not trap. A point that cannot be proved gets a line saying `UNVERIFIED` with its reason, and that line is enough for the check.

## Decisions

From the user's order (`intake/request.md`):

- The specification numbers its points to prove; `verify.md` answers each by its id.
- `verdict VERIFIED` names the ids that have no line.
- The cards' present rules on `UNVERIFIED` claims stay.
- Almost no text is added to the cards: a sentence in the spec-writer's and one in the Verifier's.

From `02-answers.md`, D1. These are defaults the Chief of Staff took, not the owner's answers, to be reviewed at the PR:

- **D1a.** A specification with no ids is not refused.
- **D1b.** A carried claim keeps its earlier SHA, under the same id.
- **D1c.** The spec-critic gets no new check.

## What changes

### 1. The form of a point

In `03-change-spec.md`, a point is a list item of the evidence section that starts with its id:

```text
## Evidence

- **C1**: `status` prints the new line on a paused batch.
- **C2**: the long gate passes at the PR's head.
```

In `verify.md`, a line starts with the same id:

```text
C1: proved at 1a2b3c4: <command and output>
C2: carried from 5d6e7f8: <reason>
C3: UNVERIFIED: <reason>
```

An id belongs to one point for the CR's life. When a specification is rewritten, a kept point keeps its id, a new one takes the next number, and a removed point's id is not used again. Without this, a carried claim could name another point (D1b).

### 2. The check in `verdict`

File: `skills/chantier/scripts/cli/src/chantier/commands/delivery.py`, in `verdict`, for `VERIFIED` only, after `_verify_note_gap` passes.

**Reading the specification.** The CLI reads the file the CR's record names (`CrEntry.specification`, in the CR's folder).

- Only the evidence section counts: from a heading that contains the word "evidence" (any case) to the next heading of the same or a higher level.
- A point is a bulleted or numbered list item that starts with `C<n>`, either in bold (`**C1**`) or followed by `:`, `.` or `)`.
- Text inside a fenced code block is ignored.
- The section limit matters: this project's specifications already use `C6` or `C11` elsewhere, for lines of `evals/SCORECARD.md`.

**Reading `verify.md`.** An id is answered when a line starts with it, after an optional list, heading, table or bold mark. `C1` does not answer `C10`. Fenced code blocks are ignored here too. One line answers one id: `C2, C3: ...` answers `C2` only.

**Result.**

- Every id has a line: the verdict is recorded as today, with the same output.
- An id has no line: exit 2 (`EXIT_PRECONDITION`), no event written. The message names every missing id, in number order, and the way out:

  ```text
  CR-101: verdict VERIFIED needs a line in <path>/work/verify.md for each point of 03-change-spec.md; none for C2, C5: start a line with the id, then its proof, "carried from <sha7>: <reason>" or "UNVERIFIED: <reason>"
  ```

- No id in the evidence section, no evidence section, or no specification file: no check (D1a).

The CLI checks only that the line is there. It does not judge the proof, and does not refuse `VERIFIED` because a line says `UNVERIFIED`. `NOT VERIFIED` is never checked.

**What follows for each kind of pass**, with no other code change:

- **Repeat pass:** `verify.md` holds a line for every id, the carried ones included.
- **Description and image passes:** they write their own file, so the check reads the `verify.md` the full pass left.
- **Verdict carried by `ship` over a clean rebase:** `verdict` does not run, so nothing is checked again.
- **Pruning CR, between lots:** a point only the final head can prove is `UNVERIFIED: <reason>` until then.

### 3. The cards

- `skills/chantier/references/spec-writer.md`, in the paragraph on what the specification holds, one sentence: under `## Evidence`, each point to prove is a list item starting with its id (`- **C1**: ...`), and an id is never renumbered or reused.
- `skills/chantier/references/verifier.md`, in the `verify.md` paragraph, one sentence: each id of the specification gets its own line starting with it, carried and `UNVERIFIED` ones included, or `VERIFIED` is refused.

Nothing changes in the agent files, `spec-critic.md` (D1c), the other cards or the topics.

The byte figures leave little room: at v0.19.0 the Verifier's brief measures 9,062 of 9,200 bytes and the spec-writer's 3,382 of 3,400. If a sentence passes a figure in `test_brief_bytes.py` (`BRIEF_BYTES`) or `test_help_topics.py` (`REFERENCES_TOTAL`), raise that figure in this PR and give the reason in the comment, as those tests ask.

### 4. Tests, scenario and docs

- `skills/chantier/scripts/cli/tests/test_verdict_note.py`: new parametrized cases (C1 to C4 below).
- `scenario/run_scenario.py`, section 12b, beside the two existing refusals of `verdict VERIFIED`: one refusal for a missing id, then the accepted verdict. `scenario/README.md`: its line on `verdict VERIFIED` names the new refusal.
- `evals/SCORECARD.md`, line C6: `VERIFIED` is also refused when a numbered point has no line in `work/verify.md`.
- `docs/gates.md`: one sentence, where it speaks of the Verifier's `VERIFIED`.

## Out of scope

- A check by the spec-critic, or by the CLI, that each decision of `02-answers.md` leads to a point.
- Judging the content of a line, or comparing its SHA with the head.
- Adding ids to specifications already written, the eval's frozen CRs (`evals/kit/sandbox-crs/`) included.
- Any change to `handback`, `ship`, the carry, the PR template or the briefs' delta block.

## Evidence

Tests on cards read the shipped files at the head under test, never a copy.

- **C1**: with a specification that numbers three points and a `verify.md` that names the head but answers only one, `verdict <cr> VERIFIED` exits 2, names exactly the two missing ids and the file, and writes no event. `NOT VERIFIED` is accepted in the same state.
- **C2**: with one line per id, one proved, one `carried from <sha7>: <reason>` and one `UNVERIFIED: <reason>`, `VERIFIED` is recorded.
- **C3**: `VERIFIED` is recorded as before with no ids, with no evidence section, with no specification file, and with ids only outside the evidence section or in a code block.
- **C4**: `C10` does not answer `C1`, and an id quoted mid-line or in a code block of `verify.md` does not answer its point.
- **C5**: `spec-writer.md` and `verifier.md` each hold their sentence, and the example form the spec-writer's card gives is one the CLI reads as a point.
- **C6**: `spec-critic.md` is unchanged in the diff.
- **C7**: the scenario shows the refusal and then the accepted verdict.
- **C8**: the PR's `just check` and `just eval-dry-run` jobs are green, the card byte tests included.
- **C9**: the long gate passes, since the CLI, the cards and the scenario change: the pipeline's `just scenario (ubuntu-latest)` job at the PR's head, and the local Windows run where `AGENTS.md` says this CR owes it.

The PR shows the output of `verdict <cr> VERIFIED` before and after, on the same prepared CR with one point left out. There is no host or default matrix: the check depends on neither.

## Questions for the Chief of Staff

None.
