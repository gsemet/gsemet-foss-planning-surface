# CR-647 before / after (round 4)

Before = origin/main f3b9b2b81f7ebdedbd838bd0f8f84f17f81d5abe (images kept from the earlier pass: same base, unchanged).
After = head 400cb3485859ef3f1e395db4939fc21b01e05452 (all `after*` images regenerated at it).
Demo surface (made-up data). Opened and looked at: before/triage-pc, before/triage-w1000 (earlier pass), after/triage-pc, after-collapsed/triage-pc, after/batch-kanban-pc, after-collapsed/batch-kanban-pc, after/triage-w1000: no username, no home folder.

Reproduce (from each checkout, `uv run --script scripts/docs_screenshots.py --checkout <dir> --out <out>`):
- default sizes (pc, phone 375): `--views triage,batch-kanban,picker,plansync`
- 1000 and 1001: `--widths 1000,1001 --views triage`
- collapsed: add `--collapse-sidebar` (head only)

| Pair | Before | After | What it shows |
|---|---|---|---|
| Triage wide, expanded | before/triage-pc.png | after/triage-pc.png | Fold control in the sidebar head; picker narrower |
| Triage wide, collapsed | none (new) | after-collapsed/triage-pc.png | 60px strip of icons, Notifications mark, wider page |
| Triage 1000px | before/triage-w1000.png (sidebar beside page) | after/triage-w1000.png (bottom menu) | Menu moves to the bottom at 1000 |
| Triage 1000px, kept collapsed | none | after-collapsed/triage-w1000.png | Choice ignored at 1000: bottom menu |
| Triage 1001px (expanded, collapsed) | before/triage-w1001.png | after/triage-w1001.png, after-collapsed/triage-w1001.png | Sidebar still beside the page |
| Phone 375 | before/triage-phone.png | after/triage-phone.png | Unchanged |
| Batch Kanban wide | before/batch-kanban-pc.png | after/batch-kanban-pc.png | PR cards' folder buttons back to the base look (item 14 fixed) |
| Batch Kanban collapsed | none | after-collapsed/batch-kanban-pc.png | Same, with the strip |
| Picker, plansync, collapsed | none | after-collapsed/picker-pc.png, plansync-pc.png | Menu and panel open whole beside the strip (not re-opened at this head; earlier pass looked at them) |

## Images the PR should attach (6)
1. before/triage-pc.png and after/triage-pc.png (expanded, before / after)
2. after-collapsed/triage-pc.png (collapsed)
3. before/triage-w1000.png and after/triage-w1000.png (1000px, before / after)
4. after/batch-kanban-pc.png (batch kanban after: PR column unchanged)
Optional 7th: before/batch-kanban-pc.png if the PR wants the unchanged column shown as a pair.
Note: after/batch-kanban-pc.png and the other `after*` files are at 400cb34; do not attach the `70d6cb0` copies (none remain).
