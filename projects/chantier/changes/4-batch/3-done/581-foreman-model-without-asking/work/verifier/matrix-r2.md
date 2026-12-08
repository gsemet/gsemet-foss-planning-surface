# CR-581 matrix probe, round 2

Head: 82429e9f90db2da4afc8cc62b41e1271ae46e24d

Committed, not pushed. No verdict, no gate, no before and after, no PR description check (matrix probe).

How each cell ran: `uv run --project <worktree> chantier ...` (the code imported is `<worktree>/skills/chantier/scripts/cli/src/chantier`),
on throwaway git repositories under `<CR folder>/work/scratch/vm/` (`<vm>`): a planning surface `<vm>/s` with project `p`
and its clone `p/.repo`, and one plain repository per batch cell, each with a local bare `origin`. The environment had no
`CHANTIER_*`, host or session variable of this session; HOME, USERPROFILE and CHANTIER_CONFIG_HOME pointed into `<vm>`.
The host was detected from its own variable (`CLAUDE_CODE_ENTRYPOINT`, `T3CODE_THREAD_ID`, `COPILOT_AGENT_SESSION_ID`).
For a shipped-default cell, no `chantier.yaml` existed in any layer. The live surface's configuration was not touched.

## Result: every cell holds

| Cell | Result |
|---|---|
| claude shipped; configured | holds |
| t3code shipped; configured `<provider>/<model>`; `inherit` | holds |
| copilot shipped; configured; `effort` refused | holds |
| `agent`, `escalation`, `skills`, `tools` under `foreman`, one line each, three hosts | holds |
| `playbook --batch` keeps the batch's Foreman | holds |
| board config view row per host; save writes the key and a `config@1` line | holds |

## playbook cells (only the head line and the `foreman:` line of a passing run are kept)

### claude shipped

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
chantier.yaml files present: []; user home exists: False
$ chantier --project <s>/projects/p playbook   (host claude)
exit 0
playbook: no chantier.yaml, the plugin's agents and models
foreman: model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=medium
count of `foreman:` lines: 1
```

### claude configured

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  claude:
    roles:
      foreman:
        model: opus
        effort: high
$ chantier --project <s>/projects/p playbook   (host claude)
exit 0
playbook: projects/p/chantier.yaml, valid, host claude
foreman: model=opus (claude-opus-5-5, Claude Opus 5.5) [surface project] effort=high [surface project]
count of `foreman:` lines: 1
```

### claude configured model only, repository layer

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/.repo/chantier.yaml
hosts:
  claude:
    roles:
      foreman:
        model: haiku
$ chantier --project <s>/projects/p playbook   (host claude)
exit 0
playbook: projects/p/.repo/chantier.yaml, valid, host claude
foreman: model=haiku (claude-haiku-5-5, Claude Haiku 5.5) [repository] effort=medium
count of `foreman:` lines: 1
```

### claude configured, surface layer, effort only

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/chantier.yaml
hosts:
  claude:
    roles:
      foreman:
        effort: low
$ chantier --project <s>/projects/p playbook   (host claude)
exit 0
playbook: chantier.yaml, valid, host claude
foreman: model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=low [surface]
count of `foreman:` lines: 1
```

### t3code shipped

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
chantier.yaml files present: []; user home exists: False
$ chantier --project <s>/projects/p playbook   (host t3code)
exit 0
playbook: no chantier.yaml, the plugin's agents and models
foreman: model=claude-sonnet-5-5 (claude-sonnet-5-5, claude-sonnet-5-5) effort=medium
count of `foreman:` lines: 1
```

### t3code configured provider/model

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  t3code:
    roles:
      foreman:
        model: claudeAgent/claude-opus-5-5
$ chantier --project <s>/projects/p playbook   (host t3code)
exit 0
playbook: projects/p/chantier.yaml, valid, host t3code
foreman: model=claudeAgent/claude-opus-5-5 (claudeAgent/claude-opus-5-5, claudeAgent/claude-opus-5-5) [surface project] effort=medium
count of `foreman:` lines: 1
```

### t3code configured another provider/model and effort

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  t3code:
    roles:
      foreman:
        model: codex/gpt-5.6-sol
        effort: high
$ chantier --project <s>/projects/p playbook   (host t3code)
exit 0
playbook: projects/p/chantier.yaml, valid, host t3code
foreman: model=codex/gpt-5.6-sol (codex/gpt-5.6-sol, codex/gpt-5.6-sol) [surface project] effort=high [surface project]
count of `foreman:` lines: 1
```

### t3code configured inherit

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  t3code:
    roles:
      foreman:
        model: inherit
$ chantier --project <s>/projects/p playbook   (host t3code)
exit 0
playbook: projects/p/chantier.yaml, valid, host t3code
foreman: model=inherit (inherit, Inherit parent thread) [surface project] effort=medium
count of `foreman:` lines: 1
```

### copilot shipped

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
chantier.yaml files present: []; user home exists: False
$ chantier --project <s>/projects/p playbook   (host copilot)
exit 0
playbook: no chantier.yaml, the plugin's agents and models
foreman: model=claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5)
count of `foreman:` lines: 1
```

### copilot configured model

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  copilot:
    roles:
      foreman:
        model: claude-opus-5.5
$ chantier --project <s>/projects/p playbook   (host copilot)
exit 0
playbook: projects/p/chantier.yaml, valid, host copilot
foreman: model=claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) [surface project]
count of `foreman:` lines: 1
```

### copilot effort refused

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  copilot:
    roles:
      foreman:
        effort: medium
$ chantier --project <s>/projects/p playbook   (host copilot)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": Copilot cannot start an agent with an effort (references/hosts/copilot.json, row "effort-at-start"): remove "effort" for foreman under hosts.copilot.roles
```

### refused claude agent: mine

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  claude:
    roles:
      foreman:
        agent: mine
$ chantier --project <s>/projects/p playbook   (host claude)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "agent" is not set on a session, which is not an agent: one of model, effort
```

### refused claude escalation: opus

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  claude:
    roles:
      foreman:
        escalation: opus
$ chantier --project <s>/projects/p playbook   (host claude)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "escalation" is not set on a session, which is not an agent: one of model, effort
```

### refused claude skills: [a]

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  claude:
    roles:
      foreman:
        skills: [a]
$ chantier --project <s>/projects/p playbook   (host claude)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "skills" is not set on a session, which is not an agent: one of model, effort
```

### refused claude tools: [a]

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  claude:
    roles:
      foreman:
        tools: [a]
$ chantier --project <s>/projects/p playbook   (host claude)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "tools" is not set on a session, which is not an agent: one of model, effort
```

### refused t3code agent: mine

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  t3code:
    roles:
      foreman:
        agent: mine
$ chantier --project <s>/projects/p playbook   (host t3code)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "agent" is not set on a session, which is not an agent: one of model, effort
```

### refused t3code escalation: opus

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  t3code:
    roles:
      foreman:
        escalation: opus
$ chantier --project <s>/projects/p playbook   (host t3code)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "escalation" is not set on a session, which is not an agent: one of model, effort
```

### refused t3code skills: [a]

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  t3code:
    roles:
      foreman:
        skills: [a]
$ chantier --project <s>/projects/p playbook   (host t3code)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "skills" is not set on a session, which is not an agent: one of model, effort
```

### refused t3code tools: [a]

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  t3code:
    roles:
      foreman:
        tools: [a]
$ chantier --project <s>/projects/p playbook   (host t3code)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "tools" is not set on a session, which is not an agent: one of model, effort
```

### refused copilot agent: mine

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  copilot:
    roles:
      foreman:
        agent: mine
$ chantier --project <s>/projects/p playbook   (host copilot)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "agent" is not set on a session, which is not an agent: one of model, effort
```

### refused copilot escalation: opus

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  copilot:
    roles:
      foreman:
        escalation: opus
$ chantier --project <s>/projects/p playbook   (host copilot)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "escalation" is not set on a session, which is not an agent: one of model, effort
```

### refused copilot skills: [a]

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  copilot:
    roles:
      foreman:
        skills: [a]
$ chantier --project <s>/projects/p playbook   (host copilot)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "skills" is not set on a session, which is not an agent: one of model, effort
```

### refused copilot tools: [a]

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  copilot:
    roles:
      foreman:
        tools: [a]
$ chantier --project <s>/projects/p playbook   (host copilot)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:5: role "foreman": "tools" is not set on a session, which is not an agent: one of model, effort
```

### refused chief-of-staff

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  claude:
    roles:
      chief-of-staff:
        model: opus
$ chantier --project <s>/projects/p playbook   (host claude)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:4: role "chief-of-staff" is not one of the plugin's roles: board-griller, coder, conflict-resolver, cr-driver, debugger, demo-explorer, foreman, inspector, investigator, qa-driver, release-driver, retro-critic, spec-critic, spec-writer, stack-driver, verifier
```

### refused griller

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  claude:
    roles:
      griller:
        model: opus
$ chantier --project <s>/projects/p playbook   (host claude)
exit 2
playbook: the configuration (projects/p/chantier.yaml) is not valid (1 problems)
projects/p/chantier.yaml:4: role "griller" is not one of the plugin's roles: board-griller, coder, conflict-resolver, cr-driver, debugger, demo-explorer, foreman, inspector, investigator, qa-driver, release-driver, retro-critic, spec-critic, spec-writer, stack-driver, verifier
```

### default reset of foreman model

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p playbook`, with the file shown

```text
file: s/projects/p/chantier.yaml
hosts:
  claude:
    roles:
      foreman:
        model: default
$ chantier --project <s>/projects/p playbook   (host claude)
exit 0
playbook: projects/p/chantier.yaml, valid, host claude
foreman: model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=medium
count of `foreman:` lines: 1
```

## playbook --batch cells (and no `team:` line for the Foreman)

### batch claude opened with a configured Foreman

SHA: 82429e9
Command: `chantier file a`, a spec written, `chantier open <cr> --default-branch main`, the file changed, then the commands shown

```text
hosts:
  claude:
    roles:
      foreman:
        model: opus
        effort: high
$ chantier open <cr> --default-branch main -> exit 0 
then: chantier.yaml removed
$ chantier playbook -> exit 0 
foreman: model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=medium
$ chantier playbook --batch batch-01 -> exit 0 
foreman: model=opus (claude-opus-5-5, Claude Opus 5.5) [repository] effort=high [repository]
$ chantier foreman set local_foreman_t --epoch 1 -> exit 0; `team:` lines naming foreman: []; team lines: 0 
$ chantier take CR-101 --epoch 1 -> exit 0; `team:` lines naming foreman: []; team lines: 0 
$ chantier handoff CR-101 -> exit 0; `team:` lines naming foreman: []; team lines: 0
```

### batch claude opened on the shipped default

SHA: 82429e9
Command: `chantier file a`, a spec written, `chantier open <cr> --default-branch main`, the file changed, then the commands shown

```text
$ chantier open <cr> --default-branch main -> exit 0 
then: chantier.yaml written with model: opus, effort: high
$ chantier playbook -> exit 0 
foreman: model=opus (claude-opus-5-5, Claude Opus 5.5) [repository] effort=high [repository]
$ chantier playbook --batch batch-01 -> exit 0 
foreman: model=sonnet (claude-sonnet-5-5, Claude Sonnet 5.5) effort=medium
```

### batch t3code opened with a configured Foreman

SHA: 82429e9
Command: `chantier file a`, a spec written, `chantier open <cr> --default-branch main`, the file changed, then the commands shown

```text
hosts:
  t3code:
    roles:
      foreman:
        model: claudeAgent/claude-opus-5-5
        effort: high
$ chantier open <cr> --default-branch main -> exit 0 
then: chantier.yaml removed
$ chantier playbook -> exit 0 
foreman: model=claude-sonnet-5-5 (claude-sonnet-5-5, claude-sonnet-5-5) effort=medium
$ chantier playbook --batch batch-01 -> exit 0 
foreman: model=claudeAgent/claude-opus-5-5 (claudeAgent/claude-opus-5-5, claudeAgent/claude-opus-5-5) [repository] effort=high [repository]
$ chantier foreman set local_foreman_t --epoch 1 -> exit 0; `team:` lines naming foreman: []; team lines: 0 
$ chantier take CR-101 --epoch 1 -> exit 0; `team:` lines naming foreman: []; team lines: 0 
$ chantier handoff CR-101 -> exit 0; `team:` lines naming foreman: []; team lines: 0
```

### batch t3code opened on the shipped default

SHA: 82429e9
Command: `chantier file a`, a spec written, `chantier open <cr> --default-branch main`, the file changed, then the commands shown

```text
$ chantier open <cr> --default-branch main -> exit 0 
then: chantier.yaml written with model: claudeAgent/claude-opus-5-5, effort: high
$ chantier playbook -> exit 0 
foreman: model=claudeAgent/claude-opus-5-5 (claudeAgent/claude-opus-5-5, claudeAgent/claude-opus-5-5) [repository] effort=high [repository]
$ chantier playbook --batch batch-01 -> exit 0 
foreman: model=claude-sonnet-5-5 (claude-sonnet-5-5, claude-sonnet-5-5) effort=medium
```

### batch copilot opened with a configured Foreman

SHA: 82429e9
Command: `chantier file a`, a spec written, `chantier open <cr> --default-branch main`, the file changed, then the commands shown

```text
hosts:
  copilot:
    roles:
      foreman:
        model: claude-opus-5.5
$ chantier open <cr> --default-branch main -> exit 0 
then: chantier.yaml removed
$ chantier playbook -> exit 0 
foreman: model=claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5)
$ chantier playbook --batch batch-01 -> exit 0 
foreman: model=claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) [repository]
$ chantier foreman set local_foreman_t --epoch 1 -> exit 0; `team:` lines naming foreman: []; team lines: 0 
$ chantier take CR-101 --epoch 1 -> exit 0; `team:` lines naming foreman: []; team lines: 0 
$ chantier handoff CR-101 -> exit 0; `team:` lines naming foreman: []; team lines: 0
```

### batch copilot opened on the shipped default

SHA: 82429e9
Command: `chantier file a`, a spec written, `chantier open <cr> --default-branch main`, the file changed, then the commands shown

```text
$ chantier open <cr> --default-branch main -> exit 0 
then: chantier.yaml written with model: claude-opus-5.5
$ chantier playbook -> exit 0 
foreman: model=claude-opus-5.5 (claude-opus-5.5, Claude Opus 5.5) [repository]
$ chantier playbook --batch batch-01 -> exit 0 
foreman: model=claude-sonnet-5.5 (claude-sonnet-5.5, Claude Sonnet 5.5)
```

## Board: config view and save

SHA: 82429e9
Command: `uv run --project <worktree> chantier --project <vm>/s/projects/p board serve --port 0 --stop-idle` (host background task),
then `POST /api/v1/call/config.get` and `config.put` with the header `X-Chantier-Board-Key: <key>`.

```text
board: pid 29356 port 65036
served source: /chantier.worktrees/batch-34-CR-581/skills/chantier/scripts/cli/src/chantier
config.get -> 200 ok True 
[claude] foreman rows: 1: {"role": "foreman", "session": true, "start": "session", "tools": null, "agent.effective": null, "model.effective": {"id": "claude-sonnet-5-5", "name": "Claude Sonnet 5.5"}, "escalation.allowed": false, "has_description": true}
[claude] other session rows: []
[copilot] foreman rows: 1: {"role": "foreman", "session": true, "start": "session", "tools": null, "agent.effective": null, "model.effective": {"id": "claude-sonnet-5.5", "name": "Claude Sonnet 5.5"}, "escalation.allowed": false, "has_description": true}
[copilot] other session rows: []
[t3code] foreman rows: 1: {"role": "foreman", "session": true, "start": "session", "tools": null, "agent.effective": null, "model.effective": {"id": "claude-sonnet-5-5", "name": "claude-sonnet-5-5"}, "escalation.allowed": false, "has_description": true}
[t3code] other session rows: []
config file before: False

config.put {"host": "claude", "role": "foreman", "key": "model", "value": "claude-opus-5-5"} -> 200 ok True 
answer journal: ['foreman.model = claude-opus-5-5 (claude)']
row after: {"id": "claude-opus-5-5", "name": "Claude Opus 5.5"} start session

config.put {"host": "copilot", "role": "foreman", "key": "model", "value": "claude-opus-5.5"} -> 200 ok True 
answer journal: ['foreman.model = claude-opus-5.5 (copilot)']
row after: {"id": "claude-opus-5.5", "name": "Claude Opus 5.5"} start session

config.put {"host": "t3code", "role": "foreman", "key": "model", "value": "claudeAgent/claude-opus-5-5"} -> 200 ok True 
answer journal: ['foreman.model = claudeAgent/claude-opus-5-5 (t3code)']
row after: {"id": "claudeAgent/claude-opus-5-5", "name": "claudeAgent/claude-opus-5-5"} start session

projects/p/chantier.yaml:
hosts:
  claude:
    roles:
      foreman:
        model: claude-opus-5-5
  copilot:
    roles:
      foreman:
        model: claude-opus-5.5
  t3code:
    roles:
      foreman:
        model: claudeAgent/claude-opus-5-5

projects/p/changes/forge-journal.jsonl:
{"v":2,"seq":1,"t":"2026-12-08T18:51:08Z","type":"config@1","source":"board","audience":["project"],"key":"hosts.claude.roles.foreman.model","old":"claude-sonnet-5-5","new":"claude-opus-5-5","batch":null}
{"v":2,"seq":2,"t":"2026-12-08T18:51:09Z","type":"config@1","source":"board","audience":["project"],"key":"hosts.copilot.roles.foreman.model","old":"claude-sonnet-5.5","new":"claude-opus-5.5","batch":null}
{"v":2,"seq":3,"t":"2026-12-08T18:51:10Z","type":"config@1","source":"board","audience":["project"],"key":"hosts.t3code.roles.foreman.model","old":"claude-sonnet-5-5","new":"claudeAgent/claude-opus-5-5","batch":null}

config.put {"host": "claude", "role": "foreman", "key": "agent", "value": "mine"} -> 409 ok False "projects/p/chantier.yaml:6: role \"foreman\": \"agent\" is not set on a session, which is not an agent: one of model, effort"
file unchanged: True

config.put {"host": "claude", "role": "foreman", "key": "escalation", "value": "claude-opus-5-5"} -> 409 ok False "projects/p/chantier.yaml:6: role \"foreman\": \"escalation\" is not set on a session, which is not an agent: one of model, effort"
file unchanged: True
```

## Board stopped

SHA: 82429e9
Command: `POST /api/v1/call/server.stop` with `X-Chantier-Board-Key: <key>`, then a read of `server.json` and a connect to the port.

```text
-> 200 True None
server entry present: False | port 65036 answers: False
background task: exited with code 0
```

## Not looked at

- The web page itself (the Models tab's rendering of the row): only the view's data over the API.
- A real Foreman start on any host with the printed model and effort.
- Aside, not a cell: `chantier init` on the scratch surface, run before the board started, was refused
  (`init: the surface's writer is not running: nothing written; ...`); nothing in the cells depends on it.

VERIFIED
