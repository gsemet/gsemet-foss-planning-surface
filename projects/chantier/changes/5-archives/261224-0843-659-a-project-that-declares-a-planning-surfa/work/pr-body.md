## Summary

A project whose instructions say it plans in a planning surface could still get a batch in its own repository when `--project` was forgotten. That happened on 2026-12-21: a new batch, numbered from 1, was opened in the repository itself, although the project's batches live in its planning surface. `open` now refuses in that case and prints the command to use; `preflight` and `brief` warn earlier.

## Deliverables

```text
no --project, "- planning: <url>, projects/<name>" declared
  open       in-project planning folder empty  -> exit 2, prints the command to use
             not empty                         -> opens as before
  preflight  one more line: "P6 warn ..."        (exit code unchanged)
  brief      "warning: ..." on stderr            (stdout and brief file unchanged)
```

- The printed command names the local clone of the surface found beside the main checkout (matched on its `origin`); with several it lists them, with none it says to clone it or find its checkout.
- The lookup is local and read-only: no fetch, no clone, no forge call. The CLI never switches to the surface by itself.

## Blast radius

`open`, `preflight` and `brief` change only when a surface is declared and `--project` is absent; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

The choices below were not put to the owner; please review them here.

- The behaviour follows defaults taken at the owner's request, not answers from the owner: `open` refuses on an empty in-project planning folder, `preflight` and `brief` warn; an in-project folder with history is used as before.
- "Empty" is taken literally: a folder that holds change requests but never had a batch is not empty, so `open` passes there, with only the warnings.
- `preflight` and `brief` warn also when the in-project folder has history.
- Making every other command refuse without `--project` stays a separate backlog item.

## Known gaps

- The printed command keeps the command name (and the role and CR for `brief`) but not the CR folders named to `open` or the other options typed, such as `--default-branch`, `--mode`, `--direct` or `--slots`: add them again before running it.
- A linked worktree of the surface lying beside the main checkout has the same `origin` and is offered like a clone.
- A `planning:` entry ending with a period (`projects/demo.`) is read with the period in the folder name.
- The long end-to-end scenario did not finish on Windows at `7851dd1`: the local run was stopped by a time limit after one of its parts had timed out. The same scenario passed in CI on Ubuntu.
- Run without `--project` from the surface's own project clone (`projects/<name>/.repo`), `open` still refuses, but says no local clone was found although the surface is the folder around it.

<details>
<summary>Details</summary>

## Changes

- New `commands/declared_surface.py`: reads the declaration and finds the local clones, for the three commands.
- `plugin_files.py`: the reading of a `## chantier` section entry is now a shared helper; the review steps read the same as before.
- `opening.py`, `preflight.py`, `brief.py`: the refusal and the two warnings.
- The session-start card topic, `docs/planning-modes.md` and `CONSTITUTION.md` say what the commands now read.

## Impacts

- A project with a `planning:` line, run without `--project` on an empty in-project folder, can no longer open a batch there.

## Test plan

- [x] New or changed tests (they fail on the previous code), at `2e0943e` (carried from `7851dd1`: clean rebase, same patch)
- [x] Local gates at `2e0943e`: none at this head, the PR's CI is the pre-push gate (a local long-gate run at `7851dd1` did not finish, see Known gaps)
- [x] Evidence: before at `1c95153`, after at `2e0943e` (carried from `7851dd1`: clean rebase, same patch), in text
- [x] Review: approved at `2e0943e` (carried from `7851dd1`: clean rebase, same patch; approved at `1c95153`, committed as `7851dd1`)
- [x] Verified at `2e0943e` (carried from `7851dd1`: clean rebase, same patch)
- [x] CI green at `2e0943e` on Ubuntu and Windows; the macOS jobs had not finished

</details>

## Internal references

CR-659.

## After the stack restack

Head `65a640d`: the stack was rebased on CR-673 (#720) without conflicts, so the review and Verifier verdicts carry to this head. The SHAs above are older ones.
