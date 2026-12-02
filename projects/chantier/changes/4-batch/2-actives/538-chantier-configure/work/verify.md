# CR-538 verification

Head: fd6529ab7c242568f3151877c0d1848d8a93c4ba

PR https://github.com/gsemet/chantier/pull/515 (draft); `gh pr view 515 --json headRefOid` →
`fd6529ab7c242568f3151877c0d1848d8a93c4ba`. Every claim below is judged at `fd6529ab` with the
worktree's real CLI, `uv run --no-sync --project <worktree> chantier` (written `chantier`), run
from throwaway repositories under `<CR folder>/work/scratch/v/` (removed afterwards), never the
live planning folder. Host chosen with `CHANTIER_HOST`. Worktree `git status --short` empty before
and after. `just check` and the long gate were not run (gate waived, O-11, stack: validated by
CR-548); the Driver's gate log `check-fd6529ab.log` ends `Success: no issues found in 567 source
files`. The previous matrix probe, `work/verifier/matrix-r1.md` (same head), is consistent with
every cell re-run here.

## 1. The `fallback` key: accepted, refused with file, line and reason. PASS

SHA fd6529ab. Scratch external surface `s/` (project `demo`, clone `projects/demo/.repo`); file
`projects/demo/.repo/chantier.yaml` (repository layer), `chantier --project demo playbook`:

```
== claude list [sonnet, haiku]                -> fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]   exit 0
== copilot list [claude-sonnet-5.5, gpt-5.3-codex] (catalogue ids) -> accepted, exit 0
== t3code list [openai/gpt-5, sonnet] (provider/model) -> accepted, exit 0
== empty (claude): fallback: []
playbook: the configuration (projects/demo/.repo/chantier.yaml) is not valid (1 problems)
projects/demo/.repo/chantier.yaml:3: hosts.claude.fallback: is a list of one or more models: `[a, b]` or `- a` lines
exit 2
== scalar (claude): fallback: sonnet
projects/demo/.repo/chantier.yaml:3: hosts.claude.fallback: is a list of one or more models: `[a, b]` or `- a` lines
exit 2
== duplicate (claude): fallback: [sonnet, claude-sonnet-5-5]
projects/demo/.repo/chantier.yaml:3: hosts.claude.fallback: "claude-sonnet-5-5" is listed twice (claude-sonnet-5-5)
exit 2
== unknown (claude): fallback: [sonnet, gpt-9]
projects/demo/.repo/chantier.yaml:3: hosts.claude.fallback: model "gpt-9" is unknown on Claude Code; known: claude-opus-5-5 (Claude Opus 5.5), claude-sonnet-5-5 (Claude Sonnet 5.5), claude-haiku-5-5 (Claude Haiku 5.5)
exit 2
== inherit-t3 (t3code): fallback: [inherit]
projects/demo/.repo/chantier.yaml:3: hosts.t3code.fallback: "inherit" is the parent's own model on T3 Code: a fallback names another model
exit 2
== sibling (claude): fallbacks: [sonnet]
projects/demo/.repo/chantier.yaml:3: host "claude": unknown key "fallbacks": one of roles, timing, fallback
exit 2
```

## 2. Layers and `default`. PASS

SHA fd6529ab. Same scratch surface; root `chantier.yaml` (surface), `projects/demo/chantier.yaml`
(surface project), `projects/demo/.repo/chantier.yaml` (repository); `CHANTIER_HOST=claude
chantier --project demo playbook | tail -1`:

```
== one layer | root=[sonnet, haiku] project=- repo=-
fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [surface]
== replaced whole | root=[sonnet, haiku] project=[haiku] repo=-
fallback: haiku (claude-haiku-5-5, Claude Haiku 5.5) [surface project]
== repository wins | root=[sonnet] project=[haiku] repo=[opus, sonnet]
fallback: opus (claude-opus-5-5, Claude Opus 5.5), sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) [repository]
== default takes back | root=[sonnet] project=[haiku] repo=default
fallback: (none)
== null takes back | root=[sonnet] project=[haiku] repo=null
fallback: (none)
== host reset ~ | root=[sonnet] project=- repo=~      (hosts: claude: ~)
fallback: (none)
== set after reset | root=[sonnet] project=default repo=[haiku]
fallback: haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]
(exit 0 each)
```

`config/chantier.defaults.yml` ships no list: with no user file, `fallback: (none)` on all three
hosts (claim 3).

## 3. `playbook`'s `fallback:` line per host, right after `escalate:`. PASS

SHA fd6529ab. `chantier --project demo playbook | grep -E "^(escalate|fallback|coder)"`.

Shipped defaults, no user file:

```
== claude
escalate: coder opus (claude-opus-5-5, Claude Opus 5.5); conflict-resolver opus (...); debugger opus (...)
fallback: (none)
exit 0
== copilot
escalate: coder claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) (generic); ...
fallback: (none)
exit 0
== t3code
escalate: coder inherit (inherit, Inherit parent thread); ...
fallback: (none)
exit 0
```

A list on each host, and `hosts.copilot.roles.coder.agent: my-coder`:

```
== claude
coder: agent=chantier:coder model=(its file's) escalation=opus (claude-opus-5-5, Claude Opus 5.5)
fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]
== copilot
coder: agent=my-coder [repository] model=(its file's)
fallback: claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5), gpt-5.3-codex (gpt-5.3-codex, GPT-5.3-Codex) [repository]; no fallback for coder: its own agent
== t3code
coder: agent=coder model=(its file's) escalation=inherit (inherit, Inherit parent thread)
fallback: openai/gpt-5 (openai/gpt-5, openai/gpt-5), sonnet (sonnet, sonnet) [repository]
(exit 0 each)
```

Invalid list without `--batch`: refused, exit 2 (claim 1). With `--batch`: claim 4.

## 4. The live read: batch opened, then the list added. PASS

SHA fd6529ab. Scratch in-project repository `m/` with a bare origin (an external surface's `open`
is refused while its writer is not running: `open: the surface's writer is not running: nothing
written; ...`, so the batch flow ran in-project, as in matrix-r1):

```
$ CHANTIER_HOST=claude chantier open --default-branch main
opened batch-01 on claude: no CR, paused, 4 slots, parallel, steering foreman
$ chantier order add --note .agents/changes/3-ready/001-probe --batch batch-01
added CR-101, queued
$ chantier foreman set probe-session --batch batch-01 --epoch 1
foreman probe-session epoch 1
$ chantier take CR-101 --batch batch-01 --epoch 1
lease: 1 (pass --lease 1 on your commands; ...)
```

Before the list:

```
$ chantier playbook --batch batch-01 | tail -1
fallback: (none)
$ chantier brief cr-driver CR-101 --lease 1 --batch batch-01
Read .../m/.git/chantier/briefs/m/batch-01/CR-101-cr-driver.md whole, first.
$ sha256sum <brief> .agents/changes/4-batch/batch.json
273356c1effaaf8c17b932f2de0476fea39859f1729022b94c4eba24711ae04f  CR-101-cr-driver.md
35ae040535c3f5e2babcce1c9320806fcf27141322ad1a8a1bed6dfd1f416723  batch.json
```

Then `chantier.yaml` = `hosts.claude.fallback: [sonnet, haiku]`:

```
$ chantier playbook --batch batch-01 | tail -1
fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]
$ chantier brief cr-driver CR-101 --lease 1 --batch batch-01      (brief rewritten)
$ sha256sum ...
273356c1effaaf8c17b932f2de0476fea39859f1729022b94c4eba24711ae04f  CR-101-cr-driver.md   (same)
35ae040535c3f5e2babcce1c9320806fcf27141322ad1a8a1bed6dfd1f416723  batch.json            (same)
$ cmp <brief> <copy before> && echo "brief bytes identical"
brief bytes identical
$ grep -c -i fallback .agents/changes/4-batch/batch.json
0
$ grep -n -i "fallback\|sonnet\|haiku" <brief>
42:3. No fallback but the user's own list.      (the floor only, no list)
```

Invalid list under `--batch`:

```
fallback: [sonnet, sonnet] -> fallback: not readable: chantier.yaml:3: hosts.claude.fallback: "sonnet" is listed twice (claude-sonnet-5-5)   exit 0
fallback: []               -> fallback: not readable: chantier.yaml:3: hosts.claude.fallback: is a list of one or more models: `[a, b]` or `- a` lines   exit 0
```

## 5. The board's save keeps the list and judges it. PASS

SHA fd6529ab. Scratch surface `s/`, writer recorded live for the calling process (as the tests'
`live_writer` does); a script calls `edit.config_view` then `edit.edit_surface_file` (the write
path the board's `config.put` runs) with `claude coder model = haiku`:

```
--- projects/demo/chantier.yaml before
# mine
board:
  port: 8123 # kept
hosts:
  claude:
    fallback: [sonnet, haiku] # mine too
--- after the save
# mine
board:
  port: 8123 # kept
hosts:
  claude:
    fallback: [sonnet, haiku] # mine too
    roles:
      coder:
        model: haiku
```

A bad list in the file: the save is refused and the file unchanged:

```
sha256 before 1656dd0bd43a8ae25c39fcf95b0554cfc8c4256f1d0b1d66597f54ee9673cb66
refused: projects/demo/chantier.yaml:3: hosts.claude.fallback: "sonnet" is listed twice (claude-sonnet-5-5)
sha256 after  1656dd0bd43a8ae25c39fcf95b0554cfc8c4256f1d0b1d66597f54ee9673cb66
```

Through a real `config.put` over the server: `test_board_config.py` "keeps fallback" and "bad
fallback" (run in claim 10).

## 6. Floor 3. PASS

SHA fd6529ab.

```
$ grep -n "^3\." skills/chantier/references/floor.md
7:3. No fallback but the user's own list.
$ grep -n "No fallback" skills/chantier/scripts/cli/tests/test_card_homes.py
18:    3: "No fallback but the user's own list.",
```

No other floor line changed (`git diff 691f916c fd6529ab -- skills/chantier/references/floor.md`:
one line). Every brief carries it (claim 4: line 42 of the Driver's brief).

## 7. The rule files: no bare "No fallback" where the exception applies; "Not edited" still do. PASS

SHA fd6529ab.

```
$ grep -n -i "no fallback\|no-fallback" AGENTS.md CONTRIBUTING.md docs/agents-and-models.md docs/protective-rules.md
AGENTS.md:376:- No fallback but the user's own `fallback` list: when a limit refuses a model, the next model of
CONTRIBUTING.md:197:The design rule that shapes everything: **no fallback** but the user's own list. When a tool, ...
docs/agents-and-models.md:3:... the fallback models you list for a limit, and the no-fallback rule.
docs/agents-and-models.md:185:**No fallback but your own list:** if a host refuses a model, a tool or an agent, chantier stops
docs/protective-rules.md:116:| A10 | A second refused start of a worker is never retried without its model or with a model the user did not list. | `held` | floor 3 "No fallback but the user's own list."; `concepts.md` "never retried without the model or with another, but the user's `fallback` list, for a limit" |
```

`docs/agents-and-models.md` has a "Fallbacks" section (linked as `#fallbacks` from
`docs/web-board.md`). The "Not edited" files, unchanged
(`git diff --stat 691f916c fd6529ab -- review-step.md docs/hosts.md connectors/__init__.py topics/grill-critic.md`: empty):

```
skills/chantier/references/review-step.md:5:... No fallback. Report a refusal's exact text to your Driver; never work around it.
docs/hosts.md:17-18: ... An unattended run and a linked worktree are refused in both modes, with no fallback.
skills/chantier/scripts/cli/src/chantier/connectors/__init__.py:27: connector and all of one repository; no fallback.
skills/chantier/references/concepts.md:153: ... no stop, no look-alike.
skills/chantier/references/topics/grill-critic.md:5: ... A host without it: say so, run the default, never a look-alike.
AGENTS.md:73-74: ... behind a proxy for instance (not a fallback)
AGENTS.md:80: user's own decision of 2026-11-21, not a fallback)
```

(`options.md` is `topics/grill-options.md` at this head; no fallback wording in it, unchanged.)
`test_card_homes.py::test_no_fallback_states_the_users_list_where_the_exception_applies` passes
(claim 10).

## 8. concepts.md holds the switch rule once; host-turn-end.md. PASS

SHA fd6529ab. `git diff 691f916c fd6529ab -- skills/chantier/references/concepts.md`: the
"Starting an agent" sentence gains ", but the user's `fallback` list, for a limit (below)" and one
block follows with "- When: only when the exact text ... names a limit", "- How: run `$CHANTIER
playbook` ...", "- An agent a limit ended while it worked ...", "- Said, never silent: ... `note
<cr> "fallback: <role> on <model as printed>; ..."`", "- The return: nothing is recorded ...",
"- The Foreman: ...", "- The user's own sessions (the Chief of Staff, a Griller, the board's
Griller) never switch." `chief-of-staff.md` gains the own-session sentence ("resume on
`<model>`"; start nothing, change no model). `test_the_switch_rule_is_said_once_in_concepts...`
asserts the `fallback: <role> on <model as printed>` text lives in `concepts.md` only (passes,
claim 10). The Foreman's `Resume:` line: the card names `help direct-mode`, whose readings include
`topics/direct-mode-back.md`, which holds it.

```
$ grep -n "nothing started or restarted" skills/chantier/references/topics/host-turn-end.md
(no output, exit 1)
```

host-turn-end.md now reads: "For a limit, restart the Foreman on the next model of the user's
`fallback` list ([concepts](../concepts.md), "Starting an agent") and tell the user afterwards; for
any other error, or no list, tell the user in one line ... and start nothing. **Unproved**."
trouble-worker, lost-restart, escalation and config each gain one sentence pointing to concepts.md.

## 9. The three `fallback-start` host rows. PASS

SHA fd6529ab. From a scratch repository with no batch:

```
$ for h in claude copilot t3code; do CHANTIER_HOST=$h chantier host fallback-start; done
== claude
host: claude (this session)
fallback-start: Start the next model of the user's fallback list (untested)
  A limit reads in the refusal or the host's error: a usage, weekly, session or rate limit; no wording of it was observed here.
  Start the same role again with the `model` parameter of `Agent` set to the next alias of the `fallback:` line (see `model-at-start`).
  The Foreman: `start_session` with the next model of the list as its `model` (see `start-foreman`).
  This path was never tried for real here.
exit 0
== copilot
fallback-start: Start the next model of the user's fallback list (untested)
  A limit reads in the refusal or the host's error: a usage, weekly or rate limit, a quota; no wording of it was observed here.
  A named plugin agent keeps its file's model: start the generic agent with the next start value of the `fallback:` line.
  The Foreman: `create_session` with the next model of the list as its `model` (see `start-foreman`).
  This path was never tried for real here.
exit 0
== t3code
fallback-start: Start the next model of the user's fallback list (untested)
  A limit reads in the refusal or the provider's error: a usage, weekly or rate limit, a quota; no wording of it was observed here.
  `delegate_task` with the next entry of the `fallback:` line as `target.model`, or `providerInstanceId` and `model` (see `model-at-start`).
  The Foreman: `t3_thread_launch` with the next model of the list in `modelSelection` (see `start-foreman`).
  This path was never tried for real here.
exit 0
$ python -c "<fallback-start rows' mark in the three host JSONs>"
claude-code ['untested']
copilot ['untested']
t3code ['untested']
```

The three `start-foreman` rows already carry the model (`start_session`'s `model`,
`create_session`'s `model`, `t3_thread_launch`'s `modelSelection`): no host lacks it, so no
Known gap for it is owed.

## 10. The CR's tests at the head. PASS

SHA fd6529ab.

```
$ uv run --no-sync pytest -q -p no:cacheprovider tests/test_board_config.py tests/test_playbook_edit.py tests/test_card_homes.py tests/test_host_rows.py tests/test_brief_bytes.py tests/test_playbook_layers.py tests/test_playbook_config.py tests/test_playbook_escalation.py
154 passed in 115.72s (0:01:55)
```

## 11. The PR description matches the diff. PASS

SHA fd6529ab. `gh pr view 515 --json body` equals `work/pr-body.md` (diff after CR stripping:
only gh's trailing newline). Checked against `git diff 691f916c fd6529ab`:
- the key, check, live loader, `read_fallback`, the `fallback:` line in `lines.py`/`rules.py`: the
  diff's `fallback_check.py`, `fallback.py`, `plugin_files.py`, `config.py`, `lines.py`,
  `rules.py`;
- "`playbook/ci_check.py` takes the `ci` key check out of `config.py`, unchanged": the removed
  `_ci` body and the new `ci_key` body are identical line for line;
- `docs/proofs/<host>.md` headings: 6 lines added in each of the three;
- "byte ceilings of six briefs are raised": `test_brief_bytes.py` raises stack-driver, qa-driver,
  debugger, verifier, chief-of-staff, foreman (six);
- cards and rules listed (concepts, trouble-worker, lost-restart, escalation, host-turn-end,
  config, chief-of-staff, AGENTS.md, floor.md, CONTRIBUTING.md, agents-and-models.md,
  protective-rules.md, web-board.md): all in the diff stat, nothing else under the cards;
- Known gaps (no real switch run; board page does not show the list) are true at this head; no
  screenshot owed (the CR board pane untouched: no `hooks/` or `status.py` change).
The Test plan's "Verified" and "CI green" boxes are left `<sha7>` for after this verdict.

VERIFIED
