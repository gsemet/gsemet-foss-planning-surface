# CR-679 description pass

Result: NOT VERIFIED (two posted statements overstate the refusal of user names; text only, no code change asked)
Head: 78921b14e04feb7af8bb17c70c0724982b9a0d84
PR: https://github.com/gsemet/chantier/pull/728
Failed: "PR description, Deliverables"; "PR description, Autonomous decisions"
open: PR description only

## Failed

Both say a user name is refused or removed. That holds for http(s) only (specification, "The
remote": "An http(s) URL that holds a user name or a password is refused"). An SSH user name is
accepted and kept. At `78921b14...`, `python -B -c` with `chantier.core.origin` of the worktree:

```text
git@github.com:owner/plan.git -> git@github.com:owner/plan.git False
ssh://git@github.com/owner/plan.git -> ssh://git@github.com/owner/plan.git False
https://me@github.com/owner/plan.git -> https://github.com/owner/plan.git True
```

(input, `public_url`, `has_credentials`.) `verify.md`'s proof says the same ("`git@host:path`,
`ssh://git@host[:22]/path`, https with no user: accepted"; `verifier/probe-r3.txt`, section E:
`init --remote git@github.com:octocat/Hello-World.git`, exit 0, written to `project.md`).

### PR description, Deliverables

Posted: "A remote URL that holds a user name or a password is refused: nothing is written and the
URL is not printed." A reader takes the usual `git@github.com:owner/repo.git` as refused. This line
is the one the previous pass suggested: the error was in that suggestion.
Fix: "A remote URL that holds a password, or an http(s) URL that holds a user name, is refused:
nothing is written and the URL is not printed. `git@host:path` and `ssh://git@host/path` are
accepted."

### PR description, Autonomous decisions

Posted: "A user name or password in the surface's `origin` is removed from the proposed
`- planning:` line, which goes into the code repository." `surface_init.py:197` builds that line
with `public_url(origin)`, which keeps an SSH user name. The previous pass missed it.
Fix: "A password in the surface's `origin`, and the user name of an http(s) one, are removed from
the proposed `- planning:` line, which goes into the code repository."

## Wording (posted description)

Wording: Changes: "New `commands/surface_init.py`: the checks, the remote, the four paths, `differs`, `propose` and `left:`." -> "New `commands/surface_init.py` (the checks, the four paths, `differs`, `propose` and `left:`) and `commands/surface_remote.py` (the remote and its two network reads)."
Wording: Changes: "`init.md`, the other texts about writes with no planning sync, `CONSTITUTION.md` describe the files and network reads." -> "`init.md`, the other texts about writes with no planning sync and `CONSTITUTION.md` describe the files and network reads."
Wording: Known gaps: "can pass the check on credentials: with no scheme" -> "can pass the check on credentials. With no scheme"

## The previous items, as posted

- Changes no longer names `AGENTS.md`: applied (the "and" left out, Wording above).
- Test plan: no `STALE` mark; Evidence names `78921b1` (`evidence/c12-real-run.md`, line 3: that
  head); the local `scenario` is said passed (`work/gates/20261225-003856.log`): applied.
- The four Wording lines: applied.

## The rest, as posted

- `gh pr view 728 --json headRefOid,body` against `work/pr-body.md`: head `78921b14...`, one
  trailing blank line apart. It renders (sections, fold); no image. PR #725 still open at `3e5aa98`.
- CI box: the check list at the head gives `scenario`, both `eval-dry-run`, Windows 2/2 success,
  ubuntu and Windows 1/2 failure. `gh run view --job ... --log-failed` on both failures: "Found 2
  errors", `recipe lint failed` (ubuntu: `leftover.py:82`, `words.py:177`). Tests did not run there.
- Local gates box: three tests (`test_host_rows`, `conflict-resolver/conflicts.md`: "at 78921b14
  ... the same 3 host_rows failed; lint as above"; none of those sources is in the PR's files).
- Before in the Evidence box: `verifier/evidence/before-after.md`, pair 1 (exit 2 at the old base).
- Review box: `log CR-679`, "move 1250da9..78921b1 (conflict) inspector approved at 78921b14...".
- Verified box: C1 to C15 are proved at `78921b1` in `verify.md`; the recorded verdict is
  NOT VERIFIED until a description pass says VERIFIED.
