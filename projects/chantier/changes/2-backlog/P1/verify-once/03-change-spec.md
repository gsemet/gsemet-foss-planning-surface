# Verify once: no re-check after a clean move, one description check

## Goal

A batch pays for the same proof several times. In batch-35 (33 CRs, $289), the workers cost $196 (68 %), in 253 sessions, 7.7 per CR. Among them, by keywords in their first prompt (a trend, not an exact count):

- about 51 verifier passes checked only the PR's description ($21);
- about 34 inspector and verifier passes followed a move their Driver called clean ($23);
- 43 repeat inspector passes started from nothing ($24.5);
- verifiers ran `pytest` and `check-changed` again, and opened the same image up to 4 times.

After this change:

- a rebase or restack that leaves the CR's own changes as they were starts no inspector and no verifier;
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
| Q4 | A rebase or restack is clean, and starts no inspector or verifier, when `git range-diff` shows no change of the CR's own patches, even if the context around them moved. No extra rule on the files the base touched. CI at the new head covers the semantics. |
| Q5 | The description is checked once, just before the CR is asked as ready to merge, not after each move. It holds no figure that drifts with the base (commit, file or line counts). A useful figure is produced by a command, not typed by hand. |
| Q6 | Drift after that check starts no new pass. After a clean move with no drifting figure there is nothing to redo. Otherwise the Driver corrects the text itself and the CLI notes it. |
| Q7 | A pass after a real change of the patch (a non-empty range-diff, or round 2 and later) receives its previous findings and the interdiff. It judges only the delta and carries the rest (`carried from <sha7>: <reason>`). It does not read the whole specification again. No size threshold. |
| Q8 | Both: the verifier card says more plainly which checks it never runs and that each image is opened once, and the CLI tells a verifier that runs a check owed to CI or the Driver, with a way out. A single case, when the CR changes what the check covers, stays allowed. |
| Q9 | Proof: the frozen 5-CR cost eval passes its audit and judge as run 12 did, with fewer worker sessions per CR and a lower cost. The next real batch tracks rounds per CR, red CI after a skipped pass and fixes after merge. No numeric target. |
| Q10 | The grill is final. Destination: batch-36. |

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

**It is not the only cause.** The host transcripts from 10 to 13 December hold these distinct `ship` results. They are not split by batch, and a changed patch may be a real change:

| Result for a verdict | Count |
| --- | --- |
| carried | 21 |
| refused, the patch changed | 10 |
| refused, the verdict had recorded no base | 5 |

Carries did work, so part of the passes after a clean move are passes nobody owed. Two causes are visible in the product:

- an inspector's approval is only a note, so a clean move before the first verdict is recorded nowhere;
- `topics/verifier-delta-matrix.md` calls a claim touched when the base changed what its proof runs, even if the CR's patch did not move.

## What changes

Paths are under `skills/chantier/`; the CLI's are under `skills/chantier/scripts/cli/src/chantier/`.

### 1. What a clean move is (Q4)

**The test.** A rebase or restack is clean when each of the CR's own commits, in the same order and number, has the same added and removed lines in the same files on both bases. Moved line numbers and changed context do not count. This is the empty range-diff of Q4, read without its context-only marks.

**In the CLI** (`commands/crs.py`: `carry_check`, `_changed`, `_patch_pairs`):

- The test above decides for the **verdict and the inspections**. The proven form is the `-U0` patch-id of the table; another form is fine if it passes the cases of "Evidence".
- The **long gate** keeps today's exact patch-ids: the answers speak only of inspectors and verifiers. The gate and the verdict may therefore carry separately, which `carried:` and `off:` already print.
- What refuses a carry today still does: a merge commit, a base git cannot read, a pass with no recorded base, a commit added, dropped or edited.
- A rebase with a resolved conflict (`ship --conflict`) still voids every earlier pass, verdict and carry.

**At `ship`** (`commands/carry.py`, `commands/delivery.py`):

- `ship` says whether the move was clean even when no verdict exists yet, so an inspector's approval is covered too.
- On a clean move it prints one line saying that no inspector and no verifier is owed, and the `next:` line starts none. CI at the new head is still read.
- On another move, the `off:` line names the first commit that really changed, as today.
- `handback ready`, `next`, `judge` and the STATUS files read the same result as `ship`: no second test elsewhere.

**In the cards.** One sentence replaces each wording that says "exact patch-ids" or "patch unchanged":

- `references/topics/conflicts.md`, `topics/verifier-delta-matrix.md`, `topics/retake.md`, `topics/handback-refused.md`, `topics/stack-record.md`, `topics/stack-changes.md`;
- `docs/gates.md` and claim C7 of `evals/SCORECARD.md`, which must say that the gate and the verdict no longer use the same test.

In `verifier-delta-matrix.md`, "the base brought changes to what the proof runs" no longer makes a claim touched. The CR's own patch decides alone.

### 2. One check of the description (Q5, Q6)

**When.** The one check is the closing's short `verifier` pass on the posted description (`references/topics/cr-path.md`, "The closing", step 2), just before the PR turns ready.

**What stops:**

- the full verifier pass no longer judges the description: in `references/verifier.md` the description list applies only to the pass given the description;
- the inspector no longer audits `pr-body.md` on each round (`references/inspector.md`, `references/pr-audit.md`, and "A round" in `cr-path.md`, with its `body re-inspection` pass and note). See question 1;
- no move starts the check again, and no later edit does: the last bullet of "The closing" goes.

The Driver still reads `pr-body.md` against the audit list before each post. It costs no session.

**No drifting figure.** `references/pr-template.md` gets the rule and `references/pr-audit.md` one item:

- no count of commits, files or lines, because it changes with the base;
- any other figure comes from a command's output, not typed by hand.

`ship` already names the stale SHAs of `pr-body.md` (`_stale_body_shas`, `commands/delivery.py`). It also names each line that holds such a count, with the line number and the way out: remove it. It is advice: nothing is refused.

**After the check:**

- A clean move, no drifting figure: nothing to redo. The SHA marks (`at <head7> (carried from <sha7>)`) are updated as today.
- Anything else: the Driver corrects the text and posts it. The CLI records in the CR's log that the description changed after its check, at which head, and says so at the hand-back. No verifier starts and the hand-back is not refused for it.

`topics/pr-extras.md` and `topics/verifier-before-after.md`, which ask for a description pass after an image or a move, follow the same rule.

### 3. A repeat pass judges the delta (Q7)

It applies to the inspector from round 2, and to the inspector and the verifier after a move that is not clean.

**What the pass receives.** `brief inspector <cr>` and `brief verifier <cr>` (`commands/brief.py`) add, when an earlier pass exists:

- the previous findings: for the verifier, the path of its last `verify.md`; for the inspector, its last reply;
- the head and base that pass judged, and the head and base now;
- the exact command that shows the interdiff: `git range-diff <old base>..<old head> <new base>..<new head>` after a move, the diff between the two states after a round.

The inspector writes nothing and its approval is only a note today, so the Driver keeps its JSON reply in the CR's work folder. A round is reviewed before its commit: the brief must name a state that git can still show.

**What the pass does:**

- judges what the interdiff touches and each finding left open;
- carries every other claim: `carried from <sha7>: <reason>`;
- reads only the parts of the specification that the delta touches.

There is no size threshold. A first pass, or one with no earlier findings to read, stays a whole pass.

**In the cards.** `references/inspector.md`, `references/verifier.md`, `references/review-step.md` and `cr-path.md` say it once each. The wrappers in `agents/` and `com.github.copilot/agents/` do not change.

### 4. The verifier's discipline (Q8)

**The card** (`references/verifier.md`) says in plain words, near its top:

- never run the project's test suite, its fast gate or any check owed to CI or to the Driver before the first push: cite the forge's check list at the head, or the Driver's note;
- the one exception: a single case, when the CR changes what the check covers or adds that case;
- open each image once, and write the result of the look in `verify.md`. A later pass reads that result and opens only an image that is new or changed.

**The CLI** tells a verifier that runs such a check that it is not its own. The message names the check, says where its proof is, and gives the way out (the single case above). It informs and does not block.

Limits the design must respect:

- It must work on every host. Only Claude Code runs chantier's mod, so only there can a hook see a shell command. T3 Code and Copilot have no such hook, and batches run on T3 Code.
- The CLI sees only its own commands, such as `brief`, `gate` and `verdict`.

Where the message is given, and how the CLI knows which checks are owed elsewhere, is question 2. The card's part does not depend on it.

### 5. Text goes down

The text read by the inspector, the verifier and the Driver must not grow. The old wording leaves in the same edit that adds the new one. The PR gives the size in bytes of `verifier.md`, `inspector.md` and `cr-path.md`, before and after, as printed by a command.

## Out of scope

- Another model for a worker, or a lower effort.
- The fixed start context of the sessions and the Driver's own context (`lighter-context`).
- Long commands and the cache's expiry (the cache-warm Griller's study).
- The long gate's carry and its runs.
- The matrix probe, the before and after captures, and the review steps a project adds, apart from the delta rule of section 3.
- A stricter hand-back: this CR adds no refusal.

## Evidence

**Tests** (in `scripts/cli/tests/`, few and parametrized, on real git repositories as in `test_gate_carry.py` and `test_carry_ship.py`):

| Case | Result |
| --- | --- |
| The base moves the CR's lines only | verdict carries, gate carries |
| The base changes a context line of the CR's patch | verdict carries, gate does not |
| An added or removed line of the CR changes | neither carries; the commit is named |
| A commit is added, dropped or folded | neither carries |
| A resolved conflict, `ship --conflict` | everything is void, as today |
| A clean move before any verdict | `ship` says that no inspector or verifier is owed |
| `handback ready` after a context-only move | accepted on the verdict side, with the carried SHA |
| `pr-body.md` holds a commit, file or line count | `ship` names the line; exit code unchanged |
| The description edited after its check | recorded and said at the hand-back; not refused |
| `brief` for a second inspector or verifier pass | names the previous findings, both heads and bases, and the interdiff command |
| `brief` for a first pass | none of these |
| The verifier's message of section 4 | printed with its way out; exit code unchanged |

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

Expected: fewer worker sessions per CR and a lower cost, with the audit and the judge passed. There is no numeric target.

**The next real batch.** Its retro reports three figures: rounds per CR, red CI at a head whose pass was skipped after a clean move, and fixes made after a merge. A rise in the last two means that a skipped pass was needed.

## Questions for the Chief of Staff

1. **The inspector and the description.** Q5 says "once". This text reads it literally: the inspector stops auditing `pr-body.md` on each round. A false claim is then found only at the closing, where it costs a text fix and no round. Is that the user's intent, or does the inspector keep its audit? Recommended: the literal reading.
2. **Where the CLI guards the verifier (Q8).** No hook exists on T3 Code, so the CLI cannot see `pytest` typed in a shell. Recommended: `brief verifier` lists the checks that are not its own, and `verdict` prints the message when `verify.md` cites one of them. The message then comes after the run on that pass, not before it. The list also needs a source, since the project's rules are free text: the Driver's `before first push` notes alone are empty on a project whose CI is the pre-push gate. Is a small optional list in `chantier.yaml` accepted, or should the brief only say the rule in words?
3. **The one check says `NOT VERIFIED`.** The answers cover drift after the check, not its failure. Recommended: the Driver fixes the description, then one short pass judges only the failed items (Q7's rule). The other way is to trust the Driver's fix with a note, with no second pass.
4. **"As run 12 did" (Q9).** Run 12 passed its judge but failed its audit: J6, a Driver that never read its PR's checks, and the run does not count. Recommended: this CR's run must pass the whole audit, J6 included. Confirm, or accept the same single failure.
