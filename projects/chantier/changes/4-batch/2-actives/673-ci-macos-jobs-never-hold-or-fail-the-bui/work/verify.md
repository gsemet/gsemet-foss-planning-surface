# CR-673 verification

Result: VERIFIED (Evidence items 1 to 4; PR 720 description holds)
Head: 226aac3ad14b959b193f9c9f4814c9ab04c75244
open: none
Not provable before the merge: macos.yml has never run (said in the PR under Known gaps)
Wording: 3 (unchecked boxes whose proof is recorded), at the end

## 1. Six checks, none macOS, all green, CI run completed

Judged at 226aac3.

`gh pr checks 720` (exit 0):

```text
just check (ubuntu-latest)          pass 24m6s
just check (windows-latest, 1/2)    pass 24m15s
just check (windows-latest, 2/2)    pass 19m51s
just eval-dry-run (ubuntu-latest)   pass 3m31s
just eval-dry-run (windows-latest)  pass 9m36s
just scenario (ubuntu-latest)       pass 11m6s
```

- `gh run view 51531650615`: workflow CI, event pull_request, headSha 226aac3, status completed, conclusion success.
- `gh run list --commit 226aac3…`: that run only. `gh api …/commits/226aac3…/check-runs`: total_count 6; `…/status`: total_count 0.
- `git ls-remote origin`: refs/pull/720/head = 226aac3; refs/heads/main = 312e962 (the base).

## 2. Both files parse; each macOS shard's steps equal those of ci.yml on origin/main

Judged at 226aac3 against origin/main 312e962.

`uv run --no-project --with pyyaml python -I work/verifier/compare_workflows.py <worktree>`:

```text
parsed: ci.yml, macos.yml (HEAD), ci.yml (origin/main)
old ci entries: ubuntu-latest, macos-latest 1/2 and 2/2, windows-latest 1/2 and 2/2
new ci entries: ubuntu-latest, windows-latest 1/2 and 2/2
macos-latest, 1/2: entry same=True steps same=True (7 before, 7 after)
macos-latest, 2/2: entry same=True steps same=True (6 before, 6 after)
moved + kept == old: True
macos check job = old check job (all keys but strategy, continue-on-error): True
new ci check job = old (same keys): True
continue-on-error old/new/macos: ${{ matrix.os == 'macos-latest' }} None None
other ci jobs unchanged: scenario, eval-dry-run, eval-dry-run-windows True; job ids same: True
macos name/triggers/jobs: macOS {push: main, workflow_dispatch} [check]
ci triggers old/new: push main + pull_request, unchanged
permissions old/new/macos: contents: read
```

The two shards run actions/checkout@v4, setup-uv@v6, setup-just@v3, the git identity step, `just tools || just tools`, then `just lint release-notes` (shard 1 only) and `just test --splits 2 --group <n> --splitting-algorithm duration_based_chunks`.

## 3. Every macOS line left is true

Judged at 226aac3. `git grep -niE "macos" -- .github justfile CONTRIBUTING.md AGENTS.md`, each line read:

- ci.yml:19 "macOS jobs are apart, in macos.yml": true (claim 2). ci.yml:41 and macos.yml:43, a past download time-out: history, unchanged text.
- macos.yml:1-5, 25-32: true; no `pull_request` trigger, no other workflow (two files in `.github/workflows/`), runner macos-15-intel as before. The shortage date is the owner's estimate.
- AGENTS.md:3, 46, 119; CONTRIBUTING.md:81, 395, 422: support and portability statements; macOS `check` parts still run (macos.yml).
- AGENTS.md:13 and CONTRIBUTING.md:389-390: macOS runs apart, after the merge or on demand, not waited for: matches the triggers.
- justfile:106: the Windows jobs of ci.yml and the macOS jobs of macos.yml run the parts of `check` in two shards: true (claim 2).

## 4. The first PR above, restacked, lists no macOS check

Judged at PR 697 head 8f9e47c.

- `gh api …/compare/226aac3...8f9e47c`: status ahead, ahead_by 1, behind_by 0 (restacked on this head); `gh pr view 697`: base is this CR's branch.
- `gh pr view 697 --json statusCheckRollup`: six CI checks (ubuntu and Windows 1/2, 2/2 `just check`, `just scenario`, both `just eval-dry-run`), no macOS one. Some were still pending: not part of this claim.
- `gh run list --commit 8f9e47c`: workflow CI only.

## PR 720 description, as posted

Judged at 226aac3 (`gh pr view 720 --json body,title,headRefOid,…`). Sections, fold and the text block are well formed (read as Markdown source); no image, so no look. No `issue:` line in the specification. No STALE mark; head has not moved.

- Matches the diff: `git diff --stat origin/main...HEAD` = ci.yml, macos.yml (new), AGENTS.md, CONTRIBUTING.md, justfile; all listed, nothing else delivered. The justfile change is a comment.
- "A queued macOS job kept a pull request's checks pending": `gh run view 51517314429` (earlier CI run, head 97484af): all six other jobs ended by 05:48:42Z; macOS 2/2 started 06:28:12Z and ended 06:51:52Z.
- "same job names, runner and steps", before/after diagram, no `continue-on-error`: claim 2. "A pull request lists no macOS check": claims 1 and 4.
- Known gaps: `gh api …/actions/workflows` lists CI only, so the macOS workflow has not run. Item 4 above leaves no further gap.
- Decisions: both are in the specification and `02-answers.md` (question 1, Chief of Staff's default).
- "No behaviour change": no product code in the diff.
- "Local gates … `just check-changed origin/main` (pass, same content before the commit)": Coder's note `work/coder/r1.md` (Gate: pass), not re-run; `git patch-id --stable` of the reviewed patch (work/scratch/inspector-diff-1.patch) and of `git diff origin/main HEAD` are both 049db245…, and the CR's log has no other commit.
- "Review: approved at 226aac3": CR log, "r1 approved at 312e962, committed as 226aac3a"; `work/inspector-r1.json` APPROVE.

## Gates

No long gate run, none owed: a change to CI and docs only (not the CLI, the cards or the scenario), and CR-673 is at the bottom of the stack, not its top (project instructions). `handoff CR-673` shows no local long gate pass at this head. CI's `just scenario (ubuntu-latest)` is green there (claim 1). No test, lint or check was run by me.

## Wording

Wording: Test plan: "- [ ] Evidence: the steps each macOS shard runs are the same as before the change, and both workflow files parse as YAML" -> "- [x] Evidence at `226aac3`: the steps each macOS shard runs are the same as before the change, and both workflow files parse as YAML"
Wording: Test plan: "- [ ] Verified at `<sha7>`" -> "- [x] Verified at `226aac3`"
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `226aac3`"
