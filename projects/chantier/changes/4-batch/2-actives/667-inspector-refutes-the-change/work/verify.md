# CR-667 verification, round 1

Result: VERIFIED
Head: 26689cd46e45ae71ea8447f5e0423c8dfb779d4e
Claims 1 to 3 (diff, brief, size ceilings) and the posted PR description: proved.
CI and the long gate: not judged (not this pass's, by the Driver's note).
Wording: 2, at the end of this file.
open: none

## Claim 1: the diff against the base adds the one sentence to inspector.md and no other file

Judged at 26689cd. Base `chantier/batch-37/cr-661-select-the-byte-tests-on-a-card-edit-and` = 19ec4d0d4c14f5e401eebcbe253d15a7e3a8ef41 (local, `git ls-remote origin` and merge-base agree); the remote CR branch is 26689cd.

`git diff --stat <base>...HEAD`:

```text
 skills/chantier/references/inspector.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

The diff's one changed line is the first paragraph: the old text is kept and this is appended after "your reply is the output.", word for word as the specification gives it:

> Your job is to refute the change, not to confirm it: look for what is wrong, and `APPROVE` when you have looked and found nothing `blocking`.

So the "Unchanged" points (what is `blocking`, evidence, repeat pass, JSON reply) have no edit. The worktree was clean (`git status --porcelain` empty).

## Claim 2: the brief written by `chantier brief inspector` at the head holds the sentence

Judged at 26689cd. Real flow in a throwaway repository under `work/scratch` (local bare `origin`), with `uv run --no-sync --project <worktree> chantier` (imports the worktree's `chantier` package): `file Probe`, `open <folder> --default-branch main`, `brief inspector CR-101 --batch 1`, each exit 0. Read from the brief file written (`.git/chantier/briefs/p/batch-01/CR-101-inspector.md` of the throwaway):

```text
occurrences of the sentence: 1
brief starts with the head's card: True
```

The card part of that brief is kept in `verifier/evidence/brief-inspector-card.txt`. The throwaway was removed; no board or watcher was started, and no live brief was written.

The named test, run alone (the way out in my card: the CR changes what this check reads, the Inspector's card; no suite, no fast gate):

```text
pytest "skills/chantier/scripts/cli/tests/test_brief_bytes.py::test_each_roles_brief_starts_with_its_card_and_stays_within_its_figure[inspector]" -v -s -p no:cacheprovider -n0
brief-bytes role=inspector bytes=5418
PASSED
1 passed in 8.98s
```

## Claim 3: the size ceilings hold with no figure raised

Judged at 26689cd.

- Inspector's brief: 5,418 bytes (the test's line above), ceiling `"inspector": 5_700` in `test_brief_bytes.py`.
- `references/` in total: 722,671 bytes, ceiling `REFERENCES_TOTAL = 722_800` in `test_help_topics.py`. Measured twice: `git ls-tree -r -l 26689cd -- skills/chantier/references` summed, and the working tree with CRLF counted as LF.
- At the base 19ec4d0: 722,529 bytes, so the CR adds 142; `inspector.md` goes from 2,841 to 2,983.
- Both figures read the same at base and head, and claim 1 shows no test file changed: none is raised.

## The forge's check list at the head (cited, not judged)

`gh pr checks 709` with head 26689cd46e45ae71ea8447f5e0423c8dfb779d4e, last read in this pass:

- pass: `just scenario (ubuntu-latest)`, `just eval-dry-run (ubuntu-latest)`, `just eval-dry-run (windows-latest)`.
- pending: every `just check` job (ubuntu, macOS 1/2 and 2/2, windows 1/2 and 2/2).

The specification's evidence 4 (those gates, and the Windows long gate where `AGENTS.md` asks for it) is the Driver's.

## PR description, as posted on https://github.com/gsemet/chantier/pull/709

Judged at 26689cd (draft, open). The posted body equals `work/pr-body.md` but for a final newline (`diff`).

- Deliverables and Changes match the diff (claim 1) and the brief (claim 2); "within the existing size ceilings" matches claim 3.
- The four decisions are in the CR's records: D1 in the specification and `02-answers.md`, Q1 and Q2 "as proposed" in `02-answers.md`.
- It says the effect on rounds and cost is not known yet and gives D1's removal condition, as the specification asks.
- Test plan: the checked "no new test" box matches a diff of one Markdown file; the Review box is backed by the log's "r1 inspector approved at 19ec4d0" and "r1 approved at 19ec4d0, committed as 26689cd". "CI green" is unchecked, with checks pending.
- No image, no `issue:` line, no `STALE` mark, no `UNVERIFIED` claim to report.

Wording: Test plan: "- [ ] Evidence: the diff against the base adds this one sentence and changes no other file" -> "- [x] Evidence: the diff against the base adds this one sentence and changes no other file"
Wording: Internal references: "D1 is the Chief of Staff's default on the owner's order of 2026-12-23." -> "The defaults under Autonomous decisions were taken on the owner's order of 2026-12-23."
