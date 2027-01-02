# CR-775 description check (PR #945, posted body)

Result: VERIFIED (description only), 4 wording notes
Head: 622a1eab895acd4e50d46cad344cbef8cc16cb09
open: none (no failed item)
"CI green" is unchecked; at the fetch `visual-3` was still running (`work/scratch/pr945.json`).

## 1. Posted text and rendering

Judged 622a1eab. `gh pr view 945 --json headRefOid,body`: head 622a1eab. `diff work/pr-body.md <posted body>`: only the four image links (local paths to `github.com/user-attachments`) and a final blank line differ. Rendered HTML (`Accept: application/vnd.github.full+json`, `body_html`): headings, both tables and lists, task boxes and four images render; no fold, no empty section, no `STALE` mark. No `issue:` line in STATUS or the request, so no ticket verb is owed.

## 2. Images

Judged 622a1eab. The four rendered images answered HTTP 200 `image/png`; each `sha256sum` equals its file in `work/verifier/evidence/` (before-1, after-1, before-2, after-2, in the order of the captions). Each was opened: webview only, made-up names (Bob, Ann), no username, no home folder, no path; each shows what its caption says.

## 3. Body against the diff and the proof

Judged 622a1eab. `git diff --stat origin/main...HEAD`: 7 files; the only product file is `frontmatterValueEditor.ts`, so "The host and the save logic do not change" holds.

- Summary, Deliverables, Impacts, Known gaps 1 and 3: `verify.md` claims 1, 2, 5; `work/verifier/flow-before.txt` and `flow-after.txt`.
- Object-typed and no-single-type fields, boolean, Known gap 2: `node work/verifier/desc-probe.cjs <worktree> work/scratch` (`work/verifier/desc-probe-622a1ea.txt`): `meta=unknown/string mix=unknown/string` (`type: object`, `oneOf`), `pair=text/string` (`type: [string, number]`), `flag=checkbox/boolean`; `meta` with `a: 1` typed gives `Schema validation failed: must be object`.
- Blast radius: one editor choice in the diff.
- Test plan: new tests fail on the base (`verify.md` claim 4); requirements (claim 6, `just requirements-update` in `work/coder/r2.md`); changelog (diff); `just check: passed` (claim 8, `work/gates/check-622a1ea.txt`); review: the log has `r2 approved at 76eab68, committed as 622a1eab`.
- Known gap 4: `work/verifier/evidence/before-after.md`.
- Autonomous decisions: match the Driver's note in the log and Q1 of `work/investigator/investigation.md`.
- Gaps left out: none. `verify.md` has no UNVERIFIED or accepted failed claim, and the uncaptured platforms and theme are stated.

Not a description fault, for information: the screenshot links are user attachments, while `pull-request.guidelines.md` ("Screenshots in the PR") describes a side branch.

## Wording

Wording: Deliverables: "a field the schema does not declare or gives no single type" -> "a field the schema does not declare, or types in a way the table has no control for (such as `oneOf`)"
Wording: Changes: "with a table-driven test of the cases above" -> "with a table-driven test of the typed-text cases (with no schema, and for a field the schema does not declare)"
Wording: Impacts: "Enter now saves such a value (it added a line before); Shift+Enter adds a line." -> "Enter now saves such a value when it is one line (it added a line before); Shift+Enter adds a line. In a multi-line value Enter still adds a line and Cmd or Ctrl+Enter saves."
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (the five typed-text cases fail on the previous code, at 76eab68; the adjusted empty-box test and real-window scenario are not regression proofs)"
