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

## Q10 The human may amend the work during the handover (2026-12-24)
The user's words: a handover is a session the user creates to attach to the Driver's worktree, take what they want from the environment of their choice (under the Griller's, i.e. chantier's, advice), carry on, then hand back. The new Driver takes the work back, checks it against the specification and brings it to the expected quality. Care point: during the handover the user may have amended the specification or added their own features or changes. The Driver must take them into account and they must be recorded clearly (what the user added or changed, where it departs from the specification), so the Driver neither reverts them as deviations nor leaves them unproved. Refines Q8: the re-check is made against the specification as amended. Open for the spec: where the amendment is written (the CR's specification, a handover note), who amends the specification, and how the Verifier proves an addition the specification did not have.

## Q11 How the human's amendments are recorded (2026-12-24)
The human's session writes a dated handover note in the CR (what was added or changed, why). At the return, the specification is amended to reflect it, and the new Driver reads the amended specification as its reference.

## Q12 An addition outside the specification (2026-12-24)
The new Driver keeps it and proves it like the rest: review, long gate and Verifier cover it, and the report marks it as the user's addition.

## Q13 Paused Driver unreachable (2026-12-24)
The human goes on with `handoff` and `log`, without the Driver. The Driver is marked unreachable and its lease stays suspended; the hand-back is the usual one.

## Q14 Grilled enough, and destination (2026-12-24)
Grilled enough: yes, after the full restatement. Destination: the running batch (the user's word: not the next batch). The specification is written now; the Chief of Staff is told once it is final.

Destination: running batch

## Q15 P1, the slot (2026-12-24)
A handed-over CR frees its Driver's slot, in the batch and on the surface. At the return the new Driver takes the first free slot, before queued CRs.

## Q16 P2, who amends the specification (2026-12-24)
The user's own session, before `order return`, shown to the user for approval; no spec-writer.

## Q17 P3, the rounds (2026-12-24)
The user's session asks how many rounds to grant and uses the existing `order rounds`. The count does not restore itself at a return; `order return` prints the command at the round limit.

## Q18 P4, hosts (2026-12-24)
Direct conversation with the paused Driver on T3 Code only. On Claude Code and Copilot, the unreachable path (`handoff` and `log`).

## Q19 P5, which CRs (2026-12-24)
`working` and `blocked`. A `ready` CR is taken back first; a release CR is never handed over.

## Q20 P6, a stack (2026-12-24)
The CR keeps its place; the CRs above wait for the return; nobody rebases or pushes its branch meanwhile.
