# Before and after (CR-627)

Before: base 702554a (CR-626's head). After: head 622ae60. Taken with
`scripts/docs_screenshots.py --checkout <base|head> --views batch-timeline,batch-gantt,batch-kanban`
(the head's script for both sides, so the base also gets the phone shots; on the base the phone page does not scroll). Demo only, clock fixed.
Looked at as images: no username, no home folder.

| view | variant | before | after |
|---|---|---|---|
| batch-timeline | phone 375x812 | before/batch-timeline-phone.png | after/batch-timeline-phone.png (view fills the screen to the bottom bar, thin bar on top) |
| batch-gantt | phone | before/batch-gantt-phone.png | after/batch-gantt-phone.png |
| batch-kanban | phone | before/batch-kanban-phone.png | after/batch-kanban-phone.png |
| batch-timeline, batch-gantt, batch-kanban | laptop 1400x860 | before/*-pc.png | after/*-pc.png: byte-identical to before (cmp), as the spec wants |

Every pair was captured; none missing.
