# Verification of CR-541, first round

Head: c04d068150d45cfd49a4b9619ec77734a6c23327

Base of the diff: `chantier/batch-33/cr-547-wake-the-steering-session-when-a-batch-p` (PR 526, draft, head confirmed by `gh pr view 526`: `c04d068150d45cfd49a4b9619ec77734a6c23327`). Every claim below is judged at c04d068 from the worktree, by the code and the cards, not the specification. The long gate is waived by the batch (O-11, stack): none run.

## (a) The README overview names the hosts docs/hosts.md names - HOLDS (c04d068)

- README line 6: `on Claude Code, GitHub Copilot or T3 Code ([supported hosts](docs/hosts.md))`.
- `grep -n -i "claude code\|copilot\|t3" docs/hosts.md`: the table rows `Claude Desktop` / `Copilot SDK host` / `T3 Code`, line 14 "On Claude Code the Foreman also runs a watcher", line 20 "Direct mode runs on any Claude Code entry point ... Copilot agent session ... T3 Code thread", line 40 "On T3 Code (`t3code`)". Same three hosts.

## (b) The four ways each exist - HOLDS (c04d068)

- `uv run --no-sync python` on `chantier.cli._parser()` (imports the worktree's package, `...batch-33-CR-541\skills\chantier\scripts\cli\src\chantier\__init__.py`): `{'serve': True, 'webui': True, 'live': True, 'status': True}`.
- `uv run --no-sync chantier --help | grep`: `serve  serve the board's API and the web client`, `webui  print the web board's link, with its key; start the ...`, `live  watch a running board live in the terminal, read-only ...`.
- `/chantier-board`: `hooks/register.tsx:26: const COMMAND = 'chantier-board'`; `hooks/register.test.tsx:219` tests "/chantier-board opens the pane, then closes it"; pane header comment `register.tsx:1: The CR board: a read-only pane over the planning folder's STATUS.json`; `docs/boards.md` line 12: "Nothing of it on Copilot, and the pane is not shown in a Remote Control view" (the README's two caveats).
- `/chantier:status`: `skills/status/SKILL.md` exists, `name: status`, description "Progress report of the running batch ... in any session".
- `chantier webui` starts the server when none runs: `commands/webui.py:48: board.spawn([... "serve", "--stop-idle"], ...)`. `chantier live` "one to four boards": `declare/live.py` `--url ... at most 4`, `docs/boards.md:79`.

## (c) The board writes only in the backlog and the project's configuration, reads the forge read-only - HOLDS (c04d068)

README "Seeing it from outside": "reads the planning folder and reads the forge, read-only, with your own `gh` or `glab`; it writes only in the backlog (...) and in the project's configuration. It never touches a batch and sends no agent a message".

- Ops the web client calls: `grep -rnE "cli\.run|server\.stop|writer\.sync|griller\.|costs\.recompute" clients/web/js` finds no `cli.run` and no `server.stop`; the only others are the Griller calls behind `GRILL_BUTTON = false`, `costs.recompute` (`board/api/ops.py:_recompute`: `ctx.live(project).start()`, answer `{"computing": True}`, no file write) and `writer.sync` ("Sync now": the writer's commit and push of the surface's published paths, AGENTS.md "the surface server's writer").
- Writes: `board/api/ops.py` `WRITES` come from `board/write_api.py` (`_new`, `_move`, `_labels`, `_group`, `_ungroup`, `_file`, `_next_batch`, `_rescan`; module docstring "the backlog only"), plus `config.put` (`config_api.WRITE`). `_to_running` (`write_api.py:162`): the running batch's mark on an inbox or priority CR, "a journal line only for a `3-ready` CR (the Chief of Staff's `order add` joins it)", no write in the batch: matches "the running batch's mark".
- Read-only key: `READ_OPS` in `ops.py:44` lists nine reads; every other op needs the private key (AGENTS.md).
- Forge: AGENTS.md "reads the forge, read-only, through the connector of its forge, with the user's own `gh` or `glab`"; same words as README. "no agent a message": AGENTS.md "it never edits a batch and never messages an agent".
- Side note, not a failure: the README says the page writes only the backlog and the configuration; the server also appends journal lines and the writer commits them, which AGENTS.md names and the README does not need to.

## (d) The Notifications kinds are the four of docs/web-board.md and of inbox.js - HOLDS (c04d068)

- README: "Notifications: a question, an approval, a PR to merge, a blocked CR".
- `docs/web-board.md:34`: "a **question** (an open `answer` wait), an **approval** (...), a PR or MR **to merge** (...) and a **blocked** CR".
- `clients/web/js/model/inbox.js:8: export const KINDS = ['question', 'approval', 'merge', 'blocked'];` and `board/needs.py:9: KINDS = ("question", "approval", "merge", "blocked")`; `i18n/en-inbox.js:8-11`: Question, Approval asked, Ready to merge, Blocked; `nav.inbox` = 'Notifications'.

## (e) Nothing of routing across projects, five report kinds, or a ledger - HOLDS (c04d068)

- `grep -n -i -E "routing|five report|report kinds|ledger|across projects|across.*projects" README.md docs/*.md`: no hit in README.md. Hits in docs: `protective-rules.md:186` (the card name `routing.md`, existing), `server-api.md:101`, `web-board.md:22` ("the 20 newest events across the surface's projects", the existing Home feed), `web-board.md:44` ("kept across views, projects and reloads"). None is "routing across projects", "report kinds" or a ledger.
- `git diff <base>..HEAD -- README.md docs | grep -i -E "^\+.*(routing|report kinds|ledger|five report|across project)"`: no output; the CR adds none.

## (f) The README's Grill sentence agrees with GRILL_BUTTON - HOLDS (c04d068)

- README: "The board's Grill button is not shown in this version."
- `clients/web/js/panel/griller.js:40: export const GRILL_BUTTON = false;` and `:44: if (!GRILL_BUTTON || !grillable(target)) return '';` (the button is not drawn). `docs/web-board.md:148`: "the button is hidden for now (a constant of the web client, `GRILL_BUTTON`, is off)". The removed README sentence ("grill an item with the board's Griller") is gone: `git diff` shows the old "## The CR board" section removed.

## (g) The Configuration tabs in docs/web-board.md are the page's tabs - HOLDS (c04d068)

- `docs/web-board.md:124`: "three tabs: **Models** (the default), **Timing** and **Limits**; the tab is in the address (`#timing`, `#limits`)".
- `views/config-timing.js:10: export const TABS = ['models', 'timing', 'limits'];`, `:12: const HASH = { models: '', timing: '#timing', limits: '#limits' };`; `views/config.js:22: tab: 'models'`; `en-board.js:57-59`: Models, Timing, Limits.
- Other statements checked: Timing read-only with the settings `steering_wake`, `cache_ttl`, `ci_reruns` (`config-timing.js` SETTINGS; no input drawn) and the columns Subagent/Session on Claude Code and T3 Code, Claude models/GPT models on Copilot (`playbook/timing_check.py:14-18` `TIMING_COLUMNS`; `edit_views.py` column words); Models tab: T3 Code typed (`playbook/models.py:42 OPEN_MODEL_HOSTS = {"t3code"}`, `config.js:modelCell` text input when `open_models`), `<model>` or `<provider>/<model>` (`models.py` `_resolve_open`: `parts = cleaned.split("/")`, at most two); no `fallback` in `views/config*.js` (the page does not show the list); Limits: `specifying.parallel`, `batch.slots` (`config-limits.js`).

## (h) /chantier:configure and the fallback list agree with the skill, the card, AGENTS.md and the floor - HOLDS (c04d068)

- Skill `skills/configure/SKILL.md` description: "Sets up the project's models, fallbacks and context size by questions in the chat, in any session, with or without a batch. Writes the project's `chantier.yaml` only after the user's yes." Card `references/configure.md`: recommends from `host models`; one ordered fallback list per project and host, not per role; restates every change then asks for the yes (section 3); writes `hosts.<host>.roles.<role>.model` and `hosts.<host>.fallback` (section 4); "a model change applies from the next batch ... The fallback list applies to every agent started from now on, even in a running batch" (section 6).
- README (line 322, 344, 41), `docs/use-cases.md` (new "Set the models" block: "In any session, with or without a batch ... recommends from what the host offers, restates every change and writes ... only after your yes ... A model change applies from the next batch; the fallback list applies to every agent started afterwards, even in a running batch"), `docs/tutorial-claude-code.md` (lines 76, 230-232) and `docs/agents-and-models.md` (Fallbacks section, last paragraph) say the same, no more.
- Floor and rules at the head: `skills/chantier/references/floor.md:7: 3. No fallback but the user's own list.`; AGENTS.md (worktree) line 379: "No fallback but the user's own `fallback` list: when a limit refuses a model, the next model of the list the user wrote in the project's `chantier.yaml` and nothing else". `docs/agents-and-models.md:194-196` "**No fallback but your own list:** ... The one exception is a limit and your `fallback` list". (The brief's own floor text, "3. No fallback.", is the older copy served by the plugin cached in the main checkout; at the head the floor carries the exception.)
- `docs/agents-and-models.md` Fallbacks section against the cards: "inherit is refused on T3 Code" = configure.md "never `inherit` on T3 Code (the check refuses it)"; "agent's parent makes the switch", "an agent already running stays on its fallback", own sessions never switch = `references/concepts.md` "Starting an agent" lines 80 and 84.
- T3 Code statements added to the pages: all roles default to `inherit` (`config/chantier.defaults.yml` t3code roles, no non-inherit model or escalation); `steering_wake: 15m`, `cache_ttl: 5m`, `ci_reruns: 1` (same file, lines 101-105); every role through `delegate_task` with no agent file (`references/hosts/t3code.json:159`); `cost pricing is not yet implemented for T3 Code` (`commands/cost/sessions.py:275`); `Spent: not measured on T3 Code yet` and no receipt (`commands/closing.py:231`, `return rows, [...], None`); `prices: not used on T3 Code yet` (`playbook/lines.py:93`); `skills/` has five skills, `agents/` 15 files (tutorial "five skills ... fifteen agents").
- One wording to watch, not a failure: README line 41 says the project's `chantier.yaml` "that `/chantier:configure` edits after your yes" sits among what "chantier writes ... in the planning folder"; the card writes the surface's `projects/<name>/chantier.yaml` or, with no surface, the code repository's root file, by the session's own tools. The parenthesis names both files as the board and the skill write them; it does not say the CLI writes them.

## (i) Tests, images, renames

### The tests pass - HOLDS (c04d068)

```
cd skills/chantier/scripts/cli && uv run --no-sync pytest -q tests/test_doc_pages.py tests/test_plugin_files.py tests/test_command_names.py tests/test_code_targets.py
........................................................................ [ 78%]
....................                                                     [100%]
92 passed in 14.13s
```
`wc -l tests/test_plugin_files.py` = 391 (under the 400 limit).

### test_doc_pages.py fails when a page names an unknown command or skill - HOLDS (c04d068), by mutation of copies

Not the worktree's files: three copies of the README in the session's scratch folder (`.../scratchpad/mut/`: `same.md` unchanged, `bad-cmd.md` with `` `chantier live` `` turned into `` `chantier lve` ``, `bad-skill.md` with `/chantier:status` turned into `/chantier:statuz`), a throwaway script (outside the worktree, run with `python -I`) importing the test module from the worktree and calling its test function with each copy:

```
same -> passes
bad-cmd -> fails: bad-cmd.md: `chantier lve`, `chantier lve`
bad-skill -> fails: bad-skill.md: /chantier:statuz, /chantier:statuz, /chantier:statuz
```
The test reads the CLI's own parser (`chantier.cli._parser()`, the worktree's package) and `skills/*/SKILL.md`, so it covers the README and the 29 `docs/*.md`.

### Every image the README and the pages show exists - HOLDS (c04d068)

A script over the README and `docs/*.md` (every `![..](path)` and `<img src>` not starting with http, resolved from the page's folder): `missing images: []`.

### No page, file or heading another file links to is renamed or deleted - HOLDS (c04d068)

- `git diff --stat --diff-filter=RD <base>..HEAD`: no output (no rename, no deletion). `git diff --name-status`: nine `M` (README.md, eight docs) and one `A` (`tests/test_doc_pages.py`).
- Headings: `git diff <base>..HEAD -- README.md docs | grep -E "^[-+]#{1,6} "` gives `+## Seeing it from outside` and `-## The CR board`. A search of the whole tree for a link to `#the-cr-board` (`grep -rn "the-cr-board\|README.md#"`, `.git` excluded) finds none; every `README.md#...` anchor in the repository (`batch-modes`, `running-batch-or-next-batch`, ...) still resolves to a README heading, and every `#anchor` link between the README and `docs/*.md` resolves (script: `[]`). The PR description says no heading another file links to is renamed: true, the removed heading has no inbound link.

## PR description (c04d068)

`gh pr view 526`: head `c04d068150d45cfd49a4b9619ec77734a6c23327`, draft, base the cr-547 branch. Its Deliverables, Autonomous decisions and Known gaps match the diff (nine pages and one test, no rename, the Grill sentence). No long gate is claimed (waived, O-11).

NOTE: `docs/web-board/config-pc.png` may predate the Timing tab: the PR names this in its Known gaps; not a claim of this CR.

VERIFIED
