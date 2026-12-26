# CR-685 description check: VERIFIED
Result: VERIFIED (posted description of PR 745 alone; 7 wording lines, none failing)
Head: 6dc4df23e3a73bcf089f91338d3664aed6b424ec
open: none

All claims below are judged at `6dc4df23` (`headRefOid`; base `72474399`, in `origin/main`). Posted text: `verifier/desc/body.md`, equal to `work/pr-body.md` but for one trailing blank line; unchanged at the end of the pass.

## Rendering

PASS. `gh api repos/gsemet/chantier/pulls/745` (`body_html`, `verifier/desc/body.html`): headings, lists, the `<details>` fold, six checked boxes, four `<img>`. No empty section, no `STALE` mark. No `issue:` line (`summary.json`: origin verbal), so no Issues References section.

## Images and the look

PASS. `curl` of the four attachment links: 200 `image/png` each; `sha256sum` of each equals its file in `verifier/evidence/{before,after}/config-settings-{pc,phone}.png`. The four were opened: before has no "Environments" section, after has it after "All projects"; sidebar `shop-api` and made-up machine names only, no user name or home folder.

## Differs from the diff

PASS. `git diff --stat 72474399...6dc4df23` against Summary, Deliverables and Changes: nothing claimed is missing; the one unmentioned behaviour is an edge hardening (Wording 6). Human decisions match the specification's table.

## Autonomous decisions and Known gaps

PASS.

- Comments (`uv run ... python -B verifier/desc/writer.py <worktree>`): untouched text byte for byte; changed `b` keeps `# above b`, loses `# in b`; first entry removed, `# head` stays; `environments: []  # none yet` plus a machine drops the comment. Also: a removed `b` drops `# above b`, and removing the only entry drops `# head` with the list (Wording 2, 3).
- Merge (`node verifier/desc/merge.mjs <worktree>`): mark moved X to Y while X was removed elsewhere gives `[Y main, X]`; same field edited by both gives the user's `7`; a blank added row is not sent; an emptied file row is sent as `{}`.
- Invalid list, refusals, edits during a Save, stale edits dropped: `verify.md` C2, C4, C5. The cleared refusal message: `verify.md` C5 "Noted, not failed" (Wording 1).
- Local Windows `scenario`: `gates/20261225-211859.log` (8 units TIMED OUT), `20261225-234843.log` ("stopped ... no pass"), `debugger/diagnosis.md`. Listed as `**UNVERIFIED:**`.

## Impacts and Blast radius

PASS. `CONSTITUTION.md` "`environments`": `take` refuses a full environment; the diff touches no take path (`git diff --stat`), and the journal and file writes start or stop nothing. The `environments` key is already read at the base, so reverted code reads what the page wrote.

## Test plan

- "New or changed tests (they fail on the previous code)": PASS. `python -B verifier/desc/onbase.py <worktree> <scratch>/b` runs the PR's new tests alone on a copy of the base's code with the head's three test files: `27 failed, 7 deselected`. Control on the head's code (`... onbase.py <worktree> <scratch>/h 6dc4df23`): `2 failed, 25 passed` (the two `..._with_environments_described` cases fail in the partial copy; CI passes them at this head). So 25 of the 27 are shown to fail because of the base's code; also `coder/r3.md` (85 lost cases at `26ef49a1`, none with the fix). Scratch copies removed.
- "Local gates: None": `handoff` and `gates/` hold no local pass at `6dc4df2`; the PR's CI is the pre-push gate (`AGENTS.md`).
- "Evidence": `verifier/evidence/before-after.md`, and the hashes above.
- "Review: approved": `log CR-685`: "r3 inspector approved at 26ef49a1...", "r3 approved and committed", move to `6dc4df23`. The `+`/`-` lines of `scratch/inspector-diff-3.patch` (the reviewed tree) and of `git diff 72474399 6dc4df23` have one same sorted sha256 `9b18194b...`.
- "Verified": `verify.md` head block and the `verdict` log line at `6dc4df23`.
- "CI green": `gh pr checks 745`: the six jobs pass (run 51871113968).

## Wording

Wording: Known gaps: "After a stale or refused Save with an edit made meanwhile, the new dry run clears the refusal message; only the Save bar says nothing was written." -> "After a stale or refused Save with an edit made meanwhile, the new dry run clears the Save's messages (the refusal and, with two files, \"The project's changes are saved.\"); only the Save bar shows what is still unsaved."
Wording: Autonomous decisions: "A changed or removed entry loses the comments inside it; a changed entry keeps the comments above it." -> "A changed or removed entry loses the comments inside it; a changed entry keeps the comments above it, a removed one (other than the first) loses those too."
Wording: Autonomous decisions: "A comment above the first entry heads the list and stays when that entry is removed." -> "A comment above the first entry heads the list and stays when that entry is removed and others remain."
Wording: Autonomous decisions: "on the same field, the user's value wins." -> "on the same field, the user's value wins, and a machine the user removed is kept if the other writer changed it."
Wording: Changes: "`config.get` and `config.put` take `environments`" -> "`config.get` gives and `config.put` takes `environments`"
Wording: Changes: "" -> "A save over a configuration file that is not UTF-8 is refused in words."
Wording: Internal references: "(stacked on CR-683)" -> "(follows CR-683, now in main)"
