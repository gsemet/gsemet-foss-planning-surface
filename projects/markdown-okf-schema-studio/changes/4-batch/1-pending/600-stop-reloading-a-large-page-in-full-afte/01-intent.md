# Stop reloading a large page in full after a block commit

The request is `intake/request.md`; decisions and scope are in `02-answers.md`, which wins over the request.


When the patched page does not report ready in 2 s (CONTENT_PATCH_ACK_TIMEOUT_MS, session/features/pageLoadState.ts), the host assigns the whole HTML again; this also destroys an editor opened meanwhile.

Priority from the study: P1. From the performance study CR-592 (accepted 2026-12-11), finding 1 of its 04-study-report.md (measured on c0d08b2f, CR-591 not measured). Owner: scheduled after the web embedding change requests.

Proposed change: acknowledge the receipt of a patch apart from its completion, or scale the wait with the page size.
