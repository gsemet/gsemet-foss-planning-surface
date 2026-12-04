# CR-539 verification

Head: efc9df72250ef8fa0da5cb46fe7c2bfb9b8d9de9

First verification. All claims below are judged at efc9df7 (`git rev-parse HEAD` in the worktree:
`efc9df72250ef8fa0da5cb46fe7c2bfb9b8d9de9`, clean tree; PR 518's `headRefOid` is the same SHA).

The real flow: a throwaway planning surface made by hand under `work/scratch/v/s` (its own `git init`,
one project `demo` with `checkout.yml` and a code clone `.repo`, as `tests/conftest.py`'s `Surface`),
a real board started from the head on it
(`uv run --no-sync --project <worktree> chantier serve --host 127.0.0.1 --port 0`, cwd the scratch
surface, `CHANTIER_CONFIG_HOME` in the scratch folder): `board on http://127.0.0.1:57724/... over
.../work/scratch/v/s`, `server version: 0.15.1`. Every op went over the published HTTP binding
(`POST /api/v1/call/<op>`, private key in the header). Scripts: `verifier/probe.py` (API) and
`verifier/page_probe.py` (headless Chromium); full outputs: `verifier/probe-out.txt` (66 ok, 0 FAIL)
and `verifier/page-probe-out.txt` (23 ok, 0 FAIL).

## 1. The view — PASS (efc9df7)

Command: `uv run --no-sync --project <worktree> python -I verifier/probe.py <scratch surface> <worktree>`.
Output (excerpt):

```text
ok   view claude: shipped default empty, layer null, not overridden  | {'layers': {'defaults': None, 'surface': None, 'surface project': None, 'repository': None}, 'effective': [], 'layer': None, 'overridden_by': None}
ok   view copilot: ... (same)   ok   view t3code: ... (same)
ok   no project file holds a fallback key  | b'<no file>'
ok   others lists no hosts.<host>.fallback  | []
ok   limits holds exactly the two limits  | ['batch.slots', 'specifying.parallel']
ok   no context key anywhere in the view
claude fallback: {"layers": {"defaults": null, "surface": ["sonnet"], "surface project": ["haiku"], "repository": ["opus", "sonnet"]}, "effective": [{"id": "claude-opus-5-5", "name": "Claude Opus 5.5"}, {"id": "claude-sonnet-5-5", "name": "Claude Sonnet 5.5"}], "layer": "repository", "overridden_by": "projects/demo/.repo/chantier.yaml"}
copilot fallback: {"layers": {"defaults": null, "surface": "reset", "surface project": null, "repository": null}, "effective": [], "layer": null, "overridden_by": null}
ok   layers list / reset / null
ok   repository's list overrides, shown with overridden_by  | ('repository', 'projects/demo/.repo/chantier.yaml')
ok   effective entries are {id, name}
```

## 2. The write — PASS (efc9df7)

Same command. For each host, a dry run (200, file unchanged) then a save, on a file with a BOM, a
comment and another key:

```text
ok   claude: list of one written, BOM, comments, other keys, LF  | b'\xef\xbb\xbf# my project file\nspecifying:\n  parallel: 3 # mine\nhosts:\n  claude:\n    fallback:\n      - claude-sonnet-5-5\n'
ok   claude: list of two replaces the list of one  | b'...    fallback:\n      - claude-sonnet-5-5\n      - claude-haiku-5-5\n'
ok   copilot: list of two replaces the list of one  | b'...    fallback:\n      - gpt-6.1-sol\n      - gpt-6.1-terra\n'
ok   t3code: list of two replaces the list of one  | b'...    fallback:\n      - openai/gpt-6\n      - anthropic/claude-sonnet\n'
ok   <host>: null removes the key and the maps it empties  | b'\xef\xbb\xbf# my project file\nspecifying:\n  parallel: 3 # mine\n'   (all three)
ok   a list replaces a plain default  | b'hosts:\n  copilot:\n    fallback:\n      - gpt-6.1-sol\n'
ok   null keeps a role's own reset  | b'hosts:\n  copilot:\n    roles:\n      coder:\n        model: default\n'
ok   refused empty list: dry 400, save 400, nothing written  | 400: "'value' of fallback is a list of one or more models, or null to inherit"
ok   refused scalar / non-text item / duplicate: dry 400, save 400, nothing written  | (same text)
ok   refused item default: dry 409, save 409, nothing written  | 409: 'no agent or model is named "default": to take the value back, choose "inherited" (the key is removed from the file)'
ok   refused unknown model: dry 409, save 409, nothing written  | 409: 'projects/demo/chantier.yaml:7: hosts.copilot.fallback: model "gpt-nope" is unknown on Copilot; known: ...'
ok   refused inherit on t3code: dry 409, save 409, nothing written  | 409: 'projects/demo/chantier.yaml:7: hosts.t3code.fallback: "inherit" is the parent\'s own model on T3 Code: a fallback names another model'
ok   a stale hash writes nothing  | (409, 'projects/demo/chantier.yaml changed since you read it: reload it', ... 'stale': True})
```

After a configured save, the view and `playbook` (run by the probe as
`uv run --no-sync --project <worktree> chantier --project <scratch>/projects/demo playbook` with
`CHANTIER_HOST=<host>`) agree, same models, same order:

```text
ok   claude: view effective and layer  | ... 'effective': [{'id': 'claude-sonnet-5-5', ...}, {'id': 'claude-haiku-5-5', ...}], 'layer': 'surface project'
ok   claude: playbook fallback line same models same order  | fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [surface project]
ok   copilot: playbook fallback line same models same order  | fallback: gpt-6.1-sol (gpt-6.1-sol, GPT-6.1 Sol), gpt-6.1-terra (gpt-6.1-terra, GPT-6.1 Terra) [surface project]
ok   t3code: playbook fallback line same models same order  | fallback: openai/gpt-6 (openai/gpt-6, openai/gpt-6), anthropic/claude-sonnet (anthropic/claude-sonnet, anthropic/claude-sonnet) [surface project]
```

## 3. Journals and effect lines — PASS (efc9df7)

Same command:

```text
ok   claude: board journal word  | fallback = claude-sonnet-5-5 (claude)
ok   copilot: board word for two  | fallback = gpt-6.1-sol, gpt-6.1-terra (copilot)
ok   t3code: config@1 old/new joined texts  | ([{... 'type': 'config@1', 'source': 'board', ... 'key': 'hosts.t3code.fallback', 'old': 'openai/gpt-6', 'new': 'openai/gpt-6, anthropic/claude-sonnet', 'batch': None}], None)   (error None: no skipped:)
ok   <host>: a save that moves nothing appends no config@1  | (200, [])   (all three)
ok   a list save under a repository override says overridden by  | fallback = claude-haiku-5-5 (claude), overridden by projects/demo/.repo/chantier.yaml
ok   <host>: answer lines  | ['wrote projects/demo/chantier.yaml', 'fallback applies from the next agent start (a running agent keeps its model)']
ok   role + list: both lines, the role line last  | ['wrote projects/demo/chantier.yaml', 'fallback applies from the next agent start (a running agent keeps its model)', 'applies at the next batch']
ok   role only: applies at the next batch, no fallback line  | ['wrote projects/demo/chantier.yaml', 'applies at the next batch']
ok   limits only: neither line  | ['wrote projects/demo/chantier.yaml', 'slots 4 -> 2: from the next open']
```

`config_text` at the head: `uv run --no-sync --project <worktree> python -I -c "from chantier.hub import schemas; ..."`:

```text
config changed on the board: hosts.copilot.fallback inherited -> a, b; applies from the next agent start; for the Chief of Staff: tell the user, act on nothing
config changed on the board: hosts.t3code.fallback inherited -> a, b; applies from the next agent start; for the Chief of Staff: tell the user, act on nothing
config changed on the board: hosts.claude.roles.coder.model inherited -> a, b; applies at the next batch; for the Chief of Staff: tell the user, act on nothing
config changed on the board: hosts.copilot.roles.coder.agent inherited -> a, b; applies at the next batch; for the Chief of Staff: tell the user, act on nothing
```

## 4. The page — PASS (efc9df7), seen running

Seen running: the shipped client served by the scratch board at the head, driven in headless
Chromium (Playwright, the user's installed chromium_headless_shell-1248), `uv run --script
verifier/page_probe.py <scratch surface> <CR evidence folder>`, URL `?p=demo&v=config&lang=en`;
the page's `config.put` frames recorded as sent:

```text
ok   a block under each host's role table          (claude, copilot, t3code: [data-fallback] right after div.scroll holding the table, inside section.host)
ok   catalogue hosts have the add select, t3code the add input
ok   no list: the none line  | 'in effect: none: a refused limit stops the start, as before' (x3)
ok   add (select) sends one list change through the dry run  | {'changes': [{'host': 'copilot', 'key': 'fallback', 'value': ['gpt-6.1-sol']}], ..., 'dry_run': True}
ok   a second add appends; the pending change replaces the first  | [{'host': 'copilot', 'key': 'fallback', 'value': ['gpt-6.1-sol', 'gpt-6.1-terra']}]
ok   first row cannot move up, last cannot move down
ok   controls carry aria-label and title  | [['Move up', 'Move up'], ['Move down', 'Move down'], ['Remove', 'Remove']]
ok   down sends the reordered list / up sends the reordered list
ok   the file is untouched before Save
ok   Save writes the list  | b'specifying:\n  parallel: 3\nhosts:\n  copilot:\n    fallback:\n      - gpt-6.1-sol\n      - gpt-6.1-terra\n'
ok   in effect line with its layer after save  | in effect: gpt-6.1-sol, gpt-6.1-terra (surface project)
ok   inherit control shown when the project holds a list
ok   remove sends the shorter list
ok   removing the last model sends null  | {'host': 'copilot', 'key': 'fallback', 'value': None}
ok   Save of null removes the key  | b'specifying:\n  parallel: 3\n'
ok   add (input) on t3code sends the free identifier  | {'host': 't3code', 'key': 'fallback', 'value': ['openai/gpt-6']}
ok   inherit typed is sent; the CLI's refusal shown; the list kept  | (['projects/demo/chantier.yaml:7: hosts.t3code.fallback: "inherit" is the parent\'s own model on T3 Code: a fallback names another model'], ...)
ok   inherit sends null / Save of inherit removes the key
ok   config-fallback.css loaded by the page
```

Screenshot (element only, the Copilot block; opened: no username, no path):
`evidence/models-tab-fallback-copilot-efc9df7.png`, caption "The Models tab's Fallback models block
for Copilot with two models pending, at efc9df7".

Proved by reading the shipped files at the head (and the head's tests, run below):
`index.html` links `css/views/config-fallback.css` right after `config-limits.css`; the sheet uses
`var()` tokens only for spacing, type and colour (`font-weight: 500` as in base.css, card.css and
other sheets), no `border-left`/`border-inline-start`; `DESIGN.md` gains "## The Configuration page,
Models tab"; the ten `config.fallback*` keys are in `en-board.js` and `fr-board.js` (French in plain
French); `config.next_batch` reworded in both ("a change of a model applies at the next batch; a
change of a fallback list, from the next agent start" / "... dès le prochain démarrage d'un agent").
Not seen running: the open-batch banner (no batch on the scratch surface) and the read-only
(disabled) state.

Tests at the head: `uv run --locked --group dev pytest -q -n auto tests/test_board_config_fallback.py
tests/test_board_config.py tests/test_limits.py tests/test_board_design.py tests/test_playbook_edit.py`
-> `119 passed in 52.81s`.

## 5. The docs and the rule — PASS (efc9df7)

`grep -n "next agent start\|fallback" docs/server-api.md docs/web-board.md AGENTS.md` at the head:
AGENTS.md:84 `each role's agent, model and escalation, per host, and each host's fallback list, and
the two limits`; AGENTS.md:102 `(the two limits, and each role's agent, model and escalation, and
each host's fallback list)`; docs/server-api.md:120-121 name `fallback` (`layers`, `effective` as
`[{id, name}]`, `layer`, `overridden_by`) and `{host, key: "fallback", value}` (a list or null);
docs/web-board.md:124 `a change of a fallback list applies from the next agent start (a running
agent keeps its model)`, :126 the Fallback models block and `hosts.<host>.fallback`. The effect line
is named in web-board.md; server-api.md names no effect line for any key, and the spec's section 7
asks only the two rows there.

## 6. No context size — PASS (efc9df7)

`git diff fd6529ab efc9df72 | grep -i "^+.*context"` -> one line only, the test's assertion
`assert not any("context" in o["path"] for o in view["others"])`; the view holds no "context"
(claim 1); `limits` holds the two keys.

## 7. CI and gates — PASS (efc9df7)

`gh api repos/gsemet/chantier/commits/efc9df72.../check-runs`: `just scenario (ubuntu-latest)
success efc9df7`, `just check (macos-latest|ubuntu-latest|windows-latest) success efc9df7`,
`just eval-dry-run (ubuntu-latest) success efc9df7`. Long gate: waived (O-11, stack; validated by
CR-548), not run. Driver's local gates (facts): just check pass (3161 passed, 39 skipped), just
eval-dry-run pass (26 of 26) at efc9df7.

## 8. The PR description — FAIL (efc9df7)

`gh pr view 518 --json headRefOid,body`: head efc9df72, layout, fold and sections in order, changes
consistent with the diff, no image, Known gaps lists the UNVERIFIED screenshot. It fails one rule of
`pr-template.md` (no chantier role as the doer of the work outside Internal references): Test plan
says `- [ ] Evidence: before at fd6529a, after at efc9df7: to come from the Verifier's run of the
board's real flow`. Fix: drop the role ("to come from a run of the board's real flow"), or better,
fill it from this note; the screenshot above can close the UNVERIFIED gap once attached.

## Known and accepted gaps (not failed)

- No real limit refusal can be provoked.
- `docs/web-board/config-pc.png` is not retaken.
- A screenshot of the Models tab: taken (element only, above), not yet in the PR.

## Observation, not this CR's claim

The scratch board answered `server.stop` (`{"stopping":true,"pid":28152}`) and stopped listening
(a second call: connection refused), but its process (PID 28152) had not exited 2 minutes later;
its writer was `blocked` (`origin/HEAD is unset`, the scratch surface has no remote) and the log
shows `ConnectionResetError: [WinError 10054]` in asyncio's `_call_connection_lost`. Not stopped by
another way (floor 10).

NOT VERIFIED
