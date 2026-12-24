# CR-659: before and after

Before: base `1c95153` (origin/main). After: head `7851dd1`.
State: a project whose `AGENTS.md` declares `- planning: https://github.com/acme/surface, projects/demo`,
a local clone of that surface beside it (ssh `origin`), an empty in-project planning folder, no `--project`.
Reproduce: `python -I ../pairs.py <CR>/work/scratch <head worktree> <base worktree> <this folder>`.
Paths: S the scratch folder, W the head worktree.
No screenshot: the change is plain text lines of the CLI, quoted here.

## open

Before:

```text
exit 0
opened batch-01 on claude: no CR, paused, 4 slots, parallel, steering foreman
next: complete the brief .agents/changes/4-batch/brief.md, then start the Foreman: its first step is `brief foreman --batch <b> --epoch <n>` (direct mode: steer it yourself); each CR joins it by `order add --note <folder> --batch batch-01`
batch.json in the repository: yes
```

After:

```text
exit 2
error: open: this project plans in the surface https://github.com/acme/surface, projects/demo (AGENTS.md), and its own .agents/changes/ is empty: no batch is opened there; use: uvx --from "W" chantier --skill "W/skills/chantier" --project "S/v/<case>/s/projects/demo" open
batch.json in the repository: no
```


## preflight

Before:

```text
exit 0
P6 ok   in the main checkout of p
P7 ok   not a linked worktree
preflight passed
batch.json in the repository: no
```

After:

```text
exit 0
P6 ok   in the main checkout of p
P7 ok   not a linked worktree
P6 warn this project plans in the surface https://github.com/acme/surface, projects/demo (AGENTS.md), and no --project was given; use: uvx --from "W" chantier --skill "W/skills/chantier" --project "S/v/<case>/s/projects/demo" preflight
preflight passed
batch.json in the repository: no
```


## brief coder

Before:

```text
exit 0
stdout| chantier coder for <cr> "<title>" of batch <batch>, in the project S/v/<case>/p.
stdout| Read S/v/<case>/p/.git/chantier/briefs/p/none/none-coder.md whole, first.
batch.json in the repository: no
```

After:

```text
exit 0
stdout| chantier coder for <cr> "<title>" of batch <batch>, in the project S/v/<case>/p.
stdout| Read S/v/<case>/p/.git/chantier/briefs/p/none/none-coder.md whole, first.
stderr| warning: this project plans in the surface https://github.com/acme/surface, projects/demo (AGENTS.md), and no --project was given; use: uvx --from "W" chantier --skill "W/skills/chantier" --project "S/v/<case>/s/projects/demo" brief coder
batch.json in the repository: no
```
