# Answers

Short name: `gardening-audit`

User's go (2026-12-26), verbatim: "Ok on lance ces 9 points".
Common to the nine CRs launched together: the text and code baseline is `origin/main` 5bfe42a (0.21.0); the Studio restructure that inspired several requests is already done with its own script, so nothing here migrates Studio. The release is out of scope.

gardening-audit-Q1. A SwRS in force, not exempt, with no implementation marker or no test marker: what does `okfreq validate` do? Checked on 0.21.0: nothing is reported today.
User: "Avertir, erreur au choix (Recommande)": a warning for everybody, which does not change the exit code, and a setting in `config.yml` that turns it into an error. okf-schema turns it on for its own bundle.

Decided by the Chief of Staff:
- The warning takes the next free code, W006. "In force" excludes `draft`, `deprecated` and `superseded`. `lint` reports it as it does the other findings of validate.
- The seven additions of the request go into `skills/okfreq-gardening/SKILL.md`, in a reference file if the skill would become too long; all generic, nothing of Studio.
- Marker-block patterns (many IDs in a header) are an audit instruction in the skill, not a check in okfreq.

Destination: running batch batch-03.

Specification approved by the user (2026-12-26): "Les deux". The user merges the PRs.
