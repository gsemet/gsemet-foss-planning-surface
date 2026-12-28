# Before and after (CR-719)

Before: base ef8600c (detached worktree). After: pushed head 35a8f6a. No visual change, so the pairs are text; no screenshot.

| Pair | What it shows | Files |
| --- | --- | --- |
| Probe: what reaches each clipboard and drop format | Before: folder and user name in `text/html`, `text/uri-list`, `text/plain` of local link drags, and in the exported file. After: none. | `probe-base.log`, `probe-head.log` |
| The head's tests run on the base sources | 14 fail on the base (the same three files give 164 pass at the head) | `new-tests-on-base.log` |
| Cut gestures at the head only | Ctrl+X and menu Cut write nothing on a content selection in reading mode | `probe-cut.log` |

Reproduce: in a built checkout (`npm run compile`, `npm run bundle`, `npm run bundle:web-host`), run
`node --import ./scripts/register-myst-patches.mjs <work folder>/verifier/probe.cjs`. The probe builds its page in a
temporary folder of an invented name, removes it, and prints paths only as `<tokens>`.

Repeat pass at c2cb9bb: `probe-delta.cjs` -> `probe-delta-c2cb9bb.log`, `probe-cut.cjs` -> `probe-cut-c2cb9bb.log`: no leak. The before side is carried from ef8600c.
