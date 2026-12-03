# CR-568: before and after

Before: `c5844541` (base). After: `33a8fb0f` (head). Windows 11, uv 0.13.6, Python 3.15.2.
`<v>` is a throwaway folder; the uv cache was `<v>/u` (new and empty at the start); `PYTHONPATH`,
`CHANTIER_SKILL_DIR` and `VIRTUAL_ENV` were unset. `<x>` is a throwaway clone `<v>/<x>`.
`help <x>` stands for `uvx --from <v>/<x> chantier --skill <v>/<x>/skills/chantier help`; only its
first line is shown, cut at `…`. "edit" changes that line in the clone's source, with no version
change.

## 1. Before and after

```text
# base c5844541, clone <v>/b
$ help b                      topics: 193; …
# edit: "topics one:"
$ help b                      topics: 193; …            <- OLD line

# head 33a8fb0f, clone <v>/a
$ help a                      topics: 193; …
# edit: "topics one:"
$ help a                      topics one: 193; …        <- NEW line
$ uv sync --locked --project <v>/a                      -> exit 0
# edit: "topics twice:"
$ uv sync --locked --check --project <v>/a              Would make no changes -> exit 0
$ help a                      topics twice: 193; …
$ git -C <v>/a status --short
  M skills/chantier/scripts/cli/src/chantier/commands/help.py
```

## 2. The wheel of a copy with no `.git`

```text
$ uv build --wheel <head copy, no .git>     -> 586 files
$ uv build --wheel <base copy, no .git>     -> 586 files
only in one: none; different content (RECORD aside): none; .pth files: none
```

The wheel of a git checkout of the head holds `_chantier_checkout.pth` and the `dist-info` files
only.

## 3. Cases at the head

```text
# linked worktree <v>/w (.git is a file)
$ help w                      topics: 193; …
# edit
$ help w                      topics one: 193; …

# two checkouts <v>/x and <v>/y, each edited
$ help x                      topics first: 193; …
$ help y                      topics second: 193; …
$ help x                      topics first: 193; …

# transition: clone <v>/t at c5844541
$ help t                      topics: 193; …
# edit: "topics one:"
$ help t                      topics: 193; …            <- stale
$ uv sync --locked --project <v>/t                      -> exit 0
$ git -C <v>/t checkout --detach 33a8fb0f
$ uv sync --locked --check --project <v>/t              The environment is outdated -> exit 1
$ uv sync --locked --project <v>/t                      -> exit 0
$ uv sync --locked --check --project <v>/t              Would make no changes -> exit 0
$ help t                      topics one: 193; …        <- the old build is replaced
# edit: "topics twice:"
$ help t                      topics twice: 193; …

# added dependency, clone <v>/d
$ uvx --from <v>/d python -c "import six, …"            ModuleNotFoundError -> exit 1
# add "six==1.17.0" to the dependencies of <v>/d/pyproject.toml
$ uvx --from <v>/d python -c "import six, …"            Built chantier @ file:///<v>/d … six 1.17.0
# edit: "topics one:"
$ help d                      topics one: 193; …
```

**Not captured: a checkout in a path with a space and an accent.** `git clone` into `<v>/é c`
failed on Windows' path length, before any build:

```text
error: unable to create file docs/demo/projects/mobile-app/changes/5-archives/260612-1030-34-accessible-buttons/03-change-spec.md: Filename too long
fatal: unable to checkout working tree
```

Only the mechanism was tried, apart from any checkout: an `import` line in the hook's own format,
pointing at a folder `é b`, read by Python 3.11.18.
