# Verification of CR-109 at e8c167e

Head: e8c167eb5f8573e70b80a90865b68a5abda0bbe8

All claims judged at e8c167eb5f8573e70b80a90865b68a5abda0bbe8, run in the CR's worktree
(`git rev-parse HEAD` = that SHA; `git status --short` clean). `<head>` below = that SHA.

## Specification evidence

1. Diff is exactly `A chantier.yaml` (e8c167e).
   `git diff --name-status origin/main...e8c167e` -> `A	chantier.yaml`
   `git diff --stat` -> `chantier.yaml | 3 +++`, 1 file changed. merge-base = origin/main = ced5465.
   PASS.
2. Content is the three lines (e8c167e).
   `git show e8c167e:chantier.yaml` ->
   ```
   long_gate:
     commands:
       preflight: just preflight
   ```
   PASS.
3. Blob id and bytes (e8c167e).
   `git rev-parse e8c167e:chantier.yaml` -> 9e242c6a4ba5a697ab678ca081d50394fdb30469
   `git cat-file -s e8c167e:chantier.yaml` -> 53; `od -c` shows two-space indent, `\n` line ends, final `\n`, no BOM, no CR.
   PASS.
4. Declared command exists (e8c167e).
   `just --show preflight` in the worktree prints the recipe (`# Run the full preflight check: ...` then
   `preflight:` with style-check/style, lint, requirements-lint, changelog, typecheck,
   refresh-requirements-guideline, test, refresh-all-examples, requirements-report, docs).
   PASS.
5. Long gate passes at the head (e8c167e).
   Gate log work/gates/20261215-160827.log, first line `gate CR-109 branch chantier/batch-02/cr-109-chore-declare-the-long-gate-in-chantier- head e8c167eb5f8573e70b80a90865b68a5abda0bbe8`,
   last line `result: pass at e8c167eb5f8573e70b80a90865b68a5abda0bbe8`; `$CHANTIER handoff CR-109` shows `[x] long gate passed`
   and the same last gate log; `$CHANTIER log CR-109` shows `driver gate result=pass head=e8c167eb... name=preflight`.
   An earlier log 20261215-160802.log failed on environment only (recorded note: worktree venv missing); the later run passed at the same head.
   Ran on Windows only (cross-platform coverage is CI's).
   PASS. I did not rerun the gate: it has a pass at this head.
6. CI green at the head (e8c167e).
   `gh pr checks 79 --repo gsemet/okf-schema`: preflight 3.10, 3.11, 3.12, 3.13 pass; cross-platform macos-latest and windows-latest pass;
   tag-release skipping (release-only job). `gh pr view 79 --json headRefOid` = e8c167eb5f8573e70b80a90865b68a5abda0bbe8 (head not moved).
   PASS.
7-8. Post-merge: out of scope.

## Specification other points
- "Untracked copy in main checkout, not moved": `git -C <main checkout> status --porcelain chantier.yaml` -> `?? chantier.yaml`; `git ls-files chantier.yaml` empty; `git check-ignore` prints nothing. Content is the same 53 bytes. Untouched by this run.
- No `.agents/changes/` path in the head's tree (`git ls-tree -r e8c167e --name-only | grep -c agents/changes` -> 0), no archive.

## PR description (read from the forge, draft, head e8c167e)
- Renders: sections, a fenced yaml block, a list; no images.
- Claims checked against the head:
  - Three-line file shown = check 2. "only path in the diff" = check 1. "53-byte" = check 3.
  - "no code reads it": `grep -rn chantier.yaml` over the worktree (excluding .git, .venv) printed no match in any tracked or untracked source (the new file itself aside); nothing in okf-schema, okfkb or okfreq reads it.
  - "in neither the wheel nor the sdist include lists": pyproject.toml has sdist `include = ["src/okf_schema", "skills"]`, wheel `include = ["src/okf_schema"]` plus force-include of `skills`; no chantier.yaml.
  - "`just preflight` is the existing recipe AGENTS.md already requires": check 4 and AGENTS.md ("Before You Commit").
  - "the untracked copy in the main checkout": shown above.
  - Decision (maintainer deletes the copy, no one else) and the refusal text match specification Q2/Q3.
  - "A plain git revert restores the previous state": one added file, true.
- No issue ticket is required (no `issue:` line in the specification or answers).
- No `UNVERIFIED` claim, no `STALE` mark, no failed claim accepted, Review box is unchecked so no approval is claimed.
- Review proof recorded (`$CHANTIER log CR-109`: `r1 inspector approved at ced5465 (uncommitted)`, then `correction: ... committed as e8c167e`), long gate and CI proofs recorded: boxes below remain unchecked with `<sha7>` placeholders left (wording only).

Wording: Checklist: "- [ ] I have run `just preflight` and all checks pass" -> "- [x] I have run `just preflight` and all checks pass" (long gate pass at e8c167e)
Wording: Checklist: "- [ ] My changes generate no new warnings" -> "- [x] My changes generate no new warnings" (gate pass at e8c167e; CI green)
Wording: Checklist: "- [ ] Review: approved at `<sha7>`" -> "- [x] Review: approved at `e8c167e`" (inspector approved, committed as e8c167e)
Wording: Checklist: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `e8c167e`" (gh pr checks 79 at e8c167e)
Wording: Checklist: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `e8c167e`" (after this verdict)
Wording: Checklist: "- [ ] I have added tests ... (No behaviour change: no test)" -> "- [x] I have added tests ... (No behaviour change: no test)"
Wording: Checklist: "- [ ] I have updated the documentation accordingly (No documentation affected)" -> "- [x] ..." or leave unchecked with the stated "not applicable"

Other: `work/pr-body.md` equals the forge body except a trailing newline.

VERIFIED

## PR description re-read as posted (head e8c167e, body now updated)
Claims match diff (1 file, 53 bytes, three lines), checks 1-6, Review note in log. Box "Verified at e8c167e" checked pending this verdict.
Wording: Checklist: "- [ ] My changes generate no new warnings" -> "- [x] My changes generate no new warnings" (gate pass and CI green at e8c167e)
Description verdict: VERIFIED
