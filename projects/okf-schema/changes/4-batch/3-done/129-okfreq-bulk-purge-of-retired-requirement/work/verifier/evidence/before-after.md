# CR-129 before and after

- Before: base `c8af6817f063ce8edfec02a8144e4f08b8137434` (origin/main).
- After: head `30db8d203280d7549eb2cb6e03c971f3a1a11e8c`.
- The change is command-line text and files: no screenshot.
- Transcript of every pair: `before-after-transcript.log` (8 checks, 0 failed).

| Pair | Before | After | What it shows |
|---|---|---|---|
| 1 `okfreq --help` | no `purge` in the command list | `purge` listed | the command is new |
| 2 `okfreq purge` | `Error: No such command 'purge'.`, exit 2 | preview of one deprecated requirement, exit 0 | the preview exists |
| 3 delete a deprecated requirement | `okfreq retire` refuses it (not a draft), project unchanged | `okfreq purge --yes` deletes it, trace check OK, mapping written | a published requirement can now be deleted |

Reproduce: `python work/verifier/probe_before.py`, after
`git archive c8af681 src | tar -x -C work/scratch/before`. It prepares one project (one StRS,
one SwRS archived), runs the base sources through `PYTHONPATH` and the head from the worktree on a
copy of it.
