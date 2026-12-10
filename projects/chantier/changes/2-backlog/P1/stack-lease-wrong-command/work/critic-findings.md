# Spec critic findings (2026-12-10)

1. **inconsistency** — Part 1, spec lines 49-52 and 73. **Touches behaviour.**
 - Lease numbers are counted per unit (`core/leases.py:130`, `old.n + 1 if old else 1`), so a CR's ended lease and the live stack lease often share a number; both start at 1.
 - The condition "that lease ended, and the stack lease has that number" also catches a CR's old Driver passing its own ended number after its hand-back, an `order hold` or `agents set <cr> -`.
 - That Driver would read "is the stack's: run `ship <cr> <pr link>` with no --lease", which is accepted (`ended_ok`), instead of `claim lost … stop now`.
 - This contradicts `topics/lease.md:7` ("Stop at once"), `topics/restart.md:6` and the check at `scenario/run_scenario.py:11044`.
 - Draft question: "When the number given is both the CR's own ended lease and the stack's live lease, what does the command answer?"
   - a. One refusal that says both: the CR's lease `<n>` ended, stop if it was yours; if you are the stack driver, the form with no `--lease` (recommended).
   - b. `claim lost` as today; the stack's text only when the number is not the CR's own.
   - c. The stack's text always, as the spec is written.

2. **inconsistency** — Part 1, spec lines 65-67, against `references/topics/stack-checks.md:5`. **Touches behaviour.**
 - The spec puts `note` among the commands that "are `<cr>`'s Driver's".
 - The stack driver's own card tells it to run `$CHANTIER note <cr> "gaps: …"`, and `note` accepts no `--lease` (`driver_notes.py:31`, `required=False`).
 - A stack driver that adds its number to `note` would be told the command is not its own.
 - Draft question: "`note <cr> --lease <stack n>`: which refusal?"
   - a. As `ship` and `gate`: the stack's number, run `note <cr> …` with no `--lease` (recommended).
   - b. The spec's Driver-only text.

3. **inconsistency** — Part 3, spec lines 98-103, against `commands/driver.py:106-111`, `status/due.py:239-247` and `core/leases.py:247-251`. **Touches behaviour.**
 - `_take_stack` refuses whenever a stack agent is recorded, before `check_free`, with or without `--reclaim`.
 - So "`take stack --reclaim` stays for a recorded driver's stale lease" names a path that does not exist.
 - `_reclaims` lists the stack only while an agent is recorded and advises `take stack --reclaim --epoch <n>`, a command refused in that state; the spec says this text "stays true".
 - After part 3, `_late_ship_tail`'s not-confirmed text for `stack` and the `lease-steering.md:7` clause point at the same route that is no longer needed.
 - Draft question: "For a stale stack lease with a stack driver still recorded, what do `next`'s due line, the refused `stack`/`forge-stack` tail and `help lease-steering` name?"
   - a. Once the host shows it ended: `agents set stack - --epoch <n>`, then `take stack --epoch <n>`; `take stack --reclaim` named only for a live lease on the user's word (recommended).
   - b. Today's texts unchanged, with the spec's sentence at lines 98-99 and 102 removed.

4. **inconsistency** — Part 1 `access` paragraph (lines 76-78) and Evidence 5, against `commands/access.py:144-145`. **Does not touch behaviour.**
 - `_push_lines` answers `push: refused: <cr> is <status>` for any CR that is not `working`, before `_lease_lost` runs.
 - On the handed-back CR of Evidence 1, `access <cr> --lease <stack n>` can never say the number is the stack's; only the live-Driver case reaches it.
 - Fix: Evidence 5 names a `working` CR in the chain, and the `access` paragraph says the handed-back case keeps `<cr> is ready`.

5. **inconsistency** — Part 1 texts (lines 58-61) against `references/topics/lease.md` and `references/topics.json:113`. **Does not touch behaviour.**
 - The new refusals end with `help lease`, but that topic has no line for a stack number on a CR's command, and the spec changes no line of it.
 - Fix: add `topics/lease.md` to the changed cards with one clause for this refusal, or drop the `help lease` pointer from the new texts.

6. **inconsistency** — Part 1, lines 66-67, against `core/leases.py:96-113`, `commands/msg.py:82` and `stack-driver.md:3`. **Does not touch behaviour.**
 - "The stack's number goes on `stack`, `forge-stack`, `push <cr> --unit stack` and `lease stack`" omits commands that accept it: `verdict`, `wait`, `log` and `handoff` (through `unit_for`), `msg steering --cr stack` and `next stack`.
 - Fix: the spec says the list is not exhaustive, or names them all.

7. **inconsistency** — Evidence (lines 123, 143), against `skills/chantier/scripts/cli/tests/test_help_topics.py:38` and the pending `2-backlog/P1/owed-local-long-gate/03-change-spec.md` section 7, also bound for batch-35. **Does not touch behaviour.**
 - The spec names only the stack driver's brief figures. Its edits to `stack-gate.md`, `stack-gate-t3code.md` and `lease-steering.md` also move the help topics' size figures.
 - `owed-local-long-gate` edits the same two `stack-gate` topics and sets the same figures.
 - The tests live in `skills/chantier/scripts/cli/tests/`, not `tests/`.
 - Fix: Evidence 9 adds the `test_help_topics.py` figures for the three topics, notes that the later of the two CRs sets them again, and gives the tests' real path.
