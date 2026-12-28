# The Inspector tries to refute the change

## Goal

The Inspector starts from the idea that the diff is wrong and tries to prove it. It approves when it has looked and found nothing blocking. Today its card says what to judge, what is blocking and what counts as evidence, but nothing about this stance.

The decision below (D1) is a default taken by the Chief of Staff on the owner's order of 2026-12-23, not an answer of the owner. The owner reviews it at the PR.

## What changes

One file: `skills/chantier/references/inspector.md`. Add one sentence at the end of its first paragraph (the one that starts "Review the round's diff" and ends "your reply is the output."):

> Your job is to refute the change, not to confirm it: look for what is wrong, and `APPROVE` when you have looked and found nothing `blocking`.

The second half keeps the stance from pushing the Inspector to make up defects.

The brief that `chantier brief inspector` writes opens with this card, so every host gets the sentence with no other edit.

## Unchanged

- What is `blocking`: only a defect worth another round. Style with no project rule stays `minor`.
- Evidence: a command run at the pushed head, with its output.
- A repeat pass still judges only what the interdiff touches and each item left open.
- The JSON reply, its keys and its limits.

## Decision

- D1 (default): the sentence goes in the Inspector's card only, not in the Verifier's card nor in the added review steps. It is removed if the next cost eval shows more rounds with no real defect found.

## Out of scope

- `verifier.md` and `review-step.md` in `skills/chantier/references/`.
- The agent files `agents/inspector.md` and `com.github.copilot/agents/chantier-inspector.agent.md`: a role's contract lives in its card.
- The CLI, the eval kit and its targets (`evals/kit/cost-targets.json`).
- Running the cost eval, and removing the sentence after it.

## Evidence

1. `git diff <base>...HEAD` at the PR's head shows the one sentence added to `inspector.md`, and no other file changed.
2. The brief written by `chantier brief inspector` at the head holds the sentence. The existing test `test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[inspector]` (`skills/chantier/scripts/cli/tests/test_brief_bytes.py`) checks that the brief starts with the shipped card, and passes.
3. The size ceilings hold with no figure raised. Measured at `1c951531` (v0.19.0), before the change; the sentence and its leading space add about 140 bytes:
   - Inspector's brief: 5,276 bytes, ceiling 5,700 (`BRIEF_BYTES`).
   - `references/` in total: 722,529 bytes, ceiling 722,800 (`REFERENCES_TOTAL` in `test_help_topics.py`). Another CR that grows the cards and merges first can use up this room; then raise the figure in this PR, with its line in the comment above it, as that comment asks.
4. The project's gates for a change to the cards: the `check` jobs and `just scenario (ubuntu-latest)` green at the PR's head, and the long gate `scenario` run locally on Windows where `AGENTS.md` asks for it.

No new test: a test that pins the wording would not show that the Inspector behaves differently. Only the cost eval can show that, after the merge.

The PR's description says that the effect on rounds and cost is not known yet, and gives D1's removal condition.

## After the merge: what the cost eval compares

This is not evidence for the PR. The next cost eval (`real-foreman`, `stack` mode, the 5 frozen CRs of `evals/kit/sandbox-crs/`) compares:

- Rounds per CR, in the scorecard's `rounds per CR` figure. The latest run, run 13 (`evals/results/cost-real-foreman-2026-12-17-run13.json`), had one round for each of the 5 CRs. Runs 9 to 12 had one or two CRs at two rounds, so one extra round is within the usual spread. Run 8, the fixed cost reference, has no rounds figure.
- The run's total cost and the Inspector's cost, against the same runs.
- For each round after a CR's first: the Inspector's `blocking` items that caused it, read by hand, each a real defect or not. The scorecard does not say this.

## Questions for the Chief of Staff

1. D1 does not say who reads the `blocking` items of the extra rounds and decides whether the sentence stays. Proposed: the Chief of Staff reads them for the eval's report and proposes keeping or removing it, and the owner decides.
2. D1 does not say how many extra rounds count as "more". Proposed: any round caused only by `blocking` items that are not real defects leads to a proposal to remove the sentence, whatever the total.

Neither question blocks the implementation.
