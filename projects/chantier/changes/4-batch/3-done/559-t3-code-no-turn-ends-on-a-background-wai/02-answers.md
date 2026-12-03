# Answers

Owner order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ». Standing: no questions; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: the four points. Other hosts (Claude Desktop, Copilot) keep their text unchanged.
- Q2 Bounded in-turn poll: one command that waits for the check and returns, within the tool's own timeout; if the check is not done, the Driver polls again in a new command, never a loop that holds the turn past the timeout and never an end of turn.
- Q3 T3 steering wake default 30 minutes (from 15); a project's own `chantier.yaml` value still ranks above.
- Q4 `help stack` gets the two lines of the intent and nothing else.
- Q5 Tests: structure test on the t3code row text; one on the default.

Grilled enough: yes.

- Q6 (taken for the owner, « support nickel de t3code ») The other waits with the same flaw are in this CR: `ci-beside-gate`, `stack-gate`, `trouble-gate`, `host-subagent-signs` and the shared line of `release-driver.md`, reworded the same way, other hosts unchanged.
- Q7 (taken for the owner) A stack of one PR hands back as the ordinary ready-to-merge ask on the default branch.
- Q8 (taken for the owner) The poll bound is the shell tool's own timeout, no figure in the card.
- Q9 (taken for the owner) A host-neutral wording of the shared lines of `cr-driver.md` and `stack-driver.md`, pointing to the host row and `help ci`, is accepted.
- Q10 (taken for the owner, from the critic) The CR is split in two. This CR keeps the waits: points 1 and 2 of the intent (the host row, the bounded in-turn poll) with Q6 (the other waits, including `release-driver.md`'s shared line; for `ci-beside-gate`, which runs two waits, the card says to run the gate and the CI watch one after the other in the turn, each bounded). Points 3 (steering wake 30 minutes) and 4 (`help stack`) move to a new CR, "t3-steering-wake-and-help-stack", which comes after CR-553 and CR-554 (it edits `stack.md` against their final wording) and after this CR.
- Q11 (taken for the owner) The poll is stated as: one command that waits for the check and returns within the shell tool's timeout, no named wrapper; the Driver proves by hand on Windows and POSIX that such a command returns and shows the output; the row stays `untested`.
- Q12 (taken for the owner) The card says to poll only; `t3_background_wait` is not named; `docs/proofs/t3code.md` notes it was not tried.
- Q13 (taken for the owner) `docs/proofs/t3code.md` `## end-turn-background` names what was not tried (another T3 Code version; a task that ends while its parent is still in a turn); the printed row stays general.
- Q14 (taken for the owner) For the moved point 4 (`help stack`, a stack down to one PR): the Driver of that CR rereads `judge`, the `stacked` flag and `forge-stack` first and states only what the CLI does; if the CLI refuses the alone ask, that is filed as a separate CR.
- Q15 (taken for the owner) `topics/host-subagent-signs.md` is edited only if T3 Code prints it; the spec says so; its out of scope notes `foreman-idle-wakes` keeps the measure of idle wakes.
- Q16 (taken for the owner) The two extra cards the writer found (`session-shell.md`, `conflicts-early-push.md`) are reworded the same way; the gate wait applies Q14's pattern; QA driver and `lease.md` are not edited.
