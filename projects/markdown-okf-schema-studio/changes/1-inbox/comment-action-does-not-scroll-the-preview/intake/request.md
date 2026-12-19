# A comment action does not scroll the preview (release 1.18.0)

Owner's word (2026-12-19): the performance problems bother him; fix before 1.18.0. Advisor's design: `intake/perf-design.md`, problem 3 (CR 2 of its split). Product bug found by it: with the source beside the preview and scroll sync on, a Reply, Resolve or Delete makes the preview jump, because `editDocument` in `src/session/features/documentComments.ts:189-225` writes without the own-edit guard that block edits set (`ownEditUntil`, `blockEdits.ts:381-403`, EDIT-077 and EDIT-132).

Scope:
- 3A: around `applyWrittenEdits` in `editDocument`, set `ownEditUntil` to `Infinity` before and `Date.now() + OWN_EDIT_ECHO_MS` in a `finally`. Widen EDIT-132 or add a REVIEW scenario; a test beside `test/session/toolbarReq.requirements.test.ts` that fails on today's code.
- 3B: the perf probe (`test/integration/perfComplex.ts`): the generated threads are comments-file threads (`test/probe/perfComplexDocument.ts:389-419`), so "Reply" measures the move into the document (REVIEW-049): reply twice and report the first as "first action (move)"; `threadTarget` (`:588-595`) picks the thread by id, not by index.
- 4B optional (probe: say when "first readable content" is not a paint), only if small.
Out of scope: CR 1 (reloads, Save, compose box), the opening time, anything else.
Evidence: `--document 500k --journey thread` and `--document 2m --journey thread` complete their 3 rounds and the highlight stays in view; figures reported honestly (the advisor expects move and Delete on 2 MB far over the limit; do not claim otherwise). Same machine rule: one campaign run at a time, nothing else running locally.
