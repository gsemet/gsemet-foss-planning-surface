# CR-746 rebase onto origin/main
result: done, one commit d33f7dfee61b37feafb87769b122b1ed64c217b4 on cea3e07f6, message kept, not pushed
gate: rules' fast gate not run (brief: tsc and requirements lint only, low memory)
gate run: `npx --no-install tsc --noEmit -p .` -> exit 0; `just requirements-lint` -> exit 0 (run on the resolved tree, before continue)
open: none

## CHANGELOG.md, "Unreleased"
- HEAD added the CR-743 refused-drop line; this branch added two CR-746 lines at the same place.
- Choice: kept all three, CR-746 first (newest on top), then CR-743.

## Auto-merged, checked
- requirements/tiers/log.md: CR-746 and CR-743 entries both under 2026-12-29; `scripts/requirements_log.py` reports "unchanged".
- src/core/preview/styles/editModeStyles.ts: main added the drop-notice styles (EDIT-075), the branch the before-rule button height (EDIT-134); separate hunks, both present.

## Not run
- Tests (unit, Chromium, visual) and `just check`; browser-build type check (`check:browser`).
