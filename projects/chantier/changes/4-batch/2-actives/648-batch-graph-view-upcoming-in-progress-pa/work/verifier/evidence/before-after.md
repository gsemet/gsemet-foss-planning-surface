# Before / after (CR-648)

Before: origin/main f3b9b2b8 (detached worktree, removed). After: head c5688835351a9b78f10a475a95956aedf61f9e74.
Captured with `uv run --script scripts/docs_screenshots.py --checkout <checkout> --views batches,batch-graph,batch-closed,batch`
(before/ and the first after/ set), and with `verifier/p6.py` and `verifier/p17.py` (after/ `*-loaded`, `*-dashed`,
`batches-width-*`, `batches-narrow-*`; the clock fixed, data waited for 4 s). Each image was opened once: none shows a
username or home folder (the sidebar's `/home/demo/...` is the fictional demo path).

| View | before | after |
| --- | --- | --- |
| Batches, desktop | before/batches-pc.png | after/batches-pc-loaded.png (after/batches-pc.png caught the columns still "Loading...", a script wait gap) |
| Batches, phone | before/batches-phone.png | after/batches-phone-loaded.png |
| Graph tab, desktop | before/batch-graph-pc.png | after/batch-graph-pc-loaded.png |
| Graph tab, phone | before/batch-phone.png | after/batch-graph-phone-loaded.png |
| Closed batch, desktop | before/batch-closed-pc.png | after/batch-closed-pc-dashed.png (the arrow is solid: defect 2) |
| Closed batch, phone | before/batch-closed-phone.png | after/batch-closed-phone.png |
| Narrow columns (after only) | none | after/batches-width-260-pc.png (ok), batches-width-180-pc.png and batches-narrow-124-pc.png (cut cards: defect 1) |

The demo has no dependency on the closed batch; the dashed-arrow image needed `after: ["CR-31"]` added to CR-32 in the
temp surface's `batches/batch-01.json` (throwaway copy).
