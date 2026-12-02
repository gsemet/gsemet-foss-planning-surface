# CR-554 description pass 2

Head: 8f063e411fdf66f89cd288b07b8ab71e66342ed7

Scope: the PR description as reposted, alone (`gh pr view 538 --repo gsemet/chantier --json body,headRefOid` → head `8f063e411fdf66f89cd288b07b8ab71e66342ed7`), checked against `work/verify.md` (VERIFIED at this head), the CR's log (`chantier log CR-554`), the gate logs in `work/gates/` and `gh pr checks 538` (all five checks `pass`). Nothing rerun.

## Pass 1's failures

1. Role as doer in Known gaps: fixed. The bullet now ends "It is a race left to file as its own change."
2. Internal references:
   - Test plan's `work/verify.md`: fixed (now only under Internal references).
   - Test plan's round wording: fixed ("approved at `8a74b97` (the same patch as `8f063e4`, before its rebase onto the updated base)"), backed by the log notes `r1 inspector approved at 8a74b971…` and `committed as b3eb3875`, then the push at 8f063e4.
   - Autonomous decisions' "the list entry the plan named": fixed (gone).
   - Autonomous decisions' page split: **not fixed**. "`the `-p2` page set is joined`" became "(its page set is joined into one page)": the name is gone but the clause still describes an internal page split, meaningful only to who knows the topics were split; an outside reader cannot use it.

## Backed claims (at 8f063e4)

- Summary, Deliverables table, impactful choices, mermaid names, blast radius: unchanged from pass 1, backed by verify.md claims 1 to 11; `stack_upkeep.py:99` `def overdue_words`, `hub/watch_lines.py:81-83` `STACK_OVERDUE`, `OVERDUE_FOREMAN`, `OVERDUE_DIRECT`; `git diff --stat <base>...HEAD`: 12 files, matching the Changes list (`declare/watch.py` and `hub/__init__.py` read as "docstrings and `watch` help").
- Test plan: `just check` "3510 passed, 39 skipped": `work/gates/check-8f063e41.log` line 66 `3510 passed, 39 skipped in 173.90s`; eval-dry-run 31 of 31: brief's gate log; scenario section 16d: the diff adds its lines inside `forge_hub` (hunk `@@ -3083,6 +3083,52 @@ def forge_hub`), the section noted `## 16d.`; long gate passed on Windows at 8f063e4: log `gate result=pass head=8f063e41…` (run 20261202-204239), first failed run named in Known gaps; CI green: `gh pr checks 538` five `pass`.
- Known gaps: honest; the gate race now unattributed; "the long gate ran on Windows only" true of the local gate, CI's ubuntu scenario named in the Test plan.
- No chantier role as doer elsewhere: "The Chief of Staff then tells the Foreman (or takes the stack itself…)" and the table describe the product behaviour this change adds to that role (allowed product term).
- Internal references section: CR numbers and `work/verify.md` only there. No username or home folder in the body; no image.

## Failures

1. **Internal page split outside Internal references.** Autonomous decisions, second bullet: "The notification topic is `watcher-events.md` at this base (its page set is joined into one page), so the bullet went there". Fix: drop the parenthesis ("The notification topic is `watcher-events.md`, so the bullet went there; that topic has no `What it tells:` list, …"), or move the page-set note to Internal references.

NOT VERIFIED
