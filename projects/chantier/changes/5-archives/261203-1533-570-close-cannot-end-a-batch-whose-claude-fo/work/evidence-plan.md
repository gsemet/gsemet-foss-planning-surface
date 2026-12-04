# CR-570 evidence plan (written by the Driver; no investigator: the specification's study maps the code)

Kind of change: CLI behaviour (`close`), host-dependent (Claude Code, T3 Code, Copilot), cards and docs.

Matrix (each cell: host / case, result it must show, flow that proves it). In-process tests under
`skills/chantier/scripts/cli/tests/` on made-up transcripts; the new ones fail at base 4e5c55ff.

1. Claude Code, current Foreman's transcript gone (paused batch): refused with no flag, `--yes`,
   `--unpriced --yes`, naming `--stopped <session id>`; `--stopped <id>` refused on pricing, naming both
   flags; `--stopped <id> --unpriced --yes` closes; batch-NN.json/.md hold no temp path, projects folder
   or session id.
2. Claude Code, cut last line: needs both flags, then closes. Held Driver with no file, named `<id>` or
   `agent-<id>`: closes with `--stopped`, total `at least` naming the unit, no path.
3. Claude Code, Foreman gone and a held agent running: `--stopped <foreman>` (with/without `--unpriced`,
   `--yes`) refused naming that agent, no file changes. Recorded stack agent: refused with every flag.
4. Claude Code, held agent with no file and live lease (by expiry; kept by a long gate): refused with
   every flag, its own `--stopped` included; text names lease (and gate), no `agents set`.
5. Claude Code and T3 Code, unreadable `.meta.json`: `close` with no flag still raises; `--unpriced --yes`
   closes with `closed_unpriced`, no path. Beside a Chief of Staff's subagent on a priceable
   Foreman-steered batch: `--unpriced --yes` keeps the total, marks only those lines unknown.
   `test_cost_receipt.py::test_a_read_that_stopped_the_command_still_stops_it` unchanged and green.
6. Copilot, `events.jsonl` that cannot be decoded: refused as unpriced, closed with `--unpriced --yes`,
   no path kept.
7. `just check`, `just eval-dry-run`, `just scenario` (CI ubuntu job and the local Windows gate if the
   stack asks it of this CR). Card tests read the shipped files at the head.

Nothing to screenshot: no pane, no web client.
