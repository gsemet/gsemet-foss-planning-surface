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
- The new scenario case downloads packages into its own empty uv cache; it asks `git+file://` for the exact commit, because a shallow clone (as in CI) has no default branch.

## Known gaps

- Python's `site.py` as of 3.15 says `import` lines in `.pth` files are deprecated and ignored from Python 3.18: a checkout's plugin build would then fail to import there. A plain path line, or a later change of mechanism, would close it.
- A copy built from a folder with no `.git` no longer applies `.gitignore` or the build tool's default exclusions under the package folder: a stray ignored file there would now be copied (bytecode is still left out). A clean folder gives the same wheel as before.
- `pip` and `pipx` installs from a git URL were not tried and may not import.
- macOS was not tried; Linux is covered by CI alone.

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

- [ ] New or changed tests (they fail on the previous code)
- [x] Local gates at `33a8fb0` (carried from `fb9e342`): `just check` pass (3592 passed, 39 skipped), Windows
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `33a8fb0` (carried from `fb9e342`)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

## Internal references

- CR-568 plugin-mode-uvx-build-stays-stale-when-c

</details>
