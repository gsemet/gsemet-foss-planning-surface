# CR-582 verification

Head: a1069d74e9818faabe9fac766842adb931e73888

Base `132e222bc9e60b9259810d08ecd1a79f31e6c87d` (merge-base with `origin/main`). PR 583, head on the forge = this SHA. `<wt>` is the CR's worktree, `<ref>` is `skills/chantier/references`. All claims below were judged at a1069d7.

## 1. Byte counts: no touched file grows; the card is at most 1,620 bytes (a1069d7)

Command: `git cat-file -s <sha>:<file>` and `wc -c <file>` (CRLF checkout).

| File | LF base | LF head | CRLF base | CRLF head |
|---|---:|---:|---:|---:|
| `<ref>/retro-critic.md` | 1597 | 1590 | 1620 | 1606 |
| `<ref>/topics/retro-route.md` | 2354 | 2350 | 2362 | 2358 |

The head CRLF figures are my `wc -c` (`disk=1606`, `disk=2358`). The base CRLF figures are base LF bytes plus base line count (23 and 8). `git diff --name-only 132e222b HEAD` lists these two files only, so no other card or topic changed. PASS.

## 2. The shipped text is what the head's code prints (a1069d7)

Scratch git repository under `work/scratch/p`, removed afterwards; the live batch record was not touched.

- `uv run --no-sync --project <wt> chantier brief retro-critic --points <points file>`: exit 0, two-line prompt naming `.../none-retro-critic.md`. Output of the comparison with `<wt>/<ref>/retro-critic.md`: `card contained verbatim: True brief starts with card: True`. The point was numbered `1.` under `=== points`. Card as printed: `verifier/evidence/brief-retro-critic-card-a1069d7.txt` (1590 bytes).
- `uv run --no-sync --project <wt> chantier help retro-route`: exit 0, prints "In a retro or any list of your own, offer only kept points, with no recommendation, ranking or preference of yours." Output: `verifier/evidence/help-retro-route-a1069d7.txt`.
- `uv run --no-sync --project <wt> python -I -c "import chantier; print(chantier.__file__)"`: `<wt>\skills\chantier\scripts\cli\src\chantier\__init__.py`. PASS.

## 3. Specification section 1, point by point (a1069d7)

Command: `git diff 132e222b HEAD -- <ref>/retro-critic.md`, and the printed card.

| Asked | Card at head |
|---|---|
| Default drop; keeping nothing is good | "Default: drop; keeping nothing is a good result." |
| Keep rule | "Keep only a real defect whose fix is worth more than letting an agent lose a round now and then." |
| Sources, not wording | "Check each point against the sources, not its wording" |
| 1: happened as described | "its cited evidence, `events.jsonl`, the CRs' `work/` notes, code and cards at the head" |
| 2: already fixed or reported | "(code, cards, `git log`), covered by another point or reported (the planning folder's open items, `5-archives/batches/`, for a `chantier` point, open issues of the plugin manifest's `repository`)" |
| 3 and 4: recurrence, cost, fix size | "how often can it recur, at what cost each; how big is the fix?" |
| Added text or CLI surface counts | "A fix only adding card text or CLI surface counts that cost against itself." |
| Unreadable evidence | "Unreadable evidence supports no point." |
| "Read only what a question needs" gone | removed by the diff |
| Issue search read-only, no project name, path or code | "An issue search is read-only; its words carry no project name, private path or code." |
| Unchanged: writes nothing; no rewrite, proposal, tag, route or ask; judges evidence | "Write, commit, push and post nothing"; "Never: rewrite or propose a point; judge its tag or route; ask the user anything."; "Judge the evidence, not an author's argument or preference." |
| Unchanged: reply format | the lines from `Reply, one line per point` to `Nothing else.` are context lines of the diff, not changed |
| Goal and boundaries, not a procedure | one paragraph, the numbered "Per point" list is removed |

`agents/retro-critic.md` gives `tools: Bash, PowerShell, Read, Grep, Glob` (Copilot: `execute`, `read`, `search`), so the sources named can be reached; both files are unchanged.

Removed statements, outside the specification's "Unchanged" list: who starts the critic and when, that it takes no slot, round or CR, what its brief holds. The PR names them under Autonomous decisions. PASS.

## 4. Specification section 2, point by point (a1069d7)

Command: `git diff 132e222b HEAD -- <ref>/topics/retro-route.md`, and the printed topic.

- Kept points only, no recommendation, ranking or preference, both routes: "In a retro or any list of your own, offer only kept points, with no recommendation, ranking or preference of yours."; the last bullet still covers "any other list of changes (..., even a single change)". The word "only" removed from that bullet and from the release bullet is covered by that sentence.
- `nothing worth changing`: "say so with the dropped count" (same handling).
- `retro not checked: <cause>`: "say that and offer nothing"; the drafted points stay reachable through "show `4-batch/retro-dropped.md` (dropped or unchecked) if asked, before any `close`" (same handling).
- Dropped line and list on request: same text of the line.
- What goes through the critic: "A change the user asked for, or a CR's own content, does not go through the critic." (same).
- Merge: the card's `merge with <m>` line and `topics/retro-critic-write.md` are unchanged (not in the diff).
- `topics/retro-critic-write.md`, `topics/retro-critic.md`, the Retro bullet and "For you" of `status-layout.md`: read; none contradicts the new sentence. `grep -rn -i recommend <ref>` finds no other rule telling the steering session to recommend retro points. PASS.

## 5. Out of scope, size rules, B22, tests (a1069d7)

- `git diff --stat 132e222b HEAD -- config agents com.github.copilot <ref>/hosts skills/chantier/roles.yaml docs AGENTS.md skills/chantier/scripts evals types hooks`: empty. No file of "Out of scope" is touched; no test figure can have been raised.
- `uv run --locked --group dev pytest -q -p no:cacheprovider .../test_card_homes.py .../test_brief_bytes.py .../test_help_topics.py`: `81 passed in 23.19s`.
- B22 (`docs/protective-rules.md` line 230) quotes three sentences; grep finds each in `retro-critic.md`, `topics/retro-critic-write.md` and `topics/retro-critic.md`. PASS.

## 6. Gates (a1069d7)

- `just check`, run by me in `<wt>` at this head (`git rev-parse HEAD` the same before and after, `git status --porcelain` empty): exit 0, `3829 passed, 39 skipped in 235.71s`, `release-notes: ... ok`.
- `gh pr checks 583`: `just check` ubuntu, macos and windows pass, `just scenario (ubuntu-latest)` pass, `just eval-dry-run (ubuntu-latest)` pass. `gh api .../actions/runs/48129391618 --jq .head_sha`: `a1069d74e9818faabe9fac766842adb931e73888`.
- Long gate: the pass cited is the pipeline's `just scenario` job above. There is no local gate log at this head (`chantier handoff CR-582` shows `[ ] long gate passed`; `chantier log CR-582` records `no long gate passed at a1069d7`). I did not run it: `AGENTS.md` asks the local Windows run only of the top of a stack batch. Whether CR-582 owes it is the Driver's to settle; this verdict does not prove it. PASS for what the specification's "Evidence" asks of the pipeline.

## 7. The PR description (a1069d7)

Command: `gh pr view 583 --json body,headRefOid,files`.

- Matches the diff: two files, as listed under Changes; the Deliverables rows agree with sections 3 and 4; the byte table (1597 to 1590, 2354 to 2350, LF) agrees with section 1.
- Local gates line (`just check` 3829 passed, 39 skipped): reproduced in section 6.
- Review box `approved at a1069d7`: `chantier log CR-582` has "r2 inspector approved at 132e222b" and "r2 approved at 132e222b, committed as a1069d74".
- Summary figures: "14 points of 21" matches a batch record of the planning surface reading `(critic: kept 14, dropped 7)` (found by grep over `projects/*/changes`). "None of the 8 recommended ones" rests on the request's own statement (`intake/request.md`, and the specification's Goal); no record of that review was found, so it is carried as the user's report, not re-proved.
- Impacts ("fewer points ... often none"): the expected effect of the default-drop bar, not measured. No run of the new card against a real list was asked or made.
- Known gaps names the comma ambiguity of "for a `chantier` point"; the card does read that way. No `STALE` or `UNVERIFIED` mark, no image, sections and fold well formed in the source, no role named as doer outside the product terms of this change.
- Unticked boxes (Evidence, Verified, CI green) are the Driver's to update: macOS has since passed.

PASS.

VERIFIED

## 8. Description pass, on the posted description (a1069d7)

Short pass on the description alone, after the Evidence, Verified and CI boxes were ticked and the body posted. Sections 1 to 6 are carried from a1069d7: same head, evidence not rerun. Section 7's last bullet (unticked boxes) is superseded by this section.

- Head: `git rev-parse HEAD` and `gh pr view 583 --json headRefOid` both `a1069d74e9818faabe9fac766842adb931e73888`; `git status --porcelain` empty; base `main`, draft, open.
- Posted body: compared with `work/pr-body.md` (line endings normalised): `posted == pr-body.md: True`; `STALE: False UNVERIFIED: False images: False`.
- Rendering: `gh api repos/gsemet/chantier/pulls/583 -H "Accept: application/vnd.github.html+json" --jq .body_html`: the sections, both tables, the `<details>` fold and six checked task boxes render; no image.
- Diff: `git diff --stat origin/main...HEAD`: `retro-critic.md` and `topics/retro-route.md` only (`2 files changed, 6 insertions(+), 13 deletions(-)`), one commit a1069d74, as under Changes and Deliverables.
- CI box: `gh pr checks 583`: `just check` ubuntu, macos, windows pass; `just scenario` and `just eval-dry-run` (ubuntu) pass. `gh api repos/gsemet/chantier/actions/runs/48129391618`: `a1069d74e9818faabe9fac766842adb931e73888 success`.
- Verified box: `chantier log CR-582`: `driver verdict result=VERIFIED head=a1069d74e9818faabe9fac766842adb931e73888`.
- Review box: same log: `r2 inspector approved at 132e222b`, `r2 approved at 132e222b, committed as a1069d74`.
- Local gates box: section 6 (`3829 passed, 39 skipped`).
- Evidence box: byte counts at both SHAs (section 1); the printed brief and help topic at a1069d7 (section 2, `verifier/evidence/`), as the specification's "Evidence" asks of the head. No printed brief or topic was captured at the base: "before" holds for the byte counts, the base text being the diff's (sections 3 and 4).
- Known gaps, Human decisions (`02-answers.md` points 8 and 9: no model or configuration change, no backlog pass owed), no `issue:` line so no Issues References, the CR's name under Internal references only: consistent.
- Not claimed by the description and not proved here: a local long gate `scenario` run (section 6).

PASS.

VERIFIED
