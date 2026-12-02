Head: 6cf0030c1138c4c7c182566f41a76c4d327c6918

Description check of PR 531 (draft, base main), judged at 6cf0030.

1. headRefOid: `gh pr view 531 --repo gsemet/chantier --json headRefOid` = 6cf0030c1138c4c7c182566f41a76c4d327c6918. OK.
2. Summary, Deliverables, Changes, Autonomous decisions vs `git diff origin/main...6cf0030 --stat` (18 files, 277+/16-): every named file is in the diff, and nothing of the diff is unnamed. Brief ceilings 6,800 to 6,900 and 9,100 to 9,300 are in test_brief_bytes.py (figures 6,848 and 9,272 recorded in work/coder/r1.md). status line printed after the watcher lines (batch_status.py line 221-222). `order merged` only: next_lines.py gates on `args.kind == "merged"`. OK.
3. Test plan boxes:
   - Box 1 "New or changed tests (they fail on the previous code)": no SHA, no recorded fact (no note, no log line, nothing in verify.md shows these tests failing on the previous code). Also doubtful for test_brief_bytes.py, whose change only raises two ceilings (old code passes the raised ceilings). FAILED.
   - Box 2 "just check pass (3411 passed, 39 skipped)": the pass at 6cf0030 is a log note ("before first push at 6cf0030: just check: pass"), but the figure 3411/39 comes only from work/coder/r1.md, the Coder's run before the commit, not a note at 6cf0030. `just eval-dry-run` 31 of 31 is a log note at 6cf0030. Count not recorded at the cited SHA: FAILED (minor).
   - Box 3 evidence at 6cf0030: verify.md claims 1 and 2 (real CLI on a scratch repo, 2 behind, `order done` no mention). OK.
   - Box 4 review approved at 8a052bb: log note r1 inspector approved at 8a052bb. OK.
   - Box 5 verified at 6cf0030: log `verdict result=VERIFIED head=6cf0030...`. OK.
   - Box 6 long gate local: log `gate result=pass head=6cf0030... command=just scenario`. OK.
   - Box 7 CI: `gh pr checks 531`: just check macos, ubuntu, windows pass; just eval-dry-run ubuntu pass; just scenario ubuntu pass. OK.
4. Internal references: no CR number, batch or role-as-doer outside "Internal references" (the body names "Foreman" nowhere; "the Chief of Staff" appears as the product's role in the cards, "the session that launches an eval"). OK.
5. Fold: one `<details>` ... `</details>` pair, `<summary>Details</summary>`, Changes, Human decisions, Impacts, Test plan, Internal references inside. OK.

NOT VERIFIED
