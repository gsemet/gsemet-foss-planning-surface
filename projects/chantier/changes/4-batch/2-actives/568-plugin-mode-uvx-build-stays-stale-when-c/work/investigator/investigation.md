# CR-568 investigation

Base read: `5f9ac1c1` (worktree clean, left untouched). Machine: Windows 11, uv 0.13.6; `uvx` picks
Python 3.15.2 here. Every run below used a throwaway `UV_CACHE_DIR` and throwaway clones in the
session scratchpad; the user's uv cache was not cleaned, refreshed or used for `uvx`.

**Verdict: the spec's remedy works as described.** Four things to handle first: A (CI breaks step 7),
B (scenario environment), C (lint), D (`.pth` deprecation, a decision).

## A. Step 7 fails on a shallow clone (CI)

`uvx --from git+file://<shallow clone>` fails: `failed to find default branch 'HEAD'`
(`git rev-parse refs/remotes/origin/HEAD` exit 128), detached or on a branch. CI's
`actions/checkout@v4` in the `scenario` job is shallow, and a `git clone` of it stays shallow.
`git+file://<clone>@<full sha>` works from a shallow clone (tried): package copy in site-packages,
no `.pth`. Use `"git+" + clone.as_uri() + "@" + sha`. A full clone works without `@<sha>`, so a
local run would not show the failure.

A simulated CI checkout (depth-1 fetch to `refs/remotes/pull/1/merge`, detached, no branch) clones,
runs `uvx --from <clone>`, `uv sync` then `--check` (exit 0), and `git+file@<sha>` (copy).

Control: the same hook without the `CACHEDIR.TAG` condition, built from `git+file://`, imports from
`<cache>/git-v1/checkouts/.../src`. So step 7 does tell the two apart.

## B. Traps in the scenario case

- `World.env` sets `PYTHONPATH=<running checkout>/skills/chantier/scripts/cli/src`. It wins over the
  appended `.pth` path (tried): step 3 would print the running checkout's line, not the clone's.
  Pop `PYTHONPATH`, `CHANTIER_SKILL_DIR`, `VIRTUAL_ENV`, `UV_OFFLINE`, `UV_PROJECT_ENVIRONMENT`;
  set `UV_CACHE_DIR`.
- The case clones the **committed** head. Run before the Driver commits, it tests the old
  `pyproject.toml` and fails at step 3. Run it after the commit.
- Windows path length: uv's git checkout is `<cache>\git-v1\checkouts\<16>\<8>\<path>` (about 43
  characters) and the longest tracked path is 100, so the cache root must stay under about 115
  characters. A long cache path failed with `Filename too long` here. The world's
  `GIT_CONFIG_GLOBAL` holds no `core.longpaths`. Short names (`<w.root>/c`) are enough.
- Give successive edit markers different lengths: `.pyc` invalidation reads mtime (whole seconds)
  and size.
- A usable printed line: `commands/help.py:150`, `f"topics: {len(topics)}; ...`, printed first by
  `help`. Check that the replacement changed the file.
- Keep everything under `w.root`, outside `w.work` (`write_scope`). `.venv` and `__pycache__` are
  gitignored, so step 5 lists only the edited file (tried).
- Cost: steps 1-5 and 7 took 26 s here with a cold cache (one run, step 7 failing early). The
  `parallel` budget is 380 in `UNITS` (`run_scenario.py:86`) but 350 in `scenario/README.md`'s table
  (`:47`): a drift that is already on main. `surface-board` and `gitlab` drift too; not this CR's.

## C. Lint

The obvious `f"...{ascii(str(src))})\n"` fails `ruff@0.17.5 check` (RUF010). `{str(src)!a}` passes
`check` and `format --check`. `mypy` does not cover `scripts/`. `uv lock --check` stays green.

## D. Decision: Python deprecates `import` lines in `.pth` files (the spec does not say)

Python 3.15.2's `site.py` marks them deprecated (PEP 829). Its code: "In Python 3.18 and 3.19,
`import` lines are silently ignored", and 3.20 warns. Today they run, with no visible warning.
`requires-python` is `>=3.11` with no upper bound, so on 3.18 a checkout's plugin build would fail
with `ModuleNotFoundError`.

A plain path line is not deprecated, but with a non-ASCII path it fails on 3.11.18 with a cp1252
locale (tried: `ModuleNotFoundError`); 3.12.10, 3.13 and 3.15 read it. The spec's `import` line
works with a non-ASCII path on 3.11, 3.12 and 3.15.

Options: (1) as specified, and name the 3.18 limit in Known gaps; (2) a plain line when the path is
ASCII, the `import` line only otherwise (about two lines more; changes the spec's section 2).
Proposed: (2) if the Chief of Staff takes the change of text, else (1). (2) itself was not run
end to end with an ASCII path.

## The smallest change

1. `pyproject.toml:30-31`: replace `packages = [...]` with `bypass-selection = true`,
   `dev-mode-dirs = ["skills/chantier/scripts/cli/src"]`, and
   `[tool.hatch.build.targets.wheel.hooks.custom] path = "scripts/hatch_build.py"`.
2. `scripts/hatch_build.py` (new). The probe that passed all the runs below:
   `BuildHookInterface.initialize` returns unless `target_name == "wheel"` and
   `version == "standard"`; `root = Path(self.root).resolve()`; checkout = `(root/".git").exists()`
   and no `CACHEDIR.TAG` in `(root, *root.parents)`; then write the `.pth` in a
   `tempfile.TemporaryDirectory` and `build_data["force_include"][str(pth)] = pth.name`, else
   `force_include[str(root/SRC/"chantier")] = "chantier"`; `finalize` cleans the folder.
3. `AGENTS.md`: from "Another project runs chantier from its checkout in plugin mode, a build uv
   caches by version" to "(`server.json` records each entry's `source`)." (about lines 362-371).
4. `CONTRIBUTING.md`: the same passage (269-278), identical once whitespace is flattened; the
   sentence at 87-89 ("uv caches a local source by its version ... ce00ec3)"); the layout line 231
   (`scripts/  ← version tooling, run by just`).
5. `skills/chantier/references/topics/board-restart.md:7`.
6. `tests/test_launch_modes.py`: `STALE_BUILD` (138-149), the test at 152-167 (name, docstring,
   the asserted `board-restart.md` sentence). Each file must hold the passage exactly once.
7. `scenario/run_scenario.py`: the new case, in `UNITS["parallel"]` (86-87) and `CASES` (12810);
   `launcher_modes` (12756) unchanged. `scenario/README.md`: one Coverage bullet ending
   `(unit: parallel)`.

Nothing under the CLI's `src/` or `evals/kit/` changes, so `just eval-dry-run` is not owed.
`uv.lock`, the CI workflow, the launcher, the launch texts and the allow rules do not change.

## Spec claims checked

With the probe hook applied to a clone of the head:

- Base (no remedy): prime, edit, call prints the old line. Confirmed.
- Transition: the stale cached build is rebuilt at the next call. Later edits are served with no
  `Building` line.
- `uv sync`, edit, `uv sync --locked --check`: exit 0; `uvx` prints the newest line; `git status`
  lists only the edited file. The editable `_chantier.pth` holds the same `src` path.
- No-`.git` copy: stays stale after an edit.
- Linked worktree, path with a space and an accent, three checkouts side by side (each its own
  code), added dependency (installed): all pass.
- Wheel from a no-`.git` copy of the head against one from the base: same files, same content
  (`METADATA` and entry points too, `RECORD` aside). The one difference came from files planted on
  purpose: a loose `.pyc` outside `__pycache__` is included by `force_include`, excluded today.
  `__pycache__` folders are excluded in both.
- `uv build --wheel` on the git checkout: 6 files with the `.pth`. Plain `uv build` (sdist, then
  wheel) gives a **copy** (585 entries, no `.pth`): the spec's "any wheel built from a git checkout"
  is true of direct wheel builds only.
- `git+file://` from a full repository: a copy, as `docs/web-board.md` and `docs/planning-modes.md`
  (`git+https`) assume.
- Checkout folder gone: uv says `Distribution not found`. Folder without `src`: `ModuleNotFoundError`.
  No older copy runs.
- `AGENTS.md`, `CONTRIBUTING.md`, `board-restart.md`, `test_launch_modes.py`, `launcher_modes`,
  `UNITS` and `CASES` passages are as the spec describes. No other doc, card or eval text found
  that states the cached build (release notes, eval reports and dated proofs left aside).
- No `CACHEDIR.TAG` above the user's checkout or worktrees. The five Claude Code plugin copies here
  hold no `.git`.

### Q9, the build `source`

`hub/state.py:216` `build_source()` is the resolved folder of the loaded `chantier` package. The dev
run and the plugin run of one checkout give the identical string, also when `--from` is spelled in
lower case. Readers: `hub/autostart.py:71` (`other_dev_build`), `hub/watch.py:101,162`,
`hub/lines.py:106`, `status/write.py:68`, `board/restart.py:31`, `write_server` and `hub_record`.
So a plugin-mode watcher or board of the same checkout now counts as the dev seat's own build.
`commands/seat.py:161` still records `build` in the dev mode only. No code change is needed.

## Other effects and risks

- A checkout plugin run **without** `--skill` now finds the skill folder from `__file__`
  (`plugin_files.skill_dir`); a copy build still errors. Harmless. The `--skill` help text
  (`cli.py:219-221`) stays true for copies; do not touch `src/` for it.
- A running board, hub or watcher imports lazily, so it can mix loaded old modules with new files,
  for instance during a branch switch of the main checkout (accepted, Q8; the new texts say it).
- `PYTHONPATH` or the working folder can shadow `chantier`, as with today's copy: no change.
- Not tried: Linux, macOS, uv 0.13.12, a junction or `subst` path, Copilot copies.

## Questions only the user can answer

None. D is for the Driver and the Chief of Staff.

## Evidence plan

Kind: build and packaging behaviour, plus texts; nothing visual, so command output and no
screenshot.

- Before and after (Q6): one script, throwaway cache and clone, prime, edit `help.py`'s line, call:
  old line on the base, new line on the head.
- Wheels: `uv build --wheel` from `git archive` copies of base and head, compare names and content
  hashes without `RECORD`.
- Reruns at the PR's head: linked worktree, space and accent, two checkouts, transition, added
  dependency, with commands and output.
- Gates: `just check`; the new case green in `just scenario` at the committed head and in the
  pipeline's ubuntu job (the only Linux proof, and the shallow-clone one).
- Redact: print paths relative to the throwaway folder (`sed` the prefix, in both slash forms and
  the `\\` form of the `.pth`). uv's output and tracebacks print the full home folder.
- Cannot be shown: macOS; `pip` and `pipx`; behaviour on Python 3.18.
