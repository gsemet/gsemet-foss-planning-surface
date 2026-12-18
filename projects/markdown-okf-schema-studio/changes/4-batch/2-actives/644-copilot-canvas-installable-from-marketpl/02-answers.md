# Answers

1. Placement: batch-15, directly before the release CR (CR-640), after CR-643 (validation of PR #742); the owner's word, 2026-12-18.
2. Base: main with PR #742 merged (the owner merges it); the CR waits for that and says so.
3. The real install in Copilot App is the owner's to check; the CR proves what it can (packaged layout, no `studio_not_built`) and names the rest as not done.
4. Publication to a branch, tag or release is irreversible: the CR prepares it, the owner approves the first publication.

## Answers of the Chief of Staff to the spec-writer's questions (2026-12-18)

5. Gap between merge and first publication: not acceptable (marketplace install would fail for everyone, skills included). This CR leaves `.github/plugin/marketplace.json` pointing where it points today (`"./"`) apart from the description; the switch of the catalog to the `copilot-plugin` branch lands in a second small change after the owner's first publication. The spec names that follow-up.
6. Later publications stay a dispatch by the owner (`publish=copilot-plugin`); no automatic publication from CI.
7. Users of the old `"./"` source: a note in the docs and the release notes (reinstall or `copilot plugin update`) is enough; no test.
