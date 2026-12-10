# Before and after (CR-610)

Before: base `232d91e` (232d91e5). After: head `76f91c2` (76f91c223acd0362007c3b32aea01d4af5856338).

The change is plain command output and card text: no board page, diagram or coloured output
changes, so the pairs are text transcripts, not screenshots.

No detached base worktree was created (the scratch folder's path leaves no room for a checkout on
Windows). The before runs the CLI of the main checkout at `ad127fd`, whose difference from
`232d91e` is `scenario/` and one test file only (`git diff --stat 232d91e5 ad127fdd`): the same
CLI source.

| pair | what it shows | file |
|---|---|---|
| `file "Idea one"`, `--unpublished`, `seat`, `access`, no server | before: refused, flag unknown, no exception named; after: filed, `not published`, exception named | `local-no-server.log` ("BEFORE" and "1. head") |
| `triage --ready`, `triage --done`, `models set`, no server | same refusal text before and after, nothing written | `local-no-server.log` ("2. refusals") |
| a server started afterwards (after only) | the writer publishes the unpublished files once | `server-later.log` |

Reproduce: a scratch planning surface (its own `git init`, bare remote and `CHANTIER_CONFIG_HOME`),
then the commands of the logs in order. `<scratch>` and `<home>` stand for the scratch folder and
the home folder; `<key>` for the board's key.
