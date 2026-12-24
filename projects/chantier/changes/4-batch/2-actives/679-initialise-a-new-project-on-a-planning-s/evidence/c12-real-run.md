# C12: a real run on a temporary surface

Head `824f590550406153d133657ef2df7251531373c4`. Public remote
`https://github.com/octocat/Hello-World` (default branch `master`), real GitHub, the real `gh`
(logged in), the worktree's code, no planning sync. `<scratch>` stands for a temporary folder,
removed after. Each case is a fresh `git init` surface at `<scratch>/<case>/s` whose `origin` is a
made-up URL that nothing contacts.

- `c12`: `init --remote`, the printed `git clone` run as printed, `init` again.
- `b1`, `b2`, `b3`: a clone already at `../../../<name>` and no `checkout.yml`; the first `init`,
  with no `--remote`, reads it.

```text
head 824f590550406153d133657ef2df7251531373c4
git version 2.56.0.windows.4

===== C12
$ chantier --project <scratch>/c12/s/projects/Hello-World init --remote https://github.com/octocat/Hello-World  (exit 0)
  created projects/ in <scratch>/c12/s, taken as the planning surface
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
  propose <scratch>/c12/Hello-World/AGENTS.md: - planning: https://github.com/example/surface.git, projects/Hello-World
  propose README.md: | [Hello-World](projects/Hello-World/project.md) | <description> |
  left: clone missing: on the user's yes, run git clone https://github.com/octocat/Hello-World "<scratch>/c12/Hello-World"
  left: planning sync not running: what was written is not published until a Chantier Board starts
  planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it

running the printed command: git clone https://github.com/octocat/Hello-World "<scratch>/c12/Hello-World"
$ chantier --project <scratch>/c12/s/projects/Hello-World init  (exit 0)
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
  propose <scratch>/c12/Hello-World/AGENTS.md: - planning: https://github.com/example/surface.git, projects/Hello-World
  propose README.md: | [Hello-World](projects/Hello-World/project.md) | <description> |
  left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
  left: planning sync not running: what was written is not published until a Chantier Board starts
  planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
second run changed no byte of the surface: True
--- project.md
# Hello-World

Replace this line with the project's description.

## Repository

- Remote: [octocat/Hello-World](https://github.com/octocat/Hello-World)
- Default branch: `master`.
- Checkout: [checkout.yml](checkout.yml)
- Archive in the PR: no

## Rules for changes

The project's own `AGENTS.md` rules every change.

--- checkout.yml
repo: ../../../Hello-World/
worktrees: ../../../Hello-World.worktrees/

--- chantier.yaml
# The chantier configuration of this project: what a key set here changes for its batches.
# No key is set, so the shipped defaults apply. `/chantier:configure` fills this file.

--- changes/.gitignore exists: True

===== C2 on that project
validate: exit 0; no error, no gap (0 CRs)
playbook: exit 0; playbook: projects/Hello-World/chantier.yaml, valid, host t3code
clone <scratch>/c12/Hello-World
worktrees <scratch>/c12/Hello-World.worktrees
archive_in_pr False

===== clone beside the surface: b1: folder, project and repository same name
$ chantier --project <scratch>/b1/s/projects/Hello-World init  (exit 0)
  created projects/ in <scratch>/b1/s, taken as the planning surface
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
  propose <scratch>/b1/Hello-World/AGENTS.md: - planning: https://github.com/example/surface.git, projects/Hello-World
  propose README.md: | [Hello-World](projects/Hello-World/project.md) | <description> |
  left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
  left: planning sync not running: what was written is not published until a Chantier Board starts
  planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
--- project.md
# Hello-World

Replace this line with the project's description.

## Repository

- Remote: [octocat/Hello-World](https://github.com/octocat/Hello-World)
- Default branch: `master`.
- Checkout: [checkout.yml](checkout.yml)
- Archive in the PR: no

## Rules for changes

The project's own `AGENTS.md` rules every change.

--- checkout.yml
repo: ../../../Hello-World/
worktrees: ../../../Hello-World.worktrees/


===== clone beside the surface: b2: clone named as the project folder, not as the repository
$ chantier --project <scratch>/b2/s/projects/hw init  (exit 0)
  created projects/ in <scratch>/b2/s, taken as the planning surface
  created projects/hw/project.md
  created projects/hw/checkout.yml
  created projects/hw/chantier.yaml
  created projects/hw/changes/1-inbox
  created projects/hw/changes/2-backlog
  created projects/hw/changes/3-ready
  created projects/hw/changes/4-batch/1-pending
  created projects/hw/changes/4-batch/2-actives
  created projects/hw/changes/4-batch/3-done
  created projects/hw/changes/5-archives
  created projects/hw/changes/6-trash
  propose <scratch>/b2/hw/AGENTS.md: - planning: https://github.com/example/surface.git, projects/hw
  propose README.md: | [hw](projects/hw/project.md) | <description> |
  left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
  left: planning sync not running: what was written is not published until a Chantier Board starts
  planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
--- project.md
# hw

Replace this line with the project's description.

## Repository

- Remote: [octocat/Hello-World](https://github.com/octocat/Hello-World)
- Default branch: `master`.
- Checkout: [checkout.yml](checkout.yml)
- Archive in the PR: no

## Rules for changes

The project's own `AGENTS.md` rules every change.

--- checkout.yml
repo: ../../../hw/
worktrees: ../../../hw.worktrees/


===== clone beside the surface: b3: clone named as the repository of project.md's Remote: line
$ chantier --project <scratch>/b3/s/projects/other init  (exit 0)
  exists  projects/other/project.md
  created projects/other/checkout.yml
  created projects/other/chantier.yaml
  created projects/other/changes/1-inbox
  created projects/other/changes/2-backlog
  created projects/other/changes/3-ready
  created projects/other/changes/4-batch/1-pending
  created projects/other/changes/4-batch/2-actives
  created projects/other/changes/4-batch/3-done
  created projects/other/changes/5-archives
  created projects/other/changes/6-trash
  propose <scratch>/b3/Hello-World/AGENTS.md: - planning: https://github.com/example/surface.git, projects/other
  propose README.md: | [other](projects/other/project.md) | <description> |
  left: no long gate command: the clone's root chantier.yaml has no long_gate.commands; see help init-checks
  left: planning sync not running: what was written is not published until a Chantier Board starts
  planning sync: not running: written on this machine, not published; a Chantier Board started later publishes it
--- project.md
# other

- Remote: [octocat/Hello-World](https://github.com/octocat/Hello-World)

--- checkout.yml
repo: ../../../Hello-World/
worktrees: ../../../Hello-World.worktrees/
```
