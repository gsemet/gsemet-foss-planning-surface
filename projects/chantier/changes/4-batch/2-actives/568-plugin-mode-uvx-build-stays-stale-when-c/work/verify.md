# CR-568 verification

Head: 33a8fb0f69a05d7b5b9686a47a96272c65476974
Base: c5844541237222d0de0d94b7aa250bea019b1c4c

Windows 11, uv 0.13.6. Calls of the code under test used a throwaway `UV_CACHE_DIR` (`<v>/u`) and
throwaway clones under `<v>` (= `work/scratch/v`, removed at the end), without `PYTHONPATH`,
`CHANTIER_SKILL_DIR`, `VIRTUAL_ENV` (one exception under "Deviations"). Scripts: `verifier/ev.py`,
`verifier/ev2.py`. Full outputs: `verifier/*.log`. Quotable: `verifier/evidence/before-after.md`.
All claims judged at 33a8fb0 unless said.

## Not captured (the Driver marks these in the PR body)

1. A checkout in a path with a space and an accent (spec "Evidence"; task item 3). Stop: path too
   long. `git clone --quiet <worktree> <v>\é c`, exit 128:
   `error: unable to create file docs/demo/projects/mobile-app/changes/5-archives/260612-1030-34-accessible-buttons/03-change-spec.md: Filename too long`
   `fatal: unable to checkout working tree`
   `warning: Clone succeeded, but checkout failed.`
   Not retried with another path or a git setting.
2. `git+file://` and `git+https://` builds on this machine (task item 4). Same stop, in uv's git
   checkout inside `<v>/u`, both exit 1:
   `fatal: failed to unlink '<v>\u\git-v1\checkouts\fb4653279450bb42\33a8fb0f/.git/objects/pack/pack-e2f4ea53bb23a52b9331755f424bef1609afe854.idx': Filename too long`
   (git+https: the same, `...\9ac20759fae183c6\...pack-e8ff9ccbcc1566b4fb08b5830618684cb7dc3666.idx`).
   It fails in git's clone, before the build hook. `git+file://` is covered on Linux by claim 11;
   `git+https://` was run nowhere by me.
3. macOS: not tried. Linux: CI only.

## Claims

1. Base serves the old line, head the new one, no version change. PASS.
   `uvx --from <v>/b chantier --skill <v>/b/skills/chantier help` (b = c584454), edit, same call:
   `topics: 193; …` then `topics: 193; …`. Same on `<v>/a` (head): `topics: 193; …` then
   `topics one: 193; …`.
2. Dev check green, only the edited file listed, lock unchanged. PASS.
   `uv sync --locked --project <v>/a` exit 0; edit; `uv sync --locked --check --project <v>/a`
   `Would make no changes`, exit 0; uvx prints `topics twice:`; `git -C <v>/a status --short`:
   ` M skills/chantier/scripts/cli/src/chantier/commands/help.py`; `uv lock --check` exit 0.
3. No-`.git` copy of head gives the base's wheel. PASS.
   `uv build --wheel` of both copies: `586 and 586 files; only first []; only second [];
   differing (RECORD aside) []; .pth files []`; same against the base clone with `.git`. After
   `compileall` in the copy (376 `.pyc`): 0 `.pyc` in the wheel.
4. A wheel built directly from a checkout holds only the path; `uv build` (via sdist) gives the
   copy. PASS. Direct: `_chantier_checkout.pth` + 5 `dist-info` files. Via sdist: 586 files,
   identical to the copy wheel. `.pth`: `ascii: True | import sys; sys.path.append('<v>\\a\\skills\\chantier\\scripts\\cli\\src')`.
5. Linked worktree serves its edit. PASS. `.git in the worktree is a file: True`;
   `topics: 193` then `topics one: 193`. (The worktree was of a throwaway clone, as the task
   asked; removed with `git worktree remove`.)
6. Path with space and accent. NOT CAPTURED (above). Mechanism only: `.pth` line
   `import sys; sys.path.append('<v>\\\xe9 b')` read by
   `uv run --no-project --python 3.11 python -I -c "… site.addsitedir …"`: `3.11.18 read`. This
   supports the PR's sentence on `import` lines and accents; it is not a checkout run.
7. Two checkouts side by side, each its own code. PASS. `topics first:` / `topics second:` /
   `topics first:`; `chantier.__file__` under `<v>/x` and `<v>/y`.
8. Transition. PASS. At c584454 stale (`topics: 193` after an edit); checkout 33a8fb0 in the same
   clone: next call `topics one:`, then follows a further edit. Dev check there: `The environment
   is outdated` (exit 1), after one sync `Would make no changes` (exit 0). Back to c584454: a copy
   again (`topics twice:` held after a further edit).
9. Added dependency rebuilds and installs. PASS. Before: `ModuleNotFoundError: No module named
   'six'`; after adding it: `Built chantier @ file:///<v>/d`, `six 1.17.0`; edits still served.
10. A copy with no `.git` stays stale. PASS. `topics: 193` before and after the edit of `<v>/n`.
11. A git source stays a copy. PASS on Linux by the head's long gate, plus the hook's condition
    run here. CI run 47079856569 (head_sha 33a8fb0, success), job `just scenario
    (ubuntu-latest)`: `ok  parallel (github): 319/319 checks, 127.6 s`; the base's CI:
    `311/311`; the 8 more are `checkout_build`'s, `git+file://` included. Here: `CACHEDIR.TAG` on
    the root of a clone with `.git`, then above it: `uv build --wheel` gives `package files: 581;
    .pth files: []` both times; tag removed: the `.pth` again. See "Not captured" 2.
12. Pointed folder gone: import fails, no older copy. PASS. Source folder renamed:
    `ModuleNotFoundError: No module named 'chantier'`, exit 1.
13. No rebuild but for `pyproject.toml`; the builds write no file git sees. PASS. Edited
    `scripts/hatch_build.py` and a source line: stderr `''` (no build), edit served;
    `git status --short` empty after builds of an unedited clone.
14. Same build for plugin-mode and dev runs; web files from the checkout; a plugin copy is another
    build. PASS. `state.build_source()` by `uvx --from <v>/a` and by `uv run --no-sync --project
    <v>/a`: both `<v>/a/skills/chantier/scripts/cli/src/chantier`; `SHIPPED_UI` under it; from the
    no-`.git` copy: `<v>/u/archive-v0/…/site-packages/chantier`. 11 `__pycache__` folders in the
    checkout's source, none listed by git.
15. Editable install points at the same folder as before. PASS. Base:
    `_editable_impl_chantier.pth: <v>\b\skills\chantier\scripts\cli\src`; head: `_chantier.pth:
    <v>\a\skills\chantier\scripts\cli\src`. The file's name differs; no match for the old name in
    the repository.
16. `pyproject.toml` and hook as specified. PASS. `git diff c584454 HEAD`: `packages` replaced by
    `bypass-selection`, `dev-mode-dirs`, the custom hook; no dependency, version, script, `tool.uv`
    or `cache-keys` change; `uv.lock` not in the diff; the hook acts on `standard` only and has
    the docstring asked.
17. Texts. PASS. `AGENTS.md`, `CONTRIBUTING.md` (paragraph, numbered item, layout tree),
    `board-restart.md`, the `hosts/claude-code.md` row and the test follow. `uv run … pytest
    test_launch_modes.py`: head `6 passed`; the head's test over the base's texts `1 failed, 5
    passed`. Search for the old wording outside results, demo, releases: only the dated proof row
    (kept by the spec) and the new texts.
18. Scenario case as specified. PASS. Diff: `checkout_build` in `UNITS["parallel"]` and `CASES`,
    own `UV_CACHE_DIR`, the spec's seven steps, `scenario/README.md` bullet; budget unchanged
    (127.6 s of 380). Its base failure: claim 1 (old line on the base).
19. Known gaps. PASS. Python 3.15.2 `site.py`: `In Python 3.18 and 3.19, import lines are
    silently ignored`; a cached call on 3.15 printed nothing on stderr. A `stray.log` in the
    package folder of a no-`.git` copy: in the head's wheel `True`, in the base's `False`.
20. PR description at 33a8fb0 (draft, base CR-567's branch). Consistent with the diff: its
    "Changes" names the 9 changed files; no image; no username or home folder in the text.
    Test plan: "Local gates" holds (`just-check-fb9e342.log`: `3592 passed, 39 skipped`;
    `git range-diff` fb9e342 / 33a8fb0: `1: fb9e3425 = 1: 33a8fb0f`); "Review" holds (note `r2
    approved at 5f9ac1c…, committed as fb9e342…`); CI green at 33a8fb0 (`gh pr checks 556`: five
    jobs `pass`). Its `git+https://` table cell rests on claim 11, not on a run of that form. Its
    rendering was read from the source, not viewed. Still to do by the Driver: fill the Evidence,
    Verified and CI boxes, and add a Known gaps bullet for "Not captured" 1 and 2.

Long gate: the CI job of claim 11 (the project's long gate). `gate` was not run, as told.

## Deviations of this run

- Two `uv build --wheel` calls for claim 19's stray file ran with the user's normal uv cache by my
  mistake (nothing cleaned or refreshed). Both were run again in `<v>/u`; claim 19 quotes that run.
- One shell call of mine changed folder into `work/scratch/v` (a card rule forbids it); the next
  call went back to the project root.
- A command holding `rm` on a variable path was refused by the harness's removal check and did not
  run; run again without any removal.
- No background task was started; no tracked file or branch of the project was changed.

VERIFIED
