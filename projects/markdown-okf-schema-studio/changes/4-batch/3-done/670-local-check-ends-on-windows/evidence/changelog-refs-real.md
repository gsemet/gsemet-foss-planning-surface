# `changelog-refs` on the shipped `CHANGELOG.md`, with the real GitHub

Run on 2026-12-23 with this change's `scripts/changelog_refs.py`, in a throwaway local clone of the
worktree at `ea6babe6` (not a worktree; removed afterwards), with `--base ea6babe6` and
`GH_REPO=gsemet/markdown-okf-schema-studio`. The `CHANGELOG.md` of this change is the one of
`ea6babe6`.

## Printed report (exit 0)

```
commit d2b79f10: perf: with the comment threads stored
commit 50dc839d: perf: a diagram you edit while
commit 8ba430fb: fix: long runs of spaces, digits,
commit 3d6a6ab0: fix: a document with a crafted
commit ee6c3ad6: fix: the Strikethrough button on a
commit 1be4e091: fix: a Markdown comment line (`%
commit 69a3126a, PR #760: fix: dragging the start or end
commit e4516b2a: fix: a new comment no longer
commit 81e1786b: fix: a comment on the first
commit 45380b62: fix: marketplace installations of the Copilot
commit 1a2297ed: perf: on a large document, the
commit ea6babe6: fix: the comment box now opens
Pull request of each line, to compare with the line:
  PR #786 "perf: save a comment faster with many threads stored in the Markdown": perf: with the comment threads stored
  PR #780 "perf(render): redraw an edited diagram on screen before the offscreen ones": perf: a diagram you edit while
  PR #783 "fix(render): keep the preview fast on long runs and unclosed tags": fix: long runs of spaces, digits,
  PR #782 "fix: hostile comment threads and SVG styles no longer freeze Studio": fix: a document with a crafted
  PR #764 "fix(editor): strike a word between glued single tildes": fix: the Strikethrough button on a
  PR #770 "fix(render): keep a MyST comment's text inside its comment": fix: a Markdown comment line (`%
  PR #760 "fix(render): keep a comment's highlight smooth while dragging a grip": fix: dragging the start or end
  PR #761 "fix(editor): keep earlier comment threads valid after a new comment": fix: a new comment no longer
  PR #768 "fix(editor): start a first-word comment on the word the reader selected": fix: a comment on the first
  PR #758 "fix: distribute the prebuilt Markdown Studio canvas": fix: marketplace installations of the Copilot
  PR #781 "perf: open the comment box and Save faster on large documents": perf: on a large document, the
  PR #787 "fix: open the comment box on a page with a % comment line": fix: the comment box now opens
12 line(s) updated
```

No line is in the list apart.

## Resulting diff (word diff of the 12 lines)

Each line gains its commit item at the start of its group; no other text changes.

| Group before | Group after |
| --- | --- |
| `(CR-668 ..., PR #786)` | `(commit d2b79f10, CR-668 ..., PR #786)` |
| `(CR-661 ..., PR #780)` | `(commit 50dc839d, CR-661 ..., PR #780)` |
| `(CR-666 ..., PR #783)` | `(commit 8ba430fb, CR-666 ..., PR #783)` |
| `(CR-665 ..., PR #782)` | `(commit 3d6a6ab0, CR-665 ..., PR #782)` |
| `(CR-656 ..., PR #764)` | `(commit ee6c3ad6, CR-656 ..., PR #764)` |
| `(CR-655 ..., PR #770)` | `(commit 1be4e091, CR-655 ..., PR #770)` |
| no group | `(commit 69a3126a, PR #760)` |
| `(CR-652 ..., PR #761)` | `(commit e4516b2a, CR-652 ..., PR #761)` |
| `(CR-653 ..., PR #768)` | `(commit 81e1786b, CR-653 ..., PR #768)` |
| `(PR #758).` | `(commit 45380b62, PR #758).` |
| `(CR-663 ..., PR #781)` | `(commit 1a2297ed, CR-663 ..., PR #781)` |
| `(CR-667 ..., PR #787)` | `(commit ea6babe6, CR-667 ..., PR #787)` |

Every line has one commit, no line has two pull requests, the line of PR #758 names it once, and the
line of CR-663 still names PR #781.

## Second run

With the result committed in the clone, the same command prints `No line to update`, and
`git status --short -- CHANGELOG.md` is empty.
