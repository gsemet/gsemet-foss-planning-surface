# Make a source editor keystroke cheap on large documents

The request is `intake/request.md`; decisions and scope are in `02-answers.md`, which wins over the request.


Each keystroke in the source editor takes 0.9 s (500 kB) to 3 s (2 MB) to reach the preview: the host renders and parses the whole page twice or more (core/preview/contentPatch.ts).

Priority from the study: P1. From the performance study CR-592 (accepted 2026-12-11), finding 2 of its 04-study-report.md (measured on c0d08b2f, CR-591 not measured). Owner: scheduled after the web embedding change requests.

Proposed change: keep the previous page analysis, plan the patch from the content fragment, avoid the second parse. Also covers PERF-02 of deep-analysis-review.
