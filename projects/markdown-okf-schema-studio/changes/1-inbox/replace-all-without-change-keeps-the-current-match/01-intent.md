# A Replace all that changes nothing keeps the current match

Source: `intake/request.md` (a gap stated by CR-679, PR #802; filed on the owner's word, 2026-12-25).

After a Replace all that changes nothing, the find bar and its requirement disagree: the bar keeps the current
match, and the requirement says the first match left becomes current. They must say the same.

The owner wants it in batch-16, before release 1.19.0.
