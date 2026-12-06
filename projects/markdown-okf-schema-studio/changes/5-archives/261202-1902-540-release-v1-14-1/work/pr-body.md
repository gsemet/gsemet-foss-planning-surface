## Summary

Version 1.14.1 of the extension. 1.14.0 reached the VS Code Marketplace but never Open VSX: the registry's secret scan refused a key inside a library bundled with the Excalidraw drawer. The fix is already on `main` (PR #596); this pull request is the version commit that ships it, with the release notes and the announcement thread.

The version is a patch release. Its only change is a fix, so the notes use the tone of a bug-fix release and the version number matches the kind.

## Deliverables

What this pull request adds, in `docs/releases-notes/2026-12-02-v1.14.1/`:

| File | Content |
| --- | --- |
| `release-notes.md` | The GitHub release notes, one highlight and two folded sections |
| `tweet.md` | The announcement thread, three posts |

and the version commit itself:

| File | Change |
| --- | --- |
| `package.json`, `package-lock.json` | `1.14.0` → `1.14.1` |
| `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.github/plugin/marketplace.json` | `1.14.0` → `1.14.1` |
| `CHANGELOG.md` | The Unreleased line moves under `## 1.14.1 - 2026-12-02`, with its commit |

## Changes

- `chore: version 1.14.1`: the version bump, the changelog heading and the notes folder, in one commit.
- No code change: everything the release ships is already on `main` at `a716491d`.

## Impacts

No visual change: the release restores publication to Open VSX and changes nothing the user sees, so the notes carry no picture (no picture for the Open VSX fix: nothing visible changes).

The merge of this pull request makes CI tag `v1.14.1` and dispatch the **Release VSIX** run, which publishes to the Marketplace and to Open VSX. The announcement thread is a draft: only the owner posts it.

## Blast radius

Grade: 3

Release: the merge starts a publication to two registries, which cannot be undone, only superseded by a new version. The content is the fix of 1.14.0 and the notes; a plain `git revert` before the merge restores the previous state.

## Test plan

- [x] New or changed tests (they fail on the previous code): none, no code changes in this pull request; the fix's tests landed with PR #596
- [x] Requirements: No behaviour change
- [x] Changelog: the Unreleased line of the fix is moved under `## 1.14.1 - 2026-12-02` with its commit
- [x] Local gates: `just preflight` on Windows (static and security stages) passed; `just release-notes-check` ok; `just package` built the VSIX (260 files) with no secret found by the scan
- [x] Heavy CI of the released code: run 46940789681 on `main` at `a716491d` (workflow dispatch, `heavy=true`) is green: `static`, `static-windows`, `security`, `viewer-graph`, `visual`, `visual-2`, `integration (1)` and `(2)`, `acceptance`, `stress (1)` and `(2)` all succeeded
- [ ] Review
- [ ] CI green

---

# 📰 Release notes (rendered)

<h1 align="center">Markdown OKF-Schema Studio 1.14.1</h1>

<p align="center">
  <b>A bug-fix release: the extension reaches Open VSX again, with everything 1.14.0 brought.</b><br>
  <sub>3 changes since 1.14.0 · VS Code 1.95 or later · MIT</sub>
</p>

<p align="center">
  <a href="https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio">Install from VS Code Marketplace</a> ·
  <a href="https://open-vsx.org/extension/GaetanSemet/markdown-okf-schema-studio">Install from Open VSX</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio#readme">Read the guide</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/blob/v1.14.1/CHANGELOG.md">Full changelog</a> ·
  <a href="https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.0.0">1.0 showcase</a>
</p>

---

## 🧩 Fixed: the extension installs from Open VSX again

1.14.0 never reached Open VSX: the registry's scan refused a key inside a library bundled with the Excalidraw drawer. 1.14.1 is there, with everything [1.14.0](https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.14.0) brought.

<details>
<summary><b>🔎 Details</b></summary>

- Open VSX users, such as VSCodium and Cursor, update from 1.13.0 straight to 1.14.1.
- Excalidraw drawings are drawn as in 1.14.0.

</details>

<details>
<summary><b>🛠 For contributors</b></summary>

- The package step refuses to build a VSIX that holds a secret, so a registry's scan no longer decides it first.

</details>

---

# 🐦 Announcement thread (draft, the owner posts it)

# Announcement thread for 1.14.1

## 1/

I shipped 1.14.0 and Open VSX refused it: its scan found a key inside a library bundled with the Excalidraw drawer, so VSCodium and Cursor users stayed on 1.13.0. 1.14.1 ships the drawer without that key and checks every package for secrets before it is published. Open VSX now has the Excalidraw and draw.io drawings, the diagram files and the theme colours from 1.14.0.

## 2/

The details are in the release notes:
https://github.com/gsemet/markdown-okf-schema-studio/releases/tag/v1.14.1

## 3/

Install or update it from the Marketplace, or from Open VSX for VSCodium and Cursor; it is free and MIT:
https://marketplace.visualstudio.com/items?itemName=GaetanSemet.markdown-okf-schema-studio
https://open-vsx.org/extension/GaetanSemet/markdown-okf-schema-studio

---

## Internal references

Release change request 540 of batch 11; the fix it ships is change request 539 (PR #596).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
