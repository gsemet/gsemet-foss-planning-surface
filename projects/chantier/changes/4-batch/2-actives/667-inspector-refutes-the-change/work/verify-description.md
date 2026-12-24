# CR-667 description pass, PR 709

Result: VERIFIED
Head: 26689cd46e45ae71ea8447f5e0423c8dfb779d4e
Failed: none. UNVERIFIED, disclosed in the body: the macOS check jobs have no result.
Wording: 3, at the end of this file.
open: none

## Posted body, rendering and equality

Judged at 26689cd (draft, open, `headRefOid` = 26689cd46e45ae71ea8447f5e0423c8dfb779d4e, last edit 2026-12-24T02:21:18Z).

- `gh pr view 709 --json body` against `work/pr-body.md` (CR removed): only the final newline differs. `work/scratch/pr-body.checked-1.md` equals `pr-body.md`.
- `bodyHTML` (GraphQL): sections, lists, quoted sentence, the `Details` fold and its six task boxes render; "Internal references" is last, outside the fold. No image, no `STALE` mark, no empty section.

## Against the diff

Judged at 26689cd. `git diff --stat 19ec4d0...HEAD` (base = remote CR-661 branch, `git ls-remote`):

```text
 skills/chantier/references/inspector.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

`git status --porcelain` empty. Deliverables, Changes, Impacts and the "one sentence, no other file" box match it; the brief and size ceilings are claims 2 and 3 of `verify.md` (same SHA).

## Stated facts and checked boxes

- No new test / no code change: the diff is one Markdown file.
- Local gates "None": `chantier log CR-667` holds no gate; its `ship` line says `no long gate passed at 26689cd`; `AGENTS.md` makes the PR's CI the pre-push gate.
- Review at 26689cd: log, "r1 inspector approved at 19ec4d0" and "r1 approved at 19ec4d0, committed as 26689cd"; `inspector-r1.json` is `APPROVE`.
- Verified at 26689cd: log, `verdict result=VERIFIED head=26689cd...`, and `verify.md`.
- CI green at 26689cd, as qualified: `gh pr checks 709` and the jobs of run 51485324008, all `head=26689cd`: `just check` ubuntu and windows 1/2, 2/2, `just scenario (ubuntu-latest)`, `just eval-dry-run` ubuntu and windows: success. `just check` macOS 1/2 and 2/2: `in_progress`, no result. `AGENTS.md`: macOS never fails the run.
- The macOS gap is in Known gaps, marked `**UNVERIFIED:**`. The body calls the two jobs "queued"; the jobs API shows them started at 02:16:22Z and 02:06:40Z, before the edit. The fact the line carries (no result) holds and nothing is overclaimed, so this is wording, not a failed claim.
- No local Windows long gate: no gate in the log. The stack rule quoted is `AGENTS.md`'s; CR-668 to CR-672 follow this CR in the batch's stack (`chantier status`).

## Decisions and tickets

- Autonomous decisions match D1 in the specification and Q1, Q2 "as proposed" in `02-answers.md`; Human decisions matches its first paragraph. None dropped or invented.
- No `issue:` line in the CR's Markdown files or `intake/` (`grep -rn "issue:"`, exit 1).
- Effect on rounds and cost stated unknown, with D1's removal condition, as the specification asks.

## Wording

Wording: Known gaps: "**UNVERIFIED:** the macOS check jobs were still queued when this was written." -> "**UNVERIFIED:** the macOS check jobs had not finished when this was written."
Wording: Test plan: "CI green at `26689cd` (every Linux and Windows job; the macOS check jobs were still queued)" -> "CI green at `26689cd` (every Linux and Windows job; the macOS check jobs had not finished)"
Wording: Test plan: "Evidence: the diff against the base adds this one sentence and changes no other file" -> "Evidence: at `26689cd`, the diff against the base adds this one sentence and changes no other file"
