# okfreq: errors of a bundle on drive W: may count as warnings

Seen by reading the code (spec-writer of okfreq-gardening-skill-audit-checks, 2026-12-26), not tested: okfreq treats any finding whose text starts with W as a warning, and an error starts with the file path, so on Windows a bundle on drive W: would have its errors counted as warnings. To check first.