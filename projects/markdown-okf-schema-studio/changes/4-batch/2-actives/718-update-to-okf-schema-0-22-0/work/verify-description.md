# CR-718 description pass: NOT VERIFIED

Head: 4063424a662903a9947dccab51dbe10d46ef791c

Failed: D1, a decision is dropped: the posted body has no "Autonomous decisions" section.
Everything else checked in the posted body holds (D2 to D5). One wording line at the end.
Posted body of PR 856 read from the forge; identical to `work/pr-body.md` (copy checked: `work/scratch/pr-body.checked-1.md`).

## Claims

All judged at 4063424a662903a9947dccab51dbe10d46ef791c.

D1: FAILED. A decision taken without the user is missing.

- `02-answers.md`, item 2: "Packaged requirements guideline and okfreq skills (Chief of Staff, 2026-12-27): left out ... a separate change after the release." Specification, section 6, question 1, the same.
- `gh pr view 856 --json body`: no "Autonomous decisions" heading, and no mention of the guideline or the skills anywhere.
- Project rule, `.agents/guidelines/pull-request.guidelines.md`: "A decision an agent took without the user is listed in the PR body under "Autonomous decisions"." Also required by `change-requests-lifecycle.guidelines.md`, "Verify".
- The gap is real: `git grep superseded_by` in the worktree still finds the list form in `requirements/guidelines/requirements.guidelines.md:100` and `.agents/skills/okfreq/references/operations.md:252`.

Text to add, after "Blast radius" (or where the body's author prefers):

    ## Autonomous decisions

    - The repository's copies of the okfreq requirements guideline and agent skills are not refreshed here, although they are older than 0.21.0. That is left to a separate change after the release: the new guideline has writing rules to compare with the project's own, and one skill holds a local section to keep.

D2: proven. Renders.

- `gh api repos/gsemet/markdown-okf-schema-studio/pulls/856` (full media type, `body_html`): headings, the table, lists, the nested list under the second box and six checked boxes render. No image, no fold, so no image look.

D3: proven. Matches the diff at the head.

- `git diff origin/main...HEAD` (8 files): version `>=0.22.0` in `pyproject.toml` and `uv.lock` only for okf-schema, four marker comments, two `tested_in_files` lists, the log entry, `CONTRIBUTING.md` "0.22". No delivered change is left out.
- "nothing in `src/` or in the shipped writing skill calls it": `git grep` of `okf-schema`, `okfreq`, `okfkb` over `src` and `skills` finds two code comments in `okfFrontmatter.ts`, a DOM attribute name, and the writing skill's lines telling a user how to install the tool. No call.

D4: proven. Stated facts and checked boxes.

- Versions, "no other package moves", W006 2 to 0, markers, "no test code, statement or scenario changes": `verify.md` C1, C2, C3 and Scope. Source markers: `plantUmlRenderer.ts:106`, `firstClearance.ts:53`.
- `just check` at 4063424: `work/just-check.log` and the Driver's note. `requirements-chunks` and `ci-viewer-graph` 60/60 before the commit: `work/ci-viewer-graph.log` (07:15 UTC, `tests 60`, `pass 60`), `evidence/c1-c4.md`; the patch reviewed at 07:19 UTC (`work/scratch/inspector-diff-1.patch`) has the same added and removed lines as the commit (07:35 UTC).
- Review box: `chantier log CR-718`: "r1 inspector approved at 1b846272", "r1 approved at 1b84627, committed as 4063424".
- CI box: `gh pr checks 856`, run 52254510700: 18 pass, 10 skipping, 0 fail; `headRefOid` still 4063424a.
- "`okfreq validate` looks slower": measured in this pass, since only the Coder's note recorded it. `uvx --from okf-schema==<v> okfreq validate requirements --check-links --project-root .`, three alternated runs each, all exit 0 with `753 requirements, 0 errors, 44 warnings`: 0.21.0 41.9, 25.3, 19.6 s; 0.22.0 71.0, 63.7, 34.6 s (`work/scratch/verifier-timing.log`). The direction holds; the body's exact ranges are those of the Coder's two runs, not reproduced.

D5: proven. No other gap or ticket.

- `verify.md`: `open: none`, no `UNVERIFIED` claim; no `STALE` mark in the body; no `issue:` line in the intent; no image, so no before and after pair. No username or home folder in the body text.

## Wording

Wording: Impacts: "(46 to 71 s against 18 to 31 s, two noisy runs each)" -> "(35 to 71 s against 20 to 42 s, three noisy runs each)"
