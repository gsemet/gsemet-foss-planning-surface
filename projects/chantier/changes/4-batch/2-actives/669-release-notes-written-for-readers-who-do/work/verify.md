# Verify CR-669: VERIFIED

Head: f9eda22210109f2840329b7ccdcd8fc58e77ea7a
Failed: none
UNVERIFIED: "`just check` at the head" (claim 7): CI still running, owed to CI, not run here
Observations, none failing (claims 2 and 3): sample picture not cropped; the Graph tab is not said to stay; `chantier web` is not on PATH

All claims judged at f9eda22. `<CR>` is the CR folder, `<worktree>` the CR's worktree. The PR's description was not judged.

## 1. Reader test on the sample: pass (3 items of 3)

Notes written from `<CR>/evidence/sample-release-notes.md` alone, before any source: `work/verifier/reader-test.md`. Then compared with the code at f9eda22 and `docs/release-notes/2026-12-18-v0.19.0/`. No answer was wrong or missing.

| Item | Answers checked against | Result |
| --- | --- | --- |
| DAG tab | `clients/web/js/views/batch-dag.js`, `batch.js`; `DESIGN.md` "The Batch DAG" and, at v0.18.0, "The Batch graph's layout" (one column, arrows in a lane beside it); `commands/webui.py`; `docs/chantier-web.md` line 50 ("nothing is dragged"); `nav.batch` = "Batch"; write ops of `board/write_api.py` (none changes waits) | pass |
| Guided demo | `references/topics/demo.md` (both offers, "needs the user at the machine", "never an approval"), `references/demo-driver.md` (detached copy, no code, `demo:` line, else the project's docs) | pass |
| Limit across projects | `core/surface_slots.py` (refused `take`, reservation by held over own slots, "Nothing here stops a running Driver"), `config/chantier.defaults.yml` (`reservation: 3m`, no `slots`), `en-board.js` `config.surface.slots`, `views/config.js` line 140 (surface group under Limits) | pass |

All three features are new since v0.18.0: `git merge-base --is-ancestor` of f712c366, dc989c45 and c45fac9d is "no" for v0.18.0 and "yes" for v0.19.0.

Two limits of the text, not wrong answers:
- DAG: "Previously, the web page drew the waits ... beside one long column". The Graph tab still draws them that way at the head (`DESIGN.md` "The Batch graph's arrows"). "A new DAG tab" implies an addition, but the item never says the Graph stays.
- DAG: "Run `chantier web`". The command exists (`commands/webui.py`), and README line 93 and `docs/chantier-web.md` use the same words. The README's plugin install puts no `chantier` on PATH (`command -v chantier` on this machine: not found), and the item does not say where to type it.

## 2. The eleven self-check questions of `release-template.md` (f9eda22), on the sample

| # | Answer | Proof |
| --- | --- | --- |
| 1 | yes | subtitle "A feature release: ..." (14 words) |
| 2 | yes | "chantier 0.19.0" |
| 3 | yes | all three items keep the feature tone |
| 4 | yes, none to check | the sample has no fix (left out, said in its first comment) |
| 5 | yes, none to check | no restore |
| 6 | yes | no removal, changed behaviour or known issue in the three items |
| 7 | yes | 4, 7 and 6 sentences (limit 2 to 4, up to 6 to 8 for several parts); 426 visible words (limit 500), `work/verifier/count.py` |
| 8 | yes | no banned construction; batch, Drivers, stack, planning surface, Chief of Staff explained where they first appear |
| 9 | **no** | `batch-dag.png` is 1120 x 600 (in bounds), full-sentence alt text, right after its paragraph, but it also shows the "PRs to review" column, not only the changed element. It is byte-identical to the published image (sha256 `bda10ddd...`) |
| 10 | yes | 0.18.0 to 0.19.0, minor, feature |
| 11 | yes | reader test above |

Question 9 is a flaw of the sample's reused picture, not of a changed file: the specification keeps the crop rule as it is (section 5).

Image look (`batch-dag.png`, opened once): made-up shop project; no username, home folder or path.

## 3. `evidence/before-after.md`: pass

`python -I work/verifier/quote.py ...` printed:

```text
published item in before-after (docs folder): True
release isDraft False publishedAt 2026-12-18T13:10:56Z
published item in before-after (GitHub release): True
rewrite equals the sample item: True
```

The quoted item (heading and two sentences) is word for word in `gh release view v0.19.0`.

## 4. Changed files against specification sections 1 to 7: pass

`git diff 19ec4d0...f9eda22`: 5 files (`release-template.md`, `topics/release-evidence.md`, `topics/release-notes.md`, `test_help_topics.py`, `test_release_template_card.py`).

| Section | Result |
| --- | --- |
| 1 feature item | pass: `###` title under `##`, first sentence, how to use, status and limits, picture after, 2 to 4 and 6 to 8 sentences, install line; fix, restore and breaking openings kept, fix release still has no "you can now" |
| 2 contradicting rules | pass: all five table rows applied; the listed rules that stay are still there; the banned-table row holds the owner's sentence and a rewrite with what a comment is, what was impossible, what to drag |
| 3 Performance | pass: one block, five rows, "Before"/"After" columns, sources sentence, mixed sources said |
| 4 self-check | pass: question 11 verbatim; 7 and 9 reworded |
| 5 topics | pass: alt text a full sentence, picture after its paragraph; "wherever that procedure is silent"; crop and size rules unchanged |
| 6 `docs/release-process.md` | pass: unchanged; its links still name "A highlight", "Writing rules", "Bad news"; its own `##` structure ranks above |
| 7 tests | pass: see claim 5 |

A grep of `skills`, `docs`, `evals`, `scripts`, `config` for "one plain phrase", "250 words", "10 questions", "does not describe the before", "needs no text" finds only the test's own refusals. No eval check added, nothing out of scope touched. `REFERENCES_TOTAL` raised 722 800 to 724 900 in `test_help_topics.py`: not run here (CI's).

Small remark, no claim: the new table row opens "You can now ..." and names "Previously" second, while section "A highlight" says the old behaviour comes first when there was one, "or" the item opens with "You can now".

## 5. The updated test, at the head and on the base's cards: pass

Run here because the CR changes what this check covers (the one way out of the brief). No other test was run.

- f9eda22: `uv run --no-sync --project <worktree> pytest <worktree>/.../test_release_template_card.py` gives `14 passed` (`work/verifier/evidence/test-head-f9eda22.log`).
- Base 19ec4d0 cards, head's test: `4 failed, 10 passed`: `_check_budgets` ("2 to 4 sentences" absent), `_check_eleven_questions` (`10 == 11`), `_check_performance_and_reader` ("At most five rows" absent), `_check_gone` (old sentence present). `work/verifier/evidence/test-base-19ec4d0.log`.

## 6. Long gate: pass at the head

`gh pr checks 711` (head f9eda22210109f2840329b7ccdcd8fc58e77ea7a by `gh pr view`): `just scenario (ubuntu-latest)` pass, the project's long gate. `chantier gate` not run. The local Windows `scenario` run is owed by the top of a stack only; CR-669 was not yet stacked (`chantier log`: "to come"), so the Driver settles it.

## 7. `just check` at the head: UNVERIFIED

Forge check list at f9eda22 when this pass ended: `just eval-dry-run` ubuntu and windows pass; `just check` ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2 pending. No "before first push" note. Specification Evidence 1 rests on these jobs.
