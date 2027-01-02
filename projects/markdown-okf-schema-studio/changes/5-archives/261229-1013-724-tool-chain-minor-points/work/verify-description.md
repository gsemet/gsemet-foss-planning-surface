# CR-724 description pass (short, repeat): VERIFIED

Head: d30e79bf7a3873cf93959b4e9802c7f8e1c4f29c

open: none
Judged: D4 (failed before) and the 3 Wording lines applied since. D1-D3 carried from the previous pass at the same head.
Code verdict (verify.md, C1-C13) is not reopened.

## Judged

PR 876 body as posted, read with `gh pr view 876 --json body` at the head above. `diff` against `work/pr-body.md`: one trailing blank line only.
`diff work/scratch/pr-body.checked-1.md work/pr-body.md` shows only the four changes below.

## Claims

D4: PASS at d30e79bf7. The unproved sentence "PlantUML would read no file there." is gone; what stays ("can be refused in rare cases") was proved by the previous pass (`work/scratch/delta-check/impacts.cjs`).

Wording 1 (Known gaps): applied; the JAR run now names 8147b64, the SHA of `work/verifier/evidence/jar-probe.log`'s pass.

Wording 2 (Impacts): applied; "only the existing refusal message can appear" matches the diff judged in D2.

Wording 3 (Autonomous decisions): applied; the new section renders (heading and one bullet, read as source Markdown) and states the `sprite` cover and the refusals by choice already in Deliverables and Impacts.

Head and CI: `gh pr view 876 --json headRefOid,statusCheckRollup` gives d30e79bf7a3873cf93959b4e9802c7f8e1c4f29c, 18 SUCCESS, 10 SKIPPED. Published text names forms only.
