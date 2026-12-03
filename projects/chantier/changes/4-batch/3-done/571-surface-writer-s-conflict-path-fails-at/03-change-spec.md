# Writer never commits conflict markers; its conflict case stops racing

## Goal

The scenario case `surface_writer` no longer fails at random on its conflict check, and the surface writer never commits or pushes a file that git holds unmerged. Today it can publish a file with `<<<<<<<` markers in it and then report `synced`.

## What the study found

Run on 2026-12-03 on Windows, git 2.56.0.windows.4, at `4e5c55ff`, in throwaway repositories and throwaway planning surfaces only.

### The error

`git -c core.editor=true rebase --continue` exits 128 with:

    fatal: no rebase in progress

It is a consequence, not the cause. The conflict check before it had already failed: the writer had integrated without a conflict, so the scripted `git rebase origin/main` found nothing to stop on, and there was no rebase to continue.

### The cause: the case races the live writer

`surface_writer` (`scenario/run_scenario.py`) pushes the second clone's commit first and writes the surface's side after, while the writer fetches every 2 s. Two orderings break it.

1. **The surface's side is written after the writer has fast-forwarded.** Forced by a 6 s sleep between the push and the write: the check fails with `writer: synced`, events `['arrived@1']`; then `git rebase origin/main` exits 0 (`Current branch main is up to date.`) and `rebase --continue` exits 128 (`fatal: no rebase in progress`). 1 run of 1.
2. **The surface's side is written between the cycle's `git status` and its merge.** The writer saw nothing pending, so it runs `git merge --ff-only --autostash`; git cannot reapply the autostash and leaves the file unmerged, and exits 0. CR-563's failed gate shows this one: its report `scenario-20261203-083136-13660.md` holds, for the failed check, `writer: syncing ['arrived@1', 'sync-blocked@1', 'sync-resumed@1']`, with no `sync-conflict@1`. The forced run below yields the same `sync-blocked@1` then `sync-resumed@1`.

Natural rate: the unchanged case did not fail in 60 runs here (12 one at a time, then 48 with six in parallel). CR-563 saw it fail at its head and in 1 of 2 repeated runs at `0abd6260`. Nothing found is particular to git 2.56; no other git version was tried.

### The real writer is affected

Ordering 2 was forced on the real `Writer` class (an edit written just before its `merge_ff` or `rebase` call), with a seat:

- cycle 1: `blocked (git-error)`, text `stash@{0}: autostash`; `git status` shows `UU <file>`; `sync-blocked@1`;
- cycle 2: `pending`; `sync-resumed@1`;
- cycle 3: `synced`. The writer has run `git add -A` and `git commit` on the unmerged file and pushed it. The file on the origin holds `<<<<<<< Updated upstream`, `=======`, `>>>>>>> Stashed changes`.

The same happens with the rebase path (a local commit to rebase, then `rebase --autostash`).

No race is needed when someone else leaves the file unmerged: after a `git stash pop` that conflicts in the surface's checkout, the writer commits and pushes the markers on its own, with no journal line at all.

The cause in the code: `writer/blocking.py` checks for a rebase, merge, cherry-pick or revert in progress, and an unmerged index left by an autostash or a `stash pop` is none of these. `Writer._commit` then stages whatever `git status` lists, unmerged entries included.

The edit made before the cycle (the control run) behaves as designed: `conflict`, `sync-conflict@1`, nothing published.

The study did not read or touch the user's real planning surface. Apart from it, the Chief of Staff ran a read-only check of the real surface on 2026-12-03: no commit of its 5085 (all refs) adds or removes a line starting with `<<<<<<< ` or `>>>>>>> `, no file is unmerged and the stash list is empty. There is nothing to repair there.

## What changes

### The writer (`skills/chantier/scripts/cli/src/chantier/writer/`)

- **New blocked reason `unmerged`.** While the surface's index holds any unmerged path, inside or outside the writer's paths, a cycle is `blocked (unmerged)`: it adds, commits, fetches, integrates and pushes nothing. The text names at most three of the paths, as `staged` does.
  - The check sits in `blocking.py`, after `git-busy`: a rebase or merge in progress keeps today's reason.
  - It uses the read the writer already has, `git diff --name-only --diff-filter=U` (`Git.unmerged`), read NUL-separated so that no path is quoted. A failed read is a failed step, never "nothing unmerged".
  - In the rebase-conflict path (`Writer._integrate`), the rebase is still aborted when this read fails; the failure is then raised, so no rebase is left in progress.
- **`_commit` (`cycle.py`) stages and commits nothing while a path is unmerged.** This covers the same cycle that produced the stash conflict, for instance when its push is refused and the loop integrates again.
- **Unchanged:** the cycle that makes the stash conflict still ends `blocked (git-error)` with `stash@{n}: …`, and the stash is never popped, applied or dropped. Only the way out it shows changes (below).
- **One episode, two lines.** From the stash conflict (or from the first cycle that sees unmerged paths) until the paths are resolved: exactly one `sync-blocked@1`, and exactly one `sync-resumed@1`, told only once nothing is unmerged and a cycle completes. No `sync-resumed@1` one cycle after the block, as today.
  - A failed step (`Failing.told`, `_finish`) and a precondition (`Writer.episode`, `_preconditions`) each tell their own pair of lines today. A stash conflict passes from the first to the second, so the two are joined: `unmerged` after that `git-error` tells no second `sync-blocked@1`, and its end tells one `sync-resumed@1`, not two.
- **Way out**, by the user or the Chief of Staff, by where the file is:
  - a file the writer publishes (`projects/`, the root configuration file, outside the project's checkout folders): resolve it, then `git add` it; the next cycle commits and pushes as usual;
  - any other file of the surface: resolve it, `git add` it, then `git restore --staged` it. The resolved edit stays in the working tree for its owner, the writer does not commit it and does not turn `blocked (staged)`. Tried on git 2.56 in a throwaway repository: after the two commands the file is modified and unstaged with the resolved text, and the stash is still listed.

### The sentence (`hub/sync_text.py`)

Both are shown on the `writer:` line and in the journal line.

- New `WAY_OUT["unmerged"]`, in substance: "resolve each file, then `git add` it (a file the writer does not publish: then `git restore --staged` it); edits git set aside are in `git stash list`: tell the user where they are".
- `WAY_OUT["git-error"]` keeps what it says and also says, in substance: "resolve any unmerged file and `git add` it (a file the writer does not publish: then `git restore --staged` it)". The stash conflict's episode has one journal line, written with this reason, so that line must lead out.

No new journal type or field: `sync-blocked@1` already carries a free `reason`.

### The doc (`docs/planning-modes.md`, the writer's section)

One sentence: the writer never commits a file git holds unmerged; it is blocked until the file is resolved and added (a file it does not publish: added, then unstaged).

### The scenario case (`surface_writer` in `scenario/run_scenario.py`)

- **Make the conflict independent of timing.** Before either side changes, set `remote.origin.pushurl` in the throwaway surface to a path that does not exist, so the writer can still fetch but cannot push. Write the surface's side; wait until the surface's `HEAD` holds it (the writer committed it); then commit and push the second clone's side; then unset `pushurl`. The writer then always has a local commit to rebase, whatever the order of its cycles.
- The scripted resolution: when `git rebase origin/main` does not stop on a conflict, or `git rebase --continue` fails, the case records a failed check whose detail holds git's exit code and its stderr, and does not raise a bare `CalledProcessError`.
- The resumption check asks for a `sync-resumed@1` with `after: conflict`: the push that failed on purpose can also yield an `after: offline` line.

This setup was prototyped on a copy of the scenario: 3 runs of 3 passed 8/8 with no delay, and 3 of 3 with a 6 s sleep both after the surface's commit and after the second clone's push.

### Tests (`skills/chantier/scripts/cli/tests/`)

One parametrized test beside the writer's cycle tests, on the existing rig (`writer_rig.py`), with the three ways to an unmerged file: an edit just before `merge_ff`, an edit just before `rebase`, and a hand `git stash pop` that conflicts. For each, after further cycles: the origin holds no marker and no new commit of that file; the state is `blocked`; the journal holds one `sync-blocked@1` and no `sync-resumed@1`; the stash is still there. After resolving and `git add`: the resolution is pushed and exactly one `sync-resumed@1` follows.

The existing stash test (`test_a_stash_git_cannot_reapply_blocks_at_once_and_is_never_touched`, a file outside the writer's paths) goes on to resolve that file by hand with `git add` then `git restore --staged`: the writer is not blocked (neither `unmerged` nor `staged`), the resolved edit is still in the working tree and not committed, the stash is untouched, and the journal holds one `sync-blocked@1` and one `sync-resumed@1`.

A case for the failed read: when the read of unmerged paths fails during a rebase conflict, the rebase is aborted and the cycle is a failed step.

## Decisions from the grill

- Scope: this intermittent failure only (Q1). The writer change is in scope because ordering 2, the one CR-563's report shows, is a product defect on that path (Q2, Q3).
- Fix where the cause is (Q3): both places have one. The case's ordering makes it fail; the writer's handling of what then happens publishes markers. No forced push, no `--no-verify`, no lost commit or change of the user's, no fallback.
- No git command the writer does not already run is added, so `AGENTS.md`'s list of its commands does not change (Q3): `git restore --staged` is typed by the user or the Chief of Staff, never run by the writer. The `pushurl` setting is the scenario's, on its own throwaway surface.
- The failure was reproduced by forcing it, so Q4's fallback (only keep git's error text) does not apply; the scenario keeps git's error text anyway.
- Evidence is repeated runs on Windows with git 2.56, with counts before and after (Q5).
- No second listing of the changes just before the merge: the new guard ends such a late edit as `unmerged`, with nothing lost and nothing published (Q6). The cycle in which it happens is still `blocked (git-error)` (Q9).
- Checking or repairing published files stays out of this CR; the Chief of Staff's check found nothing to repair (Q7).
- A resolved file the writer does not publish leaves by `git add` then `git restore --staged`; a file in its paths keeps "resolve, then `git add`" (Q8).
- The cycle that makes the stash conflict stays `blocked (git-error)`, and its way out also says to resolve and add any unmerged file (Q9).

## Out of scope

- Narrowing the window in which an edit can land during an integration (for example, listing the changes again just before the merge) (Q6). With this change the window ends in `blocked`, with nothing lost and nothing published.
- Removing `--autostash`, or any other change to how the writer integrates.
- Popping, applying or dropping a stash for the user.
- Checking or repairing files already published with markers in a real surface.
- Other intermittent failures of the scenario.

## Evidence

On Windows with git 2.56, at the head under test:

1. The new test fails on the base commit for each of its three cases (markers reach the origin) and passes at the head.
2. The scenario case with a 6 s sleep forced into its setup: at the base (sleep between the push and the surface's write) it fails with `fatal: no rebase in progress`; at the head (sleeps after the surface's commit and after the second clone's push) it passes. The sleeps go into a copy under the CR's `work/`, built from the file at the commit under test, never into the repository.
3. `surface_writer` alone, at least 20 runs one at a time and 48 with six in parallel, with the count of failures. Before: 0 of 60 here at `4e5c55ff`, plus CR-563's observed failures. The natural rate is too low for this count alone to prove the fix; items 1 and 2 are the proof.
4. The gates the project's `AGENTS.md` names for a change under the CLI's `src/` and the scenario.
