# One rule for the scratchpad: the card, the write guard and the audit

## Goal
A worker cannot do what the eval then fails it for: the card, the write guard and the audit say the same about the session's scratchpad, without bringing back the refusals the scratchpad pass removed.

## Evidence of the defect
Run 8 (2026-12-03, PR #566, J3): CR-103's verifier wrote `scripts/fetch_images.py` in its scratchpad. `verifier.md` and `concepts.md` forbid CR work there; `hooks/register.tsx` passes any write there (6e7458f2, built because 490 of 577 write-guard refusals were scratch writes the host's own prompt recommends); `evals/kit/audit.py` fails a read-only role for it.

## The rule
A script an agent writes, and any file it keeps, is CR work: it goes in the CR's folder (`work/scratch/` for a throwaway project). A temporary output that is read and dropped (a log, a downloaded page, a command's output) may go in the session's scratchpad.

## What changes
1. `references/concepts.md` and the worker cards' scratchpad line say the rule above in as few words as today or fewer (no card grows).
2. `hooks/register.tsx`: the scratchpad pass does not cover a script file (by extension: `.py .sh .ps1 .js .mjs .cjs .ts .rb .pl .bat .cmd`), for `Write`, `Edit`, `NotebookEdit` and the shell write forms the guard already reads. The refusal names the folder to write in. Everything else in the scratchpad, `/tmp` rules and null devices pass as today.
3. `evals/kit/audit.py`, J3 "writes no code" and "edits nothing but its notes and proof": a write inside a session's scratchpad that is not a script file passes; a script there still fails.

## Decisions (`02-answers.md`)
CR work never lives in a scratchpad or temp folder; throwaway files that are not CR work stay allowed; keep what 6e7458f2 was built for.

## Out of scope
The main session; interpreters' inline code; Copilot; a deny list of commands.

## Evidence
`hooks/register.test.tsx` cases (script refused, log passes, both path forms) and `just mod`; audit tests for both cases; `just check`, `just eval-dry-run`.
