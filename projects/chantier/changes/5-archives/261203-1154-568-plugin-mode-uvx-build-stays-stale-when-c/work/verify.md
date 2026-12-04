# CR-568 verification

Head: 33a8fb0f69a05d7b5b9686a47a96272c65476974
Base: c5844541237222d0de0d94b7aa250bea019b1c4c

Windows 11, uv 0.13.6. Calls of the code under test used a throwaway `UV_CACHE_DIR` (`<v>/u`) and
throwaway clones under `<v>` (= `work/scratch/v`, removed at the end), without `PYTHONPATH`,
`CHANTIER_SKILL_DIR`, `VIRTUAL_ENV` (one exception under "Deviations"). Scripts: `verifier/ev.py`,
`verifier/ev2.py`. Full outputs: `verifier/*.log`. Quotable: `verifier/evidence/before-after.md`.
All claims judged at 33a8fb0 unless said.

A short supplementary pass at the same head captured the two items the first pass could not (claims
6 and 11; the first pass stopped on git's `Filename too long`). There `<w>` = `work/scratch/w`
(removed at the end), uv cache `<w>/u`, new and empty; `PYTHONPATH`, `CHANTIER_SKILL_DIR`,
`VIRTUAL_ENV` unset. Long paths were allowed to git for these throwaway calls only, in the child
processes' environment: `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.longpaths
GIT_CONFIG_VALUE_0=true`; no git config was written (`git config --get core.longpaths`: nothing,
global, system, both clones and the worktree). Windows' `LongPathsEnabled` was already 1 (read
only). Script `verifier/ev3.py`; outputs `verifier/supp_accent.log`, `verifier/supp_git.log`.

## Not captured

1. macOS: not tried. Linux: CI only.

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
6. A checkout in a path with a space and an accent serves its edit, no version change. PASS
   (supplementary pass, long paths for git as above). `git clone --quiet <worktree> <w>\é c`, then
   `checkout --detach 33a8fb0f…`: exit 0, `status --short` empty.
   `uvx --from "<w>/é c" chantier --skill "<w>/é c/skills/chantier" help`: `topics: 193; …`; edit;
   same call: `topics one: 193; …`. Imported from `<w>/é c/skills/chantier/scripts/cli/src/chantier`,
   by `ascii: True | import sys; sys.path.append('<w>\\\xe9 c\\skills\\chantier\\scripts\\cli\\src')`
   (Python 3.15.2). With `--python 3.11`: `topics one:`, edit, `topics twice:`.
   `git status --short`: ` M skills/chantier/scripts/cli/src/chantier/commands/help.py` only.
7. Two checkouts side by side, each its own code. PASS. `topics first:` / `topics second:` /
   `topics first:`; `chantier.__file__` under `<v>/x` and `<v>/y`.
8. Transition. PASS. At c584454 stale (`topics: 193` after an edit); checkout 33a8fb0 in the same
   clone: next call `topics one:`, then follows a further edit. Dev check there: `The environment
   is outdated` (exit 1), after one sync `Would make no changes` (exit 0). Back to c584454: a copy
   again (`topics twice:` held after a further edit).
9. Added dependency rebuilds and installs. PASS. Before: `ModuleNotFoundError: No module named
   'six'`; after adding it: `Built chantier @ file:///<v>/d`, `six 1.17.0`; edits still served.
10. A copy with no `.git` stays stale. PASS. `topics: 193` before and after the edit of `<v>/n`.
11. A git source stays a copy. PASS here on Windows (supplementary pass, long paths for git as
    above), on Linux by the head's long gate, and by the hook's condition run here.
    `uvx --from git+file:///<w>/k@33a8fb0f69a05d7b5b9686a47a96272c65476974 python -c <probe>`
    (`<w>/k`: a clone at the head): `Built chantier @ git+file://…`, `in site-packages`,
    `checkout_pth 0`, `files 581`, exit 0.
    `uvx --from git+https://github.com/gsemet/chantier@33a8fb0f69a05d7b5b9686a47a96272c65476974
    python -c <probe>`: the same three lines, exit 0. `git ls-files` counts 581 files in the package
    at the head. Cache: `CACHEDIR.TAG` at its root; the two checkouts under `git-v1/checkouts` each
    hold `.git` (the other two entries are uv's `.ok` files), so the cache condition is what made
    the copy.
    `git+file://…@33a8fb0f… chantier --skill <w>/k/skills/chantier help`: `topics: 193; …`, exit 0.
    The two `FAIL: that build runs help` lines in `supp_git.log` are my probe's omission of
    `--skill` (`error: cannot find the chantier skill folder: pass --skill <the skill's folder>`,
    exit 2); the base's build (`@c5844541`, `git+file://`) answers the same, so not the CR's.
    CI run 47079856569 (head_sha 33a8fb0, success), job `just scenario
    (ubuntu-latest)`: `ok  parallel (github): 319/319 checks, 127.6 s`; the base's CI:
    `311/311`; the 8 more are `checkout_build`'s, `git+file://` included. Here: `CACHEDIR.TAG` on
    the root of a clone with `.git`, then above it: `uv build --wheel` gives `package files: 581;
    .pth files: []` both times; tag removed: the `.pth` again.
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
    jobs `pass`). Its `git+https://` / `git+file://` table cell is now run in both forms (claim 11).
    Its rendering was read from the source, not viewed. Still to do by the Driver: fill the
    Evidence, Verified and CI boxes. No Known gaps bullet is owed for claims 6 and 11; the body
    read again in the supplementary pass (head 33a8fb0) has none, and its `macOS was not tried`
    bullet stays true.

21. The posted description, final form (a description-only pass at 33a8fb0). PASS.
    `pull_request_read` 556 (`body`, `checks`): head `33a8fb0f69a05d7b5b9686a47a96272c65476974`,
    draft, base CR-567's branch, 5 checks passed, 0 failed (`just check` ubuntu, macos, windows;
    `just scenario` and `just eval-dry-run` ubuntu). The body reads as `work/pr-body.md`.
    Form (read from the source, not viewed): the template's sections in order, one fold, nothing
    after `</details>`, no image, no `STALE`, no `UNVERIFIED` (before-after.md names no pair as not
    captured), no local username or home folder (the one handle is in the repository's public URL),
    no CR name outside Internal references, no role as doer.
    `git diff HEAD~1..HEAD --stat`: the 9 files that "Changes" names; the hook excerpt matches
    `scripts/hatch_build.py`. The command blocks match `verifier/evidence/before-after.md`.
    `just-check-fb9e342.log`: `All checks passed!`, `3592 passed, 39 skipped`.
    `git range-diff 0abd6260..fb9e342 c5844541..33a8fb0f`: `2: fb9e3425 = 1: 33a8fb0f` (the
    other entry is the old base's commit), so "carried from `fb9e342`" holds, in the template's form.
    `handoff`: long gate box unticked, last log `result: stopped at fb9e342…: no pass`; the body
    claims no local scenario pass, and its Known gaps says Linux (CI) only. All six Test plan boxes
    are ticked and backed (CI above; claims 1, 11, 17; the CR's note `r2 approved`).
    Human decisions matches `02-answers.md`'s owner order.

Long gate: the CI job of claim 11 (the project's long gate). `gate` was not run, as told.

## Deviations of this run

- Two `uv build --wheel` calls for claim 19's stray file ran with the user's normal uv cache by my
  mistake (nothing cleaned or refreshed). Both were run again in `<v>/u`; claim 19 quotes that run.
- One shell call of mine changed folder into `work/scratch/v` (a card rule forbids it); the next
  call went back to the project root.
- A command holding `rm` on a variable path was refused by the harness's removal check and did not
  run; run again without any removal.
- No background task was started; no tracked file or branch of the project was changed.

Supplementary pass:

- Its first shell call changed folder into the CR folder (the task forbids it); the next call went
  back to the project root.
- The accented-path case ran twice: the first log cut long lines before the folders were replaced,
  so the throwaway folder was emptied and both cases ran again; the claims quote that run.
- The side probes of claim 11 (`--skill`, base control, cache entries): `verifier/ev3_probe.py`,
  output quoted there; no log file.
- `gate` was not run; no background task was started; `<w>` was removed (`verifier/ev3_clean.py`);
  `git status --short` of the worktree and the main checkout: empty.

VERIFIED
