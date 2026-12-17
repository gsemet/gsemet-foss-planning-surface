# Find why leaving edit mode can take 14 to 32 s

Turning edit mode off after several commits took 14 to 32 s in 2 of 3 launches on the 2 MB mix; the cause was not profiled.

Priority from the study: P2. From the performance study CR-592 (accepted 2026-12-11), finding 8 of its 04-study-report.md (measured on c0d08b2f, CR-591 not measured). Owner: scheduled after the web embedding change requests.

Proposed change: a short debugging change that reproduces three commits and profiles the toggle.
