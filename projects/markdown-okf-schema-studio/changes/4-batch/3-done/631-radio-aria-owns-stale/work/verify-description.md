Head: 17f83ec077ad82394994e508736889b119a80ada

# CR-631 description pass (`gh pr view 725 --json title,body,isDraft,headRefOid`, head 17f83ec, draft)

- Posted body equals work/pr-body.md except one trailing blank line.
- Template sections all filled: Summary, Deliverables (mermaid sequenceDiagram, valid, plus text), Changes, Impacts ("No visual change: ..." line),
  Blast radius (Grade 1), Test plan, plus "Autonomous decisions" and "Known gaps". No empty or "None" section, no STALE mark, no image, no issue ticket owed.
- Matches the diff HEAD~2..HEAD (12 files): aria-owns renumbering, shiftIdentifierList export, recorded source text in contentMorph.ts, tests, test:breakout
  and test_workflows.py, equality to-dos removed, S4 added. CHANGELOG line names PR #725.
- Facts proven in verify.md at 17f83ec: tests red on previous code and on point 1 only (sections 1, 2); equality 332 pass, 24 todo (section 3); visual job
  durations 5m40s before, 5m24s after (section 4); 23 unit and 9 Chromium tests (sections 1, 2).
- Review box: "approved at 2a58100, committed as 17f83ec" matches the brief's notes (r2 approved at 2a581009, committed as 17f83ec0).
- Known gaps matches the filed inbox item (verify.md section 6). No UNVERIFIED claim, no head move past a proof.

Wording: Changes: "Requirement `SwRS-MDOKFSTUDIO-MDEXT-005` gains scenario S4, with its markers." -> "The requirement on in-place patching of the preview page gains a scenario for the identifiers of a patched radio group, with its markers."
Wording: Known gaps: "a separate change request will cover the other" -> "a separate follow-up will cover the other"
