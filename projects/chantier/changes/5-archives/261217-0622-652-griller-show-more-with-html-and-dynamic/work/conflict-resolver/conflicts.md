# Conflicts: restack of CR-652 onto 26e8ff6

- test_brief_bytes.py, BRIEF_BYTES: both sides raised figures; took each role's exact measure on the combined tree: board-griller 3_579, chief-of-staff 11_938, griller 8_304, foreman 8_172 (spec-writer 3_400 kept from CR-652).
- test_help_topics.py, TOPICS_TOTAL/REFERENCES_TOTAL: kept CR-652's comment line; figures set to the measure of the combined tree: 375_116 / 711_951.

Fast gate: `just check-changed origin/main`: all passed but the 5 byte-figure tests (the figures above), which then passed (test_brief_bytes.py, test_help_topics.py: 54 passed). Not re-run whole after the figure fix.
