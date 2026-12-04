# Round 1, coder A: settings, list, warnings

Worktree `C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-548`, base `d67855b8`. Nothing is committed.

## Checklist

1. defaults.yml `context:` block (S1) with the two comments: done. There is one heading comment
   above the block, and the two S1 comments sit inside it.
2. limits_check: done. `LIMIT_KEYS` gains `context.autocompact` and `context.maximum`. `_limit(node,
   kline, bad, key, subs)` now takes a `{sub: least}` map, and the new `context_key` has autocompact
   and maximum at 1 or more. Messages: `context: "autocompact" is a whole number, 1 or more, found
   "0"`, `context: unknown key "window": one of autocompact, maximum`, and `"context" holds its
   keys: \`autocompact:\`, \`maximum:\``. The specifying/batch messages are unchanged.
3. limits.py and `missing_limits` read the two keys through `LIMIT_KEYS`: done (docstrings only).
   config.py `_KEYED` gains `"context": context_key`, and the unknown-key message lists `"context"`:
   done.
4. The four Driver agent files carry `autoCompactWindow: 300000`: done. The Copilot agents are
   unchanged. New test `test_the_driver_agent_files_carry_the_shipped_autocompact_and_the_others_200000`
   in `test_playbook_layers.py`. It asserts that the four Drivers equal the shipped
   `context.autocompact`, that the ten other agents carry 200000, that board-griller has none, and
   that `agent_window` agrees. The top-level key set now has `"context"`.
5. NEW `playbook/context.py`: done. Its API is below.
6. `playbook --context`, the plain/`--batch` summary line, and `open`'s warnings: done.

## API of `chantier.playbook.context` (for B and D)

- `limits` is the dict that `plugin_files.read_limits(repo)[0]` or `limits.limits_from(...)` returns,
  with entries `{value, layer, src, layers}`. Only `value` is needed by the warnings.
- `resolved` is the playbook from `plugin_files.read_playbook(repo, host)[0]`, or a batch record's
  `d.playbook`. Use None for "the plugin's agents".

| Name | Signature | What |
|---|---|---|
| `LIMIT_SENTENCE` | str | The fixed S2 sentence |
| `DRIVER_ROLES` | tuple | `cr-driver, stack-driver, release-driver, qa-driver` |
| `agent_window` | `(role: str) -> int \| None` | The `autoCompactWindow` from the plugin's Claude Code agent file of `role` (through `role_wrappers.agent_file("claude", role)`). None when there is no file, no key, or no plugin root (`CHANTIER_PLUGIN_ROOT=""`) |
| `role_agents` | `(resolved, host) -> dict[str, str \| None]` | For each Driver role, the agent that runs instead of the plugin's own: the user's agent, or `(generic)` for a generic start. None means the plugin's agent; `chantier:<role>` counts as the plugin's |
| `context_warnings` | `(limits, host, resolved=None) -> list[str]` | W1 on any host. On `host == "claude"` only: W2 and W3. Each line starts `context warning: ` |
| `summary_lines` | `(limits, host) -> list[str]` | `context: autocompact <a>, maximum <m>`, then `LIMIT_SENTENCE` on claude |
| `list_lines` | `(limits, host, resolved=None) -> list[str]` | The whole `playbook --context` output |

How the three warnings behave:

- W1: autocompact >= maximum.
- W2: one line per distinct plugin window. It lists the Driver roles that run the plugin's agent
  when their window differs from autocompact. It is silent for a role with its own agent and with
  no plugin root.
- W3: autocompact outside 100000 to 1000000.
- A warning that needs an unset value stays silent.

For D, the board: call `context_warnings(limits_view_like_dict, "claude", resolved)`. The values
are the `value` fields, and `resolved` is the claude playbook, or None. For B: `agent_window(role)`
gives the window `<w>` for a role that runs the plugin's agent; `role_agents(d.playbook, host)[role]
is None` tells you the role runs the plugin's agent.

The summary helper lives in `playbook/lines.py` as `context_summary_line(limits)`, next to
`limits_line`, and uses the same `_limit_text`: `[layer]` for a non-default layer, `: not set` with
no value.

## Output

`playbook --context` with the shipped values (in this worktree):

```text
context.autocompact 300000 from config/chantier.defaults.yml
context.maximum 400000 from config/chantier.defaults.yml
On Claude Code this value acts only through your own Driver agent's file; the plugin's Drivers carry the shipped value.
compaction: Claude Code: the Driver agent files (autoCompactWindow); Copilot: not set by chantier; T3 Code: not set by chantier
driver windows (Claude Code agent files): cr-driver 300000, stack-driver 300000, release-driver 300000, qa-driver 300000
applies from each Driver's next take
measured by: round, note, phase release, lease O-k renew, stack
```

When a value comes from an override, the line reads `context.maximum 200000 from <file> [repository]`,
and W1 follows last. A role with the user's own agent shows `cr-driver mine (its own file)` in the
windows line. An invalid configuration gives the usual `playbook: the configuration ... is not
valid` refusal (EXIT_PRECONDITION), as plain `playbook` does.

Plain `playbook` and `playbook --batch` print, after `limits:`, the `context:` line, then the
sentence on claude, then the warnings, all before `events:`, the first lines, `escalate:` and
fallback. In a batch with unreadable limits they print `context: not readable: <problem>`. `open`
prints the warnings right after its `next:` line, in both exits (the empty batch and the batch with
CRs), and never blocks.

## Gates run (own files only, as the round asked)

- `uv run --no-sync pytest -q -n auto test_context_limits.py test_limits.py test_limits_cells.py test_playbook_layers.py test_event_audience.py test_playbook_config.py test_playbook_escalation.py test_open_empty_batch.py test_opening_and_restore.py test_board_config.py` (from `cli/tests`): 186 passed.
- `uvx ruff@0.17.5 format --check` and `check` on the touched src and test files: pass.
- `uv run --no-sync --group dev --with mypy==1.20.0 --with types-psutil mypy`: no issues, 570 files.
- `just check`: not run (the tree is mid-edit, as the round said).

## Tests

- `test_limits.py`: five context cases in the check parametrize (accept, a reset, 0, `4e5`, an
  unknown sub-key, a scalar block). The test is renamed `test_the_limits_are_checked_like_long_gate`.
- `test_playbook_config.py`: the unknown top-level key message now lists `"context"`.
- `test_playbook_layers.py`: the agent-window test, and `"context"` in the key set.
- `test_event_audience.py`: `context:` now sits right after `limits:`, and `events:` comes after
  it.
- NEW `test_context_limits.py`, three tests:
  - W1 to W3, nine cases, among them W2 silent for the user's own agents and with no plugin;
  - `playbook --context` with the shipped values and with an override, the plain summary with its
    W1, and `open` warning after `next:` with exit 0;
  - with no plugin, `not set` and no warning.

## Open points and hand-over

- I left the `_lacking` matrix in `test_limits.py` on specifying/batch. It removes two lines, so it
  cannot drop a key of the commented `context:` block. `missing_limits` covers the context keys
  through `LIMIT_KEYS`.
- The W1/W2/W3 texts are my wording. D quotes them in the board as they are, so changing a text
  here needs no other edit.
