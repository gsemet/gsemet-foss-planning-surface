# CR-734 description check: VERIFIED

Head: 9f0ce51bfe4d69cdacf5ca2bf4d565b2027680a6

- open: none (six wording notes below, none changes the verdict)
- Judged: the body posted on PR 922. It equals `pr-body.md` and `scratch/pr-body.checked-1.md` but for the final newline.

## Checks, all at 9f0ce51

- Head and posted text: `gh pr view 922 --json headRefOid,body`: head 9f0ce51, not moved. `diff` of the body against `pr-body.md`: no difference.
- Renders: `gh api .../pulls/922` (`body_html`): nine `h2` sections, one Mermaid block, one table with six `img`, six task boxes. `curl` of the six raw URLs at 6a19136: `200 image/png` each. No fold, no empty section.
- Images and look: `git ls-tree 6a19136` blobs equal `git hash-object --no-filters` of the six same-named files in `verifier/evidence/`. Unchanged images: look carried from 23e14bb (`before-after.md`, `verify.md` "Looks": no username, no home folder).
- Diff: `git diff --stat 403fc525b 9f0ce51bf` (55 files) and the diffs of `src/`, docs, skills, `CHANGELOG.md`, `justfile`, `package.json`, `requirements/tiers/log.md` and the changed tests. Each claimed product change and each of the three fixes is there; no product behaviour change is left out.
- Proofs of the boxes: local `just check` at 40d536d (`log CR-734`: `before push at 40d536d47: just check: pass`); review (`log`: `move 40d536d..9f0ce51 (rebase with conflicts) inspector approved at 9f0ce51`); CI (`gh pr checks 922`: every run job passes, `visual` 11m24s); tests failing on the previous code (`coder/r1.md` "On the previous `src/`", `coder/r2.md` for `refresh()`); requirements (`coder/r1.md`, `verify.md` C19).
- Known gaps: run 52994796051 `gh run view --json headSha,conclusion`: 9f0ce51, `failure`; `verify.md` C13 and C20 are both stated. No `UNVERIFIED` claim; `before-after.md` names no pair as not captured but the JAR, which is stated.
- Decisions and ticket: the two requirement corrections match `log.md`; `01-intent.md` has no `issue:` line. Review box: the Driver's note above is at this SHA.

## Wording

Wording: Deliverables: "What an included file or a macro brings is not pickable." -> "What an included file or a macro brings is not pickable with the built-in engine (with your own JAR, a box from an included file may be, and the comment lands on the box of that name)."
Wording: Changes: "the two \"offers nothing\" lists of the PlantUML pick and session tests" -> "the \"offers nothing\" list of the PlantUML pick test, the stored-thread reading test of the core (a thread on a `.puml` file is now looked for in the render)"
Wording: Changes: "" -> "- The user pages for PlantUML and review comments, the CFM 0.2 draft, the two agent skills and the glossary describe comments on the elements of a `.puml` diagram."
Wording: Impacts: "The pictures were taken before the\nbranch was rebased; they still show what this change does." -> "Before is the base at 1afa4b3, after is 23e14bb, both from before the branch was rebased; they still show what this change does."
Wording: Test plan: "Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "Changelog: two user-facing lines under `## Unreleased` in `CHANGELOG.md`"
Wording: Known gaps: "Only `acceptance (lifecycle-sync)` failed (run 52994796051)" -> "Only `acceptance (lifecycle-sync)` failed, and the `report` and `checks` jobs that follow it (run 52994796051)"
