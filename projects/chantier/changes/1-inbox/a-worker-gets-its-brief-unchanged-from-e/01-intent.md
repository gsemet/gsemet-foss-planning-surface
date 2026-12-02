# A worker gets its brief unchanged from every starter

A worker started by a stack driver, a Foreman or a CR Driver must get its brief unchanged. Eval run 6 (T3 Code) audit: 6 agents (retro-critic, 2 conflict-resolvers, 2 inspectors, 1 verifier) were not told to read their brief or had no `writes:` line (J1, J12), and read-only workers wrote their notes outside `work/` (J3).

Fix, cards and one CLI line:
1. The retro-critic's cards (`topics/retro-critic.md`, `retro-route.md`, `chief-of-staff.md`) say the first line comes from `playbook`, while `concepts.md` and the host row `start-retro-critic` say to use `brief`'s output. One rule: run `$CHANTIER brief retro-critic`, pass its output unchanged.
2. The stack driver's card and the stack topics (`stack-restack`, `stack-record`, `conflicts`) say, as `cr-workers.md` does for a CR Driver: start a worker with the output of `brief <role> <cr>`, unchanged; after a rebase or restack run `brief` again, never edit a line of it, never cut it with `head`.
3. The brief's facts carry a `work:` line (`<CR folder>/work`) and the investigator, verifier and coder cards write their notes there, as the verdict rule expects.

Tests stay few; the CLI line has one.
