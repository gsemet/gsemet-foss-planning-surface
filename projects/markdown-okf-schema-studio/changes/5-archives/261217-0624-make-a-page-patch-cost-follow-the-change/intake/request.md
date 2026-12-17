# Make a page patch cost follow the change, not the document

contentMorph.replace reads outerHTML of every incoming node and comment highlights are placed again over the whole page.

Priority from the study: P2. From the performance study CR-592 (accepted 2026-12-11), finding 5 of its 04-study-report.md (measured on c0d08b2f, CR-591 not measured). Owner: scheduled after the web embedding change requests.

Proposed change: send and compare only the changed blocks.
