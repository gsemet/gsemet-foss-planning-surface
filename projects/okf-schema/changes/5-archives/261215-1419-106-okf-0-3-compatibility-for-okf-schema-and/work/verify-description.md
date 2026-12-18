Head: 69ac145d6d6826f996516c8cdefe63d8c60a01b3

# CR-106 description pass 2 (PR 78 body as posted)

Judged at `69ac145` (`gh pr view 78 --repo gsemet/okf-schema --json body,headRefOid`, `headRefOid` = `69ac145d6d6826f996516c8cdefe63d8c60a01b3`, worktree `git rev-parse HEAD` the same). Body read from the forge. Proofs are C1 to C14 of `work/verify.md`, judged at the same SHA.

## The three earlier failures

- UNVERIFIED line: gone from Known gaps (the section holds only left-out work, inbox leftovers and the `tiers/` annex rule).
- "four were behind": the body now says "only `Base` was behind at the base; this change rewrote four more shipped schemas, so the examples follow". Matches C15 of verify.md (Base alone differed at 867ad5b; five shipped schemas rewritten, ten equal at the head).
- SHA placeholders: the checklist, local gates, evidence, review, verified and CI lines name `69ac145`; Review reads "approved on the working tree over `867ad5b`, committed as `69ac145`", which is the Driver note ("r3 approved at 867ad5b, committed as 69ac145"; brief notes).

## Claims against the proof

- Description, scaffold version `0.3`: C1. W19, nested lists, nested `log.md`, `validate-md` shared rules: C2, C4. E8, W20 to W22, W13 at 0.3 only: C3, C4. Unknown version one W24, never an error: C3.
- Annex: `okfkb validate` prints W19, exit 0: C2.
- Self-contained bundle, exit 2, `_schema/` included, dot names left out: C5, C4.
- Path resolver (`/` paths, fragment, W13 only in 0.3): C3, C4. Trust tier current `verified` only, date alone, `stale: malformed` / `[STALE?]` / `stale_malformed` (field present in `api.py:493-513`, asserted in `tests/test_okf03_rules.py:821`): C6.
- Supersession, W23, `okfreq supersede OLD NEW...`, report `format_version` 3: C7, C9. `lint` and `okfkb update` print every error and warning: C7. Formatter keeps untouched keys, nested lists, line endings: C8.
- Docs, skills (`okf-v0.3.md`, `migrate-to-okf-0.3.md`), schemas, examples, requirements, tests in the diff: C13, C14.
- Breaking change box, Impacts (exit 2 for `validate`, `lint`, okfkb; `okfreq validate`/`lint` exit 2 for a link out of `tiers/`; old schema error naming the file): C5, C10, C9. Autonomous decision `BundleBoundaryError(FileNotFoundError)` and CRLF-keeping writer: C14, C8.
- Known gaps match the specification's out-of-scope lines (Attested Computation, W7 block lists, W13 on a scope descriptor, `vs-spec-page-gaps`); the annex under `tiers/` stays an error: C10.
- "New or changed tests (they fail on the previous code)": new in this pass. `tests/test_okf03_rules.py` of the head run with the base `src/` of `867ad5b` (`git archive 867ad5b src`, `PYTHONPATH`): collection fails, `ImportError: cannot import name 'bundle_version' from 'okf_schema.validator'`. `tests/test_validator.py` and `tests/test_skill_resources.py` of the head against that base `src/`: `30 failed, 103 passed`. Extracted base source removed afterwards; worktree clean.
- Local gates `just preflight` pass: gate log `work/gates/20261215-141101.log`, first line head `69ac145d...`, last line `result: pass at 69ac145d6d6826f996516c8cdefe63d8c60a01b3`. `okfreq validate`/`lint`/`trace` on the repository's own requirements pass at the head: C11. Installed-package scenario and before/after logs at `69ac145`: `work/verifier/evidence/before-after.md`. CI at `69ac145`: brief note "preflight 3.10-3.13, cross-platform windows/macos pass; tag-release skipped (release job)" (forge check list cited, not run).
- Verified box: ticked for this pass, consistent with a VERIFIED verdict at `69ac145`.
- Review box: Driver note exists at its SHA ("committed as 69ac145"); the body says approved over `867ad5b`, not approved at `69ac145`.
- Renders: headings, task lists and `<details>` closed; no image, so no look. Internal references only in the Internal references section. No `STALE`, no `UNVERIFIED`, no `issue:` line (the CR carries no ticket).

## Wording

Wording: Known gaps: "Remaining from the linked inbox items: whether W7 ..." -> "Left open on purpose: whether W7 ..." ("linked inbox items" is an internal term with no link in the PR)

VERIFIED
