# CR-543: blocked on approval of the clip storyboard and trial take (2026-12-04)

## State

- PR 606: https://github.com/gsemet/markdown-okf-schema-studio/pull/606, draft, head
  `82e18684848042af8e176b24d765c3590ccaffef`, mergeable, base `main` (8a9df92, not moved).
- CI at that head: pull_request run 47261082824 success; heavy run 47261103417 success (static,
  static-windows, security, visual, visual-2, viewer-graph, integration 1 and 2, acceptance, stress 1
  and 2, report, gallery). Skipped, so not green: perf-547, toc-loop, release-check.
- Amendment 1 and the Chief of Staff's rulings are in (rounds 4 to 6). The writing-skill example with
  two replies is in. Rounds 5, 6 and 8 inspector APPROVE.
- O-103: `dompurify` 3.4.17 to 3.5.0, lock only, own commit 724d8c73, named in the PR body. No
  CHANGELOG line: the project asks one for feat and fix, not build. `just ci-static` and
  `just package` passed.
- O-100 performance at 82e1868: PASS in all six cells (evidence/final-o100-82e1868-figures.txt).
  Edit off 74 to 77 elements; edit on 3,193 to 3,196 against 4,981 to 10,562, time ratio without the
  write 1.02 to 1.07. The milliseconds are a known gap in the PR body.

## To approve

- Storyboard: work/clip/clip.md (20.5 s, 1280x720, 15 fps; longer than 12 s, reason in its review
  notes; says the agent is scripted).
- Trial take: work/clip/clip.mp4 (also .webm, .gif), contact-sheet.png, frames/.
- The trial was filmed with the VSIX of round 5; the real take uses one built from the PR head.
- Privacy: no username, home folder or path in the pictures looked at; the popover shows the date of
  the take.

## Rounds

8 of 8 used. The clip commit (files into docs/demo-video/clips/comment-thread-in-file/) is a project
file change, so it needs a round: **one more round is asked, two to keep a margin** for a Verifier or
CI finding.

## Left after the approval

Real take, clip commit and its review, Verifier at the final head, `just preflight` with its log at
that head (the last one that passed is at 8e4be98), PR body (clip, screenshots, test plan boxes),
ready, then CR-544 on top.

## Review comment: proposed reply, not posted

On `skills/writing-for-markdown-okf-schema-studio/SKILL.md` line 50:

> Done in 372a767: the "Review threads" section now shows a thread with a first comment and two
> replies, and the Review row says never to write `<!-- THREAD ... -->` any more (older ones still
> show as chips).

Nothing was posted on issue 604 or on the PR.

## For the Chief of Staff to accept (kept as known limits, not handed back blocked)

- A selection ending in image alt text or an autolink still widens to the whole block, table or list.
- After a line ending in a literal backslash (a `{list-table}` row), the highlight also takes the
  backslash.

## Checks and anomalies

- O-93: no commit message of the branch and no part of the posted body holds a Copilot, Co-Authored-By
  or "Generated with" line.
- Review request on the approved StRS changes refused: `Review cannot be requested from pull request
  author.` (HTTP 422); the body says so.
- Left to delete by someone allowed: `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/r6-probe.mjs`
  (written by the round 6 coder outside its folders; the guard refused moving it: "a shell write to
  ... is outside the folders this agent may write in", as its report quotes it).
- Earlier refusals: round 1 coder, `rm -rf` of `visual-probe-*` folders in the user's temp folder
  ("refused: a shell write to /c/Users/gaeta/AppData/Local/Temp/visual-probe-* is outside the folders
  this agent may write in (...)"), 4 folders still there; round 2 coder ("refused: a shell write to
  /tmp/ems.r2 is outside the folders this agent may write in (...)").
- Deviations: PR created with `gh pr create --body-file` (not the T3 tool), then linked; the Driver
  made the CHANGELOG PR-number edit itself once, inspected before commit; the early push after round 1
  was not done; some coders and debuggers ran in the background; the round 5 coder deleted gitignored
  leftovers under the worktree's `out/` before packaging; `msg steering` lines were "not delivered:
  no watcher".
