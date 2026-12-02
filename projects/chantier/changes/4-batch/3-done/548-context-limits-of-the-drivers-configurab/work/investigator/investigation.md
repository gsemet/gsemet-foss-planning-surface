# CR-548 investigation

Worktree `C:/Users/gaeta/Projets/chantier.worktrees/batch-33-CR-548`, head `d67855b8` (CR-547's tip). All
paths below are relative to the worktree; `cli/` = `skills/chantier/scripts/cli/`, `src/` =
`cli/src/chantier/`, `refs/` = `skills/chantier/references/`. Line numbers are at `d67855b8`.

## 0. Read this first: the base does not hold half the stack

The spec (and the brief's gate line) treat CR-548 as the top of one stack. At this worktree's base
it is not: batch-33's stack is a tree, and `git merge-base --is-ancestor` gives:

- In the base: CR-518, 519, 529, 532, 534, 536, 538, 540, 543, 547.
- **Not** in the base (each forks from an older commit): CR-520, 521, 533, 535 (fork at
  `a11c696f`, CR-534), CR-537, 546 (fork at `fd348eb2`), CR-539 (fork at `fd6529ab`, CR-538),
  CR-542, 544, 545 (fork at `55f9b451`, CR-540). CR-541 has no branch commits yet.

What that changes for this CR:

- **CR-539's "limits holds exactly two keys" test does not exist here.** It is on CR-539's branch
  only, in a new file `cli/tests/test_board_config_fallback.py`
  (`assert set(view["limits"]) == {"specifying.parallel", "batch.slots"}`). CR-539 also edits
  `config_api.py`, `schemas.py`, `edit.py`, `edit_text.py`, `en-board.js`/`fr-board.js`, `config.js`,
  `AGENTS.md`, `docs/server-api.md` and `docs/web-board.md`: all files that section 5 of this CR edits.
- **CR-520 and CR-521 lower `BRIEF_BYTES`** for the Drivers to 8,200 / 7,600 / 7,400 / 3,300
  (cr / release / stack / qa), and both edit `cr-driver.md` line 6 (`$CHANTIER host write-guard`).
  The figures measured below are the ones at *this* base. After a restack onto CR-520/521 they must
  be measured again.
- CR-535 edits `hub/schemas.py`, `scenario/run_scenario.py`, `AGENTS.md`, `CONTRIBUTING.md` and
  `docs/web-board.md`. CR-533 edits `refs/topics/watcher-events.md` and `topics.json`. CR-544 edits
  `run_scenario.py`. CR-546 edits `docs/web-board.md`.

The Driver works on this base, by meaning, and the conflicts with those CRs come at the restack.
Or the Foreman restacks CR-548 on all of its `order after` CRs first (529, 532, 533, 534, 535, 541,
547; Answer 14). Choosing between them is the steering session's call, not the user's. If the
test from CR-539 is not in the tree, the Driver writes the four-key assertion in
`test_board_config.py` itself and says so in the PR.

## 1. Files and entry points, by spec section

### S1. Settings (spec section 1)

- `config/chantier.defaults.yml` lines 141-145: `specifying:` / `batch:` blocks. Add the S1
  `context:` block after `batch:` (before `events:` at line 147).
- `src/playbook/limits_check.py`
  - line 12 `LIMIT_KEYS = ("specifying.parallel", "batch.slots")`: add `"context.autocompact"`,
    `"context.maximum"`.
  - `_limit()` (lines 15-37) takes **one** sub-key per top key. `context` has two, so `_limit`
    needs a tuple of sub-keys, or `context_key` needs its own loop. The message shape to keep is
    `'{key}: "{sub}" is a whole number, {least} or more, found "{found}"'` and
    `'{key}: unknown key "{name}": one of {subs}'`.
  - `missing_limits()` (lines 50-58) loops over `LIMIT_KEYS` with `key, sub = dotted.split(".")`. It
    works unchanged for the new keys, so shipped defaults without `context.*` become a problem.
  - Module docstring line 1: "the two limits".
- `src/playbook/limits.py`: `limits_from()` line 112 is driven by `LIMIT_KEYS`, so it gets the keys
  with no other change. Docstrings at lines 1-3 say "two limits".
- `src/playbook/config.py`
  - `_KEYED` lines 308-316: add `"context": context_key`. The import is at line 16.
  - The unknown-key text at lines 85-88 lists `"hosts", "prices", "board", "ci", "long_gate",
    "specifying", "batch" and "events"`: add `"context"`.
- `src/plugin_files.py` line 323 `read_limits()`: its docstring says "two limits". The code needs
  no change.

### S2. Agent windows

- `agents/cr-driver.md`, `stack-driver.md`, `release-driver.md`, `qa-driver.md`, frontmatter line 5:
  `autoCompactWindow: 200000` becomes `300000`.
- Ten other agent files keep 200000: coder, conflict-resolver, debugger, demo-explorer,
  inspector, investigator, retro-critic, spec-critic, spec-writer, verifier. The spec says
  "nine"; it is ten. `board-griller.md` has no window.
- The Copilot agents (`com.github.copilot/agents/`) carry no window, so they need no edit. Only
  the frontmatter changes, so the body-identity rule holds. `scripts/roles_check.py` (`just roles`)
  does not check `autoCompactWindow`.
- To read a window: `src/role_wrappers.py:14` `agent_file(host, role)` returns the plugin's file.
  Parse its frontmatter as `plugin_files.plugin_role_descriptions` does (`FRONTMATTER` + ruamel).
- New test beside `cli/tests/test_playbook_layers.py:48`
  (`test_the_shipped_defaults_give_each_role_the_model_its_agent_file_declares`). The same test,
  at lines 53-58, asserts `set(tree.value) == {"hosts","specifying","batch","events"}`: add
  `"context"`.

### S3/S4/S5/S6. Measuring and recording (spec section 2)

- `src/commands/driver.py`
  - `context_line(repo, d, agent)` lines 246-263. Today it returns
    `context: not measured (no agent recorded)`, `... (Copilot|T3 Code gives no per-agent record)`,
    `... (no steering transcript recorded)`, `... (no transcript found for agent X)`, or
    `context: <n> tokens (agent X)`.
  - The signature stays. It must find the recorded limits from `agent` alone:
    - the CR whose `c.agent == agent` (`context_limits` on the CrEntry);
    - else `d.stack_agent == agent` (on the batch record);
    - else a QA order with `o.agent == agent` (on the OrderRecord).
  - The role decides the window: CR kind `release` gives `release-driver`, the stack gives
    `stack-driver`, a QA order gives `qa-driver`, any other CR gives `cr-driver`.
  - Whether the role runs the plugin's agent is read from `d.playbook` (the frozen team; see
    `team_lines`).
  - All `Record`s are `extra="allow"` (`src/core/record_base.py:13`), so no schema change is
    needed.
  - `take()` lines 170-213, `_record_take()` lines 143-167: record `c.context_limits =
    {autocompact, maximum, layer}` (from `plugin_files.read_limits(repo)`). Do not refuse a take
    when the limits are unreadable.
  - `_take_stack()` lines 94-118: the same on `b.record`.
  - `round_()` line 242 calls `context_line`, unchanged.
- `src/commands/driver_notes.py`: `note` line 42 is unchanged. `phase` lines 46-71: return
  `["ok", context]` only when `args.phase == "release"`, else `["ok"]`.
- `src/commands/leases.py` `_renew()` lines 90-97 returns one `str`, wrapped at line 86 as
  `[_renew(...)]`. For `leases.is_order(unit)` with an order whose `agent` is set, append
  `context_line(repo, b.record, o.agent)`. A CR's or the stack's unit prints nothing new.
- `src/commands/agents.py` lines 32-39 (the `O-` branch): record `o.context_limits` when an agent
  is set.
- `src/commands/delivery.py:297` (`stack`) is not edited, as the spec says.
- Callers of `context_line`: `delivery.py:297`, `driver.py:242`, `driver_notes.py:42,70`. Nothing
  else.

### S7. Cards and topics (spec section 3)

The current text is in the files. Every line number was checked at `d67855b8`.

| File:line | Now | Change |
|---|---|---|
| `refs/cr-driver.md:14` (138 B) | `At 115,000 tokens ... hand off with context: closing: (help closing)` | merged with :15 into one bullet (spec S7) |
| `refs/cr-driver.md:15` (325 B) | `At 130,000 tokens or more on that line (round and note print it): note ... handback <cr> blocked context: ... Never say context: otherwise, but for the closing hand-off and a hand-back the host asks for (help handback-other). context: not measured: go on.` | the one bullet: compaction plus a re-read of the brief; `; maximum reached`; `does not compact` at a safe point; keep "Never say `context:` otherwise ..." (drop "the closing hand-off and") and "`context: not measured`: go on" |
| `refs/cr-driver.md:33` | `closing` (the pushed-head `VERIFIED`, a context near 115,000 tokens) | drop the figure (-32 B) |
| `refs/release-driver.md:13` (348 B) | `At 130,000 tokens or more on the last context: line (phase and note print it): ...` | only that clause becomes `When the last context: line ends ; maximum reached (phase and note print it)` (+2 B) |
| `refs/stack-driver.md:13` (252 B) | `At 130,000 tokens or more on the context: line of $CHANTIER stack, send ...` | `When the context: line of $CHANTIER stack ends ; maximum reached, send ...` |
| `refs/qa-driver.md:19` | `Your end: remove your worktree, stop your background tasks ..., then reply with [qa→foreman] qa done <folder> <n> findings.` | one clause: when `lease O-k renew`'s `context:` line ends `; maximum reached`, the same end but `[qa→foreman] qa blocked context <folder>: <where you stopped, what is next>` |
| `refs/routing.md:17` | `\| QA driver → Foreman \| qa done <folder> <n> findings \|` | add `qa blocked context <folder>: <where it stopped>` |
| `refs/topics/ask-lines.md:17-18` | `On a QA's qa done: order done and the ask ...` | add: on `qa blocked context`, relaunch the QA order (`agents set O-k <id>` anew, new lease) |
| `refs/topics/closing.md:3` | `Below 115,000 tokens on the last context: line you read, carry it out yourself, ...` | `Carry it out yourself, ...` |
| `refs/topics/closing.md:11` | `At 115,000 tokens or more, or context: not measured, hand off: ... This hand-off needs no context: line at 130,000. During the closing, at 130,000 or when the host asks: ...` | `Past the maximum (; maximum reached), or when the host asks: blocked context: closing: <last step done>; next: <what is left>`. The `not measured` hand-off goes |
| `refs/topics/lost-context.md:3` | `(the context reached the threshold, or the host asked ...)` | `after a compaction or a blocked context relaunch` wording, no figure |
| `refs/topics/lost-context.md:5` | `(its pushed-head VERIFIED at 115,000 tokens or more, or the context rule during the closing)` | no figure |
| `refs/topics.json:314` | `"trigger": "the pushed-head VERIFIED, a context near 115,000 tokens"` | no figure (it is line 314, not the spec's 334) |
| `refs/topics/host-compact.md:27-29` | `(the plugin's agents carry 200000)` | `the plugin's Drivers carry the shipped context.autocompact; the other agents 200000` |
| `refs/topics/config.md:3` | the Keys list ends with `... hosts.<host>.fallback ...` | add `context.autocompact` (300,000), `context.maximum` (400,000), with the S2 sentence |
| `refs/topics/watcher-events.md:7` | `A specifying.parallel or role-key line: one line of a few words, no tool call, no action.` | add the context keys to that sentence |
| `refs/configure.md:15` | `3. Context size. Ask only when playbook names a context setting ... None today: say so in one line and go on.` | the question wakes (`playbook` now prints `context:`); one clause: state the S2 limit sentence with it, and drop "None today" |
| `refs/topics/handback-other.md:4` | unchanged (spec) | - |

`refs/topics/watcher-pull.md:4` says "two-key `config@1` lines". It reads as the two limits. Leave
it, or word it "limit `config@1` lines". This is optional and not in the spec.

### BRIEF_BYTES (`cli/tests/test_brief_bytes.py:22-41`)

These were measured here with `just`'s pytest (`-k driver -s`, all 4 pass):

| Role | Figure | Brief now | Margin | Card bytes |
|---|---:|---:|---:|---:|
| cr-driver | 11,200 | 11,194 | 6 | 5,179 |
| release-driver | 10,600 | 10,595 | 5 | 4,880 |
| stack-driver | 10,500 | 10,409 | 91 | 5,022 |
| qa-driver | 6,400 | 6,324 | 76 | 1,856 |

The figure for qa-driver is 6,400 at this base (CR-538 raised it), not the spec's 6,300.

- cr-driver: the two bullets take 464 B with the newline. The new bullet must fit in about
  464 + 6 + 32 B (line 33's figure removed).
- release-driver: +2 B against a 5 B margin.
- qa: a clause of about 190 B against a 76 B margin. Answer 14 allows raising qa-driver by at most
  300 B, and the PR says so. Raise it to 6,600 at most at this base, or the matching figure after
  CR-520.

### S8/S9. The list and the warnings (spec section 4)

- `src/declare/rules.py:26-40`: the `playbook` command. Add `--context` (store_true).
- `src/commands/rules.py`
  - `playbook()` lines 96-131. `--context` takes an early branch that prints the S8 list and
    exits 0.
  - `_live_lines()` lines 71-93: the `limits:` line is at 81-86 and `events:` at 87-92. The new
    `context: autocompact <a>, maximum <m>` line goes after `limits:`, then the S2 sentence on
    claude, then W1-W3.
  - **That breaks `cli/tests/test_event_audience.py:277`**, which asserts that `events:` comes
    right after `limits:`. Update that test.
- `src/playbook/lines.py`
  - `limits_line` lines 293-305 and `_limit_text` lines 286-290 show the formatting to copy.
  - Add `context_line_summary`, or a similar name. Do not name it `context_line`, which is
    driver.py's.
- New `src/playbook/context.py`, suggested; it is the one home for:
  - the S2 sentence constant;
  - `agent_window(host, role)`, which reads the plugin's agent files;
  - `context_warnings(limits, host, agents_by_role)` for W1-W3.
  - It is used by rules.py, opening.py, driver.py (the window) and the board.
- `src/commands/opening.py`: `open_batch()` lines 274-317 has two `next:` exits: `_empty_lines`
  at 243-253 (no CR) and lines 305-309. Add the warnings after `next:` in both. `open` already
  reads the limits at line 276 (`_read_configuration`).
- `cli/tests/test_playbook_escalation.py:134` asserts `out[-2] == "escalate: ..."`, counted from
  the end. That is safe if the new lines stay before the escalate and fallback lines.

### Board (spec section 5; read `src/clients/web/DESIGN.md` first)

- `src/clients/web/js/views/config-limits.js:10-13` `LIMITS`: add the two rows with `min: 1`. It
  also needs to show `view.context_warnings`. The header comment says "the two numbers".
- `src/clients/web/js/i18n/en-board.js:60-69` and `fr-board.js:59-68`: add `config.limits.autocompact`
  `/.text` and `.maximum` `/.text`. `en-help.js:58` and `fr-help.js:61` say "Two limits ... Limits
  tab"; word them for four.
- `src/playbook/edit_views.py:57-75` `limits_view()` is driven by `limits_from`, so it gets the keys
  for free.
- `src/playbook/edit.py`
  - `_view()` (around line 251, `"limits": ...`): add `"context_warnings"`.
  - `_flat` line 220 and `_one` line 295 work through `LIMIT_KEYS`.
  - `_limit_one` lines 281-285 type-checks only; the minimum comes from `limits_check`, through
    the layer check.
  - Docstrings at lines 6 and 359 say "two limits".
- `src/playbook/edit_text.py:2,24`: docstrings only. `_path` splits the dotted key, so
  `context.autocompact` works.
- `src/board/config_api.py`
  - `_limit_line()` lines 59-66: today any non-parallel key falls through to the slots text. Add a
    context branch: `<key> <move>: applies from each Driver's next take`.
  - The reply's `lines` are at line 146. Add the warnings to the reply body.
  - Docstring line 2.
- `src/hub/schemas.py`
  - line 51: `LIMITS = ("batch.slots", "specifying.parallel")`.
  - `config_text()` lines 144-160: a context key must say `...; applies from each Driver's next
    take; for the Chief of Staff: tell the user, act on nothing`. Today a key in `LIMITS` that is
    not slots returns the bare head.
  - `Config1` (lines 74-78) is unchanged, so `board/api/protocol.json` does not move.
- Tests: `cli/tests/test_board_config.py:125,143` (the limit cases) and `cli/tests/test_limits.py`
  (lines 22-26 `SECTION`, `_lacking` lines 109-122). `_lacking` removes exactly two lines, so it
  cannot drop one key of a two-key block; keep it to `batch.slots` / `specifying.parallel`.

### Docs, evals, scenario (spec section 6)

- `AGENTS.md:86` and `:104` say "the two limits". The spec says lines 84, 85 and 102. Line 86
  needs the key list too. `CONTRIBUTING.md:124` says the same.
- `docs/server-api.md:120` (`config.get`, "the two limits"): also add `context_warnings`.
- `docs/web-board.md:70` (`config@1` "when a save changes the effective `specifying.parallel` or
  `batch.slots`") and `:126` (the Limits tab paragraph).
- `docs/tutorial-claude-code.md:239-246` (`The plugin's agents compact at 200,000 tokens`).
- `docs/proofs/claude-code.md:300-335` (`## compact`; the measures are at 320-326 and the unproved
  window at 329-333).
- `docs/agents-and-models.md`: it has no context section. Add one with the two settings, the host
  matrix, the S2 limit and the known gaps.
- `evals/kit/audit.py:91` `WINDOW = 200_000`, used at :620-622 (J17,
  `if a.type.startswith("chantier:")`). Replace it with the window read per agent file:
  `ROOT / "agents" / f"{a.type.removeprefix('chantier:')}.md"` (`ROOT` is at line 60). This owes
  `just eval-dry-run`.
- `scenario/run_scenario.py`
  - `:1348-1351`: `phase CR-101 inspector` asserts `out[1].startswith("context: ")`. It becomes
    `out == ["ok"]`. Add a `phase <release cr> release` check somewhere a release CR exists.
  - `:7000-7005` and `:7021`: the exact `note` lines. They take the S4 form; the
    `context: not measured` prefix must survive.
  - `:7202-7210`: the check needs `"115,000 tokens" in flat_driver`. Invert it to "no figure" and
    keep the `closing:` step-note clauses.
  - `:8286-8289` and `:9050-9059` (`stack`'s last line `startswith("context:")` /
    `"context: not measured"`) must stay true with the new line.
  - The new step (W1 with `open` not blocked, a `note` past the maximum, `lease O-k renew`) may
    need a bullet in `scenario/README.md`'s Coverage list (`cli/tests/test_scenario_coverage.py`).
- `cli/tests/test_cli_runs.py:119`:
  `assert out == ["ok", "context: not measured (no agent recorded)"]` takes the S4 form.

### Search for the old values (the risk rule)

`git grep -nE "115[,_]?000|130[,_]?000"` on skills/, scenario/, docs/ and evals/ (without
release-notes and results), config, agents and AGENTS.md returns exactly:

- cr-driver.md 14, 15, 33;
- release-driver.md 13;
- stack-driver.md 13;
- topics.json 314;
- closing.md 3, 11;
- lost-context.md 5;
- run_scenario.py 7202, 7204.

`200000` / `200_000` as the plugin window appears in agents/*.md, `audit.py:91`,
`host-compact.md:29` and `tutorial-claude-code.md:239`. `test_playbook_layers.py:271`
(`above: 200000`) is a price tier, not this value. No test asserts any window today.

## 2. Risks

- The base and the stack (section 0): restack conflicts on cards, `BRIEF_BYTES`, the board files,
  `schemas.py`, `run_scenario.py`, `AGENTS.md` and docs. CR-539's test is absent.
- `missing_limits` makes the shipped defaults without `context.*` an error. Every test that copies
  the defaults whole is fine. A third-party defaults copy would get "the shipped defaults lack
  ...". That is intended (S1).
- An invalid `context.*` value blocks `open` and `playbook`, like any invalid key. That is a
  check, not a warning (S9 warnings stay for valid but odd values).
- `context_line` has to tell the unit from the agent id alone. Two units with one agent id cannot
  happen today (`agents set` restarts the lease). Keep the lookup order CR, stack, QA.
- With `CHANTIER_PLUGIN_ROOT=""` (cli/tests/test_event_audience.py cases) there are no defaults
  and no agent files. The `context:` summary must print `not set`, as `_limit_text` does, and W2
  must stay silent.
- The `not measured` lines must keep the `context: not measured` prefix (scenario 9059).
- The QA card has no margin to spare (Answer 14: +300 B at most).

## 3. Smallest change

Exactly the spec's sections 1-6 above. No new command (the `--context` flag only) and no
schema-model change. `delivery.py` is not edited, and neither is `costs/sessions.py`.

## 4. Coder chunks (disjoint files, parallel)

Agree the shared API first, in one line given to each coder. `src/playbook/context.py` (owned by
A) exports:

- `LIMIT_SENTENCE`;
- `agent_window(host, role) -> int | None`;
- `context_warnings(limits, host, agents_by_role) -> list[str]`;
- `summary_line(limits, host) -> list[str]`.

A, B and D import it; B and D may stub it until A lands.

- **A. Settings, list, warnings.** It owns:
  - `config/chantier.defaults.yml`, `agents/{cr,stack,release,qa}-driver.md` (window);
  - `src/playbook/limits_check.py`, `limits.py`, `config.py`, new `context.py`, `lines.py`;
  - `src/commands/rules.py`, `src/declare/rules.py`, `src/commands/opening.py`,
    `src/plugin_files.py` (docstring);
  - the tests `test_limits.py`, `test_playbook_config.py`, `test_playbook_layers.py`,
    `test_event_audience.py`.
- **B. Measuring and recording.** It owns:
  - `src/commands/driver.py`, `driver_notes.py`, `leases.py`, `agents.py`;
  - `cli/tests/test_cli_runs.py`, a new unit test file (e.g. `cli/tests/test_context_line.py`);
  - `scenario/run_scenario.py`, `scenario/README.md`.
  - It takes the card strings from C (`; maximum reached`, `qa blocked context`) for scenario
    7202.
- **C. Cards and topics.** It owns:
  - `refs/cr-driver.md`, `release-driver.md`, `stack-driver.md`, `qa-driver.md`, `routing.md`;
  - `refs/topics/{ask-lines,closing,lost-context,host-compact,config,watcher-events}.md`,
    `refs/topics.json`, `refs/configure.md`;
  - `cli/tests/test_brief_bytes.py` (the qa figure and docstring).
- **D. Board, docs, evals.** It owns:
  - `src/clients/web/js/views/config-limits.js`, `i18n/{en,fr}-board.js`, `i18n/{en,fr}-help.js`;
  - `src/board/config_api.py`, `src/hub/schemas.py`, `src/playbook/edit.py`, `edit_text.py`,
    `edit_views.py`;
  - `cli/tests/test_board_config.py`;
  - `AGENTS.md`, `CONTRIBUTING.md`;
  - `docs/{agents-and-models,web-board,server-api,tutorial-claude-code}.md`,
    `docs/proofs/claude-code.md`;
  - `evals/kit/audit.py`.

## 5. Questions only the user can answer

None. Answer 14 settles both of the spec's open questions (the QA end line, and the QA figure at
+300 B at most). The base and order question in section 0 belongs to the steering session.

## 6. Evidence plan

Kind: CLI output, cards, a board view, an eval-kit change.

- Before and after:
  - `playbook --context` and plain `playbook` output: the shipped values, then a repository
    `chantier.yaml` override showing its layer and W1. Paste them in the PR body.
  - `note` and `phase` output before and after: `phase` prints `ok` only; `note` prints the S4
    line.
  - `lease O-k renew` on a QA order.
  - `open` with W1 shows the warning after `next:` and is not blocked.
  - The section-3 `git grep` output, empty after.
- Board: a screenshot of the Configuration page's Limits tab, with the two new rows and a W1
  warning, from a throwaway board on a test surface (no username or home folder in it). The pane
  is not touched, so no pane screenshot is owed.
- Technique:
  - unit tests (`just test`) and `just scenario` (the changed steps and the new one);
  - `just eval-dry-run` (src/ and evals/kit/ change);
  - `just check`;
  - `test_brief_bytes.py` with `-s` for the four Driver figures.
  - `just mod` is not owed (no hooks/ or types/ change).
- Cannot be shown: that Claude Code honours `autoCompactWindow: 300000` for a subagent, or that a
  compacted Driver re-reads its brief (S10, known gaps). The PR records the trial: a Driver past
  200k on Claude Code, its compaction point read from its session file.
