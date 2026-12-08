# Retro: a very critical review keeps only what matters

Short name: `retro-bar`. Batch batch-34. This CR waits for no other CR.

## Goal

After a retro, or any list of changes chantier proposes on its own, a very critical review keeps only the points that matter and will have an effect, and the user is offered only those. The principle (the user's): a sum of local optimisations does not converge to a global optimum, and too many rules written to the letter kill the agents' contexts. The backlog must stop growing.

The evidence (one batch): the retro critic kept 14 points of 21; the steering session then recommended 8 of them without checking the sources; a critical Fable review of those 8, reading events and code, kept none (two were factually wrong: the proposed check already existed, a stale lease is already refused; one was already fixed; the others cost less than their fix).

This reworks the existing `retro-critic` role: its bar, its card, and what the steering session offers after it. No second review step is added.

The strong model the user asked for (Claude Fable 5.2 at effort `medium`, then Gemini 4 Neon, then OpenAI Astra) is delivered by the CR `model-lists-per-role`, not here. Until that CR is merged, the critic runs its present default model with the new bar.

## What changes

### 1. The critic's bar: `skills/chantier/references/retro-critic.md`

The card's three per-point questions are replaced by this bar:

- **Default: drop.** Keeping nothing is a good result.
- **Keep** only a real defect whose fix is worth more than letting an agent lose a round now and then.
- Each point is **checked against the sources, not its wording**:
  1. Did it happen as described? The evidence it cites, the batch's `events.jsonl`, the CRs' `work/` notes, the code and cards at the head.
  2. Is it already fixed (code, cards, `git log`), or already reported (an open item of the planning folder, an earlier batch's record, an open issue of chantier's repository for a chantier point)?
  3. How often can it recur, and what does each occurrence cost?
  4. How big is the fix?
- A fix that only adds rule text to a card, or CLI surface, counts that cost against itself.
- Evidence the critic cannot read does not support a point.

The card's present sentence "Read only what a question needs: ..." must no longer keep the critic from reading the events and the code. A search for an open issue is read-only, and its words carry no project name, private path or code (the rule of `references/topics/retro-route-chantier.md`).

Unchanged: the critic writes, commits, pushes and posts nothing; it does not rewrite or propose a point, judge a tag or route, or ask the user; it judges the evidence, not an author's argument or preference; its reply format (`<n>. keep|merge with <m>|drop: <why>`, the open item's folder name in the why when one covers the point, then `kept <k>, dropped <d>`).

The card states the bar once, as a goal and its boundaries, not as a procedure, and **does not grow**: at most its present 1,620 bytes.

### 2. The steering session offers only what the review kept

`skills/chantier/references/topics/retro-route.md`: the steering session offers the kept points only, **with no recommendation, ranking or preference of its own over them**. This holds for both routes the file describes: a batch's or a release's retro, and any other list or single change chantier proposes on its own.

Already so, and unchanged: a dropped point is not brought back (`topics/retro-critic-write.md`, "Follow the verdicts as given"); the dropped list is shown on request; the handling of a merge, of `retro not checked: <cause>` and of "nothing worth changing"; what goes through the critic and what does not (a change the user asked for and a CR's own content do not).

`topics/retro-critic-write.md`, `topics/retro-critic.md` and `status-layout.md` (the Retro bullet of "Completion") change only if one of their sentences would otherwise contradict this.

### 3. Size and the files that quote the cards

- No card and no topic file grows: words added are paid for by words removed in the same file.
- No figure is raised in `skills/chantier/scripts/cli/tests/test_brief_bytes.py` or in `_FIGURES` of `test_help_topics.py`.
- `docs/protective-rules.md` B22 stays true to the card and topics it quotes; `test_card_homes.py` passes.
- `skills/chantier/roles.yaml`, `agents/retro-critic.md` and `com.github.copilot/agents/chantier-retro-critic.agent.md` are not changed: their description still fits, and the role's tools stay read-only.

## The user's decisions, and where each is

Numbers are the points of `02-answers.md`.

| Point | Here |
|---|---|
| 1, 3, 4: the critic's model, its automatic fallback, shipped and changeable by the user | `model-lists-per-role` (point 8) |
| 2: one critical pass over the inbox and P1 | not in this CR (superseded by point 9) |
| 5: shipped per-role model lists as the normal case | `model-lists-per-role` |
| 6: two CRs; this one stacked above, keeping its critic's list | two CRs kept; the stacking and the list here are superseded by point 8 |
| 7: default drop; each point checked against the sources; only the kept points offered; no card grows | §1, §2, §3 (its model, its backlog pass and its stacking are superseded by points 8 and 9) |
| 8: waits for no other CR; no model default and no configuration change | the whole scope |
| 9: the Chief of Staff makes the backlog pass now and apart | out of scope; the PR names no pass as owed |

## Out of scope

- Any model or effort, the critic's included: `config/chantier.defaults.yml`, the agent files' `model`, the model tables, the host rows (`references/hosts/*.json`), `docs/agents-and-models.md`, the model tests, the model lists and their fallback, the floor and `AGENTS.md` on fallbacks.
- The pass over the existing inbox and backlog, and dropping any item.
- The retro's drafting (`retro draft`, `topics/retro.md`), the points file's form and `commands/brief_points.py`, the critic's verdict format, its restart-once rule.
- A second review step, a new role, a new CLI command or any change under the CLI's `src/`.

## Evidence

- `just check` passes. The long gate `scenario` as `AGENTS.md` asks, since cards change. No `just eval-dry-run`: nothing under the CLI's `src/` or `evals/kit/` changes.
- Byte counts, base and head, of `references/retro-critic.md` and of each touched topic or card: none larger.
- `chantier brief retro-critic --points <file>`, run at the head under test, prints the new card; `chantier help retro-route` prints the new sentence.
- The Verifier reads those shipped files against §1 and §2, point by point.
- `git diff` of the PR touches no file named in "Out of scope".

## Open questions for the Chief of Staff

None. The questions of the earlier specification on models belong to `model-lists-per-role`.
