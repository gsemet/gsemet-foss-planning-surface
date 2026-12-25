# Description check CR-688 (PR 738), as posted

VERIFIED: the posted body renders, matches the diff and its claims have proof. Three wording faults below.
Head: 05ae198c8d959eac50808cb3033bff2233a0d511
open: none for the description (C12, CI, stays pending; its box is unchecked)

All checks judged at 05ae198, base a9d5782. `<wt>` the CR's worktree.

## Checks

- Head: `gh pr view 738 --json headRefOid` and `git -C <wt> rev-parse HEAD` both give 05ae198c.
- Body: `gh pr view 738 --json body` equals `work/pr-body.md` and the kept copy (`diff`: same).
- Renders: `gh api repos/gsemet/chantier/pulls/738 -H "Accept: application/vnd.github.html+json"`: 11 h2 in the template's order, 2 tables, 1 fold, 6 checkboxes, 0 images. No `STALE`, no username, no home folder. No `issue:` line, so no Issues References section.
- Diff: `git diff a9d5782..05ae198` (26 files) against Summary, Deliverables and Changes: nothing claimed is missing, nothing delivered is unmentioned.
- Sizes: the table and "1214 or 1215" equal `verify.md` C2. "about 2.3 KB": C1's 1113 bytes plus 1215.
- "shipped since v0.19.0": `git ls-tree v0.19.0 skills/chantier/scripts/chantier.py` gives blob 340fbd57.
- `sync-checkout.md` line table: the line numbers match `grep -n` of the page at a9d5782 and 05ae198.
- "`--print` ... writes nothing": `launcher.py` `main` at 05ae198 only prints `launch_form` on that flag.
- Launcher order, commands, "Most sessions wrote `--project` before the flag" (11 of 12): `verify.md`, rounds 4 and C11.
- "New or changed tests (they fail on the previous code)": no record existed, so I ran the head's changed tests over the base's code: 13 failed, 105 passed, `test_launcher.py` does not collect (`verifier/evidence/tests-on-base.txt`). The one test file with no failure only raises size budgets.
- Local gates "None": AGENTS.md, the PR's CI is the pre-push gate.
- Evidence box: before at d4fbaed, `verifier/evidence/c11-r3b-cos-s1.txt` (`Exit code 2 ... the following arguments are required: <command>`); after, `launcher-r4.txt`.
- Review box: `$CHANTIER log CR-688`: inspector approved at 677a1b7, committed c03638a, moves to 519c84b and 05ae198 with range-diff equal.
- Verified box: verdict VERIFIED at 05ae198 in the same log.
- CI box unchecked: `gh pr checks 738`: `just eval-dry-run (ubuntu-latest)` pass, the five others pending.
- Decisions: the two Human decisions equal `02-answers.md` ("Owner's answer") and order O-93; the Chief of Staff's default on who syncs is listed as autonomous. Known gaps holds the one `**UNVERIFIED:**` claim.

## Wording

Wording: Known gaps: "The two `uv sync` allow rules stay, although no skill makes an agent type that command any more." -> "The two `uv sync` allow rules stay. No skill makes an agent type either command any more; the `--check` one is still typed before an eval's launch and audit, the other covers a sync typed by hand."
Wording: Changes: "`CONSTITUTION.md`, `CONTRIBUTING.md`, `docs/protective-rules.md` (quotes only)." -> "`CONSTITUTION.md` and `CONTRIBUTING.md`; `docs/protective-rules.md` (quotes only)."
Wording: Deliverables: "the steering session runs `--sync` once before it" -> "the steering session (the one that runs a batch) runs `--sync` once before it"
