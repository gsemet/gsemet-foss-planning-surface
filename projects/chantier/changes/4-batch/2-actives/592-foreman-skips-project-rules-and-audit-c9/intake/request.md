# The Foreman can skip the project's rules; the audit's C9 raises a false alarm on --help

Study asked by the owner on 2026-12-04 (« fait une etude pour le probleme de foreman »), after eval
run 10 (`evals/results/real-foreman-2026-12-04-run10.md`, findings 1 and 2).

## What happened

The Foreman ran `status`, `playbook --batch` and `next`, then sent `ready`; it never ran
`chantier rules`. Little harm here: the host had put the sandbox's `AGENTS.md` in its context, and
`rules` would have listed that file only. Runs 8 (high) and 9 (medium) ran it; runs 7 (high) and 10
(medium) did not, so the effort alone does not explain it. No recent change moved the line.

## Causes, ranked (effect inferred, text proven)

1. No command to copy: `references/foreman.md:9` says "Read rules and `status`" in prose; the
   Foreman brief's facts (`commands/brief.py`, `_foreman_lines`) name neither `rules` nor the
   instruction file.
2. The rules look already read: `AGENTS.md` is in context, and `status` prints
   `rules: .../references/floor.md` (`status/ready_line.py:169`).
3. The only exact pointer is in `take`'s output (`commands/facts.py:186`), aimed at Drivers.

## Proposed fix

1. `foreman.md:9`: run `$CHANTIER rules` and read what it lists, then `$CHANTIER status`.
2. `_foreman_lines`: add `project rules (above this card): $CHANTIER rules`.
3. `ready_line.py`: rename `rules:` to `floor:`; check the tests on that string.

If skipped again: print the `rules` file list in the brief (J14 would then change).

## C9: false alarm, confirmed

The flagged call ends with `chantier agents set --help`. `evals/kit/audit.py:144` matches bare text
and the check (about lines 1025-1027) does not exclude help calls. Ignore a match whose own simple
command holds `--help` or `-h` (reuse `HELP`, `ENDS`), and add a case in `evals/kit/dry_run.py`.
Related: one `--epoch` anywhere in a shell call satisfies the check for every command in it.
