## Summary

Claude Code's `opus` and `sonnet` aliases now run Opus 5.6 and Sonnet 5.6, while chantier still shipped 5.5. A user had to set 5.6 by hand, and could not name it on the `claude` host or get its calls priced.

With no `chantier.yaml`, every role that ran Opus 5.5 or Sonnet 5.5 now runs 5.6 on Claude Code, T3 Code and Copilot.

## Deliverables

- Shipped defaults and agent files name the 5.6 models. Only the version changes: no role changes family, order, effort or escalation.
- The `claude` catalog accepts `claude-opus-5-6` and `claude-sonnet-5-6`.
- The calls of 5.6 agents are priced.
- The Copilot catalog is refreshed from GitHub's current tables.
- The model documentation and the two "How chantier works" diagrams say 5.6.

## Blast radius

The default model of every role changes, and a `claude` override naming 5.5 is now refused. A plain `git revert` restores the previous behaviour, but users who had switched their files to 5.6 would have to switch back.

Grade: 2

## Autonomous decisions

None of these is the user's answer; each is open to review here.

- 5.6 ships on the `claude`, `t3code` and `copilot` hosts, on Copilot only where GitHub's catalog holds it. Prices come from published figures only. No project's own override is touched.
- A `claude` override naming `claude-opus-5-5` or `claude-sonnet-5-5` is refused, with the known models listed: keeping both rows would make the short name `opus` ambiguous. It deserves a line in the release notes.
- No `preflight` warning for an old Claude Code: one sentence in the docs says 2.1.354 or later is needed.
- Copilot ships on the catalog alone.

## Known gaps

- **UNVERIFIED:** `claude-opus-5.6` and `claude-sonnet-5.6` were never started on a live Copilot. They are in GitHub's tables but not yet in its CLI reference.
- **UNVERIFIED:** 5.6 was not started on a live T3 Code.
- The release-note line about the refused 5.5 override is left to the release.
- No test writes a configured `claude-opus-5.6` for Copilot, nor an accepted `claude-opus-5-6` for T3 Code: those configured values are tested with 5.5, and 5.6 there through the shipped defaults.

<details>
<summary>Details</summary>

## Changes

- `config/chantier.defaults.yml`, `agents/*.md` and `com.github.copilot/agents/*.agent.md`: version only.
- `playbook/models.py`: the 5.6 rows replace the 5.5 rows of the `claude` catalog.
- `costs/transcripts.py`: prices for the two 5.6 models, [from the pricing page](https://platform.claude.com/docs/en/about-claude/pricing), read again 2026-12-23. The 5.5 prices stay for past calls.
- `playbook/copilot-models.json` and `playbook/copilot_tables/`: written by `just copilot-models`, never by hand.
- Host rows, docs, tests and the scenario's `playbook` checks follow.

Opus or Sonnet 5.5 stays where it records what ran (release notes, proofs, demo batch, eval results, "What a batch costs"), in the eval kit's frozen fixtures, in transcript and cost fixtures, in GitHub's own catalog, and in tests of a value that is still valid on T3 Code or Copilot.

`just copilot-models` on `github/docs` commit `19518d61cd9b66f1654e052253a17553a1b9b1f1`:

```
claude-opus-5.6 | Claude Opus 5.6 | GA | cli True | plans pro_plus,max,business,enterprise | in CLI reference False
claude-sonnet-5.6 | Claude Sonnet 5.6 | GA | cli True | plans pro,pro_plus,max,business,enterprise | in CLI reference False
```

As for 5.5, the refresh reports that `cli` differs between two of GitHub's tables for both.

- Added: `gemini-3.7-flash`, `gemini-4-neon`, `gemini-helium`, `gpt-5.4`, `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.3-astra`, `kimi-k3.1-pro`, `mai-code-2`, `mai-code-2-flash`.
- Removed: `claude-fable-5`, `claude-opus-4.8-(fast-mode)`, `claude-opus-5`, `gemini-4-argon`, `gpt-5.6-terra`, `grok-4.6`, `kimi-k3`, `mai-code-1.1-flash`.

A user's list naming a removed model is still accepted as written on Copilot.

## Impacts

- Roles run Opus 5.6 or Sonnet 5.6 by default; `opus` and `sonnet` in a user's file now mean 5.6.
- The shipped Claude models need Claude Code 2.1.354 or later.
- T3 Code and Copilot still accept 5.5 as written.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`:
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-660, "Ship Opus 5.6 and Sonnet 5.6 as the default Claude models".
