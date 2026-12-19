# Release 1.18.0 report

- Version PR: #752, merged 2026-12-19 21:33 UTC into main as f617e61c ("chore: version 1.18.0").
- Tag: v1.18.0 on f617e61c, created by the `tag-release` job after all heavy jobs of CI run 50542450601 passed.
- Release VSIX run 50543970502 (workflow_dispatch from main): success. Marketplace served 1.18.0 at 22:50 local, Open VSX at 22:53. GitHub release: not draft, VSIX, embed .tgz and images attached.
- Release page: https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.18.0
- No recovery dispatch, no re-run of a heavy job, no moved tag.
- Copilot plugin publication (branch `copilot-plugin`, tag `copilot-plugin-v1.18.0`): dry run only (33 files, 31.7 MiB, tree 572c76d); the real dispatch waits for the owner.
- Issue comments "Released in v1.18.0": not posted; waiting for the owner's approval of the list.
- Known gaps in the notes: perf figures from one run on one Windows machine, 11 of 16 launches at or above 20 % load; six CR-642 delivery gaps (fix CR in backlog P1); Copilot marketplace install not working yet (verified on macOS only); symlink refusal untested.
