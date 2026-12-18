# Conflicts CR-640
- rebase: done, 3 commits on origin/main 4d98eed4 (HEAD 154735b3), no merge
- fast gate: the rules name none (`rules` has no fast gate line); marker scan of the three resolved files: no conflict marker left
- open: none

## 1. CHANGELOG.md, commit "add the changelog lines the release is missing"
Both sides kept in `## Unreleased`: origin/main's CR-644 line (Copilot plugin published with its canvas), then the added perf line (CR-614).

## 2. .github/plugin/marketplace.json and plugin.json, commit "version 1.18.0"
origin/main changed the description (canvas sentence); the commit changed the version. Kept main's description with version 1.18.0.

## 3. CHANGELOG.md, commit "start the 1.18.0 release notes and changelog references"
The `## 1.18.0 - 2026-12-18` heading sits over all former Unreleased lines, with an empty `## Unreleased` above. Lines taken with the commit's refs; the CR-644 line (no refs added by the commit) kept as on main, before the perf line. The draft folder docs/releases-notes/2026-12-18-v1.18.0 is untouched.
