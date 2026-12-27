# Answers: unreadable files and impossible dates give an error, not a traceback

The user, 2026-12-27: "oui" to adding this request to the running batch, after a summary that named both crashes: a .md file that is not UTF-8, and a date that does not exist such as 2026-13-45.
Destination: running batch batch-04.
The user grants the merge of the verified PRs of this batch, with Linux and Windows green, and of its version PR (2026-12-27, "Vous, release comprise").

Settled by the Chief of Staff (technical, each to correct if the code says otherwise):
- A .md file of a bundle that is not valid UTF-8: `E1` on that file, which names the file and the line or byte, and says to save it as UTF-8. The other files are still checked. Exit code 1, as today with the traceback.
- A concept whose frontmatter holds a date that does not exist: `E1`, as for invalid YAML, with the line when the parser gives it. Exit code 1.
- Both hold in every command that reads the files of a bundle: okf-schema validate, validate-md, lint, index, list, show, stats; the okfkb commands; the okfreq commands. No traceback in any of them. The spec-writer lists them after running each on such a file, and keeps for each the refusal it already gives for invalid YAML.
- No command rewrites a file it could not read: lint, index and update leave its bytes as they are.
- The root index.md: CR-134 gives W25 for its unreadable frontmatter, the impossible date included. A root index.md, another index.md or a log.md that is not UTF-8 gives an error here, because nothing in it can be read.
- Configuration and schema files (_schema/, requirements/config.yml) that are not UTF-8 or hold such a date: one clear line in place of a traceback, where the change is small; else named as out of scope.
- No other encoding is guessed or converted. A UTF-8 byte order mark keeps its present behaviour.
- Lands after CR-134, which changes validator.py and the same documentation.

Spec critic: no: errors that already stop the command become readable; no exit code changes.

Questions of the specification, settled by the Chief of Staff on 2026-12-27:
- Q1: one rule replaces "exit code 1" above: in okf-schema and okfkb, each command treats an unreadable file as it treats invalid YAML today, with the exit code of invalid YAML, and prints the `E1`. So `validate` exits 1, and `list`, `index`, `backlinks`, `search`, `read`, `query` still exit 0, now with the `E1` on standard error in place of silence. No command that exits 0 today starts to fail. The line "Spec critic: no" holds.
- Q2: accepted, as for invalid YAML today.

Specification final, 2026-12-27: no open question. The go is the user's "oui" and "fait la aussi".
