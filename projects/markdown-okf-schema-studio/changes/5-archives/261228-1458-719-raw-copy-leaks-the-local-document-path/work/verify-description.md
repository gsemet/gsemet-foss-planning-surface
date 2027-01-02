# CR-719 description pass (PR 859, body as posted)

Result: VERIFIED. The posted body renders, matches the diff and its stated facts have proof; 7 wording notes, none blocking.
Head: c2cb9bb343352877a3f1677cea79cc23a897780c
open: none

## Checks, all at c2cb9bb343352877a3f1677cea79cc23a897780c

- Posted text: `gh pr view 859 --json body` differs from `work/pr-body.md` by one trailing empty line only. `headRefOid` is c2cb9bb3: the head has not moved past a proof. Draft, open, one commit, title equal to its subject.
- Renders: `body_html` of the pull request: six sections, one table of five rows, code spans, six checked task items. No image, no fold, so no look to do; no user name or home folder in the text. No `STALE` mark.
- Matches the diff (`git diff db8e5200 c2cb9bb3`): `rawCopy.ts` (cleaning rule, `copy`, `dragstart`, handles and text fields left alone), `exportContent.ts` (`data-plantuml-base`), tests, requirements, CHANGELOG line: all stated or covered by the table and the test plan.
- Table and Summary "before": `verifier/evidence/probe-base.log` (paths and login name in the raw copy, in native copies with no source text and from the old side of a card, in drags, in local link addresses) and `new-tests-on-base.log` (export, 14 of 164 fail). Block selection and chrome only use the same native browser copy; the base probe does not read their content separately.
- Table "after": `verify.md` C1 to C4, C6.
- Pasted image: `verify.md` C5 for "now". For "before": `node verifier/probe-paste.cjs` in the worktree -> before `"[local picture](https://file%2B.vscode-resource.vscode-cdn.net/c%3A/invented/folder/pic.png)"`, after `"local picture"`; `git diff --stat db8e5200 c2cb9bb3 -- src/core/paste`: empty.
- Test plan: tests fail on the base: `new-tests-on-base.log`, carried from 35a8f6a: fix and test files byte-identical. Requirements: `conflict-resolver/conflicts.md` (`just requirements-update` changed nothing at c2cb9bb3, lint pass), `check-markers` passed in `just-check-3.log`. Changelog: in the diff.
- Local gates: `just-check-3.log`: unit 9123 pass, 1 fail (`restrictedSettingsSession`), the other steps pass; the file alone 9/9 is the unit's note `before first push at c2cb9bb`.
- Review: `log CR-719`: `move 35a8f6a..c2cb9bb (conflict) inspector approved at c2cb9bb3`.
- CI: `gh pr checks 859`: every job pass or skipping.
- Gaps and decisions: no `UNVERIFIED` claim, no uncaptured pair, no accepted failure. The two decisions of `02-answers.md` are the owner's. No `issue:` line, so no ticket to name.

## Wording

Wording: Summary: "An exported page with a PlantUML file carried the path of that file." -> "An exported page with a PlantUML file, or with a PlantUML diagram in an included document, carried the path of that file or document."
Wording: Deliverables: "old side of a card, chrome only" -> "old side of a side-by-side comparison, buttons and labels only"
Wording: Deliverables: "Drag of an in-page link (heading link, table of contents)" -> "Drag of a link inside the project (heading, table of contents, another document, download)"
Wording: Deliverables: "cleared; web links keep their address" -> "no address, the link's shown text as plain text; web and mail links keep their address"
Wording: Impacts: "No visual change." -> "No visual change: only what a copy, a drag or an export hands out differs, not what the preview shows."
Wording: Impacts: "Links keep their address as before." -> "In the copied HTML, every link keeps its `href` as before."
Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (they fail on the previous code; checked at `35a8f6a`, fix and tests unchanged at `c2cb9bb`)"
