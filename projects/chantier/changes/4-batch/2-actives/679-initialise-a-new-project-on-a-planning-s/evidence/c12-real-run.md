# C12: a real run on a temporary surface

Public remote `https://github.com/octocat/Hello-World`, the real `gh` (logged in), the worktree's
code, no planning sync. `<scratch>` stands for a temporary folder, removed after. The surface's
`origin` is a made-up URL that nothing contacts.

## 1. `chantier --project <scratch>/surface/projects/Hello-World init --remote https://github.com/octocat/Hello-World` (exit 0)

```text
created projects/ in <scratch>/surface, taken as the planning surface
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
propose <scratch>/Hello-World/AGENTS.md: - planning: https://github.com/example/planning-surface.git, projects/Hello-World
propose README.md: | [Hello-World](projects/Hello-World/project.md) | <description> |
left: clone missing: on the user's yes, run git clone https://github.com/octocat/Hello-World "<scratch>/Hello-World"
left: planning sync not running: what was written is not published until a Chantier Board starts
planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
```

## 2. `git clone https://github.com/octocat/Hello-World "<scratch>/Hello-World"`, then `init` again with no `--remote` (exit 0)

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
propose <scratch>/Hello-World/AGENTS.md: - planning: https://github.com/example/planning-surface.git, projects/Hello-World
propose README.md: | [Hello-World](projects/Hello-World/project.md) | <description> |
left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
left: planning sync not running: what was written is not published until a Chantier Board starts
planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
```

## `project.md` and `checkout.yml` as created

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

```yaml
repo: ../../../Hello-World/
worktrees: ../../../Hello-World.worktrees/
```
