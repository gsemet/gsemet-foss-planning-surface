## Summary

A project whose instructions say it plans in a planning surface could still get a batch in its own repository when `--project` was forgotten. That happened on 2026-12-21: a batch was opened as `batch-01` in the repository while the surface was at `batch-15`. `open` now refuses in that case and prints the command to use; `preflight` and `brief` warn earlier.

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

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`: not run yet
- [ ] Evidence: not captured yet
- [ ] Review: not approved yet
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-659.
