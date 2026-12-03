# Answers

Owner order (2026-12-03): « Ok corrige », after the verdict of eval run 7 (failed). Standing: « Stop les questions »; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: finding 6 of run 7.
- Q2 Refuse at the first try, before anything is recorded, with the missing parts named; no redo path for an accepted hand-back is added.
- Q3 Only what the cards already require of a hand-back is checked; no new requirement.

Destination: running batch batch-33.
Spec critic: yes (a CLI refusal).

Grilled enough: yes.
- Q4 (taken for the owner) The check is presence only: no comparison of the texts with the body or the record; the `next:` line is unchanged; when `ship` could not read the base or the draft state, no draft check.
- Q5 (taken for the owner, from the spec-critic) Only list items under Known gaps count; a gap written as prose is not checked. "Out of scope" says so, since the template asks for one bullet per gap.
- Spec-critic fix to apply: the draft check's "When" is the record's current `pr_draft` (written by `ship` and by `stack --draft` / `--out-of-draft`) with its `pr_base` as read by the last `ship`.
- Fold these answers into the decisions and drop the questions section.
- Fact (Chief of Staff, 2026-12-03, read from the machine's uv cache): eval run 7 ran a cached `uvx` build of `55ae4bba` (built 2026-12-02T15:59Z), not `36f7d4b`; only the cards were read at `36f7d4b`. Where the specification cites run 7 it says so, and every behaviour it relies on is checked in the current code.
- Precision (2026-12-03, checked): that cached build was made at 15:59Z from run 6's head `882959a`, whose CLI source is identical to `55ae4bba` (the same change before its rebase merge on `main`, hence the later commit date).
