## Summary

Every session of this project loads `AGENTS.md` whole and pays for it at each call. The file was 51.2 KB, and about 36 KB of it described the CLI's scope and its named exceptions, which few sessions need. This PR moves that text to a root `CONSTITUTION.md`, read by section, and keeps a guard so `AGENTS.md` stays short.

## Deliverables

- `AGENTS.md`: 490 lines / 52,733 bytes (CRLF as LF) before, 153 lines / 16,611 bytes after. The two removed bullets ("The CLI's scope: …", "The CLI has named git exceptions: …") are replaced by one 8-line bullet that states the principle and names `CONSTITUTION.md` as part of the project's rules, with the same rank.
- `CONSTITUTION.md` (521 lines): an opening paragraph, an index, one heading per theme, one subheading per command. It is named as code, never linked, so `chantier rules` does not list it and no session loads it at start.
- Size guard `test_agents_md_stays_short`: fails over 500 lines or 18,000 bytes and tells the reader to move text, never to raise the limit. A second test holds that `rules` does not list `CONSTITUTION.md`.
- Pointers follow the text: `CONTRIBUTING.md`, `docs/protective-rules.md` (C26), the header of `board/griller.py`, and the tests that pin phrases.
- Host row `start-driver` and `docs/proofs/t3code.md`: the measured first call of a Driver in the last batch (69.9k tokens, 35 Drivers, 10-12 December 2026), dated and marked "before the shorter `AGENTS.md`". No figure for the shorter file is written.
- No screenshot: nothing visible changes.

## Blast radius

Grade: **1**. Documentation moves and one test; a plain `git revert` restores the previous layout.

## Autonomous decisions

- The planning sync's section sits before the commands, in the order the specification lists.
- The "below" and "above" left inside `CONSTITUTION.md` where they still point at text in the same file were kept.

## Known gaps

- The long gate `just scenario` was not run locally on Windows: the pipeline's ubuntu job is green at the head, and the local Windows run is owed only by the CR on top of the stack.
- The `start-driver` row line carries no date, since `test_host_rows.py` forbids one; the dates are in `docs/proofs/t3code.md`.
- A CR landing after this one that edits the moved text must put its edit in `CONSTITUTION.md`.

<details>
<summary>Details</summary>

## Changes

- `AGENTS.md`, `CONSTITUTION.md`, `CONTRIBUTING.md`, `docs/protective-rules.md`, `docs/proofs/t3code.md`, `skills/chantier/references/hosts/t3code.json`, `board/griller.py` (header only).
- Tests: `test_help_topics.py` (guard, rules test), `test_board_running_lane.py`, `test_watch_seatless.py`, `test_board_read_key.py`, `test_command_names.py`, `test_card_homes.py`.

## Human decisions

- The moved text goes to one root `CONSTITUTION.md`; `AGENTS.md` holds at most 500 lines and 18 KB; the kept rules are not rewritten.
- The host row carries that measured figure only, marked as measured before the shorter file.

## Impacts

Sessions start about 9k tokens lighter, an expectation and no target. Anyone changing what a command, the Board, a watcher or the planning sync reads, writes or runs reads its section of `CONSTITUTION.md`.

## Test plan

- [x] New or changed tests: the size guard and the rules test (new), six tests re-pointed at `CONSTITUTION.md`
- [x] Local gates at `34262f1` (before the restack onto CR-646's fix; patch unchanged): `just check-changed <base>`: pass (613 passed)
- [x] Evidence: the guard fails on a copy of 553 lines and on a copy of 18,740 bytes; `experiments/context.py` reproduces that measure's table, at `920569d`
- [x] Review: approved at `920569d`
- [x] Verified at `920569d`
- [ ] CI green at `920569d` (pending)

</details>

## Internal references

CR-650, batch-36, part 1 of two (part 2: `lighter-context-part-2-worker-notes-head`).
