# Answers

The owner's words (2026-12-03): « Ok pour close qui refuse de clore sans cout, mais il faut un force pour clore quand même », then « Oui » to adding this CR to batch-33. Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: every refusal of `close` that comes only from a transcript that cannot be read (gone or unreadable), the current Foreman's first. Study first: list each such refusal, on each host, with `file:line`, and say which have no way out today.
- Q2 A forced close never passes over an agent that chantier sees running. It passes only what cannot be read, on the user's explicit yes, given after the refusal.
- Q3 Prefer the existing `--stopped` declaration (the user's word that the agent is stopped), with `--unpriced` where the cost is unknown too; no new flag unless the study shows these cannot carry it. The refusal names the command to run.
- Q4 What this CR lets be closed keeps no transcript path, home folder or user name in the record or the published Markdown. CR-565's other named gaps stay out of scope.
- Q5 `--yes` alone never passes the check, and no agent runs the forcing flag unasked.
- Q6 Evidence: a test that fails at the base (refused with every flag) and passes at the head, and one showing a running agent is still refused with every flag.

Destination: running batch batch-33.
Spec critic: yes (it loosens a safety check).

Grilled enough: yes.
- Q7 (taken for the owner) Today's `--stopped` naming an agent whose transcript reads as running stays: it is the user's declaration, and without it an agent cut by an app restart has no way out. Q6's "running agent still refused" means: refused without `--stopped` naming that agent.
- Q8 (taken for the owner) For a transcript that cannot be read, a live lease counts as chantier seeing the agent run (Q2). The refusal says when the lease expires, so the way out is known.
- Q9 (taken for the owner, from the owner's word « il faut un force pour clore quand même ») An unreadable `.meta.json` beside a subagent's transcript is in scope: without a flag `close` still stops as CR-565 does; with `--unpriced` on the user's yes it closes.
- Q10 (taken for the owner, critic 2) When only the Chief of Staff's own line cannot be read and the batch cost can be priced: no flag stops with an error; `--unpriced` is accepted, keeps the batch total and records only that line as unknown.
- Q11 (taken for the owner, critic 3) While a held agent's lease is live and its transcript cannot be read, the refusal offers only the lease and the way to wait it out; no `agents set` command is printed.
- Q12 (taken for the owner, critic 4) A Driver declared stopped whose transcript is gone: the closed record's total is marked `at least` and names that Driver as not counted, as an unreadable T3 Code thread already does.

## Spec critic fixes (all accepted, 2026-12-03)

1. Fold Q7–Q12 into "What changes", the study, the evidence and the answers; add Q9 for Claude Code and T3 Code, with `pause` and the budget check unchanged; remove the questions section and refresh the summary.
2. See Q10.
3. See Q11.
4. See Q12.
5. When a long gate keeps a lease live, the refusal names the gate, as `leases.line` does.
6. §6 names the scenario step that asserts the removed refusal, and `scenario/README.md`'s list of `--stopped` refusals.
7. "No placeholder" covers unit and agent names only; `--epoch <n>` stays.

## Open points of the specification (taken for the owner, 2026-12-03)

- Q13 `pause` stays unchanged on an unreadable `.meta.json`; Q9 holds for a paused batch. The gap goes in the PR's Known gaps.
- Q14 `close` with no flag keeps stopping as it does today on that file (Q9); only the cards name `--unpriced` for it.
- Q15 The writer's two readings stand: Q10 applies to the unreadable `.meta.json` beside a Chief of Staff subagent only; Q12's `at least` mark also covers a Driver transcript with no user or assistant record.
