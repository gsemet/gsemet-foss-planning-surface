# CR-565 verification: the posted PR description

Head: 7831e8856656a8a9e3ee93d8c6b48410f4e1f9c4

Short pass on the description of PR #558 alone, after `verify.md` (VERIFIED at the same head, left
as it is). The specification was not run again. Result: **NOT VERIFIED**, on one sentence (F1).

All claims below were judged at `7831e885`. Evidence files are in `verifier/evidence/`.

## What was read

- `gh pr view 558 --json headRefOid,body,...`: head `7831e885...`, base `main`, draft, open; the
  posted body equals `work/pr-body.md` (`posted==pr-body.md True`).
- Changes since the earlier pass: `git diff 1afff651b -- <CR folder>/work/pr-body.md` (planning
  surface): the two new paragraphs, one reworded autonomous decision, Known gaps (four
  punctuation-only rewordings, one new bullet), four boxes ticked, the tests box reworded, the
  footer line.

## F1. Real T3 Code store paragraph: FAIL (7831e885)

Posted: "at `7831e88` it finds the thread and prices it (89 model calls, none unpriced, and the 9
tasks the thread started)".

[6-real-store.txt](verifier/evidence/6-real-store.txt):

```text
priced: yes; rows (main + subagents): 1; priced calls: 89; unpriced calls: 0; figure above zero: yes
tasks the thread started: 9
task threads with a Claude part: 9; transcripts on disk: 9
```

`verifier/evidence/rig/real.py` calls `session_costs()` on the steering thread's own transcript
only. For the 9 tasks it calls `s.children()` and `found_transcript()`: they are found and their
transcripts are on disk; none of them was priced. The 89 calls are the steering thread's alone (one
row, so no subagent of its own either). The sentence says the 9 tasks were priced; nothing in
`verify.md`, the gates or the evidence shows it.

Wording the evidence supports: "at `7831e88` it finds the thread and prices its own transcript
(89 model calls, none unpriced). It also finds the 9 tasks the thread started, their transcripts on
disk; their cost was not priced in this check."

## The rest of the paragraph: PASS (7831e885)

- "at `0abd626` it matched nothing": `base parts(bare) empty: yes`; `rows with the bare id as
  thread id: 0`.
- "read only", "taken without its `mcp:` prefix", "finds the thread": file header (`mode=ro`),
  `head thread_of(bare) is the mcp: thread: yes`, `head parts(bare) == parts(full): yes`.
- No id, path or user name in the paragraph.

## Other changed text

- "The table was run on made-up batches, before at `0abd626` and after at `7831e88`": PASS
  (7831e885). `before-after.md` (made-up batches); base and head lines in
  `4-claude-copilot.txt` (Claude Code and Copilot), `2-3-refusal-flag.txt` (T3 Code; base
  `unrecognized arguments: --unpriced`); the priced batch's refusal in `3-flag-limits.txt` is the
  head's, its "Before" being that missing flag.
- "A CR page with no figure recorded reads `The final cost is unknown; no figure was recorded.`":
  PASS (7831e885). `5-pages-gaps.txt`: `STATUS.md Cost: The final cost is unknown; no figure was
  recorded.`
- Autonomous decision, "What an unpriced close records about the failed pricing is the error's
  second, public wording ...": PASS (7831e885). `4-claude-copilot.txt`: `private strings in
  batch-01.json: []`, `in batch-01.md: []`, public `cost_cause` values;
  `5b-t3-privacy.txt` for T3 Code.
- Known gaps, reworded bullets: PASS (7831e885), punctuation and sentence breaks only (the diff
  above).
- Known gaps, new `evals/kit/audit.py` bullet: PASS (7831e885). `git grep "foreman transcript
  <uuid>"` -> `evals/kit/audit.py:397`; `git diff --quiet 0abd6260 7831e885 -- evals/kit/audit.py`
  -> untouched. Remark, not a failure: the module docstring writes it too (lines 56-57, split over
  two lines), so "Docstrings ... still write" would be exact.
- Test box: PASS (7831e885). [9-tests.txt](verifier/evidence/9-tests.txt): `15 failed, 72 passed,
  1 error`; `test_cost_receipt.py cannot be imported`; `Of the 25 new or changed cases outside that
  file, 15 fail on the base and 10 pass there by design`.
- "Evidence" box: PASS (7831e885), `before-after.md`; no pair is listed as not captured.
- "Verified" box: PASS when ticked (`verify.md` ends VERIFIED; `handoff CR-565`: `[x] verdict
  VERIFIED`). This pass cancels that verdict until the description is verified.
- "CI green" box: PASS (7831e885). `gh pr checks 558`: `just check` (ubuntu, macos, windows),
  `just eval-dry-run` (ubuntu), `just scenario` (ubuntu): `pass`.
- Footer line, and rendering: PASS (7831e885). GitHub's `bodyHTML`: sections, table, code block,
  mermaid block, task list and the fold render; the footer is the last line inside the fold. No
  image, no `STALE` mark.

NOT VERIFIED
