# Verify CR-669: VERIFIED

Head: 83f1879986c46ed6b6918626fec2300be39a6e4d
Failed: none
UNVERIFIED: "`just check` at the head" (claim 7): windows 2/2, macos 1/2 and 2/2 pending; owed to CI, not run here
Delta pass of the move f9eda222..83f18799 (restack): claims 4 (card totals), 6, 7 and 8 judged at 83f1879; 1 to 5 otherwise carried
Observations, none failing (claims 2 and 3): sample picture not cropped; the Graph tab is not said to stay; `chantier web` is not on PATH

`<CR>` is the CR folder, `<worktree>` the CR's worktree. The PR's description was not judged.

## 1. Reader test on the sample: pass (3 items of 3)

carried from f9eda22: sample unchanged (sha256 `57e66bc1...`), and the move changes none of the CR's lines on a card.

Notes written from `<CR>/evidence/sample-release-notes.md` alone, before any source: `work/verifier/reader-test.md`. Then compared with the code and `docs/release-notes/2026-12-18-v0.19.0/`. No answer was wrong or missing.

| Item | Answers checked against | Result |
| --- | --- | --- |
| DAG tab | `clients/web/js/views/batch-dag.js`, `batch.js`; `DESIGN.md` "The Batch DAG" and, at v0.18.0, "The Batch graph's layout"; `commands/webui.py`; `docs/chantier-web.md` line 50 ("nothing is dragged"); `nav.batch` = "Batch"; write ops of `board/write_api.py` (none changes waits) | pass |
| Guided demo | `references/topics/demo.md` (both offers, "needs the user at the machine", "never an approval"), `references/demo-driver.md` (detached copy, no code, `demo:` line, else the project's docs) | pass |
| Limit across projects | `core/surface_slots.py` (refused `take`, reservation, "Nothing here stops a running Driver"), `config/chantier.defaults.yml` (`reservation: 3m`, no `slots`), `en-board.js` `config.surface.slots`, `views/config.js` line 140 | pass |

All three features are new since v0.18.0: `git merge-base --is-ancestor` of f712c366, dc989c45 and c45fac9d is "no" for v0.18.0 and "yes" for v0.19.0.

Two limits of the text, not wrong answers:
- DAG: "Previously, the web page drew the waits ... beside one long column". The Graph tab still draws them that way. "A new DAG tab" implies an addition, but the item never says the Graph stays.
- DAG: "Run `chantier web`". The command exists (`commands/webui.py`), and README and `docs/chantier-web.md` use the same words. The README's plugin install puts no `chantier` on PATH (`command -v chantier`: not found), and the item does not say where to type it.

## 2. The eleven self-check questions of `release-template.md`, on the sample

carried from f9eda22: `release-template.md` and the sample are unchanged by the move.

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
| 9 | **no** | `batch-dag.png` is 1120 x 600 (in bounds), full-sentence alt text, right after its paragraph, but it also shows the "PRs to review" column, not only the changed element. Byte-identical to the published image |
| 10 | yes | 0.18.0 to 0.19.0, minor, feature |
| 11 | yes | reader test above |

Question 9 is a flaw of the sample's reused picture, not of a changed file: the specification keeps the crop rule as it is (section 5).

Image look (`batch-dag.png`, opened once at f9eda22; sha256 still `bda10ddd...`, not reopened): made-up shop project; no username, home folder or path.

## 3. `evidence/before-after.md`: pass

carried from f9eda22: the file is unchanged since that pass (dated before it).

`python -I work/verifier/quote.py ...` printed:

```text
published item in before-after (docs folder): True
release isDraft False publishedAt 2026-12-18T13:10:56Z
published item in before-after (GitHub release): True
rewrite equals the sample item: True
```

The quoted item (heading and two sentences) is word for word in `gh release view v0.19.0`.

## 4. Changed files against specification sections 1 to 7: pass

Sections 1 to 6 carried from f9eda22: `git range-diff 19ec4d0..f9eda22 6d6ee44..83f1879` differs only in `test_help_topics.py`; `git diff --stat 19ec4d0 6d6ee44` lists none of `release-template.md`, `release-evidence.md`, `release-notes.md`, `test_release_template_card.py`.

| Section | Result |
| --- | --- |
| 1 feature item | pass: `###` title under `##`, first sentence, how to use, status and limits, picture after, 2 to 4 and 6 to 8 sentences, install line; fix, restore and breaking openings kept, fix release still has no "you can now" |
| 2 contradicting rules | pass: all five table rows applied; the listed rules that stay are still there; the banned-table row holds the owner's sentence and a rewrite |
| 3 Performance | pass: one block, five rows, "Before"/"After" columns, sources sentence, mixed sources said |
| 4 self-check | pass: question 11 verbatim; 7 and 9 reworded |
| 5 topics | pass: alt text a full sentence, picture after its paragraph; "wherever that procedure is silent"; crop and size rules unchanged |
| 6 `docs/release-process.md` | pass: unchanged; its links still name "A highlight", "Writing rules", "Bad news" |
| 7 tests | pass: see claim 5 and the totals below |

Judged at 83f1879: `git grep -n -i -E "one plain phrase|250 words|10 questions|does not describe the before|needs no text" 83f1879 -- skills docs evals scripts config` finds only the refusals in `test_release_template_card.py` (lines 93, 94).

Card totals, judged at 83f1879 (the restack's conflict):

- `git diff 6d6ee44 83f1879 -- .../test_help_topics.py`: `TOPICS_TOTAL` 385_100 to 385_200, `REFERENCES_TOTAL` 727_300 to 729_700, one comment added; the base's CR-668 comment and the earlier ones are kept.
- Blob sizes (`git ls-tree -r -l`): base topics 385055, references 727259; head topics 385157, references 729623. Each new figure is the head's measure rounded up to the next 100 bytes.
- `uv run --no-sync --project <worktree> pytest .../test_help_topics.py -k cards_stay_within_their_totals`: `1 passed, 28 deselected`. Run because the CR changes what this check covers (the one way out of the brief).

Small remark, no claim: the new table row opens "You can now ..." and names "Previously" second, while section "A highlight" says the old behaviour comes first when there was one, "or" the item opens with "You can now".

## 5. The updated test, at the head and on the base's cards: pass

carried from f9eda22: the test and the three cards it reads are unchanged by the move.

- f9eda22: `pytest .../test_release_template_card.py` gives `14 passed` (`work/verifier/evidence/test-head-f9eda22.log`).
- Base 19ec4d0 cards, head's test: `4 failed, 10 passed`: `_check_budgets`, `_check_eleven_questions` (`10 == 11`), `_check_performance_and_reader`, `_check_gone` (`work/verifier/evidence/test-base-19ec4d0.log`). `git diff --stat` shows the new base 6d6ee44 leaves those cards as 19ec4d0 had them.

## 6. Long gate: pass at the head

Judged at 83f1879. `gh pr view 711 --json headRefOid`: 83f1879986c46ed6b6918626fec2300be39a6e4d. `gh pr checks 711`: `just scenario (ubuntu-latest) pass 10m22s` (run 51502700896), the project's long gate. `chantier gate` not run.

No open PR has this branch as its base (`gh pr list`), so CR-669 looks like the top of its stack: the project's rules then owe a local Windows `scenario` run before it is called ready to merge. That run is the Driver's; no pass of it was read here.

## 7. `just check` at the head: UNVERIFIED

Judged at 83f1879, `gh pr checks 711` at 04:13 UTC and again just after:

```text
just check (ubuntu-latest)          pass  15m52s
just check (windows-latest, 1/2)    pass  17m29s
just check (windows-latest, 2/2)    pending
just check (macos-latest, 1/2)      pending
just check (macos-latest, 2/2)      pending
just eval-dry-run (ubuntu-latest)   pass  4m34s
just eval-dry-run (windows-latest)  pass  12m16s
```

Specification Evidence 1 rests on these jobs. No "before first push" note. The conflict resolver's log (`conflict-resolver-check-changed.log`) ends `595 passed`; it is the fast gate, not `just check`.

## 8. The move keeps the CR's change: pass

Judged at 83f1879. `git range-diff 19ec4d0..f9eda22 6d6ee44..83f1879` pairs the one commit (`f9eda222 ! 83f18799`), differing only in the two total figures and their comment in `test_help_topics.py`. `git diff --stat 6d6ee44 83f1879`: the same 5 files, 52 insertions, 16 deletions. `git status --short`: empty.
