# Short demo clips of the 1.18 features, in the documentation

Short name: `demo-clips`. Destination: the running batch, batch-16.

## Goal

A reader of the documentation sees the new features of 1.18.0 work, in clips of a few seconds, one
feature each, next to the text that explains them: discussions stored in the Markdown itself, moving
the edges of a comment, a comment on a code block and on part of a picture, a question and answer
thread with Copilot, and Studio in the Copilot App canvas.

The clips are real recordings. A feature that cannot be filmed is reported with the reason, never
imitated.

## Decisions of the owner (2026-12-22)

| # | Decision | What it means here |
|---|---|---|
| Q1 | All six candidates are kept; the CFM page is folded into the discussions clip | Five subjects: discussions (with the CFM page), comment edges, code block and picture, question and answer with Copilot, Studio canvas |
| Q2 | Documentation only | The clips go in pages under `docs/`. Not in the README, the release notes, a GitHub release or an announcement |
| Q3 | The Chief of Staff approves the storyboards; the owner judges the clips in the morning | No take before the Chief of Staff's approval of its storyboard. The owner's judgement comes on the finished clips |
| Rule | A clip the kit cannot film is reported with the reason, never faked | See "The canvas and Copilot subjects" |
| Rule | No username, home folder or author name is readable in any frame | See "Privacy of the frames" |

## What the code settles

- The clip kit (`docs/demo-video/clip-kit/`, run by `just clip NAME [STEP]`) films a VS Code window
  with a Studio preview in it. `lib/take.mjs` waits for the VS Code workbench page and the preview
  frame. It cannot film the GitHub Copilot App or a web browser.
- The kit's profile (`lib/profile.mjs`) sets `markdownOkfSchemaStudio.comments.authorName` to
  `Reviewer` and turns the AI features of VS Code off (`chat.disableAIFeatures`).
- The opt-in Copilot reply to a saved comment ("Notify Copilot on annotations") exists only in the
  Copilot App canvas (`docs/copilot-canvas.md`, "Conversation and review threads"). In VS Code an
  agent answers in a thread by editing the file, for example with the plugin's `review` skill in
  `inline` mode; the kit's window runs no agent.
- Selecting text inside a code block comments on that passage, not on the block. A thread on the
  **whole** block is started from the block's editor with the **Thread** button of the palette or
  `/thread`: the markers go around the block and an empty thread is added. The preview then outlines
  the block and shows a badge below it.
- A drag on a picture draws a frame and opens the **Comment** box.
- Two clips of comments already exist in `docs/demo-video/clips/`:
  - `comment-thread` (filmed on 1.12.1), shown in `docs/user/review-comments.md`. Its caption says
    that threads live in `.comments.json`, which is no longer true: they are in the Markdown.
  - `comment-thread-in-file` (filmed on 1.15.0): a scripted agent replies in the file. No Resolve, no
    CFM. No documentation page embeds it. Its `scenario.mjs` is the model for a window with the raw
    text on the left and Studio on the right.
- The site's Videos page lists every clip folder that holds a WebM, without any change to code.

## What changes

Every clip follows `docs/demo-video/guidelines/feature-clip-process.guidelines.md`: a storyboard
`clip.md`, a `scenario.mjs`, a `stage/`, and the outputs the kit renders, in
`docs/demo-video/clips/<clip>/`. Folder names below are the ones to use.

### 1. `discussions-in-markdown`

- Window: the raw Markdown on the left, Studio on the right, on the same file.
- Beats: select a sentence, **Comment**, type, save; open the thread, reply; **Resolve**. The raw
  text shows the markers and the `<!-- COMMENT:<id>:thread` block appear and change, up to the word
  `resolved` in its header.
- Last beat: the CFM specification page, the public description of this syntax (how: question 3).
- Page: `docs/user/review-comments.md`, section "Comment, reply, resolve and delete". It replaces the
  `comment-thread` GIF there.

### 2. `comment-edge-grips`

- Beats: a comment on part of a sentence is open; drag the grip of its end, then of its start, to
  other characters of the same paragraph; the highlight follows the pointer and stays after release.
- Start: the thread is already in the stage file.
- Page: `docs/user/review-comments.md`, section "Move or set the passage", after the paragraph "A
  comment on text".

### 3. `comment-code-and-picture`

- Beat 1: from the editor of a code block, start a thread with **Thread** or `/thread`; the block gets
  its outline and badge; a click opens the thread.
- Beat 2: drag a frame on part of a picture, type, **Save**; the frame stays on the picture.
- The picture is made for the stage and holds no personal data or third-party content.
- Page: `docs/user/review-comments.md`, section "Comment on frames of an image". The section "Comment
  on a passage of code" gains one sentence on the whole-block thread with a link to the clip.
- One clip or two: question 4.

### 4. The canvas and Copilot subjects

- **Studio canvas**: the kit cannot film it, because the canvas is a panel of the GitHub Copilot App
  and not a VS Code window. No clip is made. The pull request body and the hand-back say so, with this
  reason.
- **Question and answer with Copilot**: the reply this feature is about is written in that same
  canvas, so the kit cannot film it either. It is reported in the same way, unless question 1 is
  answered otherwise.
- No still, mock-up, staged reply signed `Copilot` or other recording tool stands in for them.
  `docs/copilot-canvas.md` is not changed.

### Tests

`test/site/siteClips.test.ts` gains one test on `docs/user/review-comments.md`, on the pattern of "the
shipped settings page plays the raw copy clip as video": it renders the shipped page from the
repository and checks that it holds the `<video>` of each new clip, that the clip's WebM, GIF and
`poster.png` exist, and that the page no longer shows `comment-thread.gif`. It is marked
`@tests_req SwRS-MDOKFSTUDIO-DELIV-020#S1`. No requirement changes: the behaviour of the site is the
same.

## How the clips are made

1. `just dev`, then `just package`; film the VSIX built at the branch's head
   (`out/reports/package/markdown-okf-schema-studio.vsix`), not the Marketplace version.
2. `just clip <clip> doctor --vsix <path>`.
3. Draft each storyboard in the planning area, with one picture per key moment from a trial take.
4. **Stop: the Chief of Staff approves each storyboard.** This replaces the maintainer's approval of
   the guideline for this change.
5. Take and render with `just clip <clip> all --vsix <path>`, then `just clip <clip> check`.
6. Move the approved storyboard to `docs/demo-video/clips/<clip>/clip.md` and embed the GIF in the
   page, with an alt text that says what happens.
7. Open the pull request as a draft, each GIF shown in its body. The owner judges the clips there.

A take needs an unlocked screen and no other app-window test running. If Studio does not do what the
storyboard expects, that is a finding to report against the feature; the scenario never hides it.

Limits, from the guideline: 5 to 30 s (over 12 s needs a reason in the clip's review notes; the
discussions clip probably will), no title or end card, at most one zoom and one pan, MP4 at most
10 MB, WebM and GIF at most 3 MB each.

## Privacy of the frames

- The window uses the kit's throwaway profile and a neutral stage: no username, home folder or
  personal path in the title, tabs, breadcrumbs, terminal or notifications.
- No author name of a person is readable, in the popover or in the `name="..."` of the raw text. The
  only label is the kit's `Reviewer` (question 5).
- Someone looks at the contact sheet, the first and last frames, the poster and every key frame of
  each clip for this before the push, and again on the pushed files.

## Out of scope

- Any change to `src/`, to the clip kit or to the CFM specification (`docs/cfm/`).
- The README, the 1.18.0 release notes, the GitHub release, any announcement.
- Extending the kit to film the Copilot App or a browser.
- Retaking `comment-thread-in-file`.

## Host and default matrix

| Case | Expected | Proved by |
|---|---|---|
| Take on Windows, kit profile (VS Code pinned by the kit, author `Reviewer`) | The clips show the beats above; key badges show the Windows keys | The take and `check.json` |
| Take on macOS or Linux | Same beats, that host's keys | Not proved: one host films |
| `comments.authorName` empty (the default) | Studio would show the Git user name | Not filmed on purpose: personal data |
| Documentation site | Each GIF becomes a looping video of the WebM, with its poster | The new test, and the built site |
| Page read on GitHub | The GIF plays | Look at the pushed page |
| GitHub Copilot App canvas, any host | No clip | Reported with the reason |

## Evidence

- `just clip <clip> check` passes for each clip; its `check.json` is committed.
- For each clip: length, sizes, version filmed, and its contact sheet, in the pull request.
- The privacy look above, stated per clip with who did it and at which commit.
- Each caption is compared with what its frames show.
- The new site test fails without the page change and passes with it.
- The Chief of Staff's approval of each storyboard is recorded before its take.
- The report on the subjects not filmed is in the pull request body.
- `just preflight` passes.

## Questions for the Chief of Staff

The text above follows the recommendation where one is needed. None of these is decided.

1. **Copilot question and answer: report it, or film a stand-in?** The owner kept this clip, but the
   Copilot reply exists only in the canvas. Recommended: report it as not filmable. The alternative is
   a VS Code clip where a script writes the reply, disclosed as in `comment-thread-in-file`; that is
   close to what "never faked" forbids.
2. **The old `comment-thread` clip: delete its folder?** Its caption is now false, and the Videos page
   would still show it after the page stops using it. Recommended: delete it in this change. Until
   answered, the folder stays.
3. **How does the CFM page appear?** The kit cannot film a browser. Recommended: open
   `docs/cfm/0.1/index.md` in Studio, in the same window, at the part on comment threads. The
   alternative is a caption that names the page, with the link in the documentation text.
4. **Code block and picture: one clip or two?** The owner listed them as one candidate; the guideline
   wants one feature per clip. Recommended: one clip with two beats, split only if the trial take is
   over 12 s or needs two zooms.
5. **Is the label `Reviewer` acceptable?** It is a role and not a person, but it stands where an author
   name does. Recommended: yes.
6. **Is the Videos page part of "documentation only"?** It lists every new clip by itself, and leaving
   one out would need a code change. Recommended: yes.
7. **One pull request for all the clips?** Recommended: yes, since they share one page and one
   morning review.
