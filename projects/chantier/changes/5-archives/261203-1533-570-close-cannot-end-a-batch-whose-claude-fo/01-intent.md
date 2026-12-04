# close can always be forced on the user's yes, a gone transcript included

The owner wants `close` to refuse an unknown cost and to keep a way to close anyway: « Ok pour close qui refuse de clore sans cout, mais il faut un force pour clore quand même » (2026-12-03). CR-565 gave `close --unpriced`. One case is left with no way at all: on Claude Code, when the current Foreman's transcript file is gone, the "something still runs" check (`rails_idle.py`) cannot read it and refuses before pricing; `--unpriced` does not pass it, and `--stopped` does not take an unreadable one.

Wanted: on the user's explicit yes, such a batch can be closed.

Source: `intake/request.md`; CR-565's Known gaps and its Verifier's probe.
