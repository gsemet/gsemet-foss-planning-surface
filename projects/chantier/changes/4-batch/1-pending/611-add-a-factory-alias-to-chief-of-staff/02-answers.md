# Answers

Short name: `factory`

## factory-Q1 · Alias

The alias is `/chief-of-staff factory` (`factor` was a typo).

## factory-Q2 · Continuous stack

`continuous-stack` means a stack that grows as new CRs join: the user is asked to merge as the mergeable stack grows, rather than waiting for one final stack.

## Factory behavior

- The alias selects Foreman mode. If there is no batch, it opens an empty batch in a paused state.
- By default, the batch uses stack mode with `continuous-stack` delivery. The user may give
  different instructions.
- The Chief of Staff accepts parameters for the next batch: `stack`, `parallel`, `series` and
  `continuous-stack` delivery. `stack`, `parallel` and `series` are batch modes; `continuous-stack`
  is a stack delivery choice
- At the end of each specification, the user is asked whether the CR goes to the current batch,
  the next batch, or the backlog at P1, P2, P3 or P4. The recommended default is the current
  batch; the user can choose another destination.
- A CR approved for the current batch is added promptly and the Foreman can take it. When the
  batch is empty, it pauses and stays open, awaiting another CR.

For example, `/chief-of-staff factory` starts a Foreman and, if no batch exists, opens an empty,
paused batch with continuous-stack delivery. A specified CR is recommended for the current batch
by default, with the destination question still presented to the user.

`/chief-of-staff direct` just set the chief of staff role without start a foreman, it does not start a batch.

`/chief-of-staff foreman parallel` starts a  foreman and note that the next batch will be started in parallel. The CoS recommends to start the batch in parallel in pause mode.

use argument-hint to display completion: `/chief-of-staff [foreman|direct|factory] [paralell|series|stack|continue-stack]`...

resolve conflict reasonability following what the user wants (`factory series` means to use series over continuous-stack)...

## factory-Q3 · Stack names in the argument hint

The owner, 2026-12-10, verbatim: « Met dans la CR add-a-fsctory alias le fait de nommer stack (=continuous stack) ou final-stack ou continuous-stack dans l’argument hint. »

The `argument-hint` names the stack choices `stack` (which means continuous-stack), `final-stack` and `continuous-stack`.

use argument-hint to display completion: `/chief-of-staff [foreman|direct|factory] [paralell|series|continue-stack|final-stack]`...

Accepted as well `/chief-of-staff foreman stack final`

Destination: running batch batch-35.

## factory-Q4 · When the retro is written

« À la fermeture »: one retro when the user closes the batch.

## factory-Q5 · The batch is closed during the session

« Il te demande »: the Chief of Staff asks whether to open a new empty paused batch or stop.

## factory-Q6 · When the destination is asked

« Au "assez grillé ?" »: as today, before the specification.

## Settled by the Chief of Staff (the user chose « Les importantes seules »)

- Spellings: `parallel` and `continuous-stack` only; the misspelled forms are not accepted.
- Backlog: the CR's current priority row is marked as the recommended one.

Spec critic: yes (what the user sees and decides, and the skill's arguments).

## factory-Q7 · A further yes at the opening

« Oui »: typing the command is the user's go; the plan is shown as a report.

## factory-Q8 · "Backlog" at "grilled enough?" in factory mode

« Spécifier puis ranger »: the CR is specified, then filed P1 to P4; filing it with no specification stays reachable by a free answer.

## Settled by the critic's recommended options (the user chose « Les importantes seules »)

- Finding 2: the Chief of Staff says in the batch's `brief.md` and in each order it relays that the retro waits for the close; the Foreman's card gains the rule.
- Finding 3: the factory mode is written in the batch's `brief.md` and read back from it.
- Finding 5: the factory ask is the Chief of Staff's only; the Griller keeps today's.
- Finding 7: an open direct-mode batch keeps its steering; the Chief of Staff says so and offers the switch.
- Apply findings 1, 8 to 11.

The critic's findings are in `work/critic-findings.md`: apply them as the lines above and the answers settle them.
