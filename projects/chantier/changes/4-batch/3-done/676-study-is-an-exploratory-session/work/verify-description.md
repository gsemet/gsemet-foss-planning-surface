# CR-676, description pass: VERIFIED

Head: 2fcf020a25e9f4679c069756d85a6927d4fe9927
Posted: https://github.com/gsemet/chantier/pull/724, same text as `work/pr-body.md` (line endings aside)
failed: none
open: C9 UNVERIFIED (declared in Known gaps)

## The size sentence (failed at the last pass): now holds

Judged at 2fcf020a against 98be76df.

As posted: "The files under `skills/chantier/references/` (role cards, topics, host and forge rows) go from 730,899 bytes to 730,216 bytes in total; the role cards alone go from 85,931 to 87,338 bytes."

Measured again: `git ls-tree -r -l <sha> skills/chantier/references`, all files summed, and the files named by `card:` in `skills/chantier/roles.yaml` at the same SHA.

```text
98be76df all 730899 files 250 cards 22 85931
2fcf020a all 730216 files 249 cards 22 87338
```

## The rest

- The two Wording lines of the last pass are in the posted text as given: `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md` shows those two lines and the size sentence, nothing else. Judged at 2fcf020a.
- The test count they state: `verifier/evidence/study-tests-on-base.txt` ends `19 failed, 7 passed` (carried from 2fcf020: same head, evidence file of the full pass).
- `gh pr view 724`: `headRefOid` 2fcf020a, so the head has not moved past a proof. The posted body equals `work/pr-body.md`.
- Everything else in the text: carried from 2fcf020: unchanged since the last description pass at the same head.
