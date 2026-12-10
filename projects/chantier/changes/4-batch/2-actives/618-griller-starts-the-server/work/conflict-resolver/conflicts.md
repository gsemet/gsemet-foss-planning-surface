# CR-618 rebase on origin/main (91fe024a)

One commit replayed: 322f6b52, now 79b14672. CR-610's commit is on main and was skipped before this run.

## skills/chantier/scripts/cli/tests/test_brief_bytes.py

- Docstring: kept main's sentences (CR-611, CR-614), then CR-618's sentence about the Griller after them.
- `BRIEF_BYTES`: `chief-of-staff` 10_500 and `foreman` 7_500 from main; `griller` 6_900 from CR-618 (main had left it at the base's 6_300).
- Measured after the resolution: chief-of-staff 10463, griller 6818, foreman 7446. Each is the figure rounded up to the next 100.

The other files merged without conflict. `scenario/run_scenario.py` was left as merged: the missing `seatless_griller` entry in CASES is the coder's next fix.

## Fast gate

`just check-changed origin/main`: exit 0, 4177 passed, 39 skipped; release-notes ok.
