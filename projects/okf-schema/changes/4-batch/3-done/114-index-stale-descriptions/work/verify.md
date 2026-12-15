# Verify CR-114

Head: 5823bdaf6e4fda59b852dd95be3afbe7a22dce97

Base compared: f9dc3e6 (CR-113 worktree code, read only). Real CLI (`okf_schema.cli`, `okfkb update`) driven by `verifier/scenario.sh` on a disposable bundle; outputs in `verifier/evidence/{base,head}-{index,update}.txt`.

## Claims (all judged at 5823bda unless said)

1. Reported case (spec 1), 5823bda: `description: first` -> `second`; base run3 `concepts/index.md` keeps `- [A](a.md) — my own words`/stale, head run3 shows `- [A](a.md) — second  [note]`, summary `4 updated, 0 created, 2 unchanged, 0 skipped`; run4 `0 updated, 0 created, 6 unchanged, 0 skipped`. Same via `okfkb update` (head run3 `Index: 4 updated`, run4 `Index: 0 updated ... 6 unchanged`). Base run4 of update still shows `1 updated`.
2. Introduction (2), nested parent too: base `sub` stays stale, head `- [sub](./sub/) — Intro two.` (root) and `- [deep](./deep/) — Deep two.` (nested `concepts/index.md`).
3. Hand text in zone replaced (3): head `my hand sub` / `my hand deep` / `my own words` replaced in run3 (evidence head-index.txt "BEFORE rerun" vs "AFTER"); base keeps them. Spellings `tables/`, `./tables/`, `./tables` covered by test `test_index_bundle_replaces_text_edited_in_the_zone` (3 cases), passes.
4. Outside zone (4): the `## Mine` sections (`* [A](./concepts/a.md) - mine outside`, `* [A](a.md) - mine outside`) and the text before the zone are identical before and after run3 at head.
5. Nothing to copy (5): head: concept without description `- [Nod](nod.md)  [note]`; hand/ with no intro `— Auto-generated index for concepts in \`hand\`.`; tests `..._writes_no_description_when_the_concept_has_none`, `..._drops_a_description_removed...`, `..._gives_the_generic_sentence_without_an_introduction` pass.
6. Form (6): head `- [ML](ml.md) — Orders of the day. One row per order.  [note]` (`|` with blank line), `- [Fold](fold.md) — Para one line. Para two line.  [note]` (`>`), run4 unchanged. Base writes `Para one line.` only. Other forms (`[draft]`, link, >120, end-comment line) by `test_index_bundle_writes_the_whole_description_on_one_line`, passes.
7. Schema (7): schema `bare` with neither `x-okf-summary` nor `description`: base `- [sc](./sc/) — ` (empty), head `- [sc](./sc/) — Bare intro.`. Schema-before-intro test passes.
8. CLI (8): tests `test_index_refreshes_a_changed_description` (tests/test_cli_remaining.py), the kb update one (tests/test_kb_cli.py) pass; real runs above exit 0 with the summary line.
9. Installed product (9): acceptance test `test_index_refreshes_a_changed_description_and_then_changes_no_file` is skipped on Windows (4 skipped, "POSIX console scripts"); same flow proved by hand in 1 using the real console entry points. Not run as installed on POSIX: left to CI at main.
10. Shipped examples (10): on copies of both examples at head, `okf-schema index`: `0 updated, 0 created, 5 unchanged` and `0 updated, 0 created, 4 unchanged`.
11/12. Existing tests: `git grep` at HEAD for the seven listed tests, `test_parse_existing_index_subdirectory_keys`, `_is_damaged_summary`, `_subdir_entry_key`, `preserved_descriptions`: no match (removed). Targeted pytest `tests/test_api.py test_cli_remaining test_kb_cli test_public_specs test_acceptance_core -k "index or gap or spec or refresh or update"`: 393 passed, 4 skipped (coverage threshold failure is the subset's, not a test failure).
13. Breaking change: `git log -1 7bd09d3` subject `feat(index)!: refresh every entry's description at each run`, body has `BREAKING CHANGE:` with the 3 steps (concept description; `<dir>/index.md` introduction or `x-okf-summary`; own section outside the zone). `git diff f9dc3e6 HEAD -- pyproject.toml`: 0 lines. CHANGELOG regenerated with the same text.
14. Public spec: diff removes gap 3 + marker `index-old-descriptions` from docs/spec/okf-schema.md (renumbered), `_gap_index_old_descriptions` and its table line from tests/test_public_specs.py, and "the index entries" from docs/spec/okf-kb.md; test_public_specs passes. `git grep "keeps the old|kept exactly as written"` in docs, README, skills, src: none.
15. Gate: log `20261215-215412.log` first line `gate CR-114 branch chantier/batch-02/cr-114-index-refresh-every-entry-s-description- head 5823bdaf6e4fda59b852dd95be3afbe7a22dce97`, last line `result: pass at 5823bdaf6e4fda59b852dd95be3afbe7a22dce97`; `handoff CR-114` shows `[x] long gate passed`, note `before first push at 5823bda: just preflight (gate): pass`.
Scaffold `src/okf_schema/data`: diff vs base is 0 lines (unaffected, as expected). CI: `statusCheckRollup` is `[]` at 5823bda (gh pr view 88); ci.yml runs on PRs to main only.

## PR description as posted (gh pr view 88 --json body)

Renders (headings, lists, details fold). Diff match OK (Deliverables match the diff). Review box `approved at 7bd09d3`: handoff notes `r1 approved at f9dc3e6, committed as 7bd09d3` (OK). Local gates box matches the gate pass (pass at 5823bda; the count `2017 passed, 14 skipped` is not in the gate log tail I read, only "pass"; not independently proven).

FAULT: the posted body differs from `work/pr-body.md`. It says in Known gaps "it runs in CI only" and keeps the box `- [ ] CI green at <sha7>`. No CI runs on this stacked PR (no check listed, `statusCheckRollup: []`), so the CI gap is stated wrongly and the "No CI" line of pr-body.md was never posted. Repost the body from pr-body.md.

Wording: Known gaps: "The installed-product acceptance test is skipped on Windows hosts; it runs in CI only." -> "The installed-product acceptance test is skipped on Windows hosts and CI does not run on this stacked PR; it first runs once the stack reaches `main`."
Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at `f9dc3e6`, after at `5823bda`"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `5823bda`" (once VERIFIED)
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] No CI: no check listed at `5823bda` (CI runs on pull requests to `main` only; this PR is stacked)"
Wording: Internal references: "CR-114, batch-02, stacked on CR-113." stays under Internal references (not a fault).

Wording: 4, in C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/okf-schema/changes/4-batch/2-actives/114-index-stale-descriptions/work/verify.md

The code, docs, tests and commit are proven. NOT VERIFIED only for the posted PR description (false CI gap).

NOT VERIFIED
