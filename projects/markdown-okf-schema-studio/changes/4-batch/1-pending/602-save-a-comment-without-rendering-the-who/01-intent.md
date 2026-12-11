# Save a comment without rendering the whole document again

The request is `intake/request.md`; decisions and scope are in `02-answers.md`, which wins over the request.


Saving a comment takes 1.6 s (500 kB) to 5.7 s (2 MB): visit, comment anchoring and parse5 on the host, then a full morph and highlight pass in the page.

Priority from the study: P1. From the performance study CR-592 (accepted 2026-12-11), finding 3 of its 04-study-report.md (measured on c0d08b2f, CR-591 not measured). Owner: scheduled after the web embedding change requests.

Proposed change: post only the thread data when only the comment block changed.
