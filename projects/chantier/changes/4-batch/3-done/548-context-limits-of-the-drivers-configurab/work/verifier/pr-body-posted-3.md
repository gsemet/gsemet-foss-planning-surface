## Summary

Drivers (the agents that carry one change from its first commit to a merged pull request) used to hand their work back at two fixed context sizes, 115,000 tokens for the closing hand-off and 130,000 for a `blocked context` hand-back. No setting changed either figure, and both sat below the window the plugin's agents compact at, so a Driver gave up work that its host would have compacted and carried on.

This change replaces both figures with two settings, set where every other limit is set:

- `context.autocompact` (300,000 by default): the window at which the host compacts a Driver.
- `context.maximum` (400,000 by default): a safety net for a missing or badly configured autocompact. A Driver past it ends itself with a `blocked context` hand-back.

The cards name no figure any more. A Driver works through its change in one session, compacted by its host, and re-reads its brief after a compaction.

## Deliverables

What a Driver and the user get, one flow:

```mermaid
flowchart LR
  Y[chantier.yaml / board Limits tab] -->|context.autocompact, context.maximum| P[playbook --context]
  Y --> T[take: records context_limits]
  T --> L[context: line of round, note, phase release, lease O-k renew, stack]
  L -->|tokens past maximum| M["...; maximum reached"]
  M --> H[Driver notes, then hands back blocked context]
  P --> W[warnings W1, W2, W3: never blocking]
```

The `context:` line before and after (a Driver's `note`):

| | Line |
|---|---|
| before | `context: 118000 tokens (agent <id>)` |
| after | `context: 118000 tokens (agent <id>); autocompact 300000 (Claude Code compacts), maximum 400000` |
| past the maximum | `context: 412000 tokens (agent <id>); autocompact 300000 (Claude Code compacts), maximum 400000; maximum reached` |

`playbook --context` at the shipped values:

```text
context.autocompact 300000 from config/chantier.defaults.yml
context.maximum 400000 from config/chantier.defaults.yml
On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
compaction: Claude Code: the Driver agent files (autoCompactWindow); Copilot: not set by chantier; T3 Code: not set by chantier
driver windows (Claude Code agent files): cr-driver 300000, stack-driver 300000, release-driver 300000, qa-driver 300000
applies from each Driver's next take
measured by: round, note, phase release, lease O-k renew, stack
```

With the repository's `chantier.yaml` setting `context.maximum: 200000` (its layer shows, and W1 follows):

```text
context.autocompact 300000 from config/chantier.defaults.yml
context.maximum 200000 from chantier.yaml [repository]
...
context warning: autocompact 300000 is at or above maximum 200000: the maximum would end a Driver before its host compacts it
```

The board's Limits tab with the two new rows and a W1 warning, at `cab4527`:

![Limits tab at cab4527](https://github.com/user-attachments/assets/1f6a7fbf-3917-40b9-85e0-2e2adc5cc3e4)

Choices that shape the change:

- The two settings are separate keys in the `context:` block of the shipped defaults and of `chantier.yaml`, editable on the board's Limits tab, listed by `playbook --context` (value and source file) and summarised by one `context:` line of plain `playbook` and `playbook --batch`.
- A setting that looks wrong is warned about, never blocked: W1 (autocompact at or above the maximum), W2 (on Claude Code, the value does not reach the plugin's Driver agent files), W3 (on Claude Code, autocompact outside 100,000 to 1,000,000). They show in `playbook`, `open`, the board and a save's reply.
- A setting applies from each Driver's next `take`: `take` records the limits on the change, `take stack` on the batch, `agents set O-k` on the QA order; the `context:` line prints the recorded values.
- The line is printed less often: `round`, `note`, `phase release`, `lease O-k renew` (the QA Driver's wake) and `stack`; every other `phase` prints `ok` only.
- On Claude Code the autocompact value acts only through the user's own Driver agent's file; the plugin's four Driver agent files carry the shipped 300,000, and a test keeps them equal to the shipped setting. The text says so wherever the field appears.
- The QA Driver now ends past the maximum with `qa blocked context <folder>: <where it stopped>`, which the Foreman reads as a relaunch of the QA order.

## Blast radius

Grade: **2**. The change touches shared code (the settings reader, the `context:` line, the board's configuration view) and the cards every Driver reads. A new key is read from the shipped defaults, so a defaults file without `context.*` is refused as incomplete. Rolling back is a revert; recorded `context_limits` entries on a batch are ignored by older code.

## Autonomous decisions

- The line-measuring code moved into a new module, `commands/context_size.py`, because `commands/driver.py` was at the repository's 400-line cap; `driver.py` re-exports `context_line`, so `commands/delivery.py` is untouched.
- The `does not compact` branch is a constant for hosts that measure the context but cannot compact (`NO_COMPACT`, empty today): the host reference data has no capability flag for it.
- The QA Driver card's size ceiling (`BRIEF_BYTES["qa-driver"]`) rises from 3,300 to 3,500 bytes, 200 of the 300 the project's owner allowed, for the one clause that tells the QA Driver how to end past the maximum.
- Ten agent files (not nine, as the specification said) keep the 200,000 window; only the four Driver agent files move to 300,000.
- The test that the board's `limits` view holds a given set of keys is written here for four keys, because the two-key test it replaces is not at this change's base.

## Known gaps

- **UNVERIFIED:** that the Drivers' model and host accept a 300,000 or 400,000 window. Both defaults may be above the model's window (measured compaction near 165k to 170k even with a 300,000 setting), so the maximum may never be reached: a Driver ends at the maximum or at the window, whichever comes first. Trial to close it: a Driver past 200k on Claude Code, its compaction point read from its session file.
- **UNVERIFIED:** that a compacted Driver notices its compaction and reads its brief again.
- The autocompact setting moves no compaction for the plugin's Drivers on Claude Code; it acts through the user's own Driver agent's file (the text and warning W2 say so).
- **UNVERIFIED:** Copilot's and T3 Code's own compaction; chantier sets no window there and their `context:` line stays `not measured`.

<details>
<summary>Details</summary>

## Changes

- Settings: `config/chantier.defaults.yml` (`context:` block); `playbook/limits_check.py`, `limits.py`, `config.py` (whole numbers of 1 or more, layered like every other key); new `playbook/context.py` (the limit sentence, the agent windows, the warnings).
- Recording and line: `commands/driver.py` (`take`, `take stack`), `commands/agents.py` (`agents set O-k`), new `commands/context_size.py` (`context_line`), `commands/driver_notes.py` (`phase` prints the line for `release` only), `commands/leases.py` (`lease O-k renew`).
- List and warnings: `playbook --context` (`commands/rules.py`, `declare/rules.py`), `context:` summary line in `playbook/lines.py`, warnings after `open`'s `next:` line (`commands/opening.py`).
- Board: `clients/web/js/views/config-limits.js`, the English and French board and help texts, `board/config_api.py`, `hub/schemas.py`, `playbook/edit.py`, `edit_text.py`, `edit_views.py`.
- Agents and cards: the four Driver agent files (`autoCompactWindow: 300000`); the Driver, release, stack and QA cards, `routing.md`, the closing, lost-context, host-compact, config, ask-lines and watcher-events topics, `topics.json`, `configure.md`: no figure left.
- Docs, evals, scenario: `AGENTS.md`, `CONTRIBUTING.md`, `docs/agents-and-models.md`, `docs/web-board.md`, `docs/server-api.md`, `docs/tutorial-claude-code.md`, `docs/proofs/claude-code.md`, `evals/kit/audit.py` (the window read per agent file), `scenario/run_scenario.py` and `scenario/README.md` (new `context_limits` case).

## Human decisions

The last five bullets were ruled on the owner's behalf and stay open at review.

- Two separate settings, autocompact and maximum; the maximum is for a missing or badly configured autocompact.
- Defaults 300,000 and 400,000.
- Both are set in `chantier.yaml` and on the board's Limits tab.
- A setting that looks wrong is warned about, never blocked.
- One command lists the context limits only, with value and source.
- The closing hand-off at a fixed size goes; the Driver carries out its closing in the same session.
- Past the maximum, the Driver ends itself; the steering session stops nothing.
- The release and QA Drivers use the same settings.
- A changed setting applies from the Driver's next take.
- The autocompact setting ships with its limit stated: on Claude Code it acts only through the user's own Driver agent's file.

## Impacts

- Users: two new rows on the board's Limits tab, a `context:` line in `playbook`, and warnings in `open`; Drivers no longer hand back work at 115,000 or 130,000 tokens.
- Developers: the `context:` line is printed less often (a third fewer lines in a batch); the scenario's `phase` expectations changed.
- The visual change is the Limits tab's two rows and its warning; the screenshot in Deliverables shows them.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_context_limits.py`, `test_context_line.py`, `test_limits.py`, `test_playbook_config.py`, `test_playbook_layers.py`, `test_board_config.py`, `test_cli_runs.py`, `test_event_audience.py`, `test_brief_bytes.py`
- [x] Local gates at `cab4527`: `just check` pass (3395 passed), `just scenario` pass (Windows, local); `just eval-dry-run` pass at `0cfc396` (carried to `cab4527`: the pipeline's `just eval-dry-run (ubuntu-latest)` is green at `cab4527`)
- [x] Evidence: after at `cab4527` (`playbook --context` output, the Limits tab screenshot); before is the base's `context:` line and its absent settings
- [x] Review: approved at `cab4527` (after two restacks with conflicts; the first pass at `d67855b` carried over the clean part)
- [x] Verified at `cab4527`
- [x] CI green at `cab4527`: all five checks pass (`just check` on macOS, Ubuntu and Windows, `just eval-dry-run`, `just scenario` on Ubuntu)

## Internal references

CR-548 context-limits-of-the-drivers-configurable.

</details>

