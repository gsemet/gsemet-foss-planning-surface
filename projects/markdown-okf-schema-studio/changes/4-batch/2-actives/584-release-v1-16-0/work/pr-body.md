## Summary

Publishes version 1.16.0: linked source and Studio panes, a review skill for agents, smaller Mermaid diagrams, faster very deep documents, and tighter file and URL checks. Merging this version commit tags and publishes the release.

## Deliverables

The version bump to 1.16.0, the changelog heading, and the release notes and announcement thread in `docs/releases-notes/2026-12-10-v1.16.0/`, shown below.

## Changes

- Version 1.16.0 in the npm manifest, lock file, plugin manifests and catalog.
- The unreleased changelog lines moved under `## 1.16.0`.
- Release notes and announcement thread.

## Impacts

See the release notes. No change of its own.

No picture for the review skill (a chat exchange) or the speed of deep documents (a timing).

**Check before merging:**

- The changelog line about 20,000 nested levels compares two unreleased states. Version 1.15.1 ran out of memory on that document. The release notes use figures measured against 1.15.1.
- Content nested more than 256 levels deep is now cut with a message. The release notes say so under "Changed"; the changelog does not.

## Blast radius

Grade: 3. A release is published to both registries and cannot be unpublished by a revert.

## Test plan

- [ ] New or changed tests: none
- [x] Requirements: no behaviour change
- [x] Changelog: lines moved under `## 1.16.0`
- [x] Local gates: `just check` passed; `just preflight` (static and security stages on Windows) passed on the same sources
- [ ] Review
- [x] CI green on 13733df, including the heavy run (integration, acceptance, perf, both stress legs)

---

# 📰 Release notes (rendered)

<h1 align="center">Markdown OKF-Schema Studio 1.16.0</h1>

<p align="center">
  <b>A feature release: linked source and Studio panes, agent review, lighter diagrams.</b><br>
  <sub>71 changes since 1.15.1 · VS Code 1.95 or later · MIT</sub>
</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio">Install from VS Code Marketplace</a> ·
  <a href="https://open-vsx.org/extension/GaetanSemet/markdown-okf-schema-studio">Install from Open VSX</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio#readme">Read the guide</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/blob/v1.16.0/CHANGELOG.md">Full changelog</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.0.0">1.0 showcase</a>
</p>

---

## ↔️ Edit the source and read Studio side by side

Splitting a Studio tab now opens the Markdown text beside it. Both panes scroll together and follow the next file you open.

![The Markdown text on the left and the same document in Studio on the right](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/13733df09461a928daf39ab06df6c1d5f825f2bf/docs/releases-notes/2026-12-10-v1.16.0/split-source-and-studio.png)

## 🤖 Let your agent answer your review comments

The new `review` skill watches the files an agent edited and answers your comments, in the chat or in the comment thread.

## 📐 Read smaller, cleaner Mermaid diagrams

Diagrams are smaller by default and cleaner in every theme.

![The same state diagram before, on the left, and now smaller, on the right](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/13733df09461a928daf39ab06df6c1d5f825f2bf/docs/releases-notes/2026-12-10-v1.16.0/mermaid-before-after.png)

## ⚡ Open very deeply nested documents without freezing

2,000 nested context tags took about 3 s and 20,000 ran out of memory; each now renders in under 0.2 s.

## 🛠 Smoother editing

Changed: content nested more than 256 levels deep is now cut, with a message saying so.

Changed: the PlantUML JAR refuses includes it cannot check; write them as plain paths inside the folder.

Changed: relative JAR paths are refused; give `markdownOkfSchemaStudio.plantuml.jarPath` (VS Code settings, empty by default) a full path.

Changed: for a file outside a workspace folder, the PlantUML JAR reads nothing from your home folder.

Changed: a schema `$ref` that leaves the schema folder is no longer read; move that schema inside.

- **Side-by-side stays on** when you follow a link, go back, or open another document.
- **Frontmatter choices stay** when you move between documents: the Description column and the properties.
- **Auto width** also widens a linked image alone and a paragraph of several images.
- **Fixed:** commenting a whole heading keeps the marker inside it, and old ones are repaired on save.
- **Fixed:** a frontmatter link that is still loading can be clicked and followed.

<details><summary><b>🐞 All fixes</b></summary>

- Fixed: deeply nested SVG, self-referencing chart specs and data files no longer hang or crash the preview.
- Fixed: the preview, exported HTML and browser copy keep document text and messages in their place.
- Fixed: the exported file drops script URLs hidden by tabs, control characters or SVG animation.

</details>

<details><summary><b>🔎 Details</b></summary>

- Split Editor, Open to the Side and Open With beside all make the linked pair.
- The anchor button unlinks and relinks the panes, and the pair survives a window reload.
- `/markdown-okf-schema-studio:review inline` replies inside the file; without `inline`, it answers in the chat.
- Side-by-side says when a document has nothing to compare, such as a file Git does not know.
- The speed figures were measured on one machine, on context tags nested inside one block.

</details>

<details><summary><b>🛠 For contributors</b></summary>

- The project site has a Performance page with the comment timings of the latest heavy run.
- A guard-rail test checks that the preview's content security policy stays first and single.
- The integration step that saves commented documents no longer fails at random.

</details>

---

# 🐦 Announcement thread (draft, posted by the owner)

# Announcement thread for 1.16.0

## 1/

An agent had written me a long design note, and I wanted to fix the wording in the source while reading the rendered page. In 1.16, splitting the tab gives me the Markdown on the left and Studio on the right, and they scroll together. A new review skill lets the agent answer the comments I leave on that note, and Mermaid diagrams are smaller and cleaner.

Image: ![split-source-and-studio.png](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/13733df09461a928daf39ab06df6c1d5f825f2bf/docs/releases-notes/2026-12-10-v1.16.0/split-source-and-studio.png)

## 2/

The details are in the release notes:
https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.16.0

## 3/

Install or update it from the Marketplace; it is free and MIT:
https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)
