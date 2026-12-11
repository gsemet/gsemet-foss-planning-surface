# CR-620: before and after

Before: base `2b2a9bc`. After: head `20e09d6`. All pictures are of the demo (`docs/demo/`), English
unless said; each was opened and looked at: no username, no home folder (the only path is the
demo's made-up `/home/demo/...`).

## Pairs

Command, run once per checkout (the base on a detached worktree, removed after):
`just --justfile <head>/justfile --working-directory <head> docs-screenshots-pr <out> <checkout> inbox,inbox-all`

| View | Before (`2b2a9bc`) | After (`20e09d6`) | What changes |
|---|---|---|---|
| Notifications, a project, 1400px | `before/inbox-pc.png` | `after/inbox-pc.png` | the Recent activity card under the list; the note line shows its author and text |
| Notifications, a project, 375px | `before/inbox-phone.png` | `after/inbox-phone.png` | the same, a line wraps on two |
| Notifications, All projects, 1400px | `before/inbox-all-pc.png` | `after/inbox-all-pc.png` | the same, with the project column |
| Notifications, All projects, 375px | `before/inbox-all-phone.png` | `after/inbox-all-phone.png` | the same |

## After only (`20e09d6`), the card element on a served copy of the demo

- `after/new-lines-pc.png`, `after/new-lines-phone.png`: the list scrolled down, "2 new lines".
- `after/filter-no-match.png`: a filter that matches nothing.
- `after/french-pc.png`: the card in French.
