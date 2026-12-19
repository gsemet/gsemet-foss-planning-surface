Short name: `take-over`
Destination: backlog P2 (the user's word, 2026-12-12)
Spec critic: no

- take-over-Q0 (the user, 2026-12-12): file a P2 CR "take over" to think about how a developer takes over a Driver's work when it is blocked or iterates too much: a checkout at home, the documents as they stand, the logs or the session on the same PC, an archive of the logs from another PC.

## Q1 Who triggers a handover (2026-12-20)
The user alone, on their word. Chantier may propose it (a blocked Driver, too many rounds) but never opens one itself.

## Q2 What the Driver does during a handover (2026-12-20)
It stays alive in read-only mode: it can answer the human's questions and explain its state, but writes, commits and pushes nothing. (To settle in the spec, with the user: what "read-only" means for its lease, which must not look like a dead Driver, and that `claim lost` rules still give one writer.)

## Q3 Where the human works (2026-12-20)
In an agent session, local or on a remote environment (a T3 Code session), which takes over the worktree and the branch with the human in command.

## Q4 How the hand returns to chantier (2026-12-20)
The human pushes the branch; a new Driver takes the CR back (`take --note resume:`), reads the state and goes on or concludes. Open: how the push is recorded by the Board when done by hand, and what the new Driver trusts of the human's work (gate, verdict at the new head).
