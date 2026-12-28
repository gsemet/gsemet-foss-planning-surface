# CR-713 description check of PR 855: VERIFIED
Head: 82a163c93cbda12413b4cf04a4f92ec71afcfbb1
open: none
Short pass on D1, D2 and the nine Wording lines of the previous check, on the posted body and title; the rest carried.

`gh pr view 855 --json body,title,headRefOid`: body equals `work/pr-body.md` and `work/scratch/pr-body.checked-3.md`
(trailing newline aside); head as above.

D1 PASS at 82a163c. Changes now says "Test markers that named another scenario of a software requirement are moved or
removed (image addresses, notices and pickers, the content policy, message classes), and one is added".
D2 PASS at 82a163c. Details no longer speak of an edit, edit-save or dispose path for these markers.
Proof of both, `git diff origin/main...HEAD -- test` and the scenario titles under `requirements/tiers/swrs/embed/`:
EMBED-020 S1 to S3 (schema validation under the content policy, `noAjvInBundles`); EMBED-022 S1 to S7 (new image
address); EMBED-001 S4 to S1 (`rendering.test.ts`, new assertion "asked once") and S4 removed (`hostBridgeInChromium`);
EMBED-011 S4 added (unknown theme, `webStudio.test.ts`); EMBED-021 S1 removed (reply test). `grep -rnE` on `test`:
EMBED-001#S4 stays at `webPanel.test.ts:264,280`, EMBED-021#S1 at `modeGate.test.ts:93,126` ("Other tests keep both").

Wording lines: applied, no new false claim. `gh pr checks 855` and `gh run view 52270761260` (headSha 82a163c,
success): every job that ran passes, `static-unit` included; integration, acceptance, stress, perf, toc-loop skipped,
so the checked "CI green" box and its sentence hold. The a784667 mentions rest on the same tree as the head
(previous check: both c4fca9d3).

Wording: none.
