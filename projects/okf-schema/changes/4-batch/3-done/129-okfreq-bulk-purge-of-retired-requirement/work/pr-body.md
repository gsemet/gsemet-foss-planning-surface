## Description

`okfreq purge` deletes the retired requirements (`superseded` and `deprecated`) of a project in one command, all of them or those of one scope.

```console
okfreq purge [--scope SCOPE] [--mapping FILE] [--path PATH] [--yes]
```

- Without `--yes`, it lists what it would delete and writes nothing.
- It refuses the whole run while a requirement that stays, or a marker in source or tests, still cites a file to delete.
- Purged IDs go to `retired_ids`, so their numbers are never reused. A mapping file records which requirement replaced each one, and `tiers/log.md` gets one entry.
- A failure or Ctrl-C restores every file; one that cannot be put back is named with its copy. A process killed from outside restores nothing: running the command again finishes the purge, and the first mapping file holds the full replacements.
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

- [x] I have run `just preflight` and all checks pass (on Windows, at 30db8d2)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings

## Deliverables

- The command (`okfreq/purge.py`), its tests (`tests/test_okfreq_purge.py`) and requirement `SwRS-OKFSCHEMA-OKFREQ-025`.
- README, CLI reference and other documentation pages, OKF-Rec specification, skills, shared guideline and the `purge_retired` example.
- `just preflight` at 30db8d2: passed.
- Run of the real command at 30db8d2 on disposable projects, with default and custom lifecycle field and marker keywords: retired requirements are purged, each marker verb refuses the run, a project's own `archived` value is kept. On Windows, a requirement file held open makes the purge fail with the project unchanged.
- CI at 30db8d2: the Linux (Python 3.12 and 3.13), Windows and macOS jobs passed, the Linux case of a folder that refuses the deletion included.

## Blast radius

Medium: a new command that deletes files, and a refactor of the write path of `okfreq move`.

## Human decisions

- The bulk purge is available in every project, with no setting. It lists first, deletes only with `--yes`, and refuses when a requirement in force or a marker still cites a file to delete.
- The shared guideline allows this path and no other.

## Autonomous decisions

- A retired requirement that stays and cites one to delete also blocks the purge.
- The replacement recorded follows `superseded_by` only. Entries of `replaced_by` appear in the preview and in a comment of the mapping file.
- A second run after a killed one finishes the purge; a replacement already deleted is recorded as `null`.
- A scope that only requirements still carry can be named with `--scope`.
- Approved requirements whose generated fields are refreshed get no special mark.

## Known gaps

- In a list written with leading commas, removing a middle item can leave a line with only a comma. The file stays valid.
- On a large bundle a purge is slow (1336 requirements with 672 retired, on a Windows workstation, at 30db8d2: about 15 s to preview and 25 s with `--yes`).

## Internal references

CR-129, batch-03.
