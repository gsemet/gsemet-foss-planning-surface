# Redo three comment clips so each tells its whole story

Short name: `redo-clips`. Destination: the running batch, batch-16.

## Goal

A reader of `docs/user/review-comments.md` understands three comment features from their clips alone:

- **a comment on part of a picture**: what it looks like, then what it writes in the Markdown file, with
  coordinates that belong to the picture file;
- **moving the edges of a comment**: from a plain text, to a comment, to the same comment on another
  passage;
- **a discussion in the Markdown file**: a reader and an agent talk in a thread, the reader asks for a
  change, the change appears in Studio, and the reader resolves the thread.

The owner watched the three clips delivered by CR-664 (PR #785) on 2026-12-24 and asked for these
stories. The clips are filmed again, under the same names and at the same places in the documentation.

## Decisions (2026-12-24 and 2026-12-25)

| # | By | Decision |
|---|---|---|
| Request | Owner | Redo the three clips as written in `intake/request.md`, in this batch, right away |
| Q1 | Chief of Staff | `discussions-in-markdown` goes to the end of the story: the agent's change of the text and the added picture appear in Studio after the reader's request. The agent is scripted, as in `comment-thread-in-file`, and nothing in the clip suggests a real model run |
| Q2 | Chief of Staff | "Relative to the file" means the pixels of the picture itself (SwRS-MDOKFSTUDIO-REVIEW-067). The clip shows this on screen, on the raw Markdown |
| Q3 | Chief of Staff | Order of `discussions-in-markdown`: a first comment exists or is written by the reader, the agent adds one, the reader answers with the third |
| Q4 | Chief of Staff | The rules of CR-664 hold: documentation only; the Chief of Staff approves the storyboards; the owner judges the clips; no username, home folder or author name readable in any frame; a clip is never faked. Clip names and places do not change. One pull request |
| Q5 | Owner | `discussions-in-markdown` drops today's Resolve beat and the CFM specification beat |
| Q6 | Owner | Once the agent has made the change, the reader clicks **Resolve** on the thread: this ends the new story. The agent never resolves or deletes a thread |

The owner may change the points of the Chief of Staff. No spec critic: documentation and clips only.

## What the code settles

- The kit is `docs/demo-video/clip-kit/`, run by `just clip NAME [STEP]`. Its rules are in
  `docs/demo-video/guidelines/feature-clip-process.guidelines.md`: 5 to 30 s, one caption per beat, at
  most one zoom (2x at most) and one pan per clip. Over 12 s, the review notes of `clip.md` say why.
- A window with the raw text on the left and Studio on the right, in equal panes, already exists in the
  scenarios of `comment-edge-grips`, `discussions-in-markdown` and `comment-thread-in-file`.
- `comment-thread-in-file/scenario.mjs` is the model of the scripted agent: its `agent(t)` helper waits
  for the saved text to be on disk, then writes the Markdown file as an outside program would. Its
  comments are signed `Agent`.
- A frame is stored as `<frame x="" y="" width="" height=""/>` inside
  `<target kind="image" image="1" src="...">`, in the pixels of the picture, from its top-left corner.
- The popover of a thread opens over the text below its passage. Left open, it would hide a picture
  added there.

## What changes

In `docs/demo-video/clips/<clip>/`, for each of the three clips: `clip.md`, `scenario.mjs` and `stage/`
are rewritten where the story needs it, and every output and evidence file is made again (`.mp4`,
`.webm`, `.gif`, `poster.png`, `contact-sheet.png`, `first-last.png`, `frames/`, `check.json`). Stage
files and frames the new story no longer uses are deleted. Exact captions, times and stage texts are
written in the storyboards, which the Chief of Staff approves.

### 1. `comment-picture-frame`

1. A frame is dragged on part of the picture, a comment is typed and saved; the frame stays on the
   picture.
2. The clip ends on the raw Markdown file: the markers around the picture and the thread block, large
   enough to read the `<target>` line with the name of the picture file and the `<frame>` line with its
   four numbers.
3. On that last view, a caption says that the numbers are pixels of the picture itself, counted from its
   top-left corner, and the `<frame>` line is pointed out.

The stage picture is replaced:

- more complex than today's small settings panel: several distinct areas, so that a frame on one of
  them means something;
- limits visible at a glance: an opaque white background to its four edges, and an outline that stands
  out on the cream page;
- drawn for the clip, with no personal data and no third-party content;
- its native size is written in the review notes, so the numbers can be checked against it.

`verify` checks on disk that the thread holds one frame with the right `src`, and that the frame matches
the area dragged, in native pixels, within the small margin a pointer allows.

### 2. `comment-edge-grips`

1. The clip starts on a plain text: no comment marker in the file, no highlight in Studio.
2. Part of a sentence is selected, commented and saved.
3. The comment is opened, then its edges are moved with the grips, the end and the start, to other
   characters of the same paragraph. The highlight follows, and the markers move in the raw text beside
   it.

The thread of `stage/release-notes.md` is removed, since the clip now creates it. `verify` checks on
disk that the markers stand around the final passage and that the message is unchanged.

### 3. `discussions-in-markdown`

1. A first comment is on a passage: already in the file, or written by the reader. The storyboard says
   which, by the time available.
2. The agent adds the second comment of the thread.
3. The reader answers with the third, which asks the agent to change the text and to add a picture
   below.
4. The agent changes the text and adds the picture below it. Both appear in Studio and in the raw text.
   The popover is closed by then, so that the picture is in full view long enough to be seen.
5. The reader opens the thread again and clicks **Resolve**. The thread is shown as resolved in Studio,
   and its header in the raw text says `resolved`. The clip ends there.

- The five beats fit in 30 s, the kit's limit. If the trial take is longer, the first comment is already
  in the file at the start (Q3 allows it) and the texts typed are shortened; no beat is dropped.
- The agent keeps the two markers around the changed text and leaves the thread block as it is: only the
  reader's click resolves the thread.
- The agent is the scenario writing the file on disk. Its label is `Agent`, never the name of a product
  or a model. No caption, name or picture suggests that a model ran, and the review notes of `clip.md`
  say that the agent is scripted.
- The added picture is drawn for the clip and answers the reader's request.
- `verify` checks on disk the three comments in order with their names (`Reviewer` or `Agent`), the
  markers around the changed text, the picture below it and the word `resolved` in the thread's header.
  `run` checks that the thread is still open after the agent's change, before the reader's click.
- Two beats of today's clip go: the old Resolve beat, with its zoom on the raw text, and the CFM
  specification page, with its copy at setup, its link in `stage/release-plan.md` and its settings.

### 4. `docs/user/review-comments.md`

The three images keep their place and address. Their alt texts are rewritten to say what the new clips
show. The rest of the page does not change.

### 5. Tests

None is added or changed. The test "the shipped review comments page plays the comment clips as video,
and no longer the comment thread clip" in `test/site/siteClips.test.ts` already covers these names and
places and must still pass. No requirement changes: Studio behaves the same.

## How the clips are made

1. `just dev`, then `just package`: film the VSIX built from the branch
   (`out/reports/package/markdown-okf-schema-studio.vsix`), not the Marketplace version.
2. `just clip <clip> doctor --vsix <path>`.
3. Draft each storyboard in this CR's folder, `work/storyboards/<clip>/`, with one picture per key moment
   from a trial take.
4. **Stop: the Chief of Staff approves each storyboard.** This stands for the maintainer's approval of
   the guideline.
5. `just clip <clip> all --vsix <path>`, then `just clip <clip> check`. The approved storyboard becomes
   `docs/demo-video/clips/<clip>/clip.md`.
6. One pull request, with each GIF shown in its body. The owner judges the clips there.

A take needs an unlocked screen and no other app-window test running on the machine. If Studio does not
do what a storyboard expects, that is a finding to report; the scenario never hides it.

## Privacy of the frames

- The window uses the kit's throwaway profile and a neutral stage: no username, home folder or personal
  path in the title, tabs, popover or raw text.
- The only author labels are the roles `Reviewer` (the kit's profile) and `Agent` (the scripted agent).

## Out of scope

- Any change to `src/`, to the clip kit or to the CFM specification.
- The clips `comment-whole-code-block` and `comment-thread-in-file`.
- The README, the release notes (the 1.18.0 notes have their own picture of the edge grips), the GitHub
  release and any announcement.
- Renaming or moving a clip.

## Host and default matrix

| Case | Expected | Proved by |
|---|---|---|
| Take on Windows, kit profile, VS Code pinned by the kit | The three stories above | C1 to C5 |
| Take on macOS or Linux | Same stories | Not proved: one host films |
| `comments.authorName` empty (the default) | Studio would show the Git user name | Not filmed on purpose: personal data |

## Evidence

- **C1**: `comment-picture-frame`: the contact sheet and key frames show the new picture with its four
  edges visible, the frame drawn and saved, then the raw Markdown with readable `<target>` and `<frame>`
  lines and the caption about the picture's own pixels.
- **C2**: `comment-picture-frame`: the numbers of the `<frame>` line on screen, set against the native
  size of the stage picture, fall on the area framed in the clip.
- **C3**: `comment-edge-grips`: the first frame shows a text with no comment in either pane; later frames
  show the comment saved, then its end and its start moved, with the markers moved in the raw text.
- **C4**: `discussions-in-markdown`: the key frames show, in order, the first comment, the agent's, the
  reader's request, the changed text and the whole added picture in Studio with the thread still open,
  then the thread resolved by the reader's click, in Studio and in the raw text. No CFM page is shown,
  and the clip lasts at most 30 s.
- **C5**: `just clip <clip> check` passes for each clip, the scenario's `verify` included, and the
  committed `check.json` is the one of the committed outputs.
- **C6**: each caption is compared with what its frames show; none suggests a real model run, and the
  notes of `discussions-in-markdown` say the agent is scripted.
- **C7**: the contact sheet, first and last frames, poster and key frames of each clip are looked at for
  a username, a home folder or a person's name, on the files at the pushed head; none is readable.
- **C8**: the Chief of Staff's approval of each storyboard is recorded before its final take.
- **C9**: the test of `test/site/siteClips.test.ts` named above passes unchanged, and each alt text of
  `docs/user/review-comments.md` says what its new clip shows.
- **C10**: the diff touches only the three clip folders and `docs/user/review-comments.md`.
- **C11**: `just check` passes before the push, and the pull request's CI is green at the same commit.

## Open questions

None.
