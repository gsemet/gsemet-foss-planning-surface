# CR-729 description check, second pass: VERIFIED

Result: VERIFIED (the failed item D3 is fixed)
Head: b00798bbcc1d360d19fa00fcc4bf08da188d85ff
open: none
2 wording items below; they do not change the verdict.

## Claims

All judged at `b00798bbcc1d360d19fa00fcc4bf08da188d85ff`, on the posted body of PR 877.

D3: PASS, "Known gaps", third bullet: "The VS Code window suites (integration, acceptance, performance, stress) were not
run: neither locally nor by CI on this pull request. CI runs them on every push to `main`."
- By CI: `gh pr checks 877` gives `integration`, `acceptance`, `perf`, `stress` all `skipping`. `gh run list --branch
  <branch>` gives one run, `52426460638`, event `pull_request`, head b00798bb: no dispatch with `heavy=true`.
- Locally: `work/coder/r1.md:53` and `r2.md:45` say "Not run: ... VS Code window suites"; the worktree has no
  `.vscode-test`, and `out/reports` holds only check, clip-kit, contract, security, shipped and unit reports.
- On push to `main`: `ci.yml` line 665 runs `release-check` on every such push; the four jobs run when it succeeds
  (line 696 for `integration`, same condition at 751, 834, 967).

D1: PASS, renders. `gh api .../pulls/877` as `application/vnd.github.html+json`: all headings, the table, the mermaid
block, the lists and the 6 checked boxes.

D2: PASS, the change since the first check is 5 lines: the bullet above and the four wording lines
(`git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`). No claim of the diff is added or removed.
`diff -B` of the posted body against `work/pr-body.md`: no difference; `pr-body.md` equals `pr-body.checked-2.md`.

D4 to D6: PASS, carried from b00798b (same head, unchanged text). The added "CI green at b00798b (the real VS Code jobs
are skipped on pull requests)" agrees with `gh pr checks 877`: every run check passes, the window jobs skip.

`git rev-parse HEAD` in the worktree: `b00798bbcc1d360d19fa00fcc4bf08da188d85ff`, also the PR's `headRefOid`.

## Wording

Both lines come from the replacements proposed in the first pass.

Wording: Summary: "the first edit after a pause was slow, with no `comments.authorName`, every render started Git to read your name," -> "the first edit after a pause was slow, every render started Git to read your name when `comments.authorName` was not set,"
Wording: Test plan: "Review: approved at b00798b (carried over a clean rebase, commit unchanged)" -> "Review: approved as 7330c45, carried to b00798b (clean rebase, commit unchanged)"
