# Verification of CR-541, second judgment (after the restack move c04d068..2cbe911)

Head: 2cbe9113c8c74bf7189765c07e03c8026461e88a

`git rev-parse HEAD` in the worktree: `2cbe9113c8c74bf7189765c07e03c8026461e88a`; `git status --short`: clean. `gh pr view 526 --json headRefOid`: the same SHA, draft, base `chantier/batch-33/cr-547-...`. The long gate is waived (O-11, stack): none run.

## The move

`git range-diff c04d068~1 c04d068 33365024 2cbe9113`: the 24 base commits are `=` (unchanged); the CR's one commit became `2cbe9113`. A diff of the two patches' changed lines (`grep -E '^[+-][^+-]'` of `git show c04d068` against `git show 2cbe911`) shows what the move changed, all in the text about T3 Code's cost and the Configuration page, which the new base (CR-537 budget, the fallback block of the Configuration page) now makes different:

- `docs/costs.md`: no longer in the CR's diff (the base now carries its T3 Code text).
- README and `docs/planning-folder.md`: "On T3 Code the cost is not measured yet ... `cost` refuses ... `Spent: not measured on T3 Code yet`" became "a steering thread it cannot read shows `Spent: unknown: <cause>` instead and the record keeps the cause beside a null cost".
- `docs/use-cases.md`: the same sentence, plus the "Set the models" block.
- `docs/web-board.md`: the sentence "The page does not show or edit a host's `fallback` list yet" is gone, and the Fallback models block is described by the base.

I re-judged every claim below at 2cbe911 with the merged hunks in mind.

## Claims at 2cbe911

### (a) The README overview names the hosts docs/hosts.md names - HOLDS (2cbe911)
README lines 5-6: "on Claude Code, GitHub Copilot or T3 Code ([supported hosts](docs/hosts.md))". `docs/hosts.md` lines 9-11 (table): Claude Desktop, Copilot SDK host, T3 Code; line 21: "Claude Code ... Copilot agent session and in a T3 Code thread". `git diff 33365024 HEAD -- docs/hosts.md` is empty (page untouched). The overview is README lines 5-15, ten lines, before the first heading.

### (b) The four ways each exist - HOLDS (2cbe911)
`uv run --no-sync python -I` on `chantier.cli._parser()` of the worktree's package (`...batch-33-CR-541\skills\chantier\scripts\cli\src\chantier\__init__.py`): `{'serve': True, 'webui': True, 'live': True, 'status': True, 'configure': False, 'cost': True, 'close': True}` (`configure` is a skill, not a CLI command: `ls skills` = chantier, chief-of-staff, configure, griller, status). `hooks/register.tsx:26: const COMMAND = 'chantier-board'` (the pane opens on `/chantier-board` only). `skills/status/SKILL.md` exists. `docs/boards.md:12`: "Nothing of it on Copilot, and the pane is not shown in a Remote Control view" (the README's two caveats).

### (c) The board writes only in the backlog and the configuration, reads the forge read-only - HOLDS (2cbe911)
README "Seeing it from outside": "reads the planning folder and reads the forge, read-only, with your own `gh` or `glab`; it writes only in the backlog (...) and in the project's configuration. It never touches a batch and sends no agent a message". `grep -rnE "cli\.run|server\.stop" clients/web/js`: no output (the web client calls neither). `board/api/ops.py:44 READ_OPS` is the read-only key's allow-list. The write ops are those of `board/write_api.py` (the backlog) and `config.put`, unchanged by the move (`git diff 33365024 HEAD --stat -- . ':!README.md' ':!docs'` shows only `tests/test_doc_pages.py`: the CR touches no code). AGENTS.md at the head: the server "never edits a batch and never messages an agent", reads the forge "read-only ... with the user's own `gh` or `glab`".

### (d) The Notifications kinds are the four of docs/web-board.md and of inbox.js - HOLDS (2cbe911)
README: "Notifications: a question, an approval, a PR to merge, a blocked CR". `clients/web/js/model/inbox.js:8: export const KINDS = ['question', 'approval', 'merge', 'blocked'];`. `docs/web-board.md` Notifications section (line 34) names the same four.

### (e) Nothing of routing across projects, five report kinds, a ledger - HOLDS (2cbe911)
`grep -n -i -E "routing|five report|report kinds|ledger" README.md`: no output. `git diff 33365024 HEAD -- README.md docs | grep -i -E "^\+.*(routing|report kinds|ledger|five report)"`: no output.

### (f) The Grill sentence agrees with GRILL_BUTTON - HOLDS (2cbe911)
README line 97: "The board's Grill button is not shown in this version." `clients/web/js/panel/griller.js:40: export const GRILL_BUTTON = false;`. The old "grill an item with the board's Griller" sentence is not in the README (`git diff` removes the old "## The CR board" section).

### (g) The Configuration tabs in docs/web-board.md are the page's tabs - HOLDS (2cbe911)
`docs/web-board.md`: "The page has three tabs: **Models** (the default), **Timing** and **Limits**". `clients/web/js/views/config-timing.js:10: export const TABS = ['models', 'timing', 'limits'];`. The merged hunk: the page text says the Models tab covers "Claude Code, Copilot, T3 Code", T3 Code typed `<model>` or `<provider>/<model>`, and a "Fallback models" block under each host's table; code at the head: `playbook/models.py:42 OPEN_MODEL_HOSTS = frozenset({"t3code"})`, `clients/web/js/views/config-fallback.js` (the block: move up, move down, remove, add). So the sentence "does not show the fallback list yet" is rightly gone. Timing columns: `playbook/timing_check.py TIMING_COLUMNS`: claude `subagent, session`; copilot `claude, gpt`; t3code `subagent, session`, as the page says; T3 Code defaults `steering_wake: 15m`, `cache_ttl: 5m`, `ci_reruns: 1` (`config/chantier.defaults.yml:101-105`), as `docs/agents-and-models.md` says.

### (h) The T3 Code cost sentences the move changed are true of the code at the head - HOLDS (2cbe911)
- `commands/closing.py:235-238`: `except T3Unknown as e: ... summary = [f"Spent: unknown: {e.cause}", ...]; return [], summary, unread_receipt(chief, e.cause), e.cause` (the cause kept beside no cost); `commands/close_archive.py:53`: "why the cost cannot be read (T3 Code), kept as `cost_cause`". README, `docs/planning-folder.md:106` and `docs/use-cases.md:212` say exactly that and no longer say `cost` refuses or "not measured yet". `grep -rn "not implemented for T3\|not measured on T3" src`: no output (the old text is false at the head; `grep -n -i "not measured\|not yet implemented" README.md docs/*.md` finds none of it).
- `docs/planning-folder.md` "on Copilot ... and on T3 Code, a held agent runs while its lease is live": `rails_idle.py:53: if d.host in ("copilot", "t3code"): causes += _copilot_causes(repo, d)`; `_copilot_causes` counts a held agent with a live lease and the Foreman's heartbeat.
- `docs/costs.md` lines 14-17 (the base's T3 Code text) agree with the README (`unknown` with its cause).

### (i) /chantier:configure and the fallback list agree with the skill, the card, AGENTS.md and the floor - HOLDS (carried from c04d068 and re-read)
Carried from c04d068 (the skill, the card and the pages' configure text are untouched by the move: the base commits are `=` in the range-diff and the pages' configure hunks are identical in the two patches), plus re-read at the head: `skills/configure/SKILL.md` exists; the `docs/use-cases.md` "Set the models" block, README lines 322 and 344, and `docs/agents-and-models.md` "Fallbacks" and "No fallback but your own list" (line 194-196) say the card's contract; `skills/chantier/references/floor.md:7`: "3. No fallback but the user's own list."

### (j) Tests, images, links - HOLDS (2cbe911)
```
cd skills/chantier/scripts/cli && uv run --no-sync pytest -q tests/test_doc_pages.py tests/test_plugin_files.py tests/test_command_names.py tests/test_code_targets.py
94 passed in 11.59s
```
`wc -l tests/test_plugin_files.py` = 391 (limit 400), `tests/test_doc_pages.py` = 39 (the CR's one new file; the PR says the test is not in `test_plugin_files.py` because that file would pass 400 lines).
`just check` in the worktree at 2cbe911: `3359 passed, 39 skipped in 409.93s`, then `release-notes: ... ok`.
Mutation of three copies of the README in the session's scratch folder (`.../scratchpad/mut2/`: `same.md`, `bad-cmd.md` with `` `chantier live` `` -> `` `chantier lve` ``, `bad-skill.md` with `/chantier:status` -> `/chantier:statuz`), calling the test function from the worktree through `python -I`:
```
same -> passes
bad-cmd -> fails: bad-cmd.md: `chantier lve`, `chantier lve`
bad-skill -> fails: bad-skill.md: /chantier:statuz, /chantier:statuz, /chantier:statuz
```
A script over README.md and `docs/*.md`: `missing images []`, `bad anchors []` (every `#anchor` link resolves to a heading of its file). `git diff --diff-filter=RD --name-status 33365024 HEAD -- README.md docs`: no output (no page renamed or deleted); the headings changed: `+## Seeing it from outside`, `-## The CR board`; `grep -rn "the-cr-board"` over `*.md *.py *.js *.yml`: no link to the removed heading.

## PR and CI

`gh pr view 526`: head `2cbe9113c8c74bf7189765c07e03c8026461e88a`, draft. `gh pr checks 526` at this head: the five jobs (`just check` on ubuntu, macos, windows, `eval-dry-run`, `scenario`) are `pending` when read: CI at this head is not mine to prove; `just check` passes locally (above). Gate: waived by the batch (O-11), no gate pass is claimed.

Observation, not a failure: the Driver's note from the first judgment stands (README line 41 names the project's `chantier.yaml` among the planning-folder writes, with `/chantier:configure`; with no surface it is the repo root file).

VERIFIED
