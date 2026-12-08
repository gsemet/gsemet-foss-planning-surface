# Retro: a very critical review keeps only what matters

Short name: `retro-bar`. Batch batch-34, stacked above `model-lists-per-role` (`depends.json`).

## Goal

After a retro, or any list of changes chantier proposes on its own, a very critical review by a strong model keeps only the points that matter and will have an effect, and the user is offered only those. The principle (the user's): a sum of local optimisations does not converge to a global optimum, and too many rules written to the letter kill the agents' contexts. The backlog must stop growing.

The evidence behind it (one batch): the retro critic kept 14 points of 21; the steering session then recommended 8 of them without checking the sources; a critical Fable review of those 8, reading events and code, kept none (two were factually wrong: the proposed check already existed, a stale lease is already refused; one was already fixed; the others cost less than their fix).

This reworks the existing `retro-critic` role (its bar and its model). No second review step is added.

## What changes

### 1. The critic's bar: `skills/chantier/references/retro-critic.md`

The card's three questions are replaced by this bar:

- **Default: drop.** Keeping nothing is a good result.
- **Keep** only a real defect whose fix is worth more than letting an agent lose a round now and then.
- Each point is **checked against the sources, not its wording**:
  1. Did it happen as described? The batch's `events.jsonl`, the CRs' `work/` notes, the code and cards at the head.
  2. Is it already fixed (code, cards, `git log`), or already reported (an open item of the planning folder, an earlier batch's record, an open issue of chantier's repository for a chantier point)?
  3. How often can it recur, and what does each occurrence cost?
  4. How big is the fix?
- A fix that only adds rule text to a card, or CLI surface, counts that cost against itself.
- A source the critic cannot read or search does not count for the point; the default applies.

The card's present line "Read only what a question needs" must no longer discourage reading the events and the code. The search for an open issue is read-only and its words carry no project name, private path or code (the rule of `topics/retro-route-chantier.md`).

Unchanged: the critic writes, commits, pushes and posts nothing; it does not rewrite or propose a point, judge a tag or route, or ask the user; its reply format (`<n>. keep|merge with <m>|drop: <why>`, then `kept <k>, dropped <d>`). The `<why>` stays one line.

The card states the bar once, as a goal and boundaries, not as a procedure, and **does not grow**: at most its present 1,620 bytes.

`skills/chantier/roles.yaml` (`retro-critic` `description`), `agents/retro-critic.md` and `com.github.copilot/agents/chantier-retro-critic.agent.md` change only if their one-line description no longer fits; the two agent bodies stay identical. The role's tools stay read-only.

### 2. The steering session offers only what the review kept

`skills/chantier/references/topics/retro-route.md` (and, where they repeat the offer, `topics/retro-critic-write.md` and `status-layout.md`'s Retro bullet): the steering session offers the kept points only, **with no recommendation, ranking or preference of its own over them**. It does not bring back a dropped point. The dropped list stays available on request, as today. A merge, a failed critic (`retro not checked: <cause>`) and "nothing worth changing" keep their present handling.

What goes through the critic is unchanged: a batch's retro, a release's retro points, any other list or single change chantier proposes on its own. A change the user asked for and a CR's own content do not.

No topic file and no card grows: words added are paid for by words removed in the same file.

### 3. The critic's model

Shipped as the `retro-critic` role's model list, in the form `model-lists-per-role` delivers:

1. Claude Fable 5.2, effort `medium` (the default);
2. Gemini 4 Neon;
3. OpenAI (see question 1).

- The next entry is taken without asking when the one before is not available on the host or a limit refuses it. This is `model-lists-per-role`'s mechanism; this CR adds no mechanism of its own and no exception for the critic.
- The user can change the list in the yaml, the CLI or the UI, again through that CR's means. A user's own list replaces the shipped one; if none of its models is available, chantier stops and says so.
- No agent chooses a costlier model on its own judgment: the model is the role's configured list, passed as `playbook` prints it (issue #582, whose yes rule stays).
- `medium` is applied only where the host applies an effort at start (Claude Code, T3 Code). Copilot refuses the `effort` key, so none is set there.

Files, where `model-lists-per-role` has not already made the change:

- `config/chantier.defaults.yml`: `retro-critic` on `claude`, `copilot` and `t3code`. T3 Code's present `model: inherit` for this role gives way to the list.
- `agents/retro-critic.md` (`claude-fable-5-2`) and `com.github.copilot/agents/chantier-retro-critic.agent.md` (`claude-fable-5.2`), kept equal to the defaults by the existing test.
- `skills/chantier/scripts/cli/src/chantier/playbook/models.py`: Claude's `MODELS` has no Fable today; add `claude-fable-5-2` ("Claude Fable 5.2", alias `fable`). Its price is already in `costs/transcripts.py`.
- `references/hosts/claude-code.json`: the `start-retro-critic` row's "or the user asked for Fable" no longer fits; the model is the one `playbook` printed. The `models` text there ("the Retro critic run Opus 5.5") changes with it. The other hosts' rows are checked the same way.
- `docs/agents-and-models.md`: the defaults table's Retro critic row and the sentences on models and effort ("The shipped defaults set `medium` for the four Drivers").
- `docs/protective-rules.md` B22: keep its quoted sentences true to the new card and topics.
- Tests that fix the role's model: `tests/test_plugin_files.py` (`CLAUDE_OPUS_ROLES`, `COPILOT_OPUS_ROLES`), `tests/test_playbook_config.py`.

### 4. One critical pass over the existing backlog

Once, as part of this CR: every item of `1-inbox` and `2-backlog/P1` (48 folder entries and 25 on 2026-12-08, to be counted again when run) goes through the reworked critic with the same bar, and the result is **a proposal of what to drop**, each with its one-line why.

- It is a pass of the new card and the new model, so it runs only once both are in force in the main checkout, after the merge. It is therefore owed at the CR's hand-back and named there, and in the PR, as not yet done. The Chief of Staff runs it by the existing route for a list of its own (`topics/retro-route.md`: a points file, `brief retro-critic --points <file>`).
- It includes items the user asked for. This is a one-time exception, asked by the user, to "a change the user asked for does not go through the critic"; that rule is not changed.
- **Nothing is dropped, moved or edited without the user's yes.** The pass changes no item; after the yes, the usual means move the items.
- The other priorities (`P2` to `P4`) and `3-ready` are not part of it. CRs of the running batch are left out.
- No command, script or card text is added for this pass.

## The user's decisions, and where each is

| Answer | Here |
|---|---|
| Q1: Fable 5.2 medium by default, Neon or Astra as alternatives | §3 |
| Q2: this CR also makes one critical pass over inbox and P1, proposes drops; nothing dropped without a yes | §4 |
| Q3: automatic fallback, Neon then Astra, without asking | §3 |
| Q4: shipped with chantier, changeable in yaml, CLI or UI | §3 (means from `model-lists-per-role`) |
| Q5, Q6: shipped per-role lists, their own CR; this one stacks above and keeps its critic's list | §3 |
| Q9: default drop; sources checked; steering offers only what was kept; the pass only proposes; no card grows; stacked after | §1, §2, §4 |

## Out of scope

- The model lists themselves: their format, the choice of the available model, the fallback on a limit, the CLI command, the Configuration page, the removal of the old `fallback` key, and the change of "No fallback but the user's own list" in `references/floor.md` and `AGENTS.md`. All are `model-lists-per-role`.
- Every other role's model, the Spec critic's included.
- The retro's drafting (`retro draft`, `topics/retro.md`), the points file's form and `commands/brief_points.py`, the critic's verdict format, its restart-once rule.
- A second review step, a new role, a new CLI command.
- Dropping any backlog item.

## Evidence

- `just check` passes; the CLI is untouched but for the model table, and `just eval-dry-run` runs because that is under the CLI's `src/`. The long gate `scenario` as `AGENTS.md` asks (the cards change).
- Byte counts, base and head, of `references/retro-critic.md`, each touched topic file and `status-layout.md`: none larger. `tests/test_brief_bytes.py` passes with no figure raised.
- At the head under test, read from the shipped files: `playbook` on each of `claude`, `copilot` and `t3code` shows the retro critic's first model and, where the host applies one, `effort=medium`; the shipped list holds the three entries in order. A user's own list for the role replaces it.
- `brief retro-critic --points <file>` at the head prints the new card.
- The Verifier reads the card and the topics against §1 and §2, point by point.
- After the merge: the pass of §4, its verdicts shown to the user. A live run of the critic is also the first proof that Fable 5.2 starts for this role.

## Open questions for the Chief of Staff

1. **The OpenAI entry.** `model-lists-per-role` records that GPT-6.1 Sol stands in the OpenAI column "of the strong roles" until Astra's identifier is given, and that Astra's identifier is not in the repository. It is, for Copilot: `gpt-6-astra` ("GPT-6 Astra") in `playbook/copilot-models.json`. Does the critic's third entry ship as `gpt-6-astra`, or as GPT-6.1 Sol until the user confirms it?
2. **Copilot has no Gemini 4 Neon** in `copilot-models.json`. Is it right that the list there goes from Fable 5.2 straight to the OpenAI entry? (Its table also marks `claude-fable-5.2` as not in the CLI reference's supported models, so unproved.)
3. **Effort of the alternatives.** The answers give `medium` for Fable only. Do Neon and the OpenAI entry start with `medium` too, or with the host's default? (If the list format holds one effort per role, `medium` applies to all three.)
4. **The backlog pass.** Confirm that running it after the merge, by the Chief of Staff, as owed work of this CR (§4), is what "in this CR" means.
