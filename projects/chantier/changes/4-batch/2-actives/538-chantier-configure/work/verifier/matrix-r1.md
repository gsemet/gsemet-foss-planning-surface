# CR-538 matrix probe, round 1

Head: fd6529ab7c242568f3151877c0d1848d8a93c4ba

Matrix probe at the committed head (not pushed). Every cell is judged at `fd6529ab` and run with the
worktree's real CLI, `uv run --no-sync --project <worktree> chantier` (written `chantier` below),
from a scratch git repository with its own `chantier.yaml` (`<scratch>/m`, `git init` plus an empty
commit; `<scratch>` = `<CR folder>/work/scratch`), never the project's. The host is chosen with
`CHANTIER_HOST=<host>` (`playbook --host` only takes claude and copilot). Cell 6 runs from a second
scratch repository, `<scratch>/h`, with no batch, so that `host` reads the session's host rather
than the batch's recorded one. The worktree stayed clean (`git status --short` empty) throughout.

## Cell 1: shipped defaults print `fallback: (none)` right after `escalate:`. PASS

SHA fd6529ab. No `chantier.yaml` in `<scratch>/m`.

```
$ for h in claude copilot t3code; do CHANTIER_HOST=$h chantier playbook; done
== claude
playbook: no chantier.yaml, the plugin's agents and models
...
escalate: coder opus (claude-opus-5-5, Claude Opus 5.5); conflict-resolver opus (claude-opus-5-5, Claude Opus 5.5); debugger opus (claude-opus-5-5, Claude Opus 5.5)
fallback: (none)
exit 0
== copilot
...
escalate: coder claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) (generic); conflict-resolver claude-opus-5.5 (...) (generic); debugger claude-opus-5.5 (...) (generic)
fallback: (none)
exit 0
== t3code
...
escalate: coder inherit (inherit, Inherit parent thread); conflict-resolver inherit (...); debugger inherit (...)
fallback: (none)
exit 0
```

In all three, `fallback:` is the last line and comes right after `escalate:`.

## Cell 2: a configured list prints the models by start value, id and name, then the layer. PASS

SHA fd6529ab. `<scratch>/m/chantier.yaml`:

```yaml
hosts:
  claude:
    fallback: [sonnet, haiku]
  copilot:
    fallback:
      - claude-sonnet-5.5
      - gpt-5.3-codex
  t3code:
    fallback: [openai/gpt-5, sonnet]
```

```
$ for h in claude copilot t3code; do CHANTIER_HOST=$h chantier playbook | tail -2; done
== claude
escalate: coder opus (claude-opus-5-5, Claude Opus 5.5); ...
fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]
exit 0
== copilot
escalate: coder claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) (generic); ...
fallback: claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5), gpt-5.3-codex (gpt-5.3-codex, GPT-5.3-Codex) [repository]
exit 0
== t3code
escalate: coder inherit (inherit, Inherit parent thread); ...
fallback: openai/gpt-5 (openai/gpt-5, openai/gpt-5), sonnet (sonnet, sonnet) [repository]
exit 0
```

The `[repository]` layer is the code repository's `chantier.yaml`, the only layer here.

## Cell 3: on Copilot, a role running the user's own agent is named. PASS

SHA fd6529ab. `chantier.yaml`: `hosts.copilot.fallback: [claude-sonnet-5.5, gpt-5.3-codex]` plus
`hosts.copilot.roles.coder.agent: my-coder`.

```
$ CHANTIER_HOST=copilot chantier playbook | grep -E "^(coder|escalate|fallback):"
coder: agent=my-coder [repository] model=(its file's)
escalate: conflict-resolver claude-opus-5.5 (...) (generic); debugger claude-opus-5.5 (...) (generic)
fallback: claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5), gpt-5.3-codex (gpt-5.3-codex, GPT-5.3-Codex) [repository]; no fallback for coder: its own agent
exit 0
```

Control: the same shape on Claude Code, where a named agent does take a model at start, adds no clause:

```
$ CHANTIER_HOST=claude chantier playbook | grep -E "^(coder|fallback):"
coder: agent=my-coder [repository] model=(its file's) escalation=opus (claude-opus-5-5, Claude Opus 5.5)
fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]
```

## Cell 4: an invalid list is refused with file, line and reason; with `--batch`, `fallback: not readable: ...`. PASS

SHA fd6529ab. Without `--batch` (each `chantier.yaml` has `fallback` on line 3):

```
== empty      fallback: []
playbook: the configuration (chantier.yaml) is not valid (1 problems)
chantier.yaml:3: hosts.claude.fallback: is a list of one or more models: `[a, b]` or `- a` lines
exit 2
== duplicate  fallback: [sonnet, claude-sonnet-5-5]
chantier.yaml:3: hosts.claude.fallback: "claude-sonnet-5-5" is listed twice (claude-sonnet-5-5)
exit 2
== unknown    fallback: [sonnet, gpt-9]
chantier.yaml:3: hosts.claude.fallback: model "gpt-9" is unknown on Claude Code; known: claude-opus-5-5 (Claude Opus 5.5), claude-sonnet-5-5 (Claude Sonnet 5.5), claude-haiku-5-5 (Claude Haiku 5.5)
exit 2
== inherit-t3 (CHANTIER_HOST=t3code)  fallback: [inherit]
chantier.yaml:3: hosts.t3code.fallback: "inherit" is the parent's own model on T3 Code: a fallback names another model
exit 2
== scalar     fallback: sonnet
chantier.yaml:3: hosts.claude.fallback: is a list of one or more models: `[a, b]` or `- a` lines
exit 2
== sibling    fallbacks: [sonnet]
chantier.yaml:3: host "claude": unknown key "fallbacks": one of roles, timing, fallback
exit 2
```

With `--batch` (batch-01 opened on claude in the scratch repository, see cell 5):

```
$ CHANTIER_HOST=claude chantier playbook --batch batch-01 | grep -E "^fallback:"
== empty:      fallback: not readable: chantier.yaml:3: hosts.claude.fallback: is a list of one or more models: `[a, b]` or `- a` lines
== duplicate:  fallback: not readable: chantier.yaml:3: hosts.claude.fallback: "claude-sonnet-5-5" is listed twice (claude-sonnet-5-5)
== unknown:    fallback: not readable: chantier.yaml:3: hosts.claude.fallback: model "gpt-9" is unknown on Claude Code; known: ...
== inherit-t3: fallback: not readable: chantier.yaml:3: hosts.t3code.fallback: "inherit" is the parent's own model on T3 Code: a fallback names another model
== scalar:     fallback: not readable: chantier.yaml:3: hosts.claude.fallback: is a list of one or more models: `[a, b]` or `- a` lines
(exit 0 each)
```

## Cell 5: live read; the batch record holds no list; the Driver's brief bytes do not change. PASS

SHA fd6529ab. Real flow in `<scratch>/m` with no `chantier.yaml`, after a bare origin
(`git init --bare ../m-origin.git`, `push origin HEAD:main`):

```
$ CHANTIER_HOST=claude chantier open --default-branch main
opened batch-01 on claude: no CR, paused, 4 slots, parallel, steering foreman
$ chantier order add --note .agents/changes/3-ready/001-probe --batch batch-01   # a one-line probe spec
added CR-101, queued
$ chantier foreman set probe-session --batch batch-01 --epoch 1
foreman probe-session epoch 1
$ chantier take CR-101 --batch batch-01 --epoch 1
... lease: 1 (pass --lease 1 on your commands; ...) exit 0
```

Before the list:

```
$ chantier playbook --batch batch-01 | tail -1
fallback: (none)
$ chantier brief cr-driver CR-101 --lease 1 --batch batch-01
... Read <scratch>/m/.git/chantier/briefs/m/batch-01/CR-101-cr-driver.md whole, first.
$ sha256sum .git/chantier/briefs/m/batch-01/CR-101-cr-driver.md .agents/changes/4-batch/batch.json
4f1db716ff43efd2a282d7239b16c3948620f9f9198e6df7fd86adcf60e717df  CR-101-cr-driver.md
aec0b8d0c2098f1a4e1ff52867dc0fbc1751373a182286dbad889d1767c14826  batch.json
```

Then `chantier.yaml` written as `hosts.claude.fallback: [sonnet, haiku]`:

```
$ chantier playbook --batch batch-01 | tail -1
fallback: sonnet (claude-sonnet-5-5, Claude Sonnet 5.5), haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository]
$ chantier brief cr-driver CR-101 --lease 1 --batch batch-01
$ sha256sum ...
4f1db716ff43efd2a282d7239b16c3948620f9f9198e6df7fd86adcf60e717df  CR-101-cr-driver.md   (same)
aec0b8d0c2098f1a4e1ff52867dc0fbc1751373a182286dbad889d1767c14826  batch.json            (same)
$ cmp CR-101-cr-driver.md <copy taken before> && echo "brief bytes identical"
brief bytes identical
$ grep -c -i fallback .agents/changes/4-batch/batch.json
0
$ grep -c -i fallback .agents/changes/5-archives/batches/batch-01.json
0
$ grep -n -i "fallback\|sonnet\|haiku" .git/chantier/briefs/m/batch-01/CR-101-cr-driver.md
42:3. No fallback but the user's own list.      (the floor only, no list)
```

## Cell 6: `chantier host fallback-start` on each host: untested, with the "never tried" sentence. PASS

SHA fd6529ab. From `<scratch>/h` (no batch):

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
host: copilot (this session)
fallback-start: Start the next model of the user's fallback list (untested)
  A limit reads in the refusal or the host's error: a usage, weekly or rate limit, a quota; no wording of it was observed here.
  A named plugin agent keeps its file's model: start the generic agent with the next start value of the `fallback:` line.
  The Foreman: `create_session` with the next model of the list as its `model` (see `start-foreman`).
  This path was never tried for real here.
exit 0
== t3code
host: t3code (this session)
fallback-start: Start the next model of the user's fallback list (untested)
  A limit reads in the refusal or the provider's error: a usage, weekly or rate limit, a quota; no wording of it was observed here.
  `delegate_task` with the next entry of the `fallback:` line as `target.model`, or `providerInstanceId` and `model` (see `model-at-start`).
  The Foreman: `t3_thread_launch` with the next model of the list in `modelSelection` (see `start-foreman`).
  This path was never tried for real here.
exit 0
```

The rows' `mark` in the shipped JSON, read at the head:

```
$ python -c "...fallback-start rows' mark..." (claude-code.json, copilot.json, t3code.json)
claude-code ['untested']
copilot ['untested']
t3code ['untested']
```

## Cell 7: floor 3 reads "No fallback but the user's own list." PASS

SHA fd6529ab.

```
$ grep -n "^3\." skills/chantier/references/floor.md
7:3. No fallback but the user's own list.
```

The brief `brief` writes carries the same line (cell 5: `42:3. No fallback but the user's own list.`).

## Cleanup

`<scratch>/m`, `<scratch>/m-origin.git`, `<scratch>/h` and the brief copy are removed after this
note. No board was started; `take` created no worktree ("not created yet").

All seven cells pass.
