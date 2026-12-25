# CR-683: before and after

Before: base `819fd0aa40bdc2d7fe95f0529b631b5f50cb9c55`, on a detached worktree.
After: head `42f232a06c4773bb58460a7126a87c97673770d5`.
No screenshot: the output is plain command text.

Reproduce, from `work/verifier/`, with the worktree's `.venv` Python and `-B`:
`flow.py setup <tree>`; `board.py <tree>` in the background; `flow.py login <tree> <link>`;
`flow.py cases <head tree> <base tree>`; `flow.py config <head tree>`; `call.py <op> [json]`.

| Pair | Before (base) | After (head) | Files |
|---|---|---|---|
| Nothing described, `surface.slots` not set: three `take`, `next`, `status`, the record | same | same, but the take line of `next` gains "or a wait for an environment" (specification, section 5) | `nothing-described-nolimit-base.txt`, `-head.txt` |
| The same with `surface.slots: 4` | same | same, with the same one wording | `nothing-described-4-base.txt`, `-head.txt` |
| `environments` | no such command (`invalid choice`) | lists the machines | `flow-cases.log` (local) |
| `take --why`, `take --later` | `unrecognized arguments` | accepted | `flow-cases.log` (local) |
| A machine described at 0 slots | not limited | refused | `flow-cases.log` (local) |
| `tests/test_environments.py` | fails to import `environment_slots` | 33 passed | command in `../../verify.md` |
| `models`, `models set` | work (no key at the base) | work with nothing described; `TypeError` with environments described | `models-with-environments.txt` |
| The Configuration page's data (`config.get`) | - | 200 with nothing described; 500 with environments described | `config-page-500.txt` |
