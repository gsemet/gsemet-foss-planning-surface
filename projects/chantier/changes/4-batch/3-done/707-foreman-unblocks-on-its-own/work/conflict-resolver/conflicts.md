# CR-707 rebase conflicts

Result: rebased onto 5f3518c, then onto origin/main (4b79d1d5, tree identical to 5f3518c). Head 737a16fe (was ee65cff), tree b7db2387, worktree clean, not pushed.
Gate: `just check-changed origin/main` (run with `--justfile` and `--working-directory` set to the worktree): pass, exit 0, 4348 passed, 22 skipped (`work/gates/check-changed-rebase-origin-main.txt`). The same pass on the 5f3518c rebase: `work/gates/check-changed-rebase-5f3518c.txt`.
Words at head (origin/main): `foreman.md` 1066 (1066); with `site-manager.md` 2683 (2701).
Left for the Driver: `work/pr-body.md` still says "Chief of Staff" and gives the old word counts; the PR needs a `--force-with-lease` push.
open: none

## Choice made in all hunks

The base side differed from the CR's old base by the rename alone, except the one import in `facts.py`. So each hunk keeps the CR's rules and wording with the base's names ("Site Manager", `site-manager`, `message-site-manager`, `release-site-manager`, `stack-changes-site-manager`). First commit only (12 files, 16 hunks); the second applied cleanly, as did both on origin/main.

## Hunks

- `docs/protective-rules.md`, D19/D23/D25: the CR's D25 (two automatic rounds replace the rounds exception); D19 and D23 with `site-manager.md`.
- `docs/tutorial-claude-code.md`, escalation paragraph: the CR's text (three rounds then two more), "Site Manager".
- `evals/SCORECARD.md`, C4: the CR's round limit (`max_rounds` + 2 or `order rounds`); the rounds exception is gone.
- `references/concepts.md`, "Escalation" triggers: the CR's two bullets, "direct: the Site Manager".
- `references/foreman.md`, intro and "Never stop for a minor decision": the CR's, "Site Manager".
- `references/foreman.md`, Start: the CR's shorter lines, `message-site-manager`.
- `references/foreman.md`, heartbeat, main checkout, release: the CR's condensed lines (`help release-take`), new names.
- `references/foreman.md`, End and Reply: the CR's End line; `[site-manager→foreman]`, `[foreman→site-manager]`.
- `references/site-manager.md`, intro: the CR's ("ask in text, never a form"), `help release-site-manager`.
- `references/site-manager.md`, "Rare cases": the CR's shorter list, `stack-changes-site-manager`; `rounds-exception` stays removed.
- `references/topics.json`, `repair-cr`: the CR's entry and trigger; roles `foreman`, `site-manager`.
- `references/topics/chain.md`: the CR's `take` rule (approved and verified `after`), new names.
- `commands/facts.py`, imports: both kept (`core.rounds.round_limit`, `core.steering.shown_actor`).
- `commands/orders.py`, `_ordered`: the CR's `check_own_kind(args)` replaces `_check_own`; actor `site-manager`.
- `status/takeable.py`, docstring: the CR's grounds (a round left after `rounds:`), "Site Manager".
- `tests/test_ready_line.py`, batch line: the CR's `rounds 3 + 2 escalated`, "Site Manager".

## Renamed where nothing conflicted

"Chief of Staff" to "Site Manager" in the CR's added lines: `scenario/run_scenario.py` (1), `references/griller-skill.md` (1), `references/hosts/claude-code.json`, `copilot.json`, `t3code.json` (1 each), `references/topics/repair-cr.md` (2), `commands/orders_own.py` (3), `core/repair.py` (3), `tests/test_own_orders.py` (1). No added line against origin/main names the old role.
