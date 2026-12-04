Head: 6cf0030c1138c4c7c182566f41a76c4d327c6918

Second description check of PR 531 (draft, base main), judged at 6cf0030, after the body was re-posted.

1. `gh pr view 531 --repo gsemet/chantier --json body,headRefOid,isDraft,baseRefName`: headRefOid 6cf0030c1138c4c7c182566f41a76c4d327c6918, isDraft true, base main. OK.
2. Claims vs `git diff origin/main...6cf0030 --stat` (18 files, 277+/16-), work/verify.md and `log CR-550`:
   - Every file named in Changes and Autonomous decisions is in the diff; nothing of the diff is unnamed (checkout_line.py new at 6cf0030~1: absent; batch_status, batch_status_since, next_lines, advice, the nine card/topic files, three tests, scenario docstring).
   - next_lines.py: appends only for `args.kind == "merged"`, `NOTHING_DUE` alone when nothing is due, else `<item>; <step>`. Matches the Deliverables and "order done untouched".
   - test_brief_bytes.py: ceilings 9_100 to 9_300 and 6_800 to 6_900. Matches.
   - scenario docstring reworded, code unchanged. Matches.
   - Evidence (2 behind, status and status --since 0, order merged, fast-forward, order done): verify.md claims 1 and 2. The "first due item" form was proved in process only: the body says so under Known gaps. OK.
   - Historic figures (29 merges, 35 commits behind): 03-change-spec.md. OK.
3. Test plan boxes, each with a SHA and a recorded fact:
   - Tests at 6cf0030: names the new file and the card assertions (test_main_checkout_line.py is new at this head, test_card_homes.py gains the card-sentence cases, test_brief_bytes.py diff raises two ceilings, as the box says); the verifier ran the three files: 64 passed (verify.md claim 6). OK.
   - Local gates at 6cf0030: log note "before first push at 6cf0030: just check: 3411 passed, 39 skipped (work/scratch/driver-check.log); just eval-dry-run: 31 of 31 cases as expected"; the log files end with `3411 passed, 39 skipped` and `dry run: 31 of 31 cases as expected`. OK.
   - Evidence at 6cf0030: verify.md claims 1 and 2. OK.
   - Review approved at 8a052bb: log note "r1 approved at 8a052bb..., committed as 6cf0030". OK.
   - Verified at 6cf0030: log `verdict result=VERIFIED head=6cf0030...`. OK.
   - Long gate local at 6cf0030: log `gate result=pass head=6cf0030... command=just scenario` (Windows machine). OK.
   - CI green at 6cf0030: `gh pr checks 531`: just check macos, ubuntu, windows; just eval-dry-run, just scenario ubuntu: all pass. OK.
4. Internal references: "CR-550" and "batch-33" appear only under "Internal references". No role-as-doer, no other CR number. OK.
5. Fold: one `<details>`/`<summary>Details</summary>` ... `</details>`; Summary, Deliverables, Blast radius, Autonomous decisions and Known gaps stay outside; Changes, Human decisions, Impacts, Test plan, Internal references inside. Intact. OK.

VERIFIED
