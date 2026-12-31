# CR-752 restack onto CR-750 at ccff1d106 (over CR-754)
Result: done, two commits 75a6fedb0 and 6294c2359dde3db525a77a947b25448bab5cdc67 (old head b350ed5eb); not pushed; tree clean.
Fast gate: the rules name none; `just check` NOT run (brief: no heavy test suite, low memory), still due before push (AGENTS.md).
Light checks at 6294c2359, passed: requirements_log.py --check (also on 75a6fedb0), check-file-sizes.mjs,
check-marker-companions.mjs, check-no-merge-commits.sh origin/main, check_requirement_ids.py (0 ids added).
src/ and test/page/ are identical to b350ed5eb; the difference from it is what the new base brought.
Base: local CR-750 ccff1d106 is not its origin head (3fe8b9afa, same patch); push the branches below first.
open: none

## CHANGELOG.md, Unreleased (first commit)

- Base side: the CR-754 line (js-yaml). CR side: the CR-752 line.
- Choice: both kept, text unchanged; CR-752 on top (newest), then CR-754, then the earlier lines.

## requirements/tiers/log.md (first commit, merged by git with no conflict, form broken)

- Both `## 2026-12-30` sections joined under one heading, CR-750 first, then CR-752; no blank line before the CR-752 `###` heading, so the form check failed.
- Choice: `requirements_log.py` added that one blank line at an `edit` stop of the first commit; `git rebase --continue` folded it in. No text changed.
