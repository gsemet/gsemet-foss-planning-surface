# CR-126 verification, description pass on PR #103

Result: VERIFIED (posted description; 4 wording lines, none changes the verdict)
Head: de93a04a0551191caa001067c5f4bd84eb8bf3bb
open: none

## Judged (all at de93a04)

- Posted text: `gh pr view 103 --json body,title,headRefOid,baseRefName,isDraft,state`: open, draft, head `de93a04a...`, base `chantier/batch-03/cr-124-...`. The body, carriage returns removed, against `work/pr-body.md`: `diff` shows only one trailing empty line.
- Rendering (from the markdown source): headings, bullets and task lists well formed; no fold, no image, no `STALE` mark. No image, so no look. No path or user name in the body.
- Diff read: `git diff chantier/batch-03/cr-124-...HEAD` (`--name-status`: 17 files, all `M`).

## Claims of the body against proof

- Intro and the three sections "between Granularity and Identities", "nothing removed", "only pointers": guideline diff is 62 added lines, the three headings in that order, three pointer sentences outside them (verify.md C1, C4).
- Guidance only, no validation change, existing requirements valid: the `core.py` hunk changes a `description` string only; verify.md C6 (`okfreq validate` identical).
- Two corrected texts: `core.py` and `skills/okfreq-setup/SKILL.md` hunks; C5, C8.
- Titles in README, how-to, tutorial, `okfreq` skill, help of `okfreq new`, and the quoted example: their hunks; C11. `grep -rnE 'okfreq new (strs|swrs) +"' README.md skills docs/source`: the only other hits are two shortened lines of `reference/okfreq-cli.md` (lines 310, 313), which are not among the places the bullet names.
- S5 and its test: hunk of `SwRS-OKFSCHEMA-OKFREQ-002.md`; C2, C9.
- `okfreq init --force`, no path as written: run in `work/scratch/desc` with the head (`uv run --project <worktree> --directory <scratch>`), after `okfreq init requirements` and an overwritten guideline: `Guideline replaced`, exit 0, added `[]`, removed `[]`, changed only `requirements/guidelines/requirements.guidelines.md`. Also C6.
- Surfaces left alone: `--name-status` has no added file, no workflow, recipe or dependency file, no `project.guidelines.md`, release note or changelog. `grep` of `skills/*/SKILL.md`: `okfreq` and `okfreq-gardening` send the agent to the installed guideline (see the wording line for the other families).
- "Stacked on #100": `gh pr view 100`: open, head `chantier/batch-03/cr-124-...`.
- Type "Documentation update": matches the title's `docs` type.
- `just preflight` box: `work/gates/20261226-210058.log`, first line `gate CR-126 ... head de93a04a0551191caa001067c5f4bd84eb8bf3bb`, `result: pass at de93a04...`, `Python 3.12.10`, `platform win32`.
- Tests box: C2. Documentation box: the three documentation hunks above and C11. "No new warnings" is unchecked.
- "Review approved at de93a04": `log CR-126`, 2026-12-26T20:00:52Z `move 8b422fb..de93a04 (conflict) inspector approved at de93a04`.
- "Behaviour verified ... `init` in an empty folder, `init --force` over 0.21.0": C5, C6.
- No CI: `gh pr checks 103`: `no checks reported`; `.github/workflows/ci.yml`: `pull_request: branches: [main]`.
- Not exercised on Windows: gate log 16 `SKIPPED` acceptance tests; `tests/test_skill_resources.py:154` returns early on `win32` (the log shows it `PASSED`, `evidence/evidence.md` lines 79-80); log line 5297 for the diagram.
- Gaps and decisions: verify.md has `open: none`, no accepted failed claim; no `issue:` line in the facts. No decision in the body beyond the specification's.
- Project rules: the maintenance guideline's "Completion evidence" items (behaviour, requirement, human entrypoints, skill resources, example command, validation results) are all in the body; the release guideline covers version pull requests only.

## Wording

The documentation pages and regenerated copies not named are supporting files of the changes the body does claim (the "documentation" box covers the pages), so they are wording, not a missing delivery.

Wording: Description: "" -> "- The how-to's summary of the baseline guideline, the `title` row of the frontmatter reference and the feature coverage map follow; the repository's and the example's copies of the guideline and the example's schema are regenerated."
Wording: Description: "the other skills (they send the agent to the installed guideline and copy none of its text)" -> "the other `okfreq` skills (they send the agent to the installed guideline and copy none of its text); the other skill families (they do not deal with requirements)"
Wording: Description: "run `okfreq init --force`: it replaces the guideline" -> "run `okfreq init --force` (add the bundle's folder if it is not `requirements/`, `.agents/requirements/` or `.github/requirements/`): it replaces the guideline"
Wording: title: "docs(okfreq): teach how to write a requirement, a scope and a standard" -> "docs(okfreq): teach the form of a requirement, scopes and the use of standards"
