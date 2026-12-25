# CR-683: before and after

Before: base `baff6199171024b5be6161cdb53a865aa29731ba`, an export of its tree (`git archive`) under scratch.
After: head `3c30038e8a060078a1e2f6ab2e45a90f9cadf861`.
The C1 crash pair has its before at `42f232a06c4773bb58460a7126a87c97673770d5`, the head the last pass failed.
No screenshot: the output is plain command text.

Reproduce, from `work/verifier/`, with the worktree's `.venv` Python and `-B`:
`r4.py` (parts `setup`, `cli`, `board`, `api`) and `r4_restart.py`;
`flow.py setup <tree>`; `board.py <tree>` in the background; `flow.py login <tree> <link>`;
`flow.py remote <tree>`; `flow.py cases <head tree> <base tree>`; `r4_c2.py <head tree> <base tree>`.

| Pair | Before | After (head) | Files |
|---|---|---|---|
| Nothing described, `surface.slots` not set: three `take`, `next`, `status`, the record | base | same, but the take line of `next` gains "or a wait for an environment" (specification, section 5) | `nothing-described-nolimit-base.txt`, `-head.txt` |
| The same with `surface.slots: 4` | base | same, with the same one wording | `nothing-described-4-base.txt`, `-head.txt` |
| `environments` | base: no such command (`invalid choice`) | lists the machines | `flow-cases.log` (local) |
| `take --why`, `take --later` | base: `unrecognized arguments` | accepted | `flow-cases.log` (local) |
| A machine described at 0 slots | base: not limited | refused | `flow-cases.log`, `flow-cases-c2.log` (local) |
| `models`, `models set` with the example described | 42f232a: `TypeError` | exit 0, the files written, the block kept | `models-with-environments.txt`, `environments-described-r4.txt` |
| The Configuration page's data (`config.get`) with the example described | 42f232a: 500 | 200; `config.put` 200 on a surface | `config-page-500.txt`, `environments-described-r4.txt` |
