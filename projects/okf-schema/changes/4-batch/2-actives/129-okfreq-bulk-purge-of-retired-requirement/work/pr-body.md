## Description

`okfreq purge` deletes the retired requirements (`superseded` and `deprecated`) of a project in one command, all of them or those of one scope.

```console
okfreq purge [--scope SCOPE] [--mapping FILE] [--path PATH] [--yes]
```

- Without `--yes`, it lists what it would delete and writes nothing.
- It refuses the whole run while a requirement that stays, or a marker in source or tests, still cites a file to delete.
- Purged IDs go to `retired_ids`, so their numbers are never reused. A mapping file records which requirement replaced each one, and `tiers/log.md` gets one entry.
- A failure or Ctrl-C restores every file. A process killed from outside restores nothing: running the command again finishes the purge, and the first mapping file holds the full replacements.
- The shared guideline, which forbade deleting a published requirement, now allows this one path, on the user's request.

```mermaid
flowchart LR
  A[plan: read only] -->|cited or invalid| R[refuse, nothing written]
  A -->|preview| P[report]
  A -->|--yes| W[retired_ids, mapping, kept requirements, log, deletions]
  W --> C{trace comparison}
  C -->|same evidence| D[done]
  C -->|any difference or failure| U[restore every file]
```

The writing and restore code of `okfreq move` is now shared by both commands; `move` behaves as before.

## Type of Change

- [x] New feature
- [x] Documentation update
- [x] Refactoring

## Checklist

- [ ] I have run `just preflight` and all checks pass
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Deliverables

- The command (`okfreq/purge.py`), its tests (`tests/test_okfreq_purge.py`) and requirement `SwRS-OKFSCHEMA-OKFREQ-025`.
- CLI reference, OKF-Rec specification, skills, shared guideline and the `purge_retired` example.

## Blast radius

Medium: a new command that deletes files, and a refactor of the write path of `okfreq move`.

## Known gaps

- On a large bundle a purge is slow (about a minute for 1336 requirements with 672 retired, on a Windows workstation).

## Internal references

CR-129, batch-03.
