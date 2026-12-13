# CR-586 before and after (light theme)

- Before: base `3701e616` (origin/main). After: head `41ddfae0dc986cf48c5d1f23e6fc240e43bab63c`.
- Reproduce: `fnm exec -- node --import ./scripts/register-myst-patches.mjs work/verifier/capture.js <compiled root> <before|after> <this folder>`, run from a compiled checkout of that SHA
  (page bundle built from the checked-out `src/`). Each case: select the word, Comment, type, Save, place the comment with `planNewThread`, show it, screenshot the preview content.
- Figures (highlighted text, badge count, note height) are in `before.json` and `after.json`.
- All 20 images were opened: no username, no home folder.

| Pair (`before-X.png` / `after-X.png`) | Selected | Before | After |
| --- | --- | --- | --- |
| `img-note-under-html-comment` | a passage ending on an own-line `<img>` closing a note, `<!-- c -->` above it | same highlight, note 159.44px (extra space) | same highlight, note 145.44px |
| `img-note-under-math` | the same under a `$$` block | note 172.95px | note 158.95px |
| `img-note-plain` | the same with nothing above (control) | 122.56px | 122.56px, unchanged |
| `tight-two-line-item` | `second` in a tight two-line item | both items highlighted | `second` |
| `bare-table` | `two` in a table without outer pipes | whole table | `two` |
| `quoted-table` | `two` in a quoted table | whole table | `two` |
| `paragraph-before-math` | `words`, `$$` on the next line | `plain words` | `words` |
| `footnote-words` | `first` in a footnote definition | no highlight, a badge | `first` |
| `indented-heading` | `title` in `    ## Head title` under `1. item` | `item` and `Head title` | `title` |
| `trailing-backslash` | `plain`, the line ends in `\` before raw HTML | the whole paragraph | `plain` |

Not shown: a real VS Code webview, GitHub's own rendering.
