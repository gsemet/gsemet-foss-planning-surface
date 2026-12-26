# CR-691 description pass on PR 749: VERIFIED

Head: 23f9cc21da76c5cc7cd030ad853ad09a92fc9771
Failed: none.
Scope: D1, D2, D3 and the 4 Wording lines of the previous pass, and the text changed since the first check.

## Checked

The body as posted on the forge (`gh pr view 749 --json body --jq .body | diff -w -B --strip-trailing-cr - work/pr-body.md`
printed SAME), head 23f9cc21. `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`: only the
items below changed. No image; the table and the new paragraph under it are well formed.

D1: holds. The table's figures equal `verify.md` C9 and `verifier/c9.log` (a7b5f42 -> 23f9cc2): cr-driver
7639 -> 7397, pruning-driver 11243 -> 11281, release-driver 8167 -> 8047, stack-driver 8358 -> 8225,
qa-driver 3459 -> 3369. `verifier/c9b.py` replaces each run path with "." (one byte), and the note under the
table says this is not the size test's method.

D2: holds. `skills/chantier/scripts/cli/tests/test_cli_shape.py` at 23f9cc2: `differences()` reports a command
with no line in `TABLE` (lines 199-201); the cases `new-option` and `new-choice` expect no difference.

D3: holds. `gh pr view 749 --json headRefOid,statusCheckRollup`: head 23f9cc21, six checks SUCCESS.
`verify.md` C8 and `verifier/c8.log`: the head's table against origin/main's parser gives `[]`;
`git rev-parse origin/main`: a7b5f424920844b3b0ce421821138ec731967557.

Wording lines of the previous pass: all four are in the posted text.

## Wording

Wording: Deliverables: "Both sides measured in one scratch batch" -> "Each row's two sides measured in the same scratch batch"
