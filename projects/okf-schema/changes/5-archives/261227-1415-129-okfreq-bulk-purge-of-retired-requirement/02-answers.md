# Answers

Short name: `bulk-purge`

User's go (2026-12-26), verbatim: "Ok on lance ces 9 points".
Common to the nine CRs launched together: the text and code baseline is `origin/main` 5bfe42a (0.21.0); the Studio restructure that inspired several requests is already done with its own script, so nothing here migrates Studio. The release is out of scope.

bulk-purge-Q1. Who may run the bulk purge of retired requirements?
User: "Tous, avec confirmation (Recommande)": available in every project, no setting. It lists first and deletes only with `--yes`. The shared guideline allows this path and no other. It refuses when a requirement in force or a marker still cites a file to delete.

Decided by the Chief of Staff:
- Targets: `superseded` and `deprecated` requirements only, all or a chosen scope. Never `draft` (that is `okfreq retire`), `proposed` or `approved`.
- Citations between purged requirements do not block. Generated fields of requirements in force do not count as citations: they are refreshed.
- IDs go to `retired_ids` before any deletion; one entry in `tiers/log.md`; the mapping old -> final replacement in force is written (chains followed).
- Mapping file, one format shared by the three CRs trace-compare, move and bulk-purge (defined first in trace-compare): JSON or YAML, old requirement ID -> new ID, several old IDs may map to one new ID, `null` for a requirement purged with no replacement.
- Depends on `trace-compare`, and lands after `move`.

Destination: running batch batch-03.
Follow the specifications of `trace-compare` (`../okfreq-before-after-trace-check-under-a-/03-change-spec.md`) for the mapping file and of `move` (`../okfreq-move-move-or-renumber-a-requireme/03-change-spec.md`) for where it is written (`<bundle>/mappings/purge-<date>-<n>.yml`), the preview and `--yes`.

Specification's questions, settled by the Chief of Staff as recommended, shown to the user with the approval: Q1 A, a retired requirement that stays and cites one to delete blocks the purge; Q2 A, `superseded_by` only, the others in the preview and a comment. The writer's other choices are accepted.
Spec critic: yes (the command deletes files).

## Spec critic, 7 points (2026-12-26)

Fixes to apply: 1, 4, 6, 7, and 5 (cite `move` by section title, `mappings/` comes from `move`). `trace-compare` is CR-125, `move` is being completed at the same time: cite them by name and section title, not by folder path.
Settled by the Chief of Staff as recommended, shown to the user with the approval: 2 A (a second run after a killed one finishes; a replacement already purged ends the chain with `null`); 3 A (a scope no longer in `config.yml` but carried by requirements can be named); 5 A (approved requirements whose generated fields are refreshed get no special mark).
No question is left.

Specification approved by the user (2026-12-26): "Les quatre". The user merges the PRs.
