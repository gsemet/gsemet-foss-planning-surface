Head: 96448e326f09291e750d35e9b0345c9b9dc2930d

Description pass on PR #715 as posted (`gh pr view 715 --json body`), judged at 96448e32.

- Renders: headings, two tables, bullet lists, `<details>` fold with its summary and closing tag; no image. PROVEN by reading the posted body.
- Placeholder: `grep -nE '<sha7>|STALE'` on the body: no match. PROVEN.
- Internal references: `grep -nE 'CR-|batch|round|order|.agents/changes|Foreman|Driver|Coder|Inspector|Verifier'` on the body: only line 27 ("body order", plain English) and line 95, under "Internal references". PROVEN.
- SHA marks: the head is `96448e32` (`gh pr view 715 --json headRefOid`, `git rev-parse HEAD`). Review, Verified and CI boxes name `96448e3`: match. Review matches the record "r4 approved at 59ecfe6, committed as 96448e32". Evidence line says "carried to `96448e3`" with its reason. PROVEN.

Wording: Test plan: "Local gates at `59ecfe6`: `just check` pass at `0428c49` (before two one-step changes of one requirement); at `59ecfe6`: wording script" -> "Local gates at `59ecfe6`, carried to `96448e3` (after it only the CI timeout files changed): `just check` pass at `0428c49` (before two one-step changes of one requirement); at `59ecfe6`: wording script"

VERIFIED
