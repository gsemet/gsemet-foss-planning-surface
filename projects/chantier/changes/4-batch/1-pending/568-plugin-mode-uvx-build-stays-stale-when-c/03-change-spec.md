# A plugin-mode call from a checkout runs the code the checkout holds

## Goal

A project that runs chantier in plugin mode from a checkout of chantier
(`uvx --from "<plugin root>" chantier --skill "<skill folder>"`) gets the CLI that the checkout
holds at the time of the call, with no version bump, no cache command and no other step.

Today uv builds a wheel that copies the code and keeps it until `pyproject.toml` changes. The
cards are read live while the CLI stays old. Eval run 7 (real-foreman, T3 Code, Windows,
2026-12-03) ran a build of `55ae4bba` while the head under test was `36f7d4b`, so none of that
head's CLI fixes ran; eval run 6 met a stale build too.

The effect the owner is told: every project that runs chantier from this checkout runs its code
as it stands, as it already reads its cards.

The owner's order (2026-12-03): « Ok corrige ». For open points: « Stop les questions », each
decided with the cautious default, taken for the owner.

## What the study found

Every line below comes from a command run on Windows 11, in a throwaway uv cache and a throwaway
clone of the checkout (head `0abd6260`), on uv 0.13.6 (this machine's) and on uv 0.13.12 (the
current one, 2026-12-01). The call was `uvx --from <clone> chantier --skill <clone>/skills/chantier
help` after an edit of a printed line, with no version bump. "Dev check" is
`uv sync --locked --check --project <clone>`, run after a sync and then one more code edit.

| Tried | New code served | Dev check | uv |
| --- | --- | --- | --- |
| Nothing (today) | no | green | both |
| `--refresh`, `--refresh-package chantier`, `--reinstall` | no | not run | both |
| `tool.uv.cache-keys`, a `file` glob over the package's source | yes, by a rebuild | **exit 1** | both |
| `cache-keys`, `dir` on the package folder | no | not run | 0.13.6 |
| `cache-keys`, `git = { commit = true }` | only after a commit | **exit 1** after the commit | 0.13.6 |
| A build that points at the checkout's source (below) | yes, with no rebuild | green | both |

CR-562's proofs (uv 0.13.6) add: `--no-cache` serves the new code for its own call only, and
touching `pyproject.toml` rebuilds but outdates the checkout's venv.

`cache-keys`, uv's documented setting, was studied first. It is refused: uv reads the same keys for
the dev mode's editable install, so a key that sees a code change also fails the dev check, which
the answers forbid (Q3).

The remedy therefore works without breaking Q3, and the fallback plan of Q7 (only telling the
staleness) is not used.

## The remedy

The wheel built from a checkout of chantier holds no copy of the code: it holds one `.pth` file
that adds the checkout's `skills/chantier/scripts/cli/src` to the Python path. uv still caches that
wheel; its content stays right because it is only a path. Python then reads the checkout at each
start. The wheel built from anything else is the same copy as today.

A "checkout of chantier" for the build is a source root that:

- holds `.git` (a folder, or a linked worktree's file), the project's existing mark of its own
  checkout (Q11); and
- is not inside a cache folder: neither the root nor any parent of it holds `CACHEDIR.TAG`.

The second condition is needed: `uvx --from git+https://…@v<version> chantier` builds from a git
checkout inside uv's cache, which holds `.git`. Without the condition the wheel points into the
cache; with it, the study showed a copy, as today.

Only uv is supported (`AGENTS.md`: one method, `uvx --from <source> chantier`; Q13). So **any**
wheel built from a git checkout outside a cache folder holds only a path, `uv build --wheel` and
`uv tool install` on a checkout included: such a wheel works only on that machine, while the
checkout stays where it is. `pip` and `pipx` installs from a git URL were not tried and may not
import.

## What changes

### 1. `pyproject.toml`

`[tool.hatch.build.targets.wheel]` no longer selects `packages`. It sets `bypass-selection = true`
and `dev-mode-dirs = ["skills/chantier/scripts/cli/src"]` (the dev mode's editable install keeps
the same path entry as today), and a custom build hook:
`[tool.hatch.build.targets.wheel.hooks.custom]`, `path = "scripts/hatch_build.py"`.

No dependency, version, script entry or `tool.uv` setting changes, no `cache-keys` is added, and
`uv.lock` does not change (`uv lock --check` stayed green).

### 2. `scripts/hatch_build.py` (new)

A hatchling build hook, with no dependency beyond the build backend, clean under `just lint`:

- it acts on the `standard` wheel only, never the `editable` one;
- for a checkout (the two conditions above), it adds to the wheel one file,
  `_chantier_checkout.pth`, holding `import sys; sys.path.append(<the src folder>)`, the folder
  written with `ascii()` so the file is plain ASCII whatever the path (spaces and accents tried);
- otherwise, it adds `skills/chantier/scripts/cli/src/chantier` as `chantier`, with no bytecode;
- it writes the `.pth` file in a temporary folder, never in the repository;
- its docstring says why it exists, and that uv does not rebuild for a change to this file alone:
  a change that must reach built wheels also changes `pyproject.toml`.

There is no second path at run time: a checkout whose pointed folder is gone fails to import, and
no older copy is installed that could run in its place.

### 3. Texts that state the cached build

- `AGENTS.md` (the CLI bullet, from "Another project runs chantier from its checkout" to the end
  of that passage) and `CONTRIBUTING.md` (the same paragraph before "Daily work"): replace "a
  build uv caches by version: it changes at each version bump" and what follows from it. The new
  text, identical in both files, says:
  - another project runs chantier from its checkout in plugin mode, a build that points at the
    checkout's source, so each new process runs the code the checkout holds, with no version bump;
    uv builds again only when `pyproject.toml` changes;
  - a process already running (a board, its writer, the forge hub, a watcher) keeps the modules it
    has loaded until it is replaced (for the board, `serve --restart` on the user's yes), and
    anything it loads or serves later (a module, a card, a web client file) comes from the
    checkout as it then stands, with no notice at equal versions;
  - while a chantier dev session holds its seat, watchers of **another** build (a plugin copy,
    another checkout) start no board, and a board of another build is replaced by
    `serve --restart` on the user's yes; a plugin-mode session of the same checkout is the same
    build;
  - the dev session is still told when the board runs another build than its checkout's
    (`server.json` records each entry's `source`).
- `CONTRIBUTING.md`, the numbered item about the CLI: delete "uv caches a local source by its
  version, so even with `--refresh` it can serve an older build (…)" and say instead that the
  plugin build of a checkout points at its source (`scripts/hatch_build.py`), while a host's plugin
  copy is a copy that changes with its version.
- `CONTRIBUTING.md`, the layout tree: the `scripts/` line ("version tooling, run by `just`") also
  names the wheel's build hook, `hatch_build.py`.
- `skills/chantier/references/topics/board-restart.md`: the line "A board started from another
  project's session runs that build for every project, chantier too, with no notice at equal
  versions." becomes one that says: such a board runs that session's build for every project,
  chantier too, with no notice at equal versions; a plugin copy's build stays as built; a
  checkout's build keeps the modules already loaded until restarted, and what it loads or serves
  later comes from the checkout as it then stands.
- `skills/chantier/scripts/cli/tests/test_launch_modes.py`: `STALE_BUILD`, the test that reads it
  (with its docstring and name, which speak of an accepted stale build) and the asserted
  `board-restart.md` sentence follow the new texts.

`docs/web-board.md` and `docs/planning-modes.md` (the `git+https` start) stay true and unchanged.
The dated proof row of `docs/proofs/claude-code.md` stays.

### 4. The scenario: one new case in the `parallel` unit

A new case in `scenario/run_scenario.py`, listed in `UNITS["parallel"]` beside `launcher_modes`
and in `CASES`; no new unit. `launcher_modes` stays offline. The case guards the shipped
`pyproject.toml` and `scripts/hatch_build.py` of the head under test. It uses its own throwaway
`UV_CACHE_DIR` (never the user's cache) and a throwaway `git clone` of the head, outside that
cache:

1. `uvx --from <clone> chantier --skill <clone>/skills/chantier help`;
2. edit a printed line in the clone's source, with no version change;
3. the same call prints the new line;
4. `uv sync --locked --project <clone>`, edit the line again, then
   `uv sync --locked --check --project <clone>` exits 0, and the `uvx` call prints the newest line;
5. `git -C <clone> status --short` lists only the edited source file;
6. on a second copy with no `.git`, the same prime, edit and call still print the old line: a
   plugin copy keeps today's behaviour, and the check can tell a stale build from a fresh one;
7. a build from `git+file://<clone>` in the throwaway cache holds the package copy
   (`chantier` in the environment's site-packages) and no `_chantier_checkout.pth` file.

The case needs the network once to fill its empty cache, and runs on the paths a Windows machine
allows (short temporary folders).

With it:

- `scenario/README.md`, "Coverage": one bullet for the case (a checkout's plugin build serves an
  edit with no version bump, the dev check stays green, a copy with no `.git` and a `git+file://`
  source stay copies), marked `(unit: parallel)`.
- The `parallel` unit's budget (its literal in `UNITS`, and the README's budget table) is raised
  only if the unit's measured run with the case is over it, by the README's own rule.

## Decisions of the answers, and where they are met

- Q1, scope: the stale plugin-mode `uvx` build of a checkout. Nothing else changes.
- Q2, study first, on uv 0.13.6 and the current uv, `cache-keys` first, each claim from a run
  command, in a throwaway cache and copy: the table above.
- Q3, no repository file written at run time: nothing writes a tracked file; the dev check stays
  green after a code change that touches no dependency; no staleness is hidden; no fallback is
  added.
- Q4, the user's shared uv cache is never cleaned: no command of chantier or of this change cleans
  or refreshes it.
- Q5, a host's plugin copy keeps working as today: with no `.git` the wheel holds the same files
  with the same content as today's.
- Q6, evidence: below.
- Q7, no working remedy: not the case.
- Q8, a board, writer, hub or watcher started in plugin mode from a checkout reads the live
  checkout; no new notice, no automatic restart.
- Q9, a plugin-mode run and a dev run of one checkout count as the same build (they report the
  same build `source`): another project's watcher on that checkout is not held back by the dev
  seat, and no "another build" line names its board.
- Q10, plugin-mode runs write gitignored `__pycache__` folders in the checkout, as dev runs do.
- Q11, `.git` is the mark of a checkout, so a host copy that did hold `.git` would follow its own
  folder. Beside it, the `CACHEDIR.TAG` condition: a git checkout inside a cache folder is not a
  checkout for the build.
- Q12, the new scenario check stays, with its download.
- Q13, only uv is supported: any wheel built from a git checkout outside a cache folder holds only
  a path; `pip` and `pipx` installs from a git URL were not tried and may not import ("The
  remedy").
- Destination: running batch batch-33. Spec critic: yes.

## Effects after the merge

- `pyproject.toml` changes, so each cached plugin build of a checkout is rebuilt once at its next
  call (tried: an old stale build is replaced).
- The dev checkout's `uv sync --locked --check` reports "outdated" once, for the same reason; the
  next checked sync of the cards settles it. Later code changes leave it green.
- A change of dependencies still rebuilds (tried with an added dependency).
- A checkout moved to a commit older than this change builds a copy again, as that commit did.
- The launch texts, the allow rules (`uvx --from "<plugin root>" chantier *`), the dev mode and the
  launcher do not change.

## Out of scope

- Reloading a process already running, or a new notice for it.
- The staleness of a host's installed plugin copy, which changes with its version.
- `uvx --from git+…` and other builds from uv's cache or from an sdist unpacked outside a git
  checkout: copies, as today.
- Installers other than uv.
- Any uv cache command, any version bump, the eval kit and the eval reports.

## Limits of what was tried

- Windows only. Linux is proved by the new scenario case in the pipeline; macOS by no run.
- The five Claude Code plugin copies on this machine hold no `.git`. Copilot copies and installs
  from a git marketplace were not checked.
- The transition, two checkouts side by side, a linked worktree, a path with a space and an accent
  and the added dependency were tried on uv 0.13.6 only, before the `CACHEDIR.TAG` condition was
  added: the PR runs them again ("Evidence"). That condition was then tried on both versions on a
  local checkout, a folder with no `.git` and a `git+file://` source.
- `pip` and `pipx` were not tried.

## Evidence

- The scenario case above is green at the PR's head.
- The PR shows steps 1 to 3 run on the base (without the remedy): step 3 prints the **old** line;
  and on the head: it prints the new one (Q6).
- The wheel built from a copy of the head with no `.git` and the wheel built from the base list the
  same files with the same content (`uv build --wheel`, `RECORD` aside).
- With the final hook at the PR's head, in a throwaway uv cache and throwaway copies, the cases so
  far tried only before it are run again: a linked worktree; a path with a space and an accent;
  two checkouts side by side, each serving its own code; the transition (an old stale build
  replaced at the next call); an added dependency (rebuilt). The PR holds their commands and
  output.
- Nothing the PR shows holds a username or a home folder.
- `just check` passes; the long gate `scenario` is green at the PR's head, and the batch's Windows
  run is made as the project's rules ask. `just eval-dry-run` is not owed (nothing under the CLI's
  `src/` or `evals/kit/` changes).
