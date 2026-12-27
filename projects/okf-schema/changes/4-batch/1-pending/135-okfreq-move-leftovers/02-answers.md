# Answers: small okfreq fixes

The user, 2026-12-27: "fais les tout de suite [...] il faut tout traiter", after a summary that named this request: drive W:, the limits of move and purge, two possible crashes, the wrong wording value copied by config-merge.
Destination: running batch batch-04.
The user grants the merge of the verified PRs of this batch, with Linux and Windows green, and of its version PR (2026-12-27, "Vous, release comprise").

Settled by the Chief of Staff (technical, each to correct if the code says otherwise):
- Every point of intake/request.md is in scope. Title: "okfreq: fix the small gaps of move, purge and validate".
- Drive W: a finding is a warning by its code (W and digits, then a separator), never by its first letter. One shared function for the four places.
- No config.yml: every command that needs it says so in one line that names the expected file, with exit code 2 if the other configuration errors use 2, else theirs. No traceback.
- Empty `scopes:`: `unknown scope`, as for any scope that is not there. Check purge and the other readers of `scopes`.
- The temporary folder on Linux: a removal that fails never hides the result of the command; a warning names the folder left.
- Source or test folder given as an absolute path outside the project: move and purge show the existing scan warning in the preview and in the result, so the user knows that markers there were not seen. No path is written into a requirement.
- Case-insensitive markers.id_pattern: an ID that the trace scan recognises as a marker is rewritten with the new ID; any other mention in another case is listed with the citations left to the user.
- The preview of move announces each W008 the move would add.
- The reference page says that a read-only requirement cannot be moved on Windows.
- Reference-link definitions in an unusual place: recompute the path where the parser can locate the definition safely; what remains is listed by the command, not only documented.
- config-merge refuses a wrong value of the source before it writes, for every setting the loader checks, not only wording.
- purge, leading commas: no line with only a comma is left.
- purge, slow: profile it on a generated bundle of about 1300 requirements, half retired. Fix the main cost if the change stays contained, and give the times before and after. No promised figure.
- No change of any exit code for a case that works today.

Questions of the specification, settled by the Chief of Staff on 2026-12-27:
- Q1: only patterns that open with a flag that includes `i`. The default pattern does not change.
- Q2: purge does not block on a marker in another case, so no exit code changes; with such a pattern it lists it under `Cited elsewhere, not changed`.
- Q3: yes, a wrong value that is only a conflict stays a reported conflict, exit code 0.

Spec critic: yes, once: the CR touches commands that rewrite or delete files in several places, and what the user sees.

Spec critic (2026-12-27), 6 points, settled by the Chief of Staff:
1. Split in two CRs. This one keeps the wrong results and the tracebacks: warnings by code, missing config.yml, empty scopes, folder of copies, config-merge. `okfreq-move-purge-report-gaps` takes the rest: folders not scanned, IDs in another case, W008 in the preview, reference definitions, leading commas, speed of a purge, the Windows limit in the reference page.
2. Yes: an error under a folder such as `Web/` is an error on every system. Told to the user on 2026-12-27. The pull request names the case for the release notes.
3. The message for a missing config.yml names the folder given and the places searched.
4. and 5. Only `wording`, `missing_markers` and unknown keys can be copied wrong; the text and C14 say so.
6. One id_pattern in the other CR, `(?i)(swrs|strs)-[a-z0-9-]+-\d+`, which matches every ID of the test project.

Destination: running batch batch-04.
Specification final, 2026-12-27: no open question. The go is the user's "fais les tout de suite".
