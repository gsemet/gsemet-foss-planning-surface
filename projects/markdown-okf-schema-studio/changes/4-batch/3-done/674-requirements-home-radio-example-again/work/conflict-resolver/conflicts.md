# CR-674 rebase on origin/main 7d73b50f
result: done, cad6f738 -> ee56682cad38797b7f35f8f54d98508b8e8aae9b (one commit, not pushed)
fast gate (rules: `just check`): NOT run, the launch prompt asked for no long gate. It is owed on ee56682c before the push (constitution, section 4).
run instead, all exit 0: `just requirements-lint` (2 title-length warnings, EDIT-139 and EDIT-140, not ours), `just requirements-ids-check`, `just check-no-merge-commits`
open: none

## CONTRIBUTING.md, "Dependency Updates" (one hunk)
- base (7d73b50f): replaces "Run `just preflight` after updating." with the "Run `just check` before pushing an update..." sentences.
- ours: "okf-schema 0.20" becomes "okf-schema 0.21".
- choice: 0.21, followed by the base's new sentences; our old "just preflight" line was only unchanged context and is dropped.

## requirements/tiers/log.md (merge=union, no conflict marker)
- Restored the one blank line before "### The requirements home shows the radio list ...", before `rebase --continue` (part of the commit, no amend).
- Against both sides: the base's CR-670 entry and our CR-674 entry are both whole, under 2026-12-23; the only lines added over origin/main are our entry and its blank line.
- `scripts/requirements_log.py` (the step "Log headings" asks after a rebase), run after the blank line was restored: "unchanged".
