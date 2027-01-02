# CR-691 description pass

Result: VERIFIED (the body of PR #826 as posted); 4 wording fixes, none changes the verdict
Head: bc83dfdba2957f8e5a5b966ec0ae1362219e6d23
Base: 23e0aba00ce8333d4854f128a484fd2a49eaa3ca (branch of CR-689)
open: none

## What was checked (bc83dfd)

- Posted text: `gh pr view 826 --json body,headRefOid,title` is the text of `work/pr-body.md` (one trailing empty line apart). `git ls-remote`: the branch is at `bc83dfd`, on `23e0aba`, the head of CR-689's branch; one commit.
- Rendering: `gh api .../pulls/826` (`body_html`): all sections, the table and the six checked boxes render; no image, no fold.
- Against the diff (`git diff 23e0aba..bc83dfd`): both text changes, the tests, the requirement and the changelog line are in the body. `src` and `com.github.copilot` numstat is `1 1` for each of the two files, so no action, send moment or opt-in code changed. The setting's name is that of `src/node-services/copilotCanvas/server.ts:36`.
- Facts: table and limit, `verify.md` C2 to C4; tests red then green, C1 and C5; requirement and lint, C6 (`just requirements-update`: `work/coder/r1.md` item 5, and the regenerated `delivery/index.md` in the diff); changelog, C7; `just check`, C9 and `work/gates/check-bc83dfd.log`.
- Review box: Driver's note `move 18ab731..bc83dfd (clean rebase, log blank line) inspector approved at bc83dfd`.
- CI: `gh pr checks 826` now: every job that ran passes, `visual` 1 to 4 and `equality` 1 to 4 included; acceptance, integration, perf, stress, toc-loop skipped.
- Gaps: the one `UNVERIFIED` (no run in the Copilot app) is stated; no failed claim; no `STALE` mark; no `issue:` line (origin verbal).

## Wording

Wording: Summary: "Both texts now state the limit that the review skill states: the content of the file can only ask for an edit of that file or a reply, and anything else is asked in the chat first." -> "Both texts now state the limit that the review skill states: what is written in the file can only ask for an edit of that file or a reply, and anything else is asked in the chat first. The notification says it of the whole file; the description of the `comments` action says it of the comment text and author labels that the action returns."

Wording: Blast radius: "The `comments`, `reply` and `status` actions, the moment a notification is sent and its opt-in are untouched." -> "The `comments`, `reply` and `status` actions behave as before (only the description of `comments` changes), and so do the moment a notification is sent and its opt-in."

Wording: Test plan: "has a new scenario S4, named by both tests" -> "has a new scenario for the two texts, named by both tests"

Wording: Test plan: "Review: at bc83dfd" -> "Review: approved at bc83dfd"
