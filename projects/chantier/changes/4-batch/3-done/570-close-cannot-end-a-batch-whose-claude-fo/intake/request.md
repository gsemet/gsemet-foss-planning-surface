# close cannot end a batch whose Claude Foreman transcript is gone

On Claude Code, a batch whose current Foreman's transcript file is gone cannot be closed, with or without `--unpriced`: the "something still runs" check (`rails_idle.py`) cannot read the transcript and refuses before pricing, and `--stopped` does not take an unreadable one either.

Found by CR-565 (batch-33), probed by its Verifier at the PR's head, and named in the PR's Known gaps. The refusal existed before that CR.

The owner's words (2026-12-03): « Ok pour close qui refuse de clore sans cout, mais il faut un force pour clore quand même ». This case is one where nothing forces the close. T3 Code is not affected: there, a gone transcript closes with `close --unpriced --yes`.

Wanted: on the user's explicit yes, such a batch can be closed. What the flag may skip of the "still runs" check, and how a running agent is still never closed over, is to be settled in the specification.

Filed by the Chief of Staff (2026-12-03). Not started.
