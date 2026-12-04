---
title: Feature clip comment-thread-in-file
status: draft, awaiting approval
date: 2026-12-04
---

# Feature clip: comment-thread-in-file

**Draft storyboard, awaiting approval.** The Chief of Staff approves this storyboard and the trial
take before the real take. Once approved, it moves to `docs/demo-video/clips/comment-thread-in-file/clip.md`
in the pull request and becomes the live storyboard. Edit any row marked *(on screen)*; rows
marked *(filmed)* describe the take, and changing one means a new take. The text of an
*(on screen)* row is the exact text of the clip (`**bold**` takes the orange accent).

The clip is one continuous shot in a real VS Code window: the raw text of the file on the left,
Studio on the right. It shows the user and an agent talking in a review thread that lives in the
Markdown file, until the agent applies the answer and the thread is gone. The pictures come from
the trial take (`frames/`).

**The agent is scripted.** No real AI agent runs in the take: the scenario writes the Markdown file
on disk, the way an external agent (for example a coding agent in a terminal) would. It adds its
reply to the thread block, and later it changes the cell and removes the two markers and the thread
block. Studio and the text editor only react to the file.

## Clip

| Field | Content |
| --- | --- |
| Length | 20.5 s |
| Size *(on screen)* | 1280x720 16:9 |
| Frame rate *(on screen)* | 15 fps |
| Outputs | silent, loops; MP4 (X, release), WebM (docs site), GIF 960 px (release notes, docs page) |
| Cards | none |
| Logo | top right |
| Setting filmed | `markdownOkfSchemaStudio.comments.authorName`: `Reviewer` (the kit's profile) |
| Filmed on | Windows, VS Code 1.147.0 (the kit's pinned version), extension VSIX built from the branch |
| Stage | `stage/checkout-timing.md`: a short spec with a table of time budgets (step, backend or frontend, budget); the text editor on the left, Studio on the right, reading mode; no comment at frame 0 |

## 1. Comment on a cell

![The comment is typed in the box under the selected cell text](frames/typed.png)

![Just after Save: the cell text is highlighted in Studio, and the raw text shows the two markers around it and the thread block under the table](frames/commented.png)

| Field | Content |
| --- | --- |
| Time | 0 to 6.0 s (drag 0.3 to 1.8 s, click Comment at 2.4 s, typing 2.7 to 4.5 s, save at 4.9 s) |
| Shot *(filmed)* | The mouse drags over "300 ms" in the cell "Compute prices and tax / Backend" of the Studio table: the text of the cell only. The small Comment button shows; the pointer clicks it. The text "300 ms is slow. Can the backend do better?" is typed. Save chord. In Studio the cell text is highlighted; on the left, the raw text now holds `<!-- COMMENT:t_…:start -->300 ms<!-- COMMENT:t_…:end -->` in the row, and the thread block with the comment under the table. |
| Text 1 *(on screen)* | Select a cell's text and **comment** for the agent |
| Badge save *(on screen)* | Ctrl+Enter / ⌘Enter |

## 2. The agent answers in the file

![The agent's reply has arrived in the thread block of the raw text](frames/agent-replied.png)

![The thread is open in Studio, zoomed, the agent's proposal marked](frames/proposal.png)

| Field | Content |
| --- | --- |
| Time | 6.0 to 11.4 s (the agent writes its reply at 6.6 s, click on the highlight at 8.4 s, zoom from 8.9 s) |
| Shot *(filmed)* | The scripted agent adds its comment to the thread block on disk: on the left, a new `comment` element by "Agent" appears with "With the tax rates cached, 150 ms holds. Shall I set 150 ms?". The pointer clicks the highlight in Studio: the thread opens with the two comments (Reviewer, then Agent) and the Reply box. Zoom (at most 2x) on the highlight and the thread. |
| Zoom | thread, hold to 15.0 s |
| Mark 1 *(on screen)* | Orange outline around the agent's comment in the thread, 9.6 to 11.4 s |
| Text 2 *(on screen)* | The agent **replies** in the thread, inside the Markdown file |

## 3. Accept in the thread

![The accepting reply is saved: it shows as the third comment of the thread (the raw text, outside the zoom, gets it too)](frames/accepted.png)

| Field | Content |
| --- | --- |
| Time | 11.4 to 15.5 s (click in the Reply box at 12.2 s, typing 12.5 to 13.2 s, reply at 13.5 s, the zoom ends at 15.0 s) |
| Shot *(filmed)* | The pointer clicks the Reply box; "Yes, go ahead." is typed; reply chord. On the left, the reply appears as a third `comment` in the thread block. |
| Text 3 *(on screen)* | **Accept** with a reply |
| Badge reply *(on screen)* | Ctrl+Enter / ⌘Enter |

## 4. The agent applies it

![After the agent's change: the cell reads 150 ms in both panes, and no marker or thread block is left in the raw text](frames/applied.png)

| Field | Content |
| --- | --- |
| Time | 15.5 to 20.5 s (the agent writes the file at 16.0 s, then back to the start for the loop) |
| Shot *(filmed)* | The scripted agent writes the file: the cell becomes "150 ms", the two markers and the thread block are removed. On the left, the raw text is the plain table again with "150 ms"; in Studio the thread closes, the highlight is gone and the cell reads "150 ms". |
| Text 4 *(on screen)* | The cell is **changed** and the thread is gone from the file |

Expected result, the scenario's check: `checkout-timing.md` on disk (read after the take) is the
staged file with the one cell changed, character for character:

```markdown
# Checkout page: timing budget

The checkout page is ready in under one second. Each step has its budget.

| Step | Side | Budget |
| --- | --- | --- |
| Load the cart | Backend | 120 ms |
| Compute prices and tax | Backend | 150 ms |
| Render the summary | Frontend | 80 ms |
| Show the payment form | Frontend | 200 ms |
```

During the take, the scenario also checks each step on screen: the highlight covers "300 ms" only,
the raw text shows the markers right around "300 ms" and the comment, the agent's reply shows in the
raw text and in the thread, the accepting reply shows in the raw text, and at the end the page has
no highlight and no open thread and its cell reads "150 ms".

## Review notes

- Why 20.5 s and not under 12: the story is a conversation of two turns (a question and an answer,
  then an acceptance and the change) and its proof is in both panes; four beats of 4 to 6 s each
  are the shortest that leaves time to read the agent's reply.
- The agent is scripted (see the top). Its comment is written as the format wants (`c_` and 8 hex,
  `name="Agent"`, UTC `date`); its texts are fixed in `scenario.mjs`.
- The user's name is the profile's `Reviewer`; no personal name or path shows: the window title
  shows the workspace folder `workspace` and the file name only.
- The popover shows the take's date: harmless, but it ages the clip.
- The selection starts and ends on the characters of "300 ms" (the kit's `selectText`), so the
  markers go right around the cell's text, not around the row or the table.
- Showing the comment typed in the left editor is not filmed: the user works in Studio only.
- The zoom covers the thread from 8.9 to 15.0 s, so the third `comment` in the raw text only
  shows as the zoom ends (about 15 s); the scenario checks it in the raw text at 13.6 s.
- Trial take (2026-12-04, second run): filmed 20.55 s, 124 screencast frames, 6.0 raw fps (30 after
  retiming), playback rate 1.002; every `check` line passes (MP4 0.97 MB, WebM 0.61 MB, GIF
  2.57 MB, loop seam SSIM 0.995). The first run's `accepted` picture caught the moment between
  the Reply chord and the new comment being drawn (the box cleared, the comment not yet shown);
  the scenario now names that key frame once the thread shows the third comment.
- The trial was filmed with the extension built in coder round 5. The real take uses a VSIX built
  from the pull request's head.
- Draft workflow: this draft, `scenario.mjs`, `stage/`, the trial pictures and the trial video live
  in the planning folder, outside the repository, until the storyboard and the trial are approved.
