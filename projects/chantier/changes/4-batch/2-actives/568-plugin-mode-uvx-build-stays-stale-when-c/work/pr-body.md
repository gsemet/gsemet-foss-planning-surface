## Summary

A project that runs chantier in plugin mode from a checkout of chantier (`uvx --from "<plugin root>" chantier …`) could run old code: uv builds a copy of the code and keeps it until `pyproject.toml` changes, while the cards beside it are read live. Such a call now runs the code the checkout holds, with no version bump, no cache command and no other step.

## Deliverables

The wheel built from a git checkout now holds a path to the checkout's source instead of a copy of the code:

```mermaid
flowchart TD
  U["uvx --from (source) chantier"] --> H["scripts/hatch_build.py"]
  H -->|"root holds .git and no CACHEDIR.TAG on it or above"| P["_chantier_checkout.pth"]
  H -->|"any other source"| C["copy of the chantier package, as before"]
  P --> S["skills/chantier/scripts/cli/src of the checkout, read at each start"]
```

| Source of the build | Before | After |
| --- | --- | --- |
| A checkout of chantier (a linked worktree too) | a copy, stale until `pyproject.toml` changes | a path to its source: each new process runs what it holds |
| A host's plugin copy (no `.git`) | a copy | a copy |
| `git+https://…` / `git+file://…` (a checkout inside uv's cache) | a copy | a copy |
| The checkout's own development environment (editable install) | a path to its source | unchanged |

A printed line edited in a throwaway clone, with no version change, in a throwaway uv cache. `help` stands for `uvx --from <clone> chantier --skill <clone>/skills/chantier help`, first line only:

```text
# before, at c584454
$ help      topics: 193; …
# edit the line to "topics one:"
$ help      topics: 193; …          <- the OLD line

# after, at 33a8fb0
$ help      topics: 193; …
# edit the line to "topics one:"
$ help      topics one: 193; …      <- the NEW line
$ uv sync --locked --project <clone>                 -> exit 0
# edit the line to "topics twice:"
$ uv sync --locked --check --project <clone>         Would make no changes -> exit 0
$ help      topics twice: 193; …
$ git -C <clone> status --short
  M skills/chantier/scripts/cli/src/chantier/commands/help.py
```

The heart of the build hook (an excerpt; the copy branch is left out):

```python
cached = any((folder / "CACHEDIR.TAG").exists() for folder in (root, *root.parents))
if (root / ".git").exists() and not cached:
    # pth: a temporary file, added to the wheel as _chantier_checkout.pth
    pth.write_text(f"import sys; sys.path.append({str(source)!a})\n", encoding="ascii")
```

## Blast radius

How the CLI is packaged changes for every project that runs it through `uvx`; no data or command changes. A plain `git revert` restores the copy, and the revert itself rebuilds each cached build because it changes `pyproject.toml`.

Grade: 2

## Autonomous decisions

- Only the stale `uvx` build of a checkout is addressed.
- A `.git` entry (folder or file) is the mark of a checkout; a git checkout inside a cache folder (`CACHEDIR.TAG`) is not one, so `git+` sources stay copies.
- A board, writer, hub or watcher started from a checkout reads the live checkout, with no new notice and no automatic restart.
- A plugin-mode run and a development run of one checkout count as the same build.
- Plugin-mode runs write `__pycache__` folders (ignored by git) in the checkout, as development runs do.
- Only uv is supported: a wheel built directly from a git checkout holds only a path, which works only on that machine while the checkout stays there.
- The `.pth` file uses an `import` line, which reads any path (accents included) on Python 3.11, although Python 3.15 deprecates such lines (see Known gaps).
- The copy is filled file by file, so that no bytecode is copied.
- One text the specification did not list, the row describing the Claude Code allow rule for `uvx`, was updated because the change made it wrong.
- The new scenario case downloads packages into its own empty uv cache; it asks `git+file://` for the exact commit, because a shallow clone (as in CI) has no default branch.

## Known gaps

- Python's `site.py` as of 3.15 says `import` lines in `.pth` files are deprecated and ignored from Python 3.18: a checkout's plugin build would then fail to import there. A plain path line, or a later change of mechanism, would close it.
- A copy built from a folder with no `.git` no longer applies `.gitignore` or the build tool's default exclusions under the package folder: a stray ignored file there would now be copied (bytecode is still left out). A clean folder gives the same wheel as before.
- `pip` and `pipx` installs from a git URL were not tried and may not import.
- The end-to-end scenario ran on Linux (in CI) only, not on Windows, at this head. The full Windows run is left to the top of the stack of pull requests.
- macOS was not tried by hand; it is covered by the CI `just check` job alone.

<details>
<summary>Details</summary>

## Changes

- `pyproject.toml`: the wheel no longer selects the package; it sets `bypass-selection`, `dev-mode-dirs` and a custom build hook.
- `scripts/hatch_build.py` (new): the build hook.
- `AGENTS.md`, `CONTRIBUTING.md`, `skills/chantier/references/topics/board-restart.md`: the texts that stated the cached build now state the live checkout.
- `skills/chantier/references/hosts/claude-code.md`: the row of the `uvx` allow rule now says that, for a checkout, the rule lets through the checkout's code as it stands at each call.
- `skills/chantier/scripts/cli/tests/test_launch_modes.py`: the test of those texts follows them.
- `scenario/run_scenario.py`, `scenario/README.md`: one new case, `checkout_build`, in the `parallel` unit.

## Human decisions

- The owner ordered the fix of the stale build, and asked that open points be decided with the cautious default, without further questions.

## Impacts

- Every project that runs chantier from this checkout runs its code as it stands, as it already reads its cards.
- Each cached plugin build of a checkout is rebuilt once at its next call; the checkout's `uv sync --locked --check` reports "outdated" once, then stays green after code edits.
- A change of dependencies still rebuilds.
- No visual change.

## Test plan

- [x] New or changed tests at `33a8fb0`: the test of the texts fails over the base's texts (1 failed, 5 passed); the new scenario case passes in CI's `parallel` unit (319 of 319 checks, 311 on the base), and the behaviour it checks fails on the base (Deliverables, "before")
- [x] Local gates at `33a8fb0` (carried from `fb9e342`): `just check` pass (3592 passed, 39 skipped), Windows
- [x] Evidence: before at `c584454`, after at `33a8fb0` (Deliverables, and the cases below)
- [x] Review: approved at `33a8fb0` (carried from `fb9e342`)
- [x] Verified at `33a8fb0`
- [x] CI green at `33a8fb0`: `just check` (Linux, macOS, Windows), `just scenario` and `just eval-dry-run` (Linux)

The other cases, at `33a8fb0`, run on Windows 11 with uv 0.13.6, in throwaway uv caches and clones (`<v>`, `<w>`: throwaway folders; `help x` is the call above on the clone `<v>/x`):

```text
# the wheel of a copy with no .git
$ uv build --wheel <head copy, no .git>     -> 586 files
$ uv build --wheel <base copy, no .git>     -> 586 files
only in one: none; different content (RECORD aside): none; .pth files: none

# linked worktree <v>/w (.git is a file)
$ help w                      topics: 193; …
# edit
$ help w                      topics one: 193; …

# two checkouts <v>/x and <v>/y, each edited
$ help x                      topics first: 193; …
$ help y                      topics second: 193; …
$ help x                      topics first: 193; …

# transition: clone <v>/t at c584454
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

A path with a space and an accent, and `git+` sources. The folder is deep, so git was allowed long paths by each command's environment only (`GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.longpaths GIT_CONFIG_VALUE_0=true`):

```text
# checkout <w>/é c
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

## Internal references

- CR-568 plugin-mode-uvx-build-stays-stale-when-c

</details>
