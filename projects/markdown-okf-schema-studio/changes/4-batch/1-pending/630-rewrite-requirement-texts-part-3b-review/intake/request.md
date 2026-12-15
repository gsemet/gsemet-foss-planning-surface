# Rewrite requirement texts, part 3b: review

Part 3b of the rewrite of the requirement texts: the scope `review` (token `REVIEW`, the old `review-annotations`; about 8 StRS and 76 SwRS, 4 approved StRS: REVIEW-001, 003, 012, 015).

Cut from `rewrite-requirement-texts-part-3-editing` on the owner's answer (req-rewrite-3-Q1, 2026-12-15): that CR was too large for one reviewable PR, so `editing` stays there and `review` is this CR. Same intent, constraints, evidence, decisions and approved-StRS agreement ("form only", req-rewrite-3-Q2): read `intake/request.md` of that CR, "Change specification (as written there)", and apply it to `review` alone.

Review-only items from that specification: the four imperative titles SwRS-REVIEW-252..255 and the wording-test fallback of its section 6; the "Rationale" of SwRS-REVIEW-231 moved to its Verification notes; candidates for "Requirements in the wrong scope" (SwRS-REVIEW-232..234, 231); the files citing review ids (`.github/workflows/ci.yml` perf comment, `skills/review/`, `test/build/perfKpi.test.ts`).

Order: runs after `rewrite-requirement-texts-part-3-editing` (part 3a); part 4 follows.
