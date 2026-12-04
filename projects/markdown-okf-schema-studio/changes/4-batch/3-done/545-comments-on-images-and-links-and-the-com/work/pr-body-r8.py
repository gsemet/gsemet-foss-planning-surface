p = "pr-body.md"
s = open(p, encoding="utf-8").read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old
    s = s.replace(old, new)
rep("and the highlight covers it.\n\nFollow-up of #606.",
    "and the highlight covers it.\n\nThis pull request also adds the feature clip of comment threads, `comment-thread-in-file` (see\nClip). Its agent is scripted: no real AI agent runs in the take.\n\nFollow-up of #606.")
rep("| an `<img>` tag that is an HTML block of its own (`> <img src=\"a.png\" alt=\"alt\">`) | whole quote, note or list | the image, framed |",
    "| an `<img>` tag that is an HTML block of its own (`> <img src=\"a.png\" alt=\"alt\">`), not last in a directive or alert | whole quote, note or list | the image, framed |")
rep("## Changes\n", "## Clip\n\nCLIP_PLACEHOLDER\n\nThe agent in the clip is scripted: the scenario writes the Markdown file on disk, the way an\nexternal agent would. Real VS Code window, Windows, a VSIX of this branch.\n\n## Changes\n")
rep("- User documentation, writing skill, requirement `SwRS-MDOKFSTUDIO-REVIEW-226`, CHANGELOG.\n",
    "- User documentation, writing skill, requirement `SwRS-MDOKFSTUDIO-REVIEW-226`, CHANGELOG.\n- `docs/demo-video/clips/comment-thread-in-file/`: the feature clip and its storyboard.\n")
rep("- Screenshots and a clip of a comment thread: added after verification.\n",
    "- \"Copy as Markdown\" of a selection that starts or ends on an image inside a link copies the\n  selected part only, as it does for words, so it can hold half a link.\n\nA drag from `see ` into the address in a table cell, before (`main`) and after:\n\n![Before: the whole table is highlighted](verifier/evidence/before-white.png)\n\n![After: the words, the framed image and the address are highlighted](verifier/evidence/after-white.png)\n")
rep("- An indented heading after a list item (`    ## Head title` under `1. item`).\n",
    "- An indented heading after a list item (`    ## Head title` under `1. item`).\n- A selection that ends on an `<img>` tag that is a block of its own and is the last content of a\n  directive (a note, a warning, a dropdown, a tab item, a card) or of a GitHub alert\n  (`:::{note}`, `words first`, a blank line, `<img src=\"a.png\" alt=\"alt\">`, `:::`).\n- A table in a later indented part of a footnote or definition list\n  (`    | cell words | y |` after `[^1]: First.` and a blank line).\n- A paragraph, heading or list item whose last line ends in a literal backslash\n  (`some plain words here\`, then `<div>raw</div>`).\n")
rep("- Performance has not been measured on this head yet.\n",
    "\n## Performance\n\nMeasured at `a37d67c`, headless Chromium, 6 repetitions, against a one-word edit on `8a9df92`. Times\nleave out the file write (146 to 156 ms; with it a save takes 314 to 401 ms).\n\n| Setup | Edit mode | Comment save: elements, ms | Word edit: elements, ms | Time ratio |\n| --- | --- | --- | --- | --- |\n| Margin width, git | off | 75, 161 | 3076, 179 | 0.90 |\n| Margin width, git | on | 3194, 190 | 4981, 193 | 0.98 |\n| Auto width, no git | off | 74, 195 | 8654, 212 | 0.92 |\n| Auto width, no git | on | 3193, 241 | 10559, 257 | 0.94 |\n| Auto width, git | off | 77, 199 | 8657, 206 | 0.96 |\n| Auto width, git | on | 3196, 247 | 10562, 259 | 0.95 |\n\nThe save restyles the same elements as before this change, in time ratios of 0.98 to 1.03.\n")
rep("- [x] Local gates: `just preflight` at `a37d67c` (on Windows: the static and security stages)\n", "- [ ] Local gates\n")
rep("- [x] Review: approved at `a37d67c`\n", "- [ ] Review\n")
open(p, "w", encoding="utf-8", newline="\n").write(s)
