Short name: stack-lease.

## stack-lease-Q1 · What the CR corrects

« Les deux »: the Foreman's stale stack lease no longer needs a forced take-over, and the refusal on a stack lease passed to `ship` or `gate` names the command to run.

Grilled enough: yes.
Spec critic: yes (lease behaviour and a CLI refusal).
Destination: running batch batch-35.

## Settled by the recommended options (the user chose « Les importantes seules »)

- Finding 1: one refusal says both: the CR's lease `<n>` ended, stop if it was yours; if you are the stack driver, the form with no `--lease`.
- Finding 2: `note <cr> --lease <stack n>` refuses as `ship` and `gate`: run `note <cr> …` with no `--lease`.
- Finding 3: once the host shows the stack driver ended: `agents set stack - --epoch <n>`, then `take stack --epoch <n>`; `take stack --reclaim` named only for a live lease on the user's word.
- Writer's question 1: only the stack, not `agents set <cr>|O-k -`. Question 2: the risk of taking over a driver not yet recorded is accepted.
- Apply findings 4 to 7.

The critic's findings are in `work/critic-findings.md`: apply them as the lines above settle them, and every other one as its stated fix.
