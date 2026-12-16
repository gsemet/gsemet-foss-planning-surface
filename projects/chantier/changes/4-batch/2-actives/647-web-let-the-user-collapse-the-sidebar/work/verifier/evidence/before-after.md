# CR-647 before / after

Before = origin/main f3b9b2b81f7ebdedbd838bd0f8f84f17f81d5abe (detached worktree, removed after).
After = head 70d6cb09a36daca46f251e48ec74648d8986ca30.
Demo surface (made-up data, paths under /home/demo). I opened every image: none shows a username or home folder.

Reproduce (from each checkout, `uv run --script scripts/docs_screenshots.py --checkout <dir> --out <out>`):
- default sizes (pc, phone 375): `--views triage,batch-kanban,picker,plansync`
- 1000 and 1001: `--widths 1000,1001 --views triage`
- collapsed: add `--collapse-sidebar` (head only: the base has no collapsed state)

| Pair | Before | After | What it shows |
|---|---|---|---|
| Triage wide, expanded | before/triage-pc.png | after/triage-pc.png | The fold control sits in the sidebar head; the picker is narrower |
| Triage wide, collapsed | none (new) | after-collapsed/triage-pc.png | 60px strip of icons, Notifications mark, wider page |
| Triage 1001px | before/triage-w1001.png | after/triage-w1001.png | Sidebar still beside the page, same as before |
| Triage 1001px collapsed | none | after-collapsed/triage-w1001.png | Strip at 1001 |
| Triage 1000px | before/triage-w1000.png (sidebar beside page) | after/triage-w1000.png (bottom menu) | Menu moves to the bottom at 1000 |
| Triage 1000px, kept collapsed | none | after-collapsed/triage-w1000.png | At 1000 the choice is ignored: bottom menu |
| Phone 375 | before/triage-phone.png | after/triage-phone.png | Identical |
| Batch Kanban wide | before/batch-kanban-pc.png | after/batch-kanban-pc.png | DEFECT: the PR cards' folder button grows 27x17 to 36x36 and the cards get taller |
| Batch Kanban collapsed | none | after-collapsed/batch-kanban-pc.png | Same enlarged folder buttons |
| Picker, plansync, collapsed | none | after-collapsed/picker-pc.png, plansync-pc.png | Project menu and sync panel open whole beside the strip |
