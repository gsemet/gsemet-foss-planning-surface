# Before and after (CR-610)

Before: base `391df3e` (391df3e7c5dee519ef402958f7bc583269ea3785, CR-607's branch). After: head
`9f4b261` (9f4b26115f314f12b63e25e30d7ac29fdcc90bd0).

The change is plain command output and card text: no board page, diagram or coloured output
changes, so the pairs are text transcripts, not screenshots.

No detached base worktree was created. The before runs the base's CLI source from the existing
worktree of the base branch, read only, at `391df3e` (`PYTHONPATH`; the log names the module each
side loads).

| pair | what it shows | file |
|---|---|---|
| `file "Idea one"`, `--unpublished`, `seat`, `access`, no server | before: refused, flag unknown, no exception named; after: filed, `not published`, exception named | `local-no-server.log` ("BEFORE" and "1. head") |
| `triage --ready`, `triage --done`, `models set`, no server | same refusal text before and after, nothing written | `local-no-server.log` ("2. every other write") |
| a server started afterwards (after only) | the writer publishes the unpublished files once | `server-later.log` |

Reproduce: a scratch planning surface (its own `git init`, a bare remote as `origin` with
`git remote set-head origin -a`, its own `CHANTIER_CONFIG_HOME`), then the commands of the logs in
order. `<scratch>`, `<worktrees>` and `<home>` stand for the scratch folder, the worktrees' folder
and the home folder; `<key>` for the board's key.
