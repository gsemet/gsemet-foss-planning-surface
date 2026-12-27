# Answers: small okfreq fixes

The user, 2026-12-27: "fais les tout de suite [...] il faut tout traiter", after a summary that named this request: drive W:, the limits of move and purge, two possible crashes, the wrong wording value copied by config-merge.
Destination: running batch batch-04.
The user grants the merge of the verified PRs of this batch, with Linux and Windows green, and of its version PR (2026-12-27, "Vous, release comprise").

Settled by the Chief of Staff (technical, each to correct if the code says otherwise):
The points of this CR, taken from `okfreq-move-leftovers`:
- Source or test folder given as an absolute path outside the project: move and purge show the existing scan warning in the preview and in the result. No path is written into a requirement.
- Case-insensitive markers.id_pattern (only a pattern that opens with a flag that includes `i`): move rewrites an ID that the trace scan recognises as a marker; any other mention in another case is listed. purge lists such markers and mentions and does not block. The default pattern does not change.
- The preview of move announces each W008 the move would add.
- The reference page says that a read-only requirement cannot be moved on Windows.
- Reference-link definitions in an unusual place: recompute the path where the parser can locate the definition safely; what remains is listed by the command.
- purge, leading commas: no line with only a comma is left.
- purge, slow: profile it on about 1300 requirements, half retired. Fix the main cost if the change stays contained, and give the times before and after. No promised figure.
- No change of any exit code for a case that works today.

Spec critic: ran once on the specification before the split (2026-12-27); its points are in `okfreq-move-leftovers/02-answers.md`.

Destination: running batch batch-04.
Specification final, 2026-12-27: no open question. The go is the user's "fais les tout de suite".
