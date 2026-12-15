# Before and after, light theme, English, the demo board

Before: base 4933875 (v0.18.0), a detached worktree. After: head 368b450. Pictures taken with
`scripts/docs_screenshots.py` (`--widths 830,900 --views ...`; the 375 and 1400 ones from its default run),
windows 800px high, desktop mouse, sidebar shown. Made-up paths only; each picture looked at, no user name,
no home folder.

| Page | Width | Before | After |
| --- | --- | --- | --- |
| Home, All projects | 830 | home-w830-before.png | home-w830-after.png (Recent activity: home-w830-recent-after.png) |
| Home, All projects | 900 | home-w900-before.png | home-w900-after.png (Recent activity: home-w900-recent-after.png) |
| Costs, batch not finished | 830 | costs-open-w830-before.png | costs-open-w830-after.png (controls: costs-open-w830-controls.png) |
| Costs, closed batch | 900 | costs-w900-before.png | costs-w900-after.png |
| History | 830 | history-w830-before.png | history-w830-after.png |
| Batch | 830 | batch-w830-before.png | batch-w830-after.png |
| Triage | 830 | triage-w830-before.png | triage-w830-after.png |
| Triage, two cards selected | 830 | triage-selection-w830-before.png | triage-selection-w830-after.png |
| Project Home | 830 | project-w830-before.png | project-w830-after.png |
| Configuration, Models | 830 | config-w830-before.png | config-w830-after.png |
| Configuration, Models | 375 | config-phone-before.png | config-phone-after.png |
| Triage, selection bar | 375 | triage-selection-phone-before.png | triage-selection-phone-after.png |
| Costs | 375 | costs-phone-before.png | costs-phone-after.png |
| Home | 375 | home-phone-before.png | home-phone-after.png |
| Home, Recent activity, a CR id (crop) | 1400 | home-pc-id-before.png | home-pc-id-after.png |
| Costs, Per CR (crop) | 1400 | costs-pc-id-before.png | costs-pc-id-after.png |

(The Project Home, Configuration, Triage selection pairs of 830 and 375 are from the 47e88bb pass; the
files they show are unchanged since: `git diff 47e88bb..HEAD` touches only the Home, Costs, Dashboard
sheets, `costs-history.js` and the audit script.)

1400px: of the 17 `-pc` pictures of the default run, 14 are pixel-identical. Home (also `writer-pc`) and
Costs differ in one place: a CR id that the base broke over two lines ("CR-" above "141") is whole at the head
(the `*-pc-id-*` crops). Dashboard at 830 and 900: identical (the demo's Dashboard has no ranked table).
