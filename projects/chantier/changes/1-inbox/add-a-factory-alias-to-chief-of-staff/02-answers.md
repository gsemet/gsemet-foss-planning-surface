# Answers

Short name: `factory`

## factory-Q1 · Alias

The alias is `/chief-of-staff factory` (`factor` was a typo).

## factory-Q2 · Continuous stack

`continue` means a stack that grows as new CRs join. Chantier calls the corresponding delivery
`continuous-stack`: the user is asked to merge as the mergeable stack grows, rather than waiting
for one final stack.

## Factory behavior

- The alias selects Foreman mode. If there is no batch, it opens an empty batch in a paused state.
- By default, the batch uses stack mode with `continuous-stack` delivery. The user may give
  different instructions.
- The Chief of Staff accepts parameters for the next batch: `stack`, `parallel`, `series` and
  continuous-stack delivery. `stack`, `parallel` and `series` are batch modes; `continuous-stack`
  is a stack delivery choice. The exact argument syntax is not yet fixed.
- At the end of each specification, the user is asked whether the CR goes to the current batch,
  the next batch, or the backlog at P1, P2, P3 or P4. The recommended default is the current
  batch; the user can choose another destination.
- A CR approved for the current batch is added promptly and the Foreman can take it. When the
  batch is empty, it pauses and stays open, awaiting another CR.

For example, `/chief-of-staff factory` starts a Foreman and, if no batch exists, opens an empty,
paused batch with continuous-stack delivery. A specified CR is recommended for the current batch
by default, with the destination question still presented to the user.
