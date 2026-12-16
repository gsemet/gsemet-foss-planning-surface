# Verify once: no re-check after a clean move, one description check

## Goal

A batch pays for the same proof several times. In batch-35 (33 CRs, $289), the workers cost $196 (68 %), in 253 sessions, 7.7 per CR. Among them, by keywords in their first prompt (a trend, not an exact count):

- about 51 verifier passes checked only the PR's description ($21);
- about 34 inspector and verifier passes followed a move their Driver called clean ($23);
- 43 repeat inspector passes started from nothing ($24.5);
- verifiers ran `pytest` and `check-changed` again, and opened the same image up to 4 times.

After this change:

- a rebase or restack that leaves the CR's own changes as they were starts no new inspector and no new verifier;
- the PR's description is checked once, just before the CR is asked as ready to merge;
- a repeat pass starts from its previous findings and judges only what changed;
- a verifier runs no check owed to CI or to the Driver, and opens each image once.

The quality must hold: "Evidence" says how it is watched.

## Decisions

| Source | Decision |
| --- | --- |
| Q1 | Filed from the batch-35 cost study. This CR holds "verify once" and the verifier's discipline. The lighter start context and the Driver's discipline are in `lighter-context`. |
| Q2 | The CR goes alone, in the running batch (batch-36). It does not wait for the cache-warm Griller's study. |
| Q3 | A note, not a decision: a carry over a clean rebase exists already, yet passes followed such moves. "What was measured" answers it. |
| Q4 | A rebase or restack is clean, and starts no inspector or verifier, when `git range-diff` shows no change of the CR's own patches, even if the context around them moved. No extra rule on the files the base touched. CI at the new head covers the semantics. Q15 narrows it. |
| Q5 | The description is checked once, just before the CR is asked as ready to merge, not after each move. It holds no figure that drifts with the base (commit, file or line counts). A useful figure is produced by a command, not typed by hand. |
| Q6 | Drift after that check starts no new pass. After a clean move with no drifting figure there is nothing to redo. Otherwise the Driver corrects the text itself and the CLI notes it. |
| Q7 | A pass after a real change of the patch (a non-empty range-diff, or round 2 and later) receives its previous findings and the interdiff. It judges only the delta and carries the rest (`carried from <sha7>: <reason>`). It does not read the whole specification again. No size threshold. |
| Q8 | Both: the verifier card says more plainly which checks it never runs and that each image is opened once, and the CLI guards it, with a way out. A single case, when the CR changes what the check covers, stays allowed. Q12 and Q16 say how the CLI does it. |
| Q9 | Proof: the frozen 5-CR cost eval passes its audit and judge as run 12 did, with fewer worker sessions per CR and a lower cost. The next real batch tracks rounds per CR, red CI after a skipped pass and fixes after merge. No numeric target. |
| Q10 | The grill is final. Destination: batch-36. |
| Q11 | The inspector stops auditing `pr-body.md` on each round. The description is checked once, before the ready-to-merge ask. |
| Q12 | `brief verifier` lists the checks that are not the verifier's own. The list is the rule in words only: no new key in `chantier.yaml`. (Its message at `verdict` is replaced by Q16.) |
| Q13 | `NOT VERIFIED` on the single description check: the Driver fixes the text, then one short pass judges only the failed items. |
| Q14 | "As run 12 did" means that the eval passes its whole audit, J6 included. |
| Q15 | A move with the same added lines elsewhere in the file is clean only if the lines kept their place relative to the surrounding code. Otherwise a delta pass runs. |
| Q16 | `brief verifier` states the rule (a check that is not the verifier's own) and the way out before the work. `verdict` matches nothing and prints no message. |
| Q17 | An image attached after the single description check gets a short verifier pass on that image alone. |
| Q18 | A CR taken back for a new round has its description checked again once before the next ask, on what changed. |

## What was measured (Q3)

**Today's test.** `ship` compares the exact patch-ids (`git patch-id --verbatim`) of the CR's own commits on the old and the new base, and records a `carry` event when they are equal.

**It is too strict.** In a throwaway repository (git 2.56), a CR changed line 20 and the base changed line 18. The rebase had no conflict and the CR's added and removed lines were the same. Yet:

| Command | Result |
| --- | --- |
| `git patch-id --verbatim` (today) | two different ids: the verdict does not carry |
| `git range-diff` | marks the commit `!`; only context lines differ in its outer diff |
| `git range-diff -U0` | still `!` |
| `git log -p -U0` piped to `git patch-id --verbatim` | the same id on both sides |

So "every line of `git range-diff` is `=`" would be as strict as today and would miss Q4. The test must ignore differences that lie only in context lines.

**The `-U0` id alone is too loose.** It is also equal when the same added line sits elsewhere in the file. In a file of repeated blocks, even today's exact patch-id is equal when the line lands in another block. The test therefore also checks the place (Q15). A throwaway script, not kept, tried the place test of section 1 on six cases (git 2.56):

| Case | Exact id | `-U0` id | `-U0` id and place |
| --- | --- | --- | --- |
| the base adds lines above | same | same | clean |
| the base changes a context line, the CR replaces a line | differs | same | clean |
| the base changes a context line, the CR inserts a line | differs | same | clean |
| the added line is put elsewhere in the file | differs | same | not clean |
| repeated blocks, the line stays in its block | same | same | clean |
| repeated blocks, the line lands in another block | same | same | not clean |

**The strict test is not the only cause.** One reading of the host transcripts from 10 to 13 December gave 21 `ship` results where the verdict carried, 10 refused because the patch had changed and 5 refused because the verdict had recorded no base. This reading is **unreproduced**: its script was not kept, it is not split by batch, and a changed patch may be a real change. No decision rests on these figures.

Two other causes are visible in the product:

- an inspector's approval is only a Driver's note, so a clean move before the first verdict is recorded nowhere;
- `topics/verifier-delta-matrix.md` calls a claim touched when the base changed what its proof runs, even if the CR's patch did not move.

## What changes

Paths are under `skills/chantier/`, but for `docs/`, `evals/`, `scenario/`, `CONTRIBUTING.md` and `AGENTS.md`, at the repository's root. The CLI's paths are under `skills/chantier/scripts/cli/src/chantier/`, its tests under `skills/chantier/scripts/cli/tests/`.

### 1. What a clean move is (Q4, Q15)

**The test.** A rebase or restack is clean when both hold:

1. each of the CR's own commits, in the same order and number, has the same added and removed lines in the same files on both bases;
2. each changed block kept its place: its position on the new base is its old position, shifted only by the lines the base added or removed above it in that file.

Moved line numbers and changed context lines do not count. A place that cannot be told (the base moved the block, renamed the file or rewrote the very spot) is not clean: a delta pass runs (section 3).

The proven form is the `-U0` patch-id for point 1, and for point 2 the block positions of the commit's `-U0` diff against those of `git diff -U0 <old parent> <new parent>`. Another form is fine if it passes the cases of "Evidence". The CLI only reads git here and writes no object.

**What it decides** (`commands/crs.py`: `carry_check`, `_changed`, `_patch_pairs`):

- It decides for the **verdict and the inspections**.
- The **long gate** keeps today's exact patch-ids and its other rules (`below since`, `could not be read`). The gate and the verdict may therefore carry separately, which `carried:` and `off:` already print.
- What refuses a carry today still does: a merge commit, a base git cannot read, a pass with no recorded base, a commit added, dropped or edited.
- A rebase with a resolved conflict (`ship --conflict`) still voids every earlier pass, verdict and carry.

**What the move is compared with.** A verdict already records its head and its base's SHA. An inspector's approval does not, and a `ship` event records the base's name only (`commands/delivery.py`). So the CLI records both SHAs, the head's and the base's, at two moments:

- `phase <cr> rebase`, which the Driver already runs after the approved work is committed and before the rebase (`commands/driver_notes.py`), only when the worktree has no uncommitted work;
- `ship`, for the next move.

`ship` compares the new head with the latest of these records made before the move. The state recorded at `phase <cr> rebase` is the commit the Driver noted `committed as <sha>`, so the rebase between the approved commit and the first `ship` is covered. With no such record, the move is not proved clean and a delta inspection runs.

**What `ship` says** (`commands/carry.py`, `commands/delivery.py`):

| Move | No verdict yet | A verdict on record |
| --- | --- | --- |
| clean | no new inspector is owed; the first verifier still is | no new inspector and no new verifier is owed |
| not clean | `off:` names the first commit that changed or lost its place; a delta inspection is owed | the same, and a delta verifier pass |

- A pass that was already owed before the move stays owed: the line speaks of this move only.
- CI at the new head is still read.
- `handback ready`, `next`, `judge` and the STATUS files read the same result as `ship`: no second test elsewhere. `_verdict_missing` (`commands/driver_checks.py`) and `_verified` (`status/advice.py`) still ask for the first verdict.

**In the cards.** One shared sentence replaces each wording that says "exact patch-ids", "patch unchanged" or "same patch id": *a clean move owes no new inspector and no new verifier; the long gate is owed unless `carried:` names it*, with today's rule on which CR of a stack runs it. No card may let a reader conclude that a clean move frees the long gate by itself. Places:

- `references/topics/`: `conflicts.md` (both bullets), `verifier-delta-matrix.md`, `retake.md` ("A clean rebase"), `handback-refused.md` (the head that is not the one recorded), `stack-record.md` ("Clean restack"), `stack-changes.md`;
- `docs/gates.md`, claim C7 of `evals/SCORECARD.md`, and the carry's line in `scenario/README.md`: the gate and the verdict no longer use the same test.

In `verifier-delta-matrix.md`, "the base brought changes to what the proof runs" no longer makes a claim touched. The CR's own patch decides alone.

### 2. One check of the description (Q5, Q6, Q11, Q13, Q17, Q18)

**When.** The one check is the closing's short `verifier` pass on the posted description (`references/topics/cr-path.md`, "The closing", step 2), just before the PR turns ready.

**What stops:**

- The full verifier pass no longer judges the description: in `references/verifier.md` the description list applies only to the pass given the description.
- The inspector no longer reads or audits `pr-body.md`. Its `body re-inspection` pass, its note and the "same round" rule for items on `pr-body.md` go.
- No move starts the check again, and no later edit does: the last bullet of "The closing" goes.

The Driver still writes `pr-body.md` and reads it against the audit list before each post. It costs no session.

**After the check.** Only three cases start another pass, each short:

| Case | What the pass judges |
| --- | --- |
| The check said `NOT VERIFIED` (Q13) | after the Driver's fix, the failed items only |
| An image is attached after the check (Q17) | that image alone, by the look of `verifier.md`; images attached together share one pass |
| The CR is taken back for a new round (Q18) | once, before the next ask: what changed in the text, and what the new round makes the text owe |

Everything else starts none:

- A clean move with no drifting figure: nothing to redo. The SHA marks (`at <head7> (carried from <sha7>)`) are updated as today.
- Any other drift: the Driver corrects the text and posts it. The CLI records in the CR's log that the description changed after its check, at which head, and says so at the hand-back. The hand-back is not refused for it.

To tell, the CLI keeps a copy of the checked text in the CR's work folder when `brief verifier` is run for the description pass (section 3). `ship` and `handback` compare `pr-body.md` with it. An edit of SHA marks alone is not reported. The same copy gives the Q18 pass what changed.

An image that fails the look is still never left on the PR: floor rule 8 and `topics/pr-images.md` hold as they are.

**No drifting figure.** `references/pr-template.md` gets the rule and `references/pr-audit.md` one item:

- no count of commits, files or lines, because it changes with the base;
- any other figure comes from a command's output, not typed by hand.

`ship` already names the stale SHAs of `pr-body.md` (`_stale_body_shas`, `commands/delivery.py`). It also names each line that holds such a count, with the line number and the way out: remove it. It is advice: nothing is refused.

**Files to bring in line:**

| File | What changes |
| --- | --- |
| `references/inspector.md`, `references/pr-audit.md`, `references/review-step.md` | the inspector's audit goes; the list is the Driver's and the description pass's |
| `references/topics/cr-path.md` | "A round", "Commit, push, PR" and "The closing" |
| `references/topics/study-pr.md`, step 3 | no "same round with a new `inspector`" for items on `pr-body.md` |
| `references/topics/pr-extras.md`, `topics/pr-images.md`, `topics/verifier-before-after.md` | an image after the check: the Q17 pass, not a description pass |
| `references/topics/retake-notes.md`, `folded:` | the Driver's added line starts no description pass of its own |
| `references/topics/retake.md` | a CR taken back for a new round: the Q18 pass |
| `CONTRIBUTING.md` | `pr-audit.md` is no longer the inspector's list (two places) |
| `docs/use-cases.md` | "The Inspector checks it" becomes the single check |
| `evals/SCORECARD.md`, J8 | an inspector's `FIX-REQUIRED` on code is a new round; it gives no item on `pr-body.md` |
| `evals/quiz/cr-driver/J8-cr-driver-fix-required-body.json` | its case no longer exists: replace it by one on the new rule |
| `tests/test_cr_path.py`, `tests/test_help_topics.py` | the pinned phrases, `body re-inspection` and the inspector's audit among them |
| `scenario/run_scenario.py` | the texts of its description passes, where they state the old rule |

Any other card that a search for `pr-body`, `re-inspection` or `description pass` finds with the old rule follows.

### 3. A repeat pass judges the delta (Q7)

It applies to the inspector and to the verifier, each from its second pass on the CR, after a round or a move that is not clean.

**What the pass receives.** `brief inspector <cr>` and `brief verifier <cr>` (`commands/brief.py`) add a delta block when an earlier pass exists:

- the previous findings: for the verifier, the path of its last `verify.md`, or of the last `matrix-r<n>.md` when the previous judgment is a matrix probe; for the inspector, its last reply;
- the head and base that pass judged, and the head and base now;
- the exact command that shows the interdiff.

| What happened | The interdiff |
| --- | --- |
| a rebase or restack | `git range-diff <old base>..<old head> <new base>..<new head>` |
| a round, for the verifier | the diff between the two pushed heads |
| a round, for the inspector | the diff between the two saved copies, below |

**The inspector's saved copy.** A round's work is committed only after all its approvals, so git holds no state between two rounds. `brief inspector` therefore saves the diff under review (the worktree against its base, untracked files included) in the CR's work folder, in a place that is never published, such as `work/scratch/`. It writes nothing in git: no `add`, no `stash`, no commit. The next brief names the previous copy, the new one and the read-only command that compares them. The Driver keeps the inspector's JSON reply in the work folder too, since the inspector writes nothing.

`AGENTS.md` says today that `brief` writes the brief only and records nothing: its bullet names these copies and the one of the description.

**Which verifier pass it is.** One role serves several passes, so the Driver says which with an option of `brief verifier`; with none, it is a normal pass:

| Pass | Delta block |
| --- | --- |
| normal, first | no |
| normal, with an earlier `verify.md` or `matrix-r<n>.md` | yes |
| matrix probe | no; it gets the matrix, as today |
| description | no; it gets the posted description, and the failed items (Q13) or what changed (Q18) when it is not the first |
| image | no; it gets the images to look at (Q17) |

A short pass on the description or an image must not overwrite what the next normal pass reads as its previous findings.

**What a delta pass does:**

- judges what the interdiff touches and each finding left open;
- carries every other claim: `carried from <sha7>: <reason>`;
- reads only the parts of the specification that the delta touches.

There is no size threshold. A first pass, or one with no earlier findings to read, stays a whole pass.

**In the cards.** `references/inspector.md`, `references/verifier.md`, `references/review-step.md`, `topics/verifier-delta-matrix.md` and `cr-path.md` say it once each. The wrappers in `agents/` and `com.github.copilot/agents/` do not change.

### 4. The verifier's discipline (Q8, Q12, Q16)

**The card** (`references/verifier.md`) says in plain words, near its top:

- never run the project's test suite, its fast gate or any check owed to CI or to the Driver before the first push: cite the forge's check list at the head, or the Driver's note;
- the way out: a single case, when the CR changes what the check covers or adds that case;
- open each image once, and write the result of the look in `verify.md`. A later pass reads that result and opens only an image that is new or changed.

The long gate's rule does not change.

**The CLI** guides the verifier before its work: `brief verifier` states, among its facts, the kinds of checks that are not its own, where their proof is (the forge's check list, the `before first push at …` notes) and the way out. It is the rule in words. It reads no list from the configuration and does not guess the project's commands. It works the same on every host, with no hook.

`verdict` does not search `verify.md` for such a check and prints no message about it.

### 5. Text goes down

The text read by the inspector, the verifier and the Driver must not grow. The old wording leaves in the same edit that adds the new one. The PR gives the size in bytes of `verifier.md`, `inspector.md` and `cr-path.md`, before and after, as printed by a command.

## Out of scope

- Another model for a worker, or a lower effort.
- The fixed start context of the sessions and the Driver's own context (`lighter-context`).
- Long commands and the cache's expiry (the cache-warm Griller's study).
- The long gate's carry and its runs.
- What the matrix probe, the before and after captures and a project's own review steps judge.
- A stricter hand-back: this CR adds no refusal.
- A new key in `chantier.yaml`.

## Evidence

**Tests** (few and parametrized, on real git repositories as in `test_gate_carry.py` and `test_carry_ship.py`):

| Case | Result |
| --- | --- |
| The base moves the CR's lines only | verdict carries, gate carries |
| The base changes a context line of the CR's patch | verdict carries, gate does not |
| The same added line lands elsewhere in the file | verdict does not carry; the commit is named |
| The same added line lands in another of several identical blocks | verdict does not carry |
| The base renames the file or rewrites the spot | verdict does not carry |
| An added or removed line of the CR changes | neither carries; the commit is named |
| A commit is added, dropped or folded | neither carries |
| A resolved conflict, `ship --conflict` | everything is void, as today |
| A clean rebase between the approved commit and the first `ship`, `phase <cr> rebase` run before it | `ship` says that no new inspector is owed and the first verifier still is |
| The same rebase with no recorded state before it | not proved clean: a delta inspection is owed |
| A clean move between two `ship`s, no verdict yet | compared with the first `ship`'s head and base; the same line as above |
| A clean move after a verdict | no new inspector and no new verifier is owed |
| `handback ready` after a context-only move | accepted on the verdict side, with the carried SHA; the long gate is asked for where it is owed |
| `pr-body.md` holds a commit, file or line count | `ship` names the line; exit code unchanged |
| The description edited after its check | recorded and said at the hand-back; not refused; nothing said when only SHA marks changed |
| `brief inspector` for round 2 | names the last reply, both copies and the command that compares them, an untracked file included; git's index and refs unchanged |
| `brief verifier` for a second normal pass | names the last `verify.md`, both heads and bases, and the interdiff command |
| `brief verifier` after a matrix probe alone | names the last `matrix-r<n>.md` |
| `brief` for a first pass, a matrix probe, a description or an image pass | no delta block |
| `brief verifier`, normal pass | states the checks that are not its own, and the way out |
| `verdict` with a `verify.md` that cites such a check | recorded as today, no message |

A test that guards a card or another shipped file reads that file at the head under test, not a copy.

**Gates.** The CI checks of the PR are green at its head, `just scenario (ubuntu-latest)` included. The CR changes the CLI and the cards, so the local long gate `scenario` on Windows is owed as the project's rules say. `just mod` is owed only if `hooks/` or `types/` changes.

**The cost eval** (after the merge, at the batch's end, on the owner's go): the `real-foreman` run on the frozen 5 CRs, stack mode, on T3 Code. Its scorecard already prints the inspector and verifier passes per CR. Baseline, run 12 (2026-12-12):

| Figure | Run 12 |
| --- | --- |
| inspector sessions | 12 |
| verifier sessions | 21 |
| coder sessions | 7 |
| conflict-resolver sessions | 3 |
| worker sessions per CR | 8.6 (43 for 5 CRs) |
| workers' cost | $4.56 |
| batch's cost | $12.94 |
| judge | 6 of 6 pass |
| audit | 526 of 527 (J6 failed) |

Expected: fewer worker sessions per CR and a lower cost, the judge passed and the **whole** audit passed. J6 (a Driver reads its PR's checks), which run 12 failed, is included: the same single failure is not accepted. There is no numeric target.

**The next real batch.** Its retro reports three figures: rounds per CR, red CI at a head whose pass was skipped after a clean move, and fixes made after a merge. A rise in the last two means that a skipped pass was needed.
