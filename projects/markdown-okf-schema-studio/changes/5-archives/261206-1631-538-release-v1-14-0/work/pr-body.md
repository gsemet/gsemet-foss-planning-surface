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

---

# 📰 Release notes (rendered)

<h1 align="center">Markdown OKF-Schema Studio 1.14.0</h1>

<p align="center">
  <b>A feature release: Excalidraw and draw.io drawn in the preview, diagram files, theme colours.</b><br>
  <sub>48 changes since 1.13.0 · VS Code 1.95 or later · MIT</sub>
</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio">Install from VS Code Marketplace</a> ·
  <a href="https://open-vsx.org/extension/GaetanSemet/markdown-okf-schema-studio">Install from Open VSX</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio#readme">Read the guide</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/blob/v1.14.0/CHANGELOG.md">Full changelog</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.0.0">1.0 showcase</a>
</p>

---

## 🖍 Draw Excalidraw drawings in the preview

An `excalidraw` fence, a `{excalidraw}` directive or an image link to the file is drawn in your theme's colours, with its own fonts. A click on a drawing from a file opens the file.

![An Excalidraw drawing in the preview: two blue boxes and their hand-written labels, in the Cream theme](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/1887838f4cf1349074f5bfe6462ce088b82535dd/docs/releases-notes/2026-12-02-v1.14.0/excalidraw-native.png)

## 🧭 Draw draw.io diagrams in the preview

A `drawio` fence, a `{drawio}` directive or an image link to the file is drawn in your theme's colours. The option `:page:` picks a page by name or number.

![The Flow page of a draw.io file in the preview, with its caption](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/1887838f4cf1349074f5bfe6462ce088b82535dd/docs/releases-notes/2026-12-02-v1.14.0/drawio-native.png)

## 🗂 Keep a Mermaid, PlantUML or chart diagram in a file

Name a `.mmd`, `.puml`, `.vl.json` or `.vg.json` file in a directive, or link it as an image; every kind takes the same options: caption, alternative text, width, alignment and label.

![A Mermaid flow and a PlantUML sequence diagram, each drawn from its own file](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/1887838f4cf1349074f5bfe6462ce088b82535dd/docs/releases-notes/2026-12-02-v1.14.0/diagram-files.png)

## 🛠 Smoother editing

Removed: the source section under a drawn Mermaid or PlantUML diagram or chart; the source is in the text editor and in edit mode.

Known issue: the find bar's next match can still scroll back to the old position when the page changes height at the same moment.

- **Theme colours.** Charts and diagrams follow the editor theme in the preview and the HTML export; your own colours still win.

<details><summary><b>🐞 All fixes</b></summary>

- Fixed: a code block caption written as an inline option with links or bold text shows once, not twice.
- Fixed: a scroll made just after an image loads or a comment closes is kept and reaches the text editor.
- Fixed: a PlantUML diagram from a file or an `{include}`d document draws its `!include` files.

</details>

<details><summary><b>🔎 Details</b></summary>

- The draw.io viewer is bundled and loaded only on a page with a draw.io diagram; `.drawio.svg` and `.drawio.png` stay plain images.
- A diagram file that cannot be read draws nothing and gives one message, with the same layout for every kind.
- A figure that fails to draw still shows its source, closed, under its message.
- Heatmaps and colour ramps run from the page background to the accent, and Vega links and rules use the muted colour.
- Mermaid treemaps, Sankey diagrams, mindmaps, timelines, kanban boards and radar charts use the same palette, with readable labels.

</details>

<details><summary><b>🛠 For contributors</b></summary>

- The site has a **Videos** page with every clip and the demo, and the README shows five GIFs.
- The site's tables take the full width, and its How we ship, How we test and Requirements pages are clearer.
- A security scan runs as a CI job, with a `SECURITY.md`, a Dependabot configuration and a Codex plugin manifest.
- The heavy CI jobs run in parts, and the visual jobs run only when a pull request changes their input.
- The independent steps of `just check` run at the same time.
- The requirements tooling runs on okf-schema 0.19.0, and eight Dependabot updates are taken in.

</details>

---

# 🐦 Announcement thread (rendered, a draft the owner posts)

# Announcement thread for 1.14.0

## 1/

A coding agent had saved the flow of a change as an Excalidraw file next to its plan, and my preview showed a link where the drawing should be. In 1.14, the preview draws Excalidraw and draw.io files in the colours of the theme, with the fonts of the drawing. Mermaid, PlantUML and chart files go through the same directive and image link, and charts and diagrams now follow the editor theme too.

Image: ![excalidraw-native.png](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/1887838f4cf1349074f5bfe6462ce088b82535dd/docs/releases-notes/2026-12-02-v1.14.0/excalidraw-native.png)

## 2/

The details are in the release notes:
https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.14.0

## 3/

Install or update it from the Marketplace, or from Open VSX for VSCodium and Cursor; it is free and MIT:
https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio
https://open-vsx.org/extension/GaetanSemet/markdown-okf-schema-studio

---

## Internal references

- Release CR-538 of batch-11; the specification and answers (`rel1140-R1` to `R3`) are in the planning surface.
- The owner's word "auto" lets the steering session merge this version PR, this release only; the release guideline says the owner merges it. The owner's word stands, and the report of the release says so.
- Changelog lines, by pull request: #588, #563, #573, #561, #564, #570, #560, #555, #553, #567 (CR-537, CR-531, CR-528, CR-527, CR-532, CR-535, CR-526, CR-522, CR-521, CR-536).
- Pull requests since v1.13.0 without a changelog line, being `ci`, `build`, `docs` or `test` only: #554, #559, #562, #565, #566, #571, #576.

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)
