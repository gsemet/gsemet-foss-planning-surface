# Surface writer's conflict path fails at times with git 2.56 on Windows

The surface writer's conflict path fails intermittently on Windows with git 2.56.0.windows.4: `git -c core.editor=true rebase --continue` exits 128.

Seen by CR-563 (batch-33), its Verifier and its Coder, in the scenario case `surface_writer` (unit `surface-board`):

- the check that fails: "a conflicting change on both sides yields the conflict line in `seat` and the journal", then `RAISED CalledProcessError`;
- on the base commit `0abd6260` too (one run passed 8/8, a later one failed), so no CR of that batch caused it;
- evidence: CR-563's `work/verifier/evidence/writer-only-head.txt` and `writer-repeat-base-0abd626.txt`, and its `work/verify.md`, section 11.

Not known: git's own error text, the cause, and whether the writer of a real planning surface is affected or only the scenario. Study that first.

Why it matters: the stack's top owes the local Windows long gate, which may go red on code no CR of the stack changed.

Filed by the Chief of Staff on the Foreman's report (2026-12-03). Not started.
