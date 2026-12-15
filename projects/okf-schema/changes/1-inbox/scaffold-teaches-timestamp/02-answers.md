# Answers

Short name: `scaffold-ts`

1. scaffold-ts-Q1: **Scaffold schema fields.** A: `timestamp` is replaced by the OKF 0.3 fields: `generated` (`by`, `at`), `verified`, `status`, `stale_after`, `sources`.
2. scaffold-ts-Q2: **`okf-schema new`.** A: writes `generated.at` with the current time; `by` stays for the author to fill in, and a warning reminds them.
Destination: running batch batch-02.
3. scaffold-ts-Q3: **Who warns that `by` is empty.** A: `validate` and `lint` (W22, in bundles declaring 0.3) and also one help line printed by `okf-schema new` when it creates the file (stderr, exit code 0, kept by `--quiet`).
4. scaffold-ts-Q4: **How `new` leaves `by`.** A: `by: ''` (a visible empty value to fill in).
5. scaffold-ts-Q5: **`status` values in the scaffold schema.** A: only `draft`, `stable`, `deprecated`, as the `okfkb` base schema; any other value is an error (E4) for types that use the base schema.
