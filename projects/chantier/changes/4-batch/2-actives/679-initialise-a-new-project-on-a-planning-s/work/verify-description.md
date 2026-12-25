# CR-679 description pass

Result: VERIFIED (the two failed items and the three Wording lines, as posted)
Head: 78921b14e04feb7af8bb17c70c0724982b9a0d84
PR: https://github.com/gsemet/chantier/pull/728
open: none

All judged at `78921b14...`. `gh pr view 728 --json headRefOid,body`: that head, the two items and
the three lines posted as below. `diff work/scratch/pr-body.checked-1.md work/pr-body.md`: only
those five lines changed. C1 to C15 stay in `verify.md`, carried from 78921b1: same head; no test
or gate run again.

## PR description, Deliverables

Posted: "A remote URL that holds a password, or an http(s) URL that holds a user name, is refused:
nothing is written and the URL is not printed. `git@host:path` and `ssh://git@host/path` are
accepted." Proof: `python -B -c` with `chantier.core.origin` of the worktree (input, `public_url`,
`has_credentials`; True is refused by `commands/surface_remote.py`, `find_remote`, before any
write, with a message that holds no URL):

```text
git@github.com:owner/plan.git -> unchanged False
ssh://git@github.com/owner/plan.git -> unchanged False
ssh://git@github.com:22/owner/plan.git -> unchanged False
https://github.com/owner/plan.git -> unchanged False
https://me@github.com/owner/plan.git -> https://github.com/owner/plan.git True
http://me@host/o/p.git -> http://host/o/p.git True
https://me:tok@github.com/owner/plan.git -> https://github.com/owner/plan.git True
ssh://git:pw@github.com/owner/plan.git -> ssh://git@github.com/owner/plan.git True
git:pw@github.com:owner/plan.git -> git@github.com:owner/plan.git True
git://me:pw@host/p.git -> git://me@host/p.git True
```

The contrived forms that pass are in Known gaps.

## PR description, Autonomous decisions

Posted: "A password in the surface's `origin`, and the user name of an http(s) one, are removed
from the proposed `- planning:` line, which goes into the code repository." Proof:
`commands/surface_init.py`, `_declarable` builds the line from `public_url(origin)`; the output
above shows it removes a password and an http(s) user name and keeps an SSH user name.

## Wording lines of the previous pass

- Changes, first bullet: applied. `commands/surface_init.py` holds the checks, the paths,
  `differs`, `propose` and `left:`; `commands/surface_remote.py` holds `find_remote` and the two
  network reads, `remote_head` and `forge_status`.
- Changes, last bullet ("... and `CONSTITUTION.md` describe ..."): applied.
- Known gaps ("... on credentials. With no scheme ..."): applied.

## The head's checks

`gh pr view 728 --json statusCheckRollup`: `scenario`, both `eval-dry-run` and Windows 2/2 success;
ubuntu and Windows 1/2 failure, as the unchecked CI box says. PR #725 open at `3e5aa98`.
