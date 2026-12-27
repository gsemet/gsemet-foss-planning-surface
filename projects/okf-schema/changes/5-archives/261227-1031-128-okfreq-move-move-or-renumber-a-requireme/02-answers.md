# Answers

Short name: `move`

User's go (2026-12-26), verbatim: "Ok on lance ces 9 points".
Common to the nine CRs launched together: the text and code baseline is `origin/main` 5bfe42a (0.21.0); the Studio restructure that inspired several requests is already done with its own script, so nothing here migrates Studio. The release is out of scope.

move-Q1. Moving an approved requirement, whose number changes but not its text: what becomes of the approval?
User: "Gardee, et notee (Recommande)": `approved_by` and `approved_at` stay unchanged; the log names the old and the new ID.

move-Q2. What stays at the old ID?
User: "Rien, sauf la trace (Recommande)": the old file goes, the old ID is added to `retired_ids` and is never reused, and the old -> new mapping is written to a file. No forwarding requirement.

Decided by the Chief of Staff:
- One requirement (`okfreq move <ID> --scope <scope>`) and a bulk mode from a file. UUID kept. New IDs by the `okfreq new` numbering.
- Rewritten: relation fields, citations in requirement bodies, markers in the configured source and test directories, `#S<n>` fragments kept. `tiers/log.md` history is never rewritten; an entry is appended. IDs found elsewhere in the project (docs, scripts) are listed, not changed.
- Preview by default, written only with `--yes`, as the other lifecycle commands. All or nothing: a failure leaves the bundle and the sources as they were, or says exactly what to restore.
- After writing, the check of `trace-compare` runs and must find nothing lost.
- The shared guideline and the gardening skill, which say never to renumber, name this command as the only way.
- Mapping file, one format shared by the three CRs trace-compare, move and bulk-purge (defined first in trace-compare): JSON or YAML, old requirement ID -> new ID, several old IDs may map to one new ID, `null` for a requirement purged with no replacement.
- Depends on `trace-compare`.

Destination: running batch batch-03.
The mapping file and the check it runs are specified in `trace-compare`: `../okfreq-before-after-trace-check-under-a-/03-change-spec.md`; follow it.

Specification's questions, settled by the Chief of Staff as recommended, shown to the user with the approval: Q1 A (bulk file: old ID -> target scope, okfreq gives the numbers); Q2 A (a new file per run, `<bundle>/mappings/move-<date>-<n>.yml`, `--mapping FILE` for another place; `bulk-purge` follows the same rule); Q3 A; Q4 A. The other choices of the writer are accepted.
Spec critic: yes (the command rewrites the user's sources and requirements).

## Spec critic, 10 points (2026-12-26)

Fixes to apply: 1 (fold the settled Q1 to Q4 into the body, no question left), 2 (C17), 3 (C18 limited to requirement IDs), 7 (`mappings/` in the layouts), 9 (the check fails when an old ID is still a requirement), 10 ("without git" defined).
Settled by the Chief of Staff as recommended: 5 A (preview marks approved requirements edited because they cite a moved one, and the log names them); 6 A (unusable `--from` file: exit 2, messages of its own); 8 A (relative `superseded_by` rewritten in the `/` form).
Point 4, the user (2026-12-26): "Deplacer et le signaler (Recommande)": A, the move is done and the approval kept; the preview and the log entry name the former and the new owner.
No question is left. `trace-compare` is now CR-125 (`changes/4-batch/`): cite it by that number, not by a folder path.

Specification approved by the user (2026-12-26): "Les quatre". The user merges the PRs.
