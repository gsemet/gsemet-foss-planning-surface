# Answers

Short name: `trace-compare`

## Series 1

- Mapping input: an explicit JSON/YAML file, old requirement ID -> new ID (several old IDs may map to one new ID).
- Form: a new `okfreq` command taking two `okfreq trace --json` outputs (before, after) and the mapping; it reports OK or lists the differences, with an exit code.
- Compared per requirement: sets of implementing, testing and accepting files; marker counts per verb; scenario fragments (`#S<n>`); requirements that appear or disappear outside the mapping.

User's go (2026-12-26), verbatim: "Ok on lance ces 9 points".
Common to the nine CRs launched together: the text and code baseline is `origin/main` 5bfe42a (0.21.0); the Studio restructure that inspired several requests is already done with its own script, so nothing here migrates Studio. The release is out of scope.

## Launch (2026-12-26)

Checked on 0.21.0: `okfreq trace --json` lists each file once per requirement and drops repeated markers of one file, so marker counts cannot be compared from it today. The JSON needs the counts added, without breaking its readers.

Decided by the Chief of Staff, on top of Series 1:
- Mapping file, one format shared by the three CRs trace-compare, move and bulk-purge (defined first in trace-compare): JSON or YAML, old requirement ID -> new ID, several old IDs may map to one new ID, `null` for a requirement purged with no replacement.
- A before file made by an older okfreq, with no counts: refuse with a clear message rather than compare less in silence.
- Exit code 0 when nothing is lost, 1 when there are differences, 2 for unusable input.
- When several old IDs map to one, files are united and counts added. A `null` target must have had no marker.
- Read-only command. This CR lands before `move` and `bulk-purge`.

Destination: running batch batch-03.

Specification's questions, settled by the Chief of Staff as recommended, shown to the user with the approval: Q1 A, an old ID still in the bundle is accepted while it has no marker left; Q2 A, a mapping naming an ID absent from the before file is unusable input, exit 2. The technical choices (key `marker_counts`, counts per verb and fragment, `okfreq trace-compare BEFORE AFTER --mapping FILE`, a gain is a difference) are accepted.
Spec critic: none (new read-only command).

Specification approved by the user (2026-12-26): "Les trois". The user merges the PRs.
