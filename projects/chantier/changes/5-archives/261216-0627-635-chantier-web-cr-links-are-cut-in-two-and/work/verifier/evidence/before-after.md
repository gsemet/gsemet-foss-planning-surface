# Before and after, CR-635 (light theme, demo data in docs/demo, clock 2026-06-18T10:30:00Z)

Before: base 4933875 (detached worktree, removed afterwards). After: head 38cb499.
Taken by ../shots.py with the helpers of scripts/docs_screenshots.py (made-up paths, board data and
WebSocket rewritten as the script does). Sizes: 1400 wide x 860 tall, 375x812 on a phone; the
Notifications pages are taken 1700 tall as the script does. Only pairs that differ are kept.
Every image was opened and looked at: no username, no home folder (the sidebar shows /home/demo/...).

| Pair | before (4933875) | after (38cb499) | Caption |
|---|---|---|---|
| Dashboard Spending, All projects, 1400 | before/spending-all-pc.png | after/spending-all-pc.png | Most expensive CRs: the CR links go from default blue to teal, and each number stays on one line (CR-33, was cut after the hyphen). |
| Dashboard Spending, All projects, 375 | before/spending-all-phone.png | after/spending-all-phone.png | Same list on a phone: teal links, numbers on one line. |
| Home, All projects, 1400 | before/home-pc.png | after/home-pc.png | Recent activity: "CR-141" was split over two lines in the merged and PR opened rows, now whole. |
| Costs, mobile-app, 1400 | before/costs-pc.png | after/costs-pc.png | Per CR table: CR-33 and CR-34 were cut after the hyphen, now whole (whole-row links, text colour unchanged). |
| Notifications, shop-api, 1400 | before/inbox-pc.png | after/inbox-pc.png | The Open link of the approval card is teal instead of default colour; numbers unchanged. |
| Notifications, shop-api, 375 | before/inbox-phone.png | after/inbox-phone.png | Same on a phone. |
| Notifications, All projects, 1400 | before/inbox-all-pc.png | after/inbox-all-pc.png | Same, All projects. |
| Notifications, All projects, 375 | before/inbox-all-phone.png | after/inbox-all-phone.png | Same, All projects, phone. |
| History, shop-api, 1400 | before/history-pc.png | after/history-pc.png | PR links (#16, #15, #14, #12) go from default blue to teal. |
| History, shop-api, 375 | before/history-phone.png | after/history-phone.png | Same on a phone. |
| History, All projects, 1400 | before/history-all-pc.png | after/history-all-pc.png | Same, All projects. |
| History, All projects, 375 | before/history-all-phone.png | after/history-all-phone.png | Same, All projects, phone. |

Views taken but identical before and after (no change to show, not kept): Dashboard Spending for
shop-api, Help (no topic open), PRs (the forge cannot be read on the demo), Batch, Triage, Home
phone, Project home, Costs phone.

NOT CAPTURED (spec Evidence 6 names them):
- Help with a topic open: the script's Help view opens no topic, and no topic link was captured by hand.
- The CR panel's head: needs a click into a CR; not captured.
- Notifications with a number cut on the base: the pair above shows only the link colour change.
