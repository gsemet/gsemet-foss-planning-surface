## Summary

Two faults of the stack's lease, corrected together.

- **A stack number on a CR's command.** `ship`, `gate`, `note` and the other CR commands answered `claim lost: … stop now` to a stack driver that passed its stack lease number. They now refuse with a text of their own (exit 2, nothing recorded) that says the number is the stack's and what to run. When the number is also the CR's own ended lease, the text keeps the old Driver's stop clause first.
- **A stale stack lease.** `take stack` now takes over a not confirmed stack lease when no stack driver is recorded, with no `--reclaim`, and `agents set stack -` ends the stack lease whether it is live or not confirmed. A live lease is still refused. The texts for a stale stack lease name `agents set stack - --epoch <n>` then `take stack --epoch <n>`.

CR and QA order leases keep their rules.

## Changes

- New module `core/lease_stack.py` for the refusal's words (`core/leases.py` passed the 400-line limit).
- `next <cr> --lease` refuses the stack's number as `round` does.
- `access <cr> --lease` agrees with the refusal for a working CR.
- The stack driver's `lease:` line and the `stack-gate` cards say `ship`, `gate` and `note` take no `--lease`; `lease` and `lease-steering` topics updated.
- Size figures: `lease` 3052 to 3269, `stack-gate` 1477 to 1521, `stack-make` 3321 to 3365.

## Test plan

- [x] In-process tests in `test_lease_commands.py` for the refusals, the take-over, `access` and the due texts
- [x] `just check-changed origin/main`
- [ ] Long gate `scenario`
- [ ] Verifier at the pushed head

## Review

- [ ] Inspector

## Known gaps

None.

## Merge note

The pending `owed-local-long-gate` CR edits the same two `stack-gate` topics and size figures: whichever lands second sets the figures again on the rebased head.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
