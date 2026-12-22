# Description pass CR-657, PR 762 (second pass, failed item only)
Result: VERIFIED
Head: eece11d73effc131338de17cfefc4ed7038e63e1
Checked: `gh pr view 762 -R gsemet/markdown-okf-schema-studio` body and headRefOid (eece11d73effc131338de17cfefc4ed7038e63e1) as posted.

## Failed item of pass 1, now fixed
- Requirements box now reads "... `just requirements-update` left no diff at the reviewed diff (see Known gaps)": qualified, matches verify.md item 10.
- Known gaps now lists `just preflight` not run locally (CI ran static and security green at the head) and the requirements-update proof being at the reviewed diff, not the pushed head. Both UNVERIFIED items of verify.md item 10 are disclosed.
- Wording fix applied: "`just check` was not run to its end on Windows within the tool limit".

## Holds (carried from pass 1, body otherwise unchanged)
Renders; bullets match the diff; Verified/CI/Local gates lines match verify.md and notes; Review box matches "r1 approved at e4516b2a, committed as eece11d7".

Wording: none
