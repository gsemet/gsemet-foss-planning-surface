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

## Q5 State of the CR and of the Driver's lease (2026-12-20)
An explicit `handover` state, visible on the Board and in `status`. The Driver's lease is suspended without expiring (it never looks dead) and its write commands are refused; one hand writes, the human's.

## Q6 Where the worktree is (2026-12-20)
Where the Driver is: the human's session connects to the same worktree, on the same machine or environment. Nothing moves. (Moving the worktree by push and a fresh clone is not part of this CR.)

## Q7 What the human receives (2026-12-20)
The user's answer: everything else is available on request, from the Driver, which stays alive read-only (Q2). So no separate archive or export command is specified: the Driver explains and supplies the state, notes, logs and any unpushed diff when asked. Open point for the spec: a Driver that cannot answer (unreachable, model blocked, as in the Mac trial Q32) leaves the human with `handoff` and `log` alone.

## Q8 What the new Driver trusts at the return (2026-12-20)
It checks everything again at the pushed head: review, long gate and verdict are redone, as for any Driver's work.

## Q9 The handover session can talk to the paused Driver (2026-12-20)
The user's requirement: the session that has the hand during a handover must be able to "discuss" with the Driver, which is paused (read-only, Q2). So the Driver is not only read: it answers the human's session in both directions, by messages between the two threads (also when the Driver is on another environment). The paused Driver answers; it never writes, commits or pushes. Refines Q2 and Q7. Open for the spec: how the human's session addresses the Driver (a chantier message line, or the host's thread message), and what the Driver does when it cannot answer (unreachable).

## Destination (2026-12-20)
Destination: next batch (the user's answer at the first "grilled enough?"; the user then said "not enough", so the grill goes on and the CR is not yet placed).
