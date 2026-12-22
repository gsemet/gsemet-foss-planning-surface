# Ship Opus 5.6 and Sonnet 5.6 as the default Claude models

Move chantier's shipped Claude models from Opus 5.5 and Sonnet 5.5 to Opus 5.6 and Sonnet 5.6.

Owner's request (2026-12-22): "move the Opus 5.5 and Sonnet 5.5 models to the 5.6 models in all the configs".

Already done, locally: every project of the owner's planning surface overrides the `t3code` role lists and escalations with 5.6 in its `chantier.yaml`.

Still on 5.5 in chantier itself:

- `config/chantier.defaults.yml`: the `claude`, `copilot` and `t3code` hosts (on Copilot, only where GitHub's catalog holds 5.6);
- the agent files under `agents/` and the Copilot ones, kept equal to the defaults by a test;
- `playbook/models.py`: the Claude Code catalog does not know `claude-opus-5-6` or `claude-sonnet-5-6`, so a `claude` host override to them is refused;
- `costs/transcripts.py` `PRICE`: no 5.6 price, so the calls of 5.6 agents are counted but not priced. Use the published prices, never inferred ones;
- the documents and tests that name the 5.5 identifiers.

Once released, the per-project overrides can be removed.
