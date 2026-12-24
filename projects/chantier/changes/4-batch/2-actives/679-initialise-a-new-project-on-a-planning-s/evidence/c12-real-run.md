# CR-679 C12: real run

Head `78921b14e04feb7af8bb17c70c0724982b9a0d84`. Real CLI of the worktree, real `gh`, public GitHub remote; `<scratch>` is a temporary surface, never the owner's.

## init --remote https://github.com/octocat/Hello-World (exit 0)

```text
created projects/ in <scratch>/s, taken as the planning surface
created projects/Hello-World/project.md
created projects/Hello-World/checkout.yml
created projects/Hello-World/chantier.yaml
created projects/Hello-World/changes/1-inbox
created projects/Hello-World/changes/2-backlog
created projects/Hello-World/changes/3-ready
created projects/Hello-World/changes/4-batch/1-pending
created projects/Hello-World/changes/4-batch/2-actives
created projects/Hello-World/changes/4-batch/3-done
created projects/Hello-World/changes/5-archives
created projects/Hello-World/changes/6-trash
propose <scratch>/Hello-World/AGENTS.md: the surface has no origin, which the `- planning:` line needs: add one, then run init again
propose README.md: | [Hello-World](projects/Hello-World/project.md) | <description> |
left: clone missing: on the user's yes, run git clone https://github.com/octocat/Hello-World "<scratch>/Hello-World"
left: planning sync not running: what was written is not published until a Chantier Board starts
planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
```

## preflight, the missing-clone line, before the clone (exit 2)

```text
P8 FAIL no clone of the project at <scratch>/Hello-World (remote https://github.com/octocat/Hello-World): clone it there
```

## the printed git clone, as printed (exit 0)

```text
Cloning into '<scratch>/Hello-World'...
```

## init again (exit 0)

```text
exists  projects/Hello-World/project.md
exists  projects/Hello-World/checkout.yml
exists  projects/Hello-World/chantier.yaml
exists  projects/Hello-World/changes/1-inbox
exists  projects/Hello-World/changes/2-backlog
exists  projects/Hello-World/changes/3-ready
exists  projects/Hello-World/changes/4-batch/1-pending
exists  projects/Hello-World/changes/4-batch/2-actives
exists  projects/Hello-World/changes/4-batch/3-done
exists  projects/Hello-World/changes/5-archives
exists  projects/Hello-World/changes/6-trash
propose <scratch>/Hello-World/AGENTS.md: the surface has no origin, which the `- planning:` line needs: add one, then run init again
propose README.md: | [Hello-World](projects/Hello-World/project.md) | <description> |
left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
left: planning sync not running: what was written is not published until a Chantier Board starts
planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
```

Second run changed no byte of the surface: True

## validate (exit 0)

```text
no error, no gap (0 CRs)
```

## playbook (exit 0)

```text
playbook: projects/Hello-World/chantier.yaml, valid, host t3code
offered: not told (pass --offered <provider>/<model>)
board-griller: agent=board-griller model=claude-opus-5-6 next=gemini-4-neon, gpt-6.2-astra
coder: agent=coder model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-sol escalation=claude-opus-5-6 next=gemini-4-neon, gpt-6.2-astra
conflict-resolver: agent=conflict-resolver model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra escalation=claude-opus-5-6 next=gemini-4-neon, gpt-6.2-astra
cr-driver: agent=cr-driver model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra effort=medium
debugger: agent=debugger model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra escalation=claude-opus-5-6 next=gemini-4-neon, gpt-6.2-astra
demo-driver: agent=demo-driver model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra effort=medium
inspector: agent=inspector model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-sol
investigator: agent=investigator model=claude-sonnet-5-6 next=gemini-4-hydrogen, gpt-5.6-luna
pruning-driver: agent=pruning-driver model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra effort=medium
qa-driver: agent=qa-driver model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra effort=medium
release-driver: agent=release-driver model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra effort=medium
retro-critic: agent=retro-critic model=claude-fable-5-2 next=gemini-4-neon, gpt-6.2-astra, claude-opus-5-6, gpt-6.1-sol effort=medium
spec-critic: agent=spec-critic model=claude-fable-5-2 next=gemini-4-neon, gpt-6.2-astra, claude-opus-5-6, gpt-6.1-sol
spec-writer: agent=spec-writer model=claude-opus-5-6 next=gemini-4-neon, gpt-6.2-astra
stack-driver: agent=stack-driver model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra effort=medium
study-reviewer: agent=study-reviewer model=claude-fable-5-2 next=gemini-4-neon, gpt-6.2-astra, claude-opus-5-6, gpt-6.1-sol effort=medium
verifier: agent=verifier model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra
foreman: model=claude-sonnet-5-6 next=gemini-4-carbon, gpt-6.1-terra effort=medium
researcher: model=claude-opus-5-6 next=gemini-4-neon, gpt-6.2-astra effort=high
long gate: none named in chantier.yaml (long_gate.commands)
timing: T3 Code subagent: cache TTL 5 min, CI re-runs 1
timing: T3 Code session: steering wake 30 min, cache TTL 5 min
timing: T3 Code session: steering wake 30 min is above the cache TTL 5 min: each wake starts cold
limits: specifying 4, markers 0; batch slots 4
context: autocompact 300000, maximum 400000
events: wake every 20s
demo-driver prompt, first line: chantier demo-driver for the Chief of Staff, in the project <scratch>/Hello-World.
retro-critic prompt, first line: chantier retro-critic for the Chief of Staff, in the project <scratch>/Hello-World.
spec-critic prompt, first line: chantier spec-critic for the Chief of Staff, in the project <scratch>/Hello-World.
spec-writer prompt, first line: chantier spec-writer for the Chief of Staff, in the project <scratch>/Hello-World.
escalate: coder claude-opus-5-6; conflict-resolver claude-opus-5-6; debugger claude-opus-5-6
```

## Repo.find on the project (exit 0)

```text
clone <scratch>/Hello-World
worktrees <scratch>/Hello-World.worktrees
archive_in_pr False
```

## project.md

```markdown
# Hello-World

Replace this line with the project's description.

## Repository

- Remote: [octocat/Hello-World](https://github.com/octocat/Hello-World)
- Default branch: `master`.
- Checkout: [checkout.yml](checkout.yml)
- Archive in the PR: no

## Rules for changes

The project's own `AGENTS.md` rules every change.
```

## checkout.yml

```yaml
repo: ../../../Hello-World/
worktrees: ../../../Hello-World.worktrees/
```
