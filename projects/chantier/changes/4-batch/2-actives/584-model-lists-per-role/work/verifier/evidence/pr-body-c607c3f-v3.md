## Summary

Which models a user can run depends on the host and the provider. Until now chantier shipped one model per role (on T3 Code, "the parent's model" for every role but the Foreman), with one per-host `fallback` list for refusals. A role's model is now an ordered list, shipped with Gemini and OpenAI alternatives on T3 Code, and each start reads the chosen one, the next ones and the effort live.

## Deliverables

One command, `brief`, now gives each start. It prints the agent's prompt, then a block that is not part of it:

```text
Read <brief file> whole, first.
=== start (not part of the prompt)
agent: coder
model: antigravity/gemini-4-carbon next=codex/gpt-6.1-sol skipped=claude-sonnet-5-5 (not offered)
escalation: antigravity/gemini-4-neon next=codex/gpt-6.2-astra skipped=claude-opus-5-5 (not offered)
effort: high
```

On T3 Code the starting session says what its providers offer (`--offered <provider>/<model>`, `--provider`).

| | Before | After |
|---|---|---|
| A role's model in `chantier.yaml` | one | one, or an ordered list |
| On a limit refusal | one `fallback` list per host | the next entry of the role's own list, also for an unavailable model |
| T3 Code defaults | the parent's model (the Foreman: one Claude model) | a list per role |
| Models frozen when a batch opens | yes | no: read at each start |

Shipped lists (first entry preferred):

| Roles | Claude | Gemini | OpenAI |
|---|---|---|---|
| spec writer, board griller, escalations | Opus 5.5 | Gemini 4 Neon | GPT-6.2 Astra |
| Foreman, the Drivers, conflict resolver, debugger, verifier | Sonnet 5.5 | Gemini 4 Carbon | GPT-6.1 Terra |
| coder, inspector | Sonnet 5.5 | Gemini 4 Carbon | GPT-6.1 Sol |
| investigator, demo explorer | Sonnet 5.5 | Gemini 4 Hydrogen | GPT-5.6 Luna |

The two critics (retro critic, spec critic) share one longer list: Fable 5.2, Gemini 4 Neon, GPT-6.2 Astra, Opus 5.5, GPT-6.1 Sol on T3 Code and Copilot; Fable 5.2 then Opus 5.5 on Claude Code. Claude Code runs the Claude column only. On Copilot every other role keeps its single model; a user may write a longer list.

## Blast radius

Grade: 3

Configuration format, shipped defaults, `brief` output and the published API change together. A `chantier.yaml` that still holds `fallback` is refused until rewritten. A revert restores the previous behaviour, but a configuration written with lists would then be refused.

## Autonomous decisions

- The briefs of the spec writer, spec critic and retro critic now hold the contract lines a generic (no agent file) start needs; they never did, and a non-first list entry on Copilot is such a start.
- Eleven pinned brief sizes were raised by 100 bytes for the new rule wording and the start block.
- Two T3 Code host rows (the models, and the retro critic's start) are marked untested again, since the new paths were not seen.
- The retro critic's `medium` effort applies to whichever model of its list runs.
- The published API stays protocol 1, with the `fallback` field kept and always empty.

## Known gaps

- OpenAI model identifiers were never seen on T3 Code, nor any Copilot or OpenAI provider there.
- No real limit refusal was seen.
- The `thought_level` passed to a start is not read back, beyond the model name the provider reports (`gemini-4-hydrogen-high`).
- No Copilot start of an identifier outside GitHub's catalog was tried, so its refusal text is unseen.
- The Gemini 4 Neon and GPT-6.2 Astra entries of the critics' Copilot list are not in the catalog.
- `claude-fable-5.2` is in GitHub's tables but not in the Copilot CLI reference's supported models, and not on the `pro` plan.
- On Copilot, every critic entry after the first is a generic start.
- No batch run entirely on Gemini (Foreman, Driver and its workers).
- The board griller's T3 Code list has no effect today: that griller runs Claude Code only.
- No `inherit` worker was started by a Driver through T3 Code's delegation.
- The board's escalation row says `generic` for every Copilot escalation (it did before this change).
- When opening a batch is refused, the first problem line is printed twice (it was before this change).
- The spec critic's start on Fable was not tried.

<details>
<summary>Details</summary>

## Changes

- `playbook/choice.py`: the one choice from a list, used by `brief`, `playbook` and the board griller; `lists.py`, `role_models.py`, `plugin_lists.py`, `commands/brief_start.py`.
- `hosts.<host>.fallback` is refused with a line saying how to write the lists; the fallback modules and the board's fallback block are removed.
- `config/chantier.defaults.yml`: the lists; `claude-fable-5-2` is a known Claude Code model; the retro critic gets effort `medium`; the critics' agent files declare Fable.
- `playbook` takes `--offered` and `--provider`; the team lines of `take`, `round` and `handoff` no longer carry a model, an escalation or an effort.
- Published API (protocol 1): `model` and `escalation` gain `list`; the `fallback` field stays, always empty.
- Role cards, host rows and docs follow: the next entry is taken only when a model is unavailable or refused, an escalation with no usable model stops that unit and asks the user, and no model outside the list without the user's yes.

## Human decisions

- A list of models written role by role, not strength levels; Claude preferred, Gemini and OpenAI alternatives.
- A user's list replaces the shipped one; with none of its models available chantier stops and says so.
- The per-host `fallback` list is replaced, and refused if still present.
- No model outside the role's list without the user's yes to that model.
- Copilot accepts a list per role, any well-formed identifier.
- The next model is taken when the one before is not available on the host, or a limit refuses it.
- The lists are read live; a change applies at the next start.
- At each start one command, `brief`, gives the prompt, the chosen model, the next ones and the effort; no start depends on `playbook`.
- The session that starts an agent keeps its own provider when that provider offers the model.
- A model is matched whether its version is written with `.` or `-`; an unavailable one moves to the next entry.
- An escalation with no usable model stops that piece of work, says which models failed and asks the user.
- A limit on the user's own steering session (the Chief of Staff) is reported with its exact text, naming no model.
- On T3 Code with none of the three model families, chantier stops and says that `model: inherit` runs the parent's model.
- Of the Astra models, only `gpt-6.2-astra` is listed.
- The critics prefer Fable, then Gemini 4 Neon, GPT-6.2 Astra, Opus 5.5, GPT-6.1 Sol; on Claude Code, without Fable they run Opus.
- Which shipped lists Copilot gets for the other roles is decided later.
- The `chantier models` command and the board's list editor come in a later change.

## Impacts

Users with `fallback` in their configuration must rewrite it. T3 Code users get a default model for every role. Both critics, the spec critic included, now start on Fable 5.2 by default, on Claude Code and Copilot too. The board shows a list read-only. No screenshot.

## Test plan

- [x] New or changed tests (`tests/test_model_lists.py` and updates)
- [x] Local gates at `d09f50a`: `just check` (3860 passed, 39 skipped); `just eval-dry-run` (35 cases) at `c607c3f` (carried from `d09f50a`, itself from `b76c21b`: the restack on CR-588 moved one test hunk, the byte figures of `test_help_topics.py`, and no code)
- [x] Evidence: host and default matrix of `playbook` and `brief` output at `c607c3f` (carried from `d09f50a`, itself from `b76c21b`: the restack on CR-588 moved one test hunk, the byte figures of `test_help_topics.py`, and no code)
- [x] Real Gemini start on T3 Code at `c607c3f` (carried from `d09f50a`, itself from `b76c21b`: the restack on CR-588 moved one test hunk, the byte figures of `test_help_topics.py`, and no code): a read-only investigator probe from a start block with only Gemini offered, started with `target: {providerInstanceId: "antigravity", model: "gemini-4-hydrogen", options: {thought_level: "high"}}`; read back `model` `gemini-4-hydrogen`, `executedModel` `gemini-4-hydrogen-high`
- [x] Real Fable start under Claude Code at `c607c3f` (carried from `d09f50a`, itself from `b76c21b`: the restack on CR-588 moved one test hunk, the byte figures of `test_help_topics.py`, and no code): the retro critic started from a session loading this branch's plugin; its transcript shows `claude-fable-5-2`
- [x] Review: approved at `6f99a2b` (the reviewed working tree, committed unchanged); restack move `d09f50a..c607c3f` approved by the inspector at `c607c3f`
- [ ] Verified at the pushed head
- [ ] CI green at the pushed head

## Internal references

CR-584 model-lists-per-role

</details>

