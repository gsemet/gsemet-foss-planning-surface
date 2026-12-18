# Before and after (captured by the Verifier, light, fixed clock, made-up paths /home/demo/...)

| Pair | Before (base 4b4ddd2, detached) | After (head f4205e8) |
| --- | --- | --- |
| wide 1400x860 | evidence/before/home-pc.png (menu of All projects: Home, Notifications, History, Dashboard, Help; no Batches) | evidence/after/batches-pc.png (two columns docs-portal batch-02, shop-api batch-03) |
| phone 375x812 | evidence/before/home-phone.png (bottom bar: no Batches) | evidence/after/batches-phone.png (one column fills the screen, Batches in the bar) |

Also taken at head: evidence/after/home-pc.png, home-phone.png (menu with Batches).
Looked at each image: no username, no home folder (paths read /home/demo/...). The two PNG the PR commits
(docs/web-board/batches-pc.png, batches-phone.png) are byte-identical (sha256 a082bead..., cd7f3bc5...) to my capture at head.
All pairs captured.
