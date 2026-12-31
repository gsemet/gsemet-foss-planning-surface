# Follow-ups left by CR-707 (the Foreman keeps the batch moving)

Gaps named at hand-back (ask A-17, https://github.com/gsemet/chantier/pull/771):

- The CLI does not refuse an own repair add after the Site Manager's "no" (an order note); only the card says to abide by it.
- With no `escalation:` line, `round` still says the Coder starts on that line; the rule then gives the ordinary model and a note.
- The pictures of `docs/views.md` still show rounds as `1/3`.
- A chained start waits for no CI, while a Driver reads CI before the verification: it gains little unless the one below stays blocked.
- The Board restart rule asks for the last `--host` and `--port`; no command prints them after a clean stop.
- Between the user dropping a verified change and its cancellation, a chained change can still be taken on the dropped branch.
- Read in the code, not run: idle-slot accounting could count as takeable a change `take` refuses, when the one below carries a departed change.
- `order rounds` below the automatic limit answers `up to <n> rounds` while the limit stays 5.
