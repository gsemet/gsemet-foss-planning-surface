# Before and after

Before: detached worktree of the base of that time, 73b10426d4e2f326a090127a1b3c876823a8a6a8 (removed after the runs; carried from the pass at 253ce71, not repeated). After: the pushed head 15489320e9b06f61cd529a35a01591228d289d65, rebased onto a6209bf. Windows 11, VS Code 1.149.0, one test window at a time.

| Pair | Shows | Reproduce |
| --- | --- | --- |
| base-acceptance.txt / acceptance.txt | trust-004-s1 and trust-001-s1 time out at the base; 3 of 3 files pass at the head | npm ci (base), npm run test:acceptance |
| base-integration.txt / integration.txt | 'the fixture must support inline edits' fails at the base; passes at the head, which stops later | npm run test:integration |
| base-*.txt / head logs | textMate 'Failed to fetch dynamically imported module' at the base (worker path 267 characters there), none at the head (219 characters in the shared cache) | same runs |

No images: the change has no visual effect.
