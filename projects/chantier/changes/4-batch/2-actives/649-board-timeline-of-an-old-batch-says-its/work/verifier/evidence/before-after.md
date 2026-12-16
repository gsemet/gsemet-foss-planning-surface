# CR-649 before / after

Before = origin/main f3b9b2b8 (detached base worktree, since removed). After = 5a5d76b6717dad7707a214165f19b1d829456a25.
Both run on a scratch copy of the planning folder (never the live one), board started with
`board --port 0 --stop-idle --seatless`, opened by Playwright (Chromium). Wide 1440 px, phone 390 px.
Each image was opened once; none shows the user name or the home folder (page text scanned too).

| Pair | Before | After | What it shows |
|---|---|---|---|
| Closed batch-35 Timeline, wide | before-b35-timeline-wide.png | after-archive-b35-timeline-wide.png | old note "This batch's record keeps no times" vs bars drawn from the archived STATUS.json steps |
| Running batch-36 Timeline, wide | before-live-timeline-wide.png | after-live-timeline-wide.png | each CR once (19 lane heads, 0 duplicates) vs 36 heads with 17 CRs twice |
| Running batch-36 Timeline, phone | before-live-timeline-phone.png | after-live-timeline-phone.png | same, narrow |
| Closed batch-35 Timeline, phone | (none: before shows only the note) | after-archive-b35-timeline-phone.png | |
| Closed batch-35 Gantt | (none: no drawing before) | after-archive-b35-gantt-wide.png | |
| Closed batch-28 Timeline | | after-archive-b28-timeline-wide.png | missing step files sentence |
| Closed batch-32 Gantt | | after-archive-b32-gantt-wide.png | record dates, "Start not recorded", "Not started" |
| Batch-35 without STATUS.json, Gantt | | after-record-dates-b35-nofiles-gantt-wide.png | PR opening to CR end |
| Batch-25 without STATUS.json, Timeline | | after-wholebatch-b25-nofiles-timeline-wide.png | whole-batch bar |
| Batch-18 Timeline | | after-batch-dates-b18-timeline-wide.png | batch dates only |
| Batch-10 Timeline | | after-notime-b10-timeline-wide.png | reason sentence, no drawing |
| Closed with this build (sandbox batch-36 record) Timeline/Gantt/Cards | | after-closed-with-times-{timeline,gantt,cards}-wide.png, after-closed-with-times-gantt-phone.png | built by calling history.close_record on the scratch copy, not by the `close` command |

Reproduce: scratch copy of the planning folder, board from the worktree, URL
`/?k=<key>&p=chantier&v=batch&b=<batch>&t=<timeline|gantt|cards>`.
