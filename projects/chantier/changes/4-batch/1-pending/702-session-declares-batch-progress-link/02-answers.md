# Answers

User, 2026-12-28: "fait session-declares-batch-progress-link tout de suite" (do it right now), after their standing word that only impactful questions come to them, the rest settled with a Fable advisor. Grilled enough on that word.

Decisions (Fable advisor, accepted by the Chief of Staff; none found to need the user):
- Hosts: T3 Code only (the CLI's host detection). `#t3progress` means nothing elsewhere and each line costs tokens.
- The CLI builds the whole line; the model never composes it. Printed at batch open, at a seat taken or a steering taken in the session with a batch running or paused, and at a board start, restart, new port or new key. Not in `status` or any report.
- One sentence says: repeat the address alone and bare on its own line in the thread, never retyped, never as an example. The CLI prints it next to the `progress link:` line, only on T3 Code; it is in no card and no host row.
- `p=<project id>` only; `&p=*` is out (no role follows every project yet).
- No running Board or no read key: print nothing, no error.
- Address: the read-only link as today's `read-only:` line (network address when the Board listens on the network).
- No dedicated code for Foreman or Griller: the line follows the command.
- Security: same exposure as the `read-only:` line; `board --new-key` revokes it. One sentence in CONSTITUTION.md's Board section, no new exception; it also says that these commands read the Board's record, read-only, to build the line.
- To prove: `#t3progress` and `p=` survive the Board's 303.

Destination: running batch batch-38.
Spec critic: yes, it changes what the user sees and puts a link in a thread.

Spec-writer's open questions (settled by the Chief of Staff as not impactful):
- Where the instruction sentence sits: first settled as the T3 Code host rows, else the two cards; replaced after the spec critic by the CLI's own output (above).
- Two threads (Chief of Staff and Foreman) may declare the same batch: wanted.
- Both limits accepted: a Board changed from elsewhere leaves other threads on the old address until their next printing command; resuming a paused batch prints nothing new.

After the spec critic (settled by the Chief of Staff, 2026-12-28):
- The instruction sentence is printed by the CLI, in no card and no host row (above).
- `seat take` and `foreman transcript` print the line for a paused batch too (above).
- A session that works through a profile gets no line: a known limit.
- The acceptance check also covers a batch opened with no Board, where the watcher, started as the `run-watcher` row says, starts the Board: the thread then holds the declaration.
- The CONSTITUTION.md sentence also names the read-only read of the Board's record (above).
