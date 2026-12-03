# The surface writer's conflict path does not fail at times on git 2.56

With git 2.56.0.windows.4, `git -c core.editor=true rebase --continue` sometimes exits 128 in the scenario case `surface_writer`: the check "a conflicting change on both sides yields the conflict line in `seat` and the journal" fails. Seen by CR-563 at its head and at the base `0abd6260`; a run at CR-564's head passed. git's own error text, the cause, and whether a real planning surface's writer is affected are not known.

It matters because the writer publishes every project's planning folder, and the stack's top owes the local Windows long gate.

Source: `intake/request.md`; CR-563's `work/verifier/evidence/writer-only-head.txt` and `writer-repeat-base-0abd626.txt`.
