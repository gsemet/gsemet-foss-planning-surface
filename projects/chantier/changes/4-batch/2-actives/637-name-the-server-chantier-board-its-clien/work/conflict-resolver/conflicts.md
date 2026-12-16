# Conflicts: CR-637 restacked onto CR-641 (5eb5398)

Rebase of 21955df onto 5eb53980: 2 commits, new head 11ba1666 (not pushed).

- README.md (commit e3adc944): both sides edited the "backlog page's last column" sentence. Kept CR-637's "On Chantier Web" naming and the base's "Current batch" label.
- docs/web-board/{batch-pc,batch-phone,triage-pc,triage-phone,triage-selection-phone}.png (modify/delete: the base retook them, CR-637 moved the folder to docs/chantier-web/). Took the base's retaken images (5eb53980) into docs/chantier-web/ with the same names; the docs/web-board copies stay deleted. The retaken images are the base's, not re-shot under the new names.
- Second commit (ForgeReader fix): no conflict.

Fast gate: `just check-changed chantier/batch-36/cr-641-board-prs-to-review-block-fixed-and-capp` -> 1 failed, 4538 passed, 39 skipped. Failing line: test_event_types.py::test_the_shipped_schemas_are_the_published_models_in_canonical_form (CRLF in forge/schemas.json on Windows). Known, not from the rebase: .gitattributes line 7 still names chantier/hub/schemas.json, must be forge/schemas.json.
