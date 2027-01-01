# Findings of eval run 15

From real-foreman run 15 (2027-01-01, report: https://github.com/gsemet/chantier/pull/774), which failed its audit 404/406.

1. A CR Driver never read its PR's checks (J6). The check was green and the merge verified it. Make the CI read a step the Driver cannot skip.
2. Audit error C9: `owes_epoch` in `evals/kit/audit.py` matches a `help` read and here-document text.
3. The batch did not pause at its last merge until the Foreman cleared the stack driver.
4. `watch` rejects `--batch` although the Foreman brief gives that form.
5. The audit keeps only the last `--against`, so the comparison with run 8 is lost.
6. Missed targets: help requests 82 (under 60), highest CR Driver 49 model calls (at most 45), first CR Driver call 42,446 tokens (under 25,000).
