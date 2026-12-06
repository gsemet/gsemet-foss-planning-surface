## Summary

Version 1.14.0 of Markdown OKF-Schema Studio: everything on `main` since 1.13.0 reaches users through the VS Code Marketplace and Open VSX, with release notes on GitHub and an announcement thread the owner posts. It is a feature release: Excalidraw and draw.io diagrams are drawn in the preview, Mermaid, PlantUML and chart files are drawn like any diagram, and charts and diagrams follow the editor theme.

Closes #556 and #557 (both are already closed by the pull requests that fixed them).

## Deliverables

- The version commit `chore: version 1.14.0` on top of `origin/main` (`635af780`): `package.json`, `package-lock.json`, `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and `.github/plugin/marketplace.json` say 1.14.0.
- The heading `## 1.14.0 - 2026-12-02` in `CHANGELOG.md` over the ten lines of `## Unreleased`, each with its commit reference.
- The notes folder `docs/releases-notes/2026-12-02-v1.14.0/`: `release-notes.md`, `tweet.md` and three pictures (rendered below).

## Changes

- `just bump-version` computed 1.14.0 (seven `feat` commits since v1.13.0, none with `!` or a `BREAKING CHANGE:` footer); `just changelog-refs` added the commit item to each line.
- The notes follow the kind **feature**, with a `Removed:` line for the source section that no longer sits under a drawn Mermaid or PlantUML diagram or chart.
- No code, test or requirement changes.

## Impacts

No code change. The merge starts the version push: CI runs its heavy jobs again and `tag-release` creates the tag `v1.14.0` only when they are green; the **Release VSIX** run then publishes the GitHub release, the Marketplace and Open VSX.

## Blast radius

Grade: **3**: a release (version, tag, public registries). Before the merge nothing is out: no tag, no GitHub release. After it, a bad release is replaced by a new version, not undone.

## Test plan

- [x] New or changed tests: none, no behaviour change
- [x] Requirements: No behaviour change
- [x] Changelog: the ten lines of `## Unreleased` moved under `## 1.14.0 - 2026-12-02`; `just changelog-refs` added their commits
- [x] Local gates: `just release-notes-check` ok; `just preflight` passed at the head (the static and security stages, on Windows; CI runs the others)
- [x] Heavy run of the exact `main` HEAD `635af780`: CI run [46893033237](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/46893033237), attempt 2, all jobs `success` (`integration (1)`, `integration (2)`, `acceptance (trust-security)`, `stress (1)`, `stress (2)`, `visual`, `checks`); attempt 1 had `visual` part 1 red on a timing flake of `readerScrollInChromium`, and the re-run of the failed job passed with no code change
- [ ] Review
- [x] CI green: `gh pr checks 595` at `1887838`, run [46901537522](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/46901537522), every job completed `pass` (the heavy jobs are skipped on a pull request by design)

Self-check of "Release notes", answered at this head:

1. Does the subtitle name the release's kind in its first words? Yes ("A feature release: ...").
2. Does the title carry the full version? Yes (1.14.0).
3. Does every highlight and line keep the tone of the release's kind? Yes.
4. Does every fix start with "Fixed:" and say what works now? Yes (three fixes).
5. Does every restore own the earlier release that broke it? Yes: there is no restore.
6. Is every removal, behaviour change and user-facing known issue on a `Removed:`, `Changed:` or `Known issue:` line in the visible part? Yes (one `Removed:`, one `Known issue:`).
7. Is each smaller change and folded line one sentence, and is every budget kept? Yes (visible part about 225 words against 250).
8. Does every line say the consequence for the user, with none of the banned constructions? Yes.
9. Does every picture show only the changed element, within the sizes, with its alt text, and no sentence about a missing picture? Yes: 900 x 600, 1000 x 383 and 1000 x 538 px.
10. Does the version match the kind? Yes: a feature release, a minor bump.

## Owner actions

- Enable **private vulnerability reporting** in the repository settings: it is still off (read with `gh api repos/gsemet/markdown-okf-schema-studio/private-vulnerability-reporting`: `enabled: false`), and the report link of `SECURITY.md` needs it.
- Dependabot security updates, secret scanning and secret scanning push protection are already `enabled` (read with `gh api repos/gsemet/markdown-okf-schema-studio --jq .security_and_analysis`).
- Delete `VSCE_PAT` from the `release` environment once a release published with `--oidc` has succeeded (step 6 of the release guideline).
- Post the announcement thread (draft below) on X, with `excalidraw-native.png` on post 1; only the owner posts and uploads.

## No picture

- no picture for the theme colours: a before | after needs the chart-theme fixture rendered by v1.13.0, and that was not rendered for this release.
- no picture for the removed source section: it is an absence.
- no picture for the fixed code block caption: the change is one repeated caption, not worth a crop.
- no picture for the kept scroll: it is a timing behaviour that a still image does not show.
- no picture for the PlantUML `!include` fix: it would show a diagram that draws, which the diagram files picture already does.

## Autonomous decisions

- Highlights: Excalidraw drawn natively, draw.io drawn natively and diagram files (the three answers to issue #557 and its follow-ups); the theme colours are a smaller change.
- Hero image: no dedicated showcase scenario; post 1 takes the first highlight's picture, `excalidraw-native.png`. There is no clip, so no `Video:` line.
- Pictures: cropped with Pillow from the visual captures of CI run 46893033237 (`e2e-visual-attempt-1`, scenarios `diagrams/v23-excalidraw-cream-900`, `v31-drawio-cream-900` and `v35-diagram-files-cream-900`) at `635af780`; no joined before | after image. They show test fixtures, not a real document.
- Post 1 opens on a plausible moment (a coding agent saves a flow as an Excalidraw file next to its plan); it is a draft for the owner to rewrite from their own experience.
- The notes mention the find bar's next match as a `Known issue:`, from the batch report.
