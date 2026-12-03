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

## 4. A path with a space and an accent, and `git+` sources, at the head

A supplementary run at `33a8fb0f`. `<w>` is a new throwaway folder, the uv cache `<w>/u` (new and
empty). The folder is deep, so git was allowed long paths for these throwaway calls only, by the
environment of each command (no git config written):

```text
GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.longpaths GIT_CONFIG_VALUE_0=true
```

```text
# checkout <w>/é c at 33a8fb0f
$ uvx --from "<w>/é c" chantier --skill "<w>/é c/skills/chantier" help
  topics: 193; …
# edit: "topics one:" (no version change)
$ same call
  topics one: 193; …                                     <- NEW line
$ uvx --from "<w>/é c" python -c <print the .pth>
  ascii: True | import sys; sys.path.append('<w>\\\xe9 c\\skills\\chantier\\scripts\\cli\\src')
$ same help call with --python 3.11                      topics one: 193; …
# edit: "topics twice:"
$ same help call with --python 3.11                      topics twice: 193; …
$ git -C "<w>/é c" status --short
  M skills/chantier/scripts/cli/src/chantier/commands/help.py

# git+ sources stay copies (<w>/k: a clone at the head)
# <probe> prints: the folder holding the imported package, the number of
# _chantier_checkout.pth files on the path, the number of files in the package
$ uvx --from git+file:///<w>/k@33a8fb0f69a05d7b5b9686a47a96272c65476974 python -c <probe>
  in site-packages
  checkout_pth 0
  files 581
$ uvx --from git+https://github.com/gsemet/chantier@33a8fb0f69a05d7b5b9686a47a96272c65476974 python -c <probe>
  in site-packages
  checkout_pth 0
  files 581
```

581 is the number of files git tracks in the package at the head.
