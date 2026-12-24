# Answers

Grill of 2026-12-24 by the Chief of Staff (asked in French, recorded in English). Builds on CR-679.

## Q1. Who creates the repository and the clone

The agent does both: `init` prints the commands (create, private by default; then clone) and the agent runs them on the user's yes. The CLI gains no forge or git write. This overrides CR-679's Q9 for this part.

## Q2. What the migration moves

Everything: inbox, backlog and archives. `.agents/changes/` leaves the code repository, and that removal is committed through a PR.

## Q3. How it moves

A CLI command: a mechanical move that refuses when a batch blocks it.

## Q4. A paused batch

Blocks the migration too, like a running one: it is closed first.

Destination: running batch batch-37 (the owner's word, relayed by the Griller of CR-679).

## Q5. Target that already holds CRs

The migration refuses when the surface already has CRs for this project; it merges nothing.

## Grilled enough (2026-12-24)

Yes, the owner, after the full restatement ("Oui, spécifie").

## Answers after the specification (2026-12-24, the owner, asked by the Chief of Staff). These win over it.

- GitLab too: `init` also prints the `glab` command that creates the project. `glab` is not installed on this machine: the Coder takes its form from the glab documentation and says it was not run.
- `migrate` also refuses while a Chantier Board or a watcher of the code repository runs, or a specification is being written there.
