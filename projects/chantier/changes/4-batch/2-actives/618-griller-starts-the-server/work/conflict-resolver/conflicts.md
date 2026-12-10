# CR-618 rebase on origin/main (91fe024a)

One commit replayed: 322f6b52, now 79b14672. CR-610's commit is on main and was skipped before this run.

## skills/chantier/scripts/cli/tests/test_brief_bytes.py

- Docstring: kept main's sentences (CR-611, CR-614), then CR-618's sentence about the Griller after them.
- `BRIEF_BYTES`: `chief-of-staff` 10_500 and `foreman` 7_500 from main; `griller` 6_900 from CR-618 (main had left it at the base's 6_300).
- Measured after the resolution: chief-of-staff 10463, griller 6818, foreman 7446. Each is the figure rounded up to the next 100.

The other files merged without conflict. `scenario/run_scenario.py` was left as merged: the missing `seatless_griller` entry in CASES is the coder's next fix.

## Fast gate

`just check-changed origin/main`: exit 0, 4177 passed, 39 skipped; release-notes ok.

# Second rebase, on origin/main (cd0e3b22)

Replayed: 79b14672 (now 0d68101a), conflicts below; d1e0944c (now f2adef1b), clean.

**One change is staged and not committed (the resolver does not commit): `skills/chantier/references/hosts/t3code.json`.** It shortens a `run-watcher` line from 163 to 160 characters; without it, commit 0d68101a fails `test_host_rows.py::test_every_way_has_a_tool_its_means_and_a_mark[t3code]`. It must be committed before the push.

## Conflicted hunks

- `AGENTS.md` (watcher paragraph): main's issue Griller text kept; CR-618's seatless watcher clause added after it, naming it beside the issue Griller's watcher too.
- `references/griller-skill.md`: main's study line, then CR-618's two lines (watcher lines; isolated with or without a server), which replace main's older "Isolated" line.
- `references/hosts/t3code.json` (`run-watcher` roles): both `griller` (CR-618) and `issue-griller` (main). CR-618's "a Griller" is now "isolated Griller" in the three lines that would otherwise cover main's issue Griller.
- `commands/webui.py` (imports): `STEP_S` from `watch_confirm` (CR-618), `START_S` from `watch_seat` (main).
- `declare/watch.py` (help): main's issue Griller text, then CR-618's `--no-seat` clause.
- `hub/watch_seat.py`: main's module functions and CR-618's hooks merged. `plan_start` (seat rule and dev-build check), `start_board` (spawn, then `watch_confirm.started_board`) and `register_seat` replace main's `start_board`, `register` and `where`; CR-618's `taken_over`, `held_session`, `seat_named` unchanged.
- `hub/watch.py`: the overridable methods `starting`, `register`, `_take_over`, `_mine` (CR-618) call those functions; an issue Griller (main) registers no seat, takes over no server and starts none, and `_mine` keeps its comment filter. To stay under the 400-line cap (396), the silent-server end text moved to `watch_confirm.silent_end`.
- `tests/test_brief_bytes.py`: both docstring passages; main's figures, `griller` 7_200 (main 6_600 plus CR-618's lines).
- `tests/test_help_topics.py`: main's two totals replace the per-topic figures (CR-618's side); raised to `TOPICS_TOTAL` 364_600 and `REFERENCES_TOTAL` 683_500 for CR-618's text.

## Changes outside the conflict markers

- `hub/watch_seatless.py`: `self.griller = None`, so a seatless watcher whose session holds an issue claim does not turn into the issue Griller's watcher (the spec's behaviour holds).
- `tests/test_watch_seatless.py`: the t3code `run-watcher` ways have three marks (main added the issue Griller's way).

## Fast gate

`just check-changed origin/main`, first run: exit 1, 4253 passed, 39 skipped, 1 failed (`test_host_rows.py::test_every_way_has_a_tool_its_means_and_a_mark[t3code]`, the long line above).

`just check-changed origin/main`, with the staged line: exit 0, 4254 passed, 39 skipped; release-notes ok.
