# Answers

Short name: `scaffold-ts`

1. scaffold-ts-Q1: **Scaffold schema fields.** A: `timestamp` is replaced by the OKF 0.3 fields: `generated` (`by`, `at`), `verified`, `status`, `stale_after`, `sources`.
2. scaffold-ts-Q2: **`okf-schema new`.** A: writes `generated.at` with the current time; `by` stays for the author to fill in, and a warning reminds them.
Destination: running batch batch-02.
