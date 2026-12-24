# CR-671 before and after

Before: base 7d73b50 (detached checkout, removed afterwards). After: head 9f63a42.
Real VS Code window, VS Code dark, scenario `comment-draft` of the trusted suite, cropped to the preview.

Reproduce, after: `fnm exec -- npm run compile`, `fnm exec -- npm run bundle`, then with
`STUDIO_REAL_INPUT_SCENARIO=comment-draft` and `STUDIO_COMMENT_DRAFT_SHOTS=<folder>`:
`fnm exec -- node out/test/integration/run-tests.js --trusted-only`.
Reproduce, before: the same on the base, with the head's `test/integration/commentDraftWindow.ts` cut
to the base's behaviour by `../probes/before.py` (arguments: head file, output file, trusted suite).

| Pair | Before (7d73b50) | After (9f63a42) | What it shows |
| --- | --- | --- | --- |
| Refused box | `before-refused-box.png` | `refused-box.png` | Caption: "Base 7d73b50: after another write, the box can only say 'Try again'. Head 9f63a42: a rewritten passage says why, keeps the text and offers Select again." |
| Box opened again | none: the base has no Select again | `box-again.png` | Caption: "9f63a42: the next comment box opens with the kept text, on the newly selected passage." |
| Thread removed | `before-thread-gone.png` | `thread-gone.png` | Caption: "Base 7d73b50: the popover closes and the typed reply is lost. Head 9f63a42: the popover keeps the reply and offers Select again." |

The two refused-box states are not the same input: the base picture follows a line added above the
passage (which the head now saves without any alert), the head picture follows a rewrite of the
passage itself.
