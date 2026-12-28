# Keep files dropped on the preview inside the workspace

## 1. Goal

A drop message with a disguised path can no longer make the extension read a Markdown file outside
the workspace. A writer who drops workspace files from the Explorer sees no difference. To ship in
batch-16, before release 1.19.0.

This is defence in depth: sending such a message needs a script already running in the preview page,
and the review found no way for a document to get one there.

There is no `02-answers.md`. The owner's one decision is the batch and the release. Section 6 holds
the choices that are still the owner's; the rest of this text is written for the recommended answers.

## 2. What was found

Read on `origin/main` `1b846272`. The code the review named is unchanged.

**Dropped files.** `droppedFilePath` (`src/core/mapping/dropReferences.ts`) decodes the address after
the URL was parsed, so an encoded `..` survives. Its decoding was run alone in Node:

| Address | Path returned today | File it names |
| --- | --- | --- |
| `file:///C:/ws/..%2F..%2FUsers/v/notes/secret.md` | `C:\ws\..\..\Users\v\notes\secret.md` | `C:\Users\v\notes\secret.md` |
| `file:///C:/ws/..%5C..%5Cx.md` | `C:\ws\..\..\x.md` | `C:\x.md` |
| `file:///w/..%2Foutside/other.md` | `/w/../outside/other.md` | `/outside/other.md` |
| `file:////server/share/a.md` | `//server/share/a.md` | On Windows, a file of a network server |

`handleDropFiles` (`src/session/features/sourceEdits.ts`) then asks `host.workspace.folderOf` about
that unresolved path, reads the file and writes its first heading as link text. That VS Code accepts
the unresolved path as inside the folder comes from the review's memory of its source: not tested,
see C5. The fix does not depend on it.

The same handler does not resolve symbolic links: a workspace link that leads outside is followed.

A preview with restricted reads (Restricted Mode, or a document outside every workspace folder)
reads no dropped file, so it does not have this leak.

**User gestures.** `previewCopyText` and `previewExportHtml` trust a `userGesture` flag set by the
page. `previewLink` and `previewBlocksPaste` carry none. The comments in `hostRequests.ts` and
`htmlExport.ts` already say that the flag only stops clicks simulated by a script, and that a script
cannot post a message itself because the VS Code handle is not exposed to it.

## 3. What changes

### 3.1 The path of a dropped file is resolved first

In `droppedFilePath`:

- Return a normalized path, with no `.` or `..` part left: Windows rules for a drive path, POSIX
  rules otherwise, whatever system runs the code. Import the path functions from
  `src/core/path/hostPath.ts`, as `imageReference.ts` does.
- Return `undefined` for a decoded path that starts with two slashes or backslashes. The function
  already refuses a remote host; this form is another way to write one.

### 3.2 The host checks where the file really is

In `handleDropFiles`, for a document in a workspace folder, a dropped file is kept only when both
hold, in this order:

1. `host.workspace.folderOf` finds a folder for the normalized path. No disk access happens for a
   path that fails here.
2. Its real path, from `this.manager.canonicalPath`, is inside the real path of one of
   `host.workspace.folders()`, by `isPathWithin` (`src/session/sessionDocuments.ts`). Any folder
   counts, so a link from one workspace folder to another still works, and so does a workspace
   opened through a link.

The heading is read from the real path that was checked. The written reference uses the normalized
path, so a file reached through a link inside the workspace keeps the address the writer dropped.

A standalone document keeps its rule: any local file, linked relative to it, none read.

### 3.3 What the user sees

No new message. A refused file is skipped. When no file is left, the existing notice shows: "Only
files inside a workspace folder can be dropped." Nothing is written in that case.

One visible change: a file reached through a workspace link that leads outside could be dropped; it
is now refused. Pasting an image and following a link in the preview already refuse it (question 2).

### 3.4 User gestures

No code change (question 1).

### 3.5 Requirements and CHANGELOG

- `SwRS-MDOKFSTUDIO-EDIT-075`, S3: the row on a file outside every workspace folder also names a
  path that leads outside by `..` or by a symbolic link, and a network address.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- A `fix` line in the CHANGELOG, in plain words: the preview checks the real place of a dropped file
  before reading its title; no way for a document to abuse this was found; a file behind a link that
  leaves the workspace is no longer accepted.

## 4. Out of scope

- A new check, a confirmation or a rate limit on copy, export, links and paste of blocks.
- The rules of image paste, of the image picker and of link following.
- Dropping files on a standalone document, beyond 3.1.
- The notice when only some of the dropped files are refused: they are skipped in silence, as today.

## 5. Evidence

Paths in the tests are invented or in a temporary folder.

- **C1**: `test/core/mapping/dropReferences.test.ts` covers the four addresses of section 2: the first
  three give the normalized path, the fourth `undefined`. The existing cases still pass unchanged,
  on Windows and on Linux.
- **C2**: `test/session/dropFiles.requirements.test.ts` drops `file:///w/..%2Foutside/other.md` with a
  `folderOf` that, like the fixture's, accepts any path starting with `/w/`. The answer is the notice
  of 3.3, the file is not read and the document is unchanged. The test fails without the fix.
- **C3**: same file, a path inside the workspace whose real path is outside: same three results, and
  it fails without the fix. A path whose real path is in another workspace folder, and a workspace
  folder that is itself a link, are accepted with the title read.
- **C4**: same file, a drop of one good file and one refused file writes only the good one. The
  existing tests pass with their assertions unchanged; the fixture gains only the `paths` and
  `folders` it lacks.
- **C5**: `test/integration/dropFiles.test.ts`, in a real VS Code window, also drops an address with
  an encoded `..` naming a Markdown file outside the workspace. The source stays unchanged and does
  not hold that file's heading; the normal drops still work. The pull request says what the same
  drop does without the fix, which settles the untested point of section 2.
- **C6**: C5 needs the heavy CI jobs, which a pull request does not run: start them on the branch
  with `gh workflow run ci.yml --ref <branch> -f heavy=true`, and the integration jobs pass.
- **C7**: `just check` passes once on the rebased head, and the pull request CI is green at that commit.

Host matrix:

| Host | Expected |
| --- | --- |
| VS Code on Windows | Drive paths, encoded `\` and network addresses, by C1 |
| VS Code on Linux and macOS | POSIX paths and symbolic links, by C1 to C3 |
| Embedded Studio (`src/host-web`) | Drops of project files work as before: its `canonicalPath` and `folders()` agree, checked by a test or by the existing `embed` job |

## 6. Questions for the Chief of Staff

1. **Do we leave the user-gesture part out, for good?** Recommended: yes. The extension cannot see a
   click inside the page, so any proof would come from the page itself. The real alternative is a
   confirmation, which would interrupt normal pastes and `mailto:` links to stop an attack nobody
   found. The part that would matter most is the clipboard read when pasting blocks; if the owner
   wants it closed, it needs its own change to study taking the text from the browser's paste event.
2. **Is it right to refuse a file behind a workspace link that leads outside?** Recommended: yes, with
   the existing notice, as image paste and link following do. The cost: someone who links a shared
   folder into the workspace can no longer drop its files. The alternative is to write the link with
   the file name and read nothing.
