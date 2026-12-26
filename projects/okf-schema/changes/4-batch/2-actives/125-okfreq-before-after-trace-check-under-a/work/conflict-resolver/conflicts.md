# CR-125 rebase of ff623f8 onto d9831ec
result: done, one commit 74cae2f7118558e26c882d166124c9e5c23bbcf1, tree clean; not pushed
gate: rules name no fast gate; ran preflight's checks, each as `uv run --python 3.12 -- <cmd>`, all passed
gate cmds: ruff format --check, ruff check, okfreq lint requirements --check --check-links --project-root ., okfreq update-coverage requirements --check
gate cmds: python scripts/release_notes.py --check, ty check, mypy, pytest -n 4 (2540 passed, 16 skipped, coverage 96.31%)
not run: `just preflight` itself (no style write, `just changelog`, guideline refresh)
changed beyond the conflict: one doc line in okfreq-cli.md (below), not seen by the r2 inspector
open: none

## 1. requirements/tiers/log.md, under `## 2026-12-26` (textual conflict)

- Base (CR-124 stack): entry "A link that leaves tiers/ is refused by every okfreq command ..."
- CR-125: entry "Compare two traces after renumbering or merging requirements"
- Choice: both kept whole under the one date heading, CR-125 first (newest first, as other days).

## 2. docs/source/reference/okfreq-cli.md, "A link that leaves `tiers/`" (no textual conflict)

- Base added the list of commands that do not load the requirements: `init`, `scope`, `import`,
  `config-merge`, `in-file`, `install-skills`.
- CR-125 adds `trace-compare`, which reads only its three files and loads no requirements.
- Choice: added `trace-compare` to that list, so the page stays complete with both changes.

## Checked, unchanged

- `cli.py` and `core.py` merged by git; `trace-compare` needs no junction refusal.
- Generated requirement files: 0 indexes, 0 projections and 0 coverage files would change.
