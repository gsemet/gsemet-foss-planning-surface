# Answers

Short name: `owed-gate`

## owed-gate-Q1 · What the CR corrects

« L'affichage »: the rule stays; chantier says the local long gate is still owed until it has really run.

Grilled enough: yes.
Spec critic: yes (gate wording and what the CLI reports as owed, before a merge).
Destination: running batch batch-35.

## owed-gate-Q2 · One CR or two

« Une seule ».

## owed-gate-Q3 · A project with no local-run rule

« Oui, partout »: a pass carried over code it did not hold reads owed whatever the rules; the words drop "local".

## Settled by the recommended options (the user chose « Les importantes seules »)

- Finding 1: a CR above takes over the local run only when it has a PR stacked on it, as the record last read it.
- Finding 2: only a CR with no CR above it (each part's top; every CR in parallel or series) reads `not run, owed`; the others keep `carried from`, with the CRs across named.
- Finding 4: the steering session's due list has one item naming the CR, the head and the CRs across, pointing at `help local-gate`.
- Finding 9: the `--no-gate` owed line prints only when the steering session says the rule exists (`judge --local-gate`; the hand-back line worded as a reminder), never for a release CR.
- Finding 10: `status`'s `owed before the merge:` and `long gate owed:` name it; the gate column keeps `exempt: <reason>`.
- Finding 11: when git cannot tell what a carried pass crossed, it reads owed and says it could not be read.
- Spec writer's question 1: a clean rebase with no batch CR below stays carried. Question 2: a CR below whose tip moved since the run counts as across.
- Apply findings 5, 6, 7, 8 and 13.

The critic's findings are in `work/critic-findings.md`: apply them as the lines above settle them, and every other one as its stated fix.

## Settled by the Chief of Staff after the second run (the user chose « Les importantes seules »)

- The new due item replaces the "handed back …, no ask yet" item, as written.
- The `--no-gate` reminder and the owed lists appear only when `chantier.yaml` names a long gate, as written.
- No second critic pass: the changes are the critic's own recommended options.
