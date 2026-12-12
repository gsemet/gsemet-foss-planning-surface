# CR-617: before and after

Before: `a80a694e` (the PR's base, CR-613's branch). After: `db66052` (the PR's head).
The change cannot be seen (a test, a key of `topics.json`, no printed text), so no screenshot.

| pair | shows | result |
|---|---|---|
| `help-session-shell-a80a694e.txt` / `help-session-shell-db66052.txt` | `help session-shell --host t3code`, a topic that carried `review_by` | identical, 2,956 bytes |

`totals-test-one-byte-past.txt` (at `db66052`, on a copy with `topics/lease.md` grown): the new test's failure.

Reproduce: `<worktree>/.venv/Scripts/python.exe -B ../check.py <worktree> <scratch> <this folder>`
(it extracts both SHAs with `git archive` under the scratch folder and removes them).
