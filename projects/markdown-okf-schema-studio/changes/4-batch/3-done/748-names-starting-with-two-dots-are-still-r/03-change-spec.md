# Accept names starting with two dots in the seven remaining checks

Source: `intake/request.md`, and the list in `work/coder/r2.md` of CR-722. The folder has no `01-intent.md` and no `02-answers.md`, so no decision is recorded: what the request leaves open is in the questions at the end.

## Goal

A file or folder whose name starts with two dots, such as `..drafts` or `..top.md`, is inside the folder that holds it. Studio treats it so for images, includes, links, frontmatter links, `conf.py` and file changes, as CR-722 did for the preview of a document, a pasted image and a dropped file. A path that really leaves its folder is still refused.

## Cause

Seven checks compute `path.relative(root, candidate)` and take any result that starts with `..` as outside the root. `..drafts/note.md` starts with `..` and is inside. Only `..` itself, or a path that starts with `..` and a separator, leaves the root.

`isPathWithin` (`src/session/sessionDocuments.ts`) and `isInsideFolder` (`src/core/frontmatter/okfFrontmatter.ts`) already use the right test:

```ts
relative !== ".." && !relative.startsWith(`..${path.sep}`) && !path.isAbsolute(relative)
```

## What happens today

Code read at `ea11446b` (`origin/main`). "Run" means seen by calling the built code on real files on Windows. The build was of 2026-12-17, with the same seven lines. "Read" means deduced from the code only.

| Site | What the user gets today | Seen |
| --- | --- | --- |
| `src/core/security/resource-policy.ts:104`, `isWithin` | From `docs/a.md`, the image `../..drafts/pic.png` and the include `../..drafts/note.md` are refused with `resource-outside-root` | Run |
| Same function, used by `isBroadRestrictedRoot` | When the home folder's own name starts with two dots, the folder that contains it is not seen as too broad. A preview with restricted reads is then less strict than TRUST-002 says | Run |
| `src/session/previewNavigator.ts:191`, `isWithin` | A link to `../..drafts/note.md` is blocked with "The navigation target is outside the workspace." A wikilink to a note of that folder is refused too | Run |
| `src/core/frontmatter/fileLinks.ts:107`, `isWithin` | Document-relative and project-relative links to `..drafts/note.md` give E10 "escapes its … root". A `bundleRoot` or `projectRoot` set by the workspace to `..drafts` is ignored. For a document in `..drafts`, the default bundle root and the project root are not found | Run |
| `src/core/frontmatter/stemIndex.ts:35`, `isWithin` | The stem `..top`, with `..top.md` at the workspace root, gives "escapes its filename-stem root" | Run |
| `src/core/myst/confLocator.ts:49`, `isInside` | A document in `..drafts` does not get the `conf.py` of the workspace root, nor the one of a common folder such as `docs/` | Run for the workspace root, read for the common folder |
| `src/session/hostEvents.ts:63`, `isIgnoredWatchPath` | Only when the workspace is stored below a folder such as `tmp` or `out`: a change of an include or a `conf.py` in `..drafts` is ignored, because the whole path is read instead of the part below the root | Read |
| `src/session/features/htmlExport.ts:118`, `readKatex` | Nothing: the 20 font addresses of the KaTeX sheet shipped with Studio are all `fonts/…` | Read |

The fault shows when the first part of the path below the root starts with two dots. `docs/..pic.png` already works when the workspace folder is the root.

## Change

At the seven sites, a path is outside its root only when the relative path is `..`, starts with `..` and the separator, or is absolute (another drive). The rest of each check does not change:

- `isIgnoredWatchPath` still reads the whole path when the file is the root itself or is outside it.
- The checks of real paths, after symbolic links, stay in the same places.
- The messages and the refusal codes do not change.

Results after the change:

| Case | Result |
| --- | --- |
| Image or include below `..drafts`, trusted workspace | Read and shown |
| Same, in a preview with restricted reads | Still refused, now with `hidden-path` instead of `resource-outside-root` where the path is below a folder the preview may read: a name that starts with two dots also starts with a dot (TRUST-002 S3) |
| An include outside the document folder, in a preview with restricted reads | Refused with `resource-outside-root`, as today (TRUST-002 S2) |
| The folder that contains a home folder named `..home`, restricted reads | Too broad, as for any other home folder |
| Link, or wikilink, to a note in `..drafts` | Opens |
| Frontmatter link, configured root, default root | As for a folder with an ordinary name |
| Stem of a file `..top.md` in an ordinary folder | Found |
| Stem of a file inside `..drafts` | Still not found: the index skips every folder whose name starts with a dot (FM-014 S5) |
| Document in `..drafts` | Gets the `conf.py` that governs it, by the usual order |
| `../outside.md`, `..` alone, another drive, a symbolic link that leaves the root | Refused, as today |

`src/core` cannot import `src/session`, so its four sites cannot call `isPathWithin` where it is now: see Q1.

## Requirements

Each requirement below gains a row or a scenario for a name that starts with two dots, and its verification notes name the new test. No use case (StRS) changes.

| Requirement | Added case |
| --- | --- |
| SwRS-MDOKFSTUDIO-TRUST-008 | S1: a file below a folder `..drafts` of the root is found |
| SwRS-MDOKFSTUDIO-TRUST-002 | S3: a name that starts with two dots is refused with `hidden-path`. S4: a home folder whose name starts with two dots |
| SwRS-MDOKFSTUDIO-PREVIEW-057 | S1: a link to a file below `..drafts` opens |
| SwRS-MDOKFSTUDIO-FM-013 | S1: a target below `..drafts` is valid |
| SwRS-MDOKFSTUDIO-FM-014 | S5: a file `..top.md` is indexed, and a folder `..drafts` is skipped |
| SwRS-MDOKFSTUDIO-MYST-016 | A document below `..drafts` gets the `conf.py` of the workspace root |
| SwRS-MDOKFSTUDIO-WORK-011 | S3: a workspace below `tmp`, and an include in `..drafts` that changes |

Then `just requirements-update`, and a dated entry in `requirements/tiers/log.md`. New tests carry `@tests_req`, and existing markers stay with their code.

## Documents

- `CHANGELOG.md`, Unreleased: one `fix:` line that names images, includes, links, frontmatter links and `conf.py`. It adds to the line of CR-722 and does not replace it.
- The writing skill does not change: no rendered syntax changes.

## Out of scope

- The rule that hides folders whose name starts with a dot, in the stem index and in restricted reads.
- `src/core/render/plantUmlIncludes.ts:423` and `okfFrontmatter.ts:220`: already correct.
- Copies of the check in test code, such as `test/site/reportPruner.ts` and `test/build/reportPaths.test.ts`: they only handle the project's own report folders.

## Overlap

The open pull requests 876 (CR-724) and 891 (CR-732) both list `src/session/hostEvents.ts` among their files. The other six sites are in neither. If one merges first, this change is rebased on it.

## Evidence

Tests C1 to C7 use real folders in a temporary directory, or the paths of the existing test where it uses none. Each new case fails on the base, except those marked as controls.

- **C1**: `test/security/resource-policy.test.ts`: with the document folder and the workspace folder as roots, an image and an include below `..drafts` resolve to their real path. Controls: `../outside/secret.txt` stays `resource-outside-root`, and a symbolic link that leaves the root is still refused with `symlink-escape`.
- **C2**: `test/security/readOnlyRoot.requirements.test.ts`: with restricted reads, an image below `..drafts` of the workspace is refused with `hidden-path`, and the folder that contains a home folder named `..home` is too broad.
- **C3**: `test/session/previewNavigator.test.ts`: a relative link and a wikilink to a note in `..drafts` open. Controls: `../secret.md` stays blocked as outside the workspace, and a symbolic link that leaves it stays blocked.
- **C4**: `test/core/frontmatter/fileLinks.test.ts`: document-relative, bundle-relative and project-relative links to a file below `..drafts` are valid; a `bundleRoot` of `..drafts` set by the workspace is used; a document in `..drafts` gets its default bundle root and its project root. Control: `../outside.md` still gives E10.
- **C5**: `test/core/frontmatter/stemIndex.test.ts`: the stem `..top` is found. Control: a stem that exists only in `..drafts` is not found.
- **C6**: `test/core/myst/confLocator.test.ts`: a document in `..drafts` gets the `conf.py` of the workspace root and, with none there, the single one of a common folder. Control: a document outside the workspace gets neither.
- **C7**: `test/host/lifeReq.requirements.test.ts`: with the root `/home/me/tmp/book`, a change of `..drafts/include.md` is examined. Controls: `..drafts/out/include.md` is ignored, and so is a file outside the root whose path has a `tmp` folder.
- **C8**: the existing tests of the seven files pass with their assertions unchanged.
- **C9**: at the head of the pull request, a search of `src/` for `startsWith("..")` finds no line. The search is reported in the pull request.
- **C10**: `just check` passes, and the pull request CI is green at the same commit, with the unit tests of the `static-unit` and `static-windows-unit` jobs, since the separator differs between the two systems.

## Questions for the Chief of Staff

- **Q1**: One shared function, or seven corrected lines? Recommended: one function in `src/core/path/`, called by the seven sites, `isPathWithin` and `isInsideFolder`, so that the fault cannot come back in one copy. It touches two files that are already right.
- **Q2**: Is `htmlExport.ts:118` changed too, although no user can meet the fault there? Recommended: yes, for the same rule everywhere. C9 depends on it. With a no, C9 excepts this line.
- **Q3**: Is it right that a preview with restricted reads keeps refusing `..drafts`? TRUST-002 S3 says so already, as for any name that starts with a dot. Recommended: yes, no exception for two dots.
