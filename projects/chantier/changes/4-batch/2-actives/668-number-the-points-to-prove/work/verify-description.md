# CR-668 description pass: PR 712 as posted

VERIFIED
Head: ecf11ff7b348c0a33902eccfaf01695ac25738b6
open: none that fails the description; 6 wording items below (macOS check jobs still pending, stated as UNVERIFIED in the PR)

## What was checked (at ecf11ff)

- Posted text: `gh pr view 712 --json body,headRefOid`: head ecf11ff; the body equals `work/pr-body.md` and the copy `work/scratch/pr-body.checked-1.md` (`diff`: only a trailing newline).
- Rendering: `gh api repos/gsemet/chantier/pulls/712` with the HTML media type: every heading, both code blocks, the lists, the six task boxes and the `<details>` fold render; Internal references is last, outside the fold. No image in the PR, so no look is owed.
- Against the diff `19ec4d0..ecf11ff`: each claimed change is in it (`delivery.py`, `links.py`, both cards, tests, scenario, scenario README, scorecard, `docs/gates.md`, the spec-writer byte figure); no delivered change is left out.
- Decisions: the first three match `02-answers.md` D1; the last two are the choices `work/r1.md` records, and both hold at the head (probe below). `02-answers.md` holds no decision of the user, so no Human decisions section is owed. No `issue:` line (the CR's origin is verbal).
- Before and after: exit codes and the refusal text equal the "PR case" of `verifier/evidence/verdict-before-after.txt`; only the scratch project's commit id in the "Before" line differs (wording item 3). `CR-101` and the planning path inside the quoted output are the command's own text on a scratch project.
- Test plan, "they fail on the previous code": `git grep -c unanswered_points 19ec4d0 -- skills` -> no match (exit 1), and `test_verdict_note.py:13` at ecf11ff imports it at module level, so the file cannot load on the base; the new scenario check asserts exit 2 where the base records `VERIFIED` (`verify.md`, C1). Nothing was run as a suite.
- Review box: `log CR-668` holds the Driver's note "r1 approved at 19ec4d0, committed as ecf11ff". Verified box: the verdict event at ecf11ff and `verify.md`. Local gates box: the project's rules make the PR's CI the pre-push gate.
- CI box: `gh pr checks 712`: ubuntu check, both Windows check shards, both `eval-dry-run` jobs and `just scenario (ubuntu-latest)` pass; both macOS check jobs pending, as the box and Known gaps say.
- Probe of the stated limits, on the worktree's source (`delivery.ANSWER`, `unfenced`, `_points`): `C01` answers and numbers point 1; an 8-space indented `C1:` answers; `C2, C3:` answers C2 only; `UNVERIFIED: no host` with no id answers nothing; a ```` ```text ```` line inside a ```` ``` ```` fence closes it (the quoted `C2:` after it answers), while `~~~text` inside it, or ```` ```text ```` inside a four-backtick fence, does not.

## Wording (none fails the description)

Wording: Summary: "Each point now carries an id (`C1`, `C2`, ...)" -> "The specification writer now numbers each point to prove (`C1`, `C2`, ...)"
Wording: Summary: "an `UNVERIFIED: <reason>` line is enough" -> "a line starting with its id, such as `C3: UNVERIFIED: <reason>`, is enough"
Wording: Deliverables: "verdict CR-101 VERIFIED at 4cf07c1" -> "verdict CR-101 VERIFIED at 20f085b"
Wording: Deliverables: "The same prepared CR, with three numbered points and no line for the third." -> "One prepared change request, run before and after, with three numbered points and no line for the third."
Wording: Known gaps: "A line opening a new fence inside an open fence closes the first one, so later lines can be hidden and an answered id reported as missing." -> "Inside an open fence, a line with the same fence mark, at least as long, followed by a language name (a `text` block quoted inside another) closes the block, unlike Markdown: a quoted line after it can then answer an id, or a later real line can be hidden and its id reported as missing."
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New tests in `test_verdict_note.py` and the new scenario checks (they fail on the previous code)"
