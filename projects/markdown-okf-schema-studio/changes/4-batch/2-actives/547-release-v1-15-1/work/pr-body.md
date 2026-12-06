## Summary

Version 1.15.1, a patch: a review comment that starts or ends on an image or a URL stays around it instead of taking the whole block. This pull request carries the version commit, the changelog heading, the release notes, the announcement thread and a feature clip.

## Deliverables

- The version files say 1.15.1; `CHANGELOG.md` has the heading `1.15.1 - 2026-12-06` and an empty `Unreleased`.
- `docs/releases-notes/2026-12-06-v1.15.1/`: `release-notes.md`, `tweet.md`, one picture and the comment thread clip (GIF and MP4), shown below.

## Changes

- `chore: version 1.15.1`, one commit: version files, changelog, release folder. No code change.

## Impacts

Merging publishes 1.15.1 on the VS Code Marketplace, Open VSX and as a GitHub release.

**Rule conflict:** the release guideline says the owner merges the version pull request. For this release only, the owner asked that it be merged for them once ready ("tu fais une dernière release patch", after "Tu peux merger la release tout seul" for 1.15.0).

## Blast radius

A publication cannot be withdrawn; a defect is fixed by a later version.

Grade: 3

## Test plan

- [x] New or changed tests: none, no code change
- [x] Requirements: no behaviour change
- [x] Changelog: the `Unreleased` line moved under `1.15.1`, with its commit items
- [x] Local gates at `3e16a206`: `just release-notes-check` ok; `just package` ok, secret scan with no finding in 260 files; `just preflight` passed (static and security stages on Windows)
- [x] Review: the release notes self-check, ten questions, all yes (kind first in the subtitle; full version in the title; one tone; the listed fixes start "Fixed:"; no restore; the behaviour change and the known issue on `Changed:` and `Known issue:` lines; one sentence per line within budgets; consequences, no banned form; the picture is the changed table before and after at 900 px, the clip GIF is exempt from the sizes, both with alt text; a patch matches a fix release)
- [x] CI green at `3e16a206`: run 47631279153, every job that ran succeeded (`static`, `static-windows`, `security`, `visual`, `visual-2`, `viewer-graph`, `report`, `checks`); the heavy jobs run on the version push
- [x] CI of the `main` commit this is based on (`0e617fde`): run 47421300083, every job that ran succeeded, `integration (1)`, `integration (2)`, `acceptance (trust-security)`, `stress (1)` and `stress (2)` included

## Choices made in this release

- The picture joins the before and after captures of the table taken when the change was verified, side by side.
- The second highlight is the comment thread clip. It films the thread of 1.15.0, not the image and URL fix, and its agent is scripted: no real AI agent runs in the take.
- The known issue (space under an `<img>` line that ends a directive or alert) and the linked-image copy behaviour are in the visible part. The user documentation still says such an `<img>` passage takes the whole block; the notes do not repeat it.
- No performance claim: the changelog section of this release holds no performance gain.
- No issue is closed by this release.

## Internal references

- Release change request CR-547 of batch-11; CR-545 and PR #607 are what it ships.

---

# 📰 Release notes (rendered)

<h1 align="center">Markdown OKF-Schema Studio 1.15.1</h1>

<p align="center">
  <b>A bug-fix release: a comment on an image or URL stays around it.</b><br>
  <sub>3 changes since 1.15.0 · VS Code 1.95 or later · MIT</sub>
</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio">Install from VS Code Marketplace</a> ·
  <a href="https://open-vsx.org/extension/GaetanSemet/markdown-okf-schema-studio">Install from Open VSX</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio#readme">Read the guide</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/blob/v1.15.1/CHANGELOG.md">Full changelog</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.0.0">1.0 showcase</a>
</p>

---

## 🖼 Fixed: a comment on an image or URL stays around it

It highlights the whole image or URL, `<img>` tags alone on their line included, not the block; see Details for limits.

![Left, a comment highlights the whole table; right, only the words, the framed image and the address](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/3e16a206705bebc0a7f8c5161e8a8f0b59be894b/docs/releases-notes/2026-12-06-v1.15.1/comment-image-before-after.png)

## 🎬 Review threads in the file, filmed

Threads from 1.15.0: you comment, and a scripted agent replies and applies the change.

![Clip: a comment on a table cell, the agent's reply in the Markdown file, an accepting reply, then the changed cell](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/3e16a206705bebc0a7f8c5161e8a8f0b59be894b/docs/releases-notes/2026-12-06-v1.15.1/comment-thread-in-file.gif)

Changed: Copy as Markdown from or to a linked image copies the selection only, maybe half a link.

Known issue: a comment on a last `<img>` line of a directive or alert can add space; delete the thread.

<details><summary><b>🐞 All fixes</b></summary>

- Fixed: Copy as Markdown copies whole `<img>` tags, and images with brackets or parentheses.

</details>

<details><summary><b>🔎 Details</b></summary>

- To comment on an image, select some text with it; an image alone shows no Comment button.
- Some places still highlight the whole block, such as an image inside a backtick-fenced directive.
- Comments already written in your files stay valid.

</details>

---

# 🐦 Announcement thread (rendered, a draft the owner posts)

# Announcement thread for 1.15.1

## 1/

I was reviewing an agent's document and selected a few words that ran into a screenshot and a URL, to ask about them. The comment could take the whole paragraph or table, so my question no longer pointed at anything precise. 1.15.1 keeps it around the image or the URL. The video shows the review thread itself, which lives in the Markdown file: I comment on a table cell, a scripted agent replies there and then changes the value.

Video: [comment-thread-in-file.mp4](https://media.githubusercontent.com/media/gsemet/markdown-okf-schema-studio/3e16a206705bebc0a7f8c5161e8a8f0b59be894b/docs/releases-notes/2026-12-06-v1.15.1/comment-thread-in-file.mp4)

## 2/

The details are in the release notes:
https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.15.1

## 3/

Install or update it from the Marketplace; it is free and MIT:
https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio
