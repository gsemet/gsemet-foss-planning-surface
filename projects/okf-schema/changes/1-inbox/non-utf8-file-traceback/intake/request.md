# validate: a .md file that is not UTF-8 ends with a traceback

Found by the spec-writer of validate-unreadable-root-index on 0.22.0 (2026-12-27): a root index.md, or any .md file of a bundle, that is not valid UTF-8 stops okf-schema validate with a Python traceback. Every command that reads files is concerned. Wanted: an error that names the file and says to save it as UTF-8, and the other files still checked.

Joined from validate-unreadable-root-index (2026-12-27): a concept whose frontmatter holds a date that does not exist, such as `2026-13-45`, stops every command that reads it with a traceback (`ValueError`, not caught by `load_frontmatter`, by `parse_yaml` in `_internal/yaml.py` nor by `_load_round_trip` in `formatter.py`). Wanted: `E1`, as for invalid YAML, in validate, lint, index and list. The root index.md is handled by the other request (W25).
