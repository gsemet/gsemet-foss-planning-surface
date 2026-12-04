## Summary

Version 1.15.0: review comment threads are stored in the Markdown file, around the selected words, and the bundled DOMPurify library takes a security update. This pull request carries the version commit, the changelog heading, the release notes and the announcement thread.

## Deliverables

- The version files say 1.15.0; `CHANGELOG.md` has the heading `1.15.0 - 2026-12-04` and an empty `Unreleased`.
- `docs/releases-notes/2026-12-04-v1.15.0/`: `release-notes.md`, `tweet.md` and two pictures, both shown below.

## Changes

- `chore: version 1.15.0`, one commit: version files, changelog, release folder. No code change.

## Impacts

Merging publishes 1.15.0 on the VS Code Marketplace, Open VSX and as a GitHub release.

**Rule conflict:** the release guideline says the owner merges the version pull request. For this release only, the owner asked that it be merged for them once ready ("Oui, merge et publie").

## Blast radius

A publication cannot be withdrawn; a defect is fixed by a later version.

Grade: 3

## Test plan

- [x] New or changed tests: none, no code change
- [x] Requirements: no behaviour change
- [x] Changelog: the two `Unreleased` lines moved under `1.15.0`, with their commit items
- [x] Local gates at `4ae77c2c`: `just release-notes-check` ok; `just package` ok, secret scan with no finding in 260 files; `just preflight` passed (static and security stages on Windows)
- [x] Review: the release notes self-check, ten questions, all yes (kind first in the subtitle; full version in the title; one tone; fixes start "Fixed:" (none listed); no restore; behaviour changes on `Changed:` lines; one sentence per line within budgets; consequences, no banned form; pictures within bounds with alt text; minor version matches a feature release)
- [x] CI green at `4ae77c2c`: run 47372272029, every job that ran succeeded (`static`, `static-windows`, `security`, `visual`, `visual-2`, `viewer-graph`, `report`, `checks`)
- [x] CI of the `main` commit this is based on (`f2fb635f`): run 47280337900, every job that ran succeeded, `integration (1)`, `integration (2)`, `acceptance (trust-security)`, `stress (1)` and `stress (2)` included

## Choices made in this release

- The two pictures are crops of the visual captures that the CI of `f2fb635f` drew; post 1 of the thread uses the first one. No dedicated hero image, no clip.
- No picture for the **Thread** button change: it starts the same highlighted thread as the first picture.
- The notes make no performance claim (the owner's release scope). The second changelog line, about redrawing large documents, is therefore one folded line without its figures, although the guideline asks for a highlight with figures for a visible performance gain.

## Internal references

- Release change request CR-546 of batch-11; CR-543, PR #606, issue #604 are what it ships.
- PR #607 is not part of this release.

---

# 📰 Release notes (rendered)

<h1 align="center">Markdown OKF-Schema Studio 1.15.0</h1>

<p align="center">
  <b>A feature release: review comments kept in your Markdown file, on the selected words.</b><br>
  <sub>13 changes since 1.14.1 · VS Code 1.95 or later · MIT</sub>
</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio">Install from VS Code Marketplace</a> ·
  <a href="https://open-vsx.org/extension/GaetanSemet/markdown-okf-schema-studio">Install from Open VSX</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio#readme">Read the guide</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/blob/v1.15.0/CHANGELOG.md">Full changelog</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.0.0">1.0 showcase</a>
</p>

---

## 💬 Discuss a passage with your agent, inside the file

Review threads are written in the Markdown file: your agent reads and answers them, Git diffs show them, and they follow rewrites that keep their markers.

![A highlighted passage and its open thread, with a comment, a reply and the Resolve, Delete and Reply controls](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/4ae77c2ce49ffa40430780fa0e39bf0309b032d3/docs/releases-notes/2026-12-04-v1.15.0/comment-thread-in-file.png)

## 🖍 Highlight just the words you select

Select words in a table cell, a list item or a note, and the thread highlights those words.

![Highlighted words in a sentence and in one table cell, and the underline of a resolved passage](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/4ae77c2ce49ffa40430780fa0e39bf0309b032d3/docs/releases-notes/2026-12-04-v1.15.0/comment-highlight-words.png)

## 🛠 Smoother editing

Changed: new comments are written into the Markdown file, not into `.comments.json`; save the file to keep them.

Changed: the **Thread** button and `/thread` start a highlighted thread; older `<!-- THREAD` comments keep their chip.

- **Old comment files** still work: their threads show, and move into the document on first reply, resolve or reopen.
- **Turning comments off** takes one setting: `markdownOkfSchemaStudio.preview.showComments`, on by default in the VS Code settings.
- **A security update** moves the bundled DOMPurify library to 3.5.0, clearing two published advisories.

<details><summary><b>🔎 Details</b></summary>

- <kbd>Ctrl</kbd>/<kbd>Cmd</kbd>+<kbd>Alt</kbd>+<kbd>M</kbd> comments on the selection, and each comment action is one undo step.
- Studio does not save the file: save it yourself, or let autosave do it.
- A selection that ends inside inline code, a role or inline math takes that whole construct.
- On a code block, a diagram or math, a badge marks the block instead of a highlight.
- A thread that lost a marker is listed under **Orphaned comments**, and is never dropped.
- A viewer that drops HTML comments, such as GitHub, shows none of the threads.
- When a large document changes, the preview keeps the blocks that only moved.

</details>

<details><summary><b>🛠 For contributors</b></summary>

- The documentation site has two new feature clips about diagram files, and a clip can pan.
- The build takes in new versions of `@types/node` and two GitHub Actions.

</details>

---

# 🐦 Announcement thread (rendered, a draft the owner posts)

# Announcement thread for 1.15.0

## 1/

A coding agent had drafted a spec with a table of timings, and I wanted to question one value in one cell. In 1.15, I select it in the preview and start a thread there. The thread is written into the Markdown file, so the agent reads my question next to the value and can answer in the same place, and the exchange shows in the Git diff. The highlight covers only the words I selected, and older .comments.json threads are still shown.

Image: ![comment-thread-in-file.png](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/4ae77c2ce49ffa40430780fa0e39bf0309b032d3/docs/releases-notes/2026-12-04-v1.15.0/comment-thread-in-file.png)

## 2/

The details are in the release notes:
https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.15.0

## 3/

Install or update it from the Marketplace; it is free and MIT:
https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio
