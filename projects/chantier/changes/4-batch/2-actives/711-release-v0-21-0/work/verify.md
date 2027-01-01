# CR-711 Release v0.21.0: VERIFIED

Head: 84d545912c6045264cecae5498756da8e227a0c0

open: none
Not yet due: the part of C9 that follows the merge (tag on the release commit, published notes).
First local long-gate run failed 1 check, the second passed at this head (see "First gate run").

## Claims (all judged at 84d5459)

C1 met. `gh pr checks 775`, head 84d5459 (`gh pr view 775 --json headRefOid`): `just check` ubuntu, windows 1/2 and 2/2, `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`: 6 pass (run 53125291061). Release notes check included: `check: lint test release-notes` (justfile), and `.github/workflows/ci.yml` runs `just lint release-notes` in the Windows shard job.

C2 met. `work/gates/20270101-121159.log`, first line `gate CR-711 branch chantier/batch-38/cr-711-release-v0-21-0 head 84d545912c60...`; last result `pass at 84d545912c60...`; `chantier log CR-711`: `gate result=pass head=84d5459... name=scenario run=20270101-121159-25896`.

C3 met. `uv run --script scripts/version.py show`: `0.21.0`. `git log --no-merges v0.20.0..HEAD` over origin/main 341c035: one added commit, `84d54591 release: v0.21.0`. `git diff --name-status HEAD~1 HEAD`: version files, the release folder, `claims-v0.21.0.md`; the removed/added lines of the non-release files are only 0.20.0 -> 0.21.0.

C4 met. `git log --no-merges v0.20.0..HEAD` (25 commits with the release one, hence "24 changes") holds 19 `feat`/`fix`. The claims table has 19 rows, one per sha. Each of the 19 maps to one change line of `release-notes.md` (3 highlights, 5 smaller changes, 11 fixes), none missing, none twice; the "Changed:" and "Not exercised" lines restate them as the template asks.

C5 met. Claims table: 0 `exercised`, 18 `scenario only`, 1 `not exercised` (f4767f41). The test files listed in each row match the files that commit touched and that still exist (`git show --name-only` per commit). The notes' "Not exercised by an eval" bullet covers the five groups and the board command line.

C6 met. Subtitle "A breaking release: ..."; the rename highlight is visible and says: restart every session and Foreman, rerun `scripts/install_t3code_skills.py` (present), reword own rules. `/chantier:chief-of-staff` matches `skills/chief-of-staff/SKILL.md` (whole surface) and `references/chief-of-staff.md` (relays, never grills, opens or merges); `/chantier:site-manager` is the project's; `· SM` in `topics/titles.md`. PR #769's "not accepted" wording is absent. Also spot-checked: the 20 minutes (`topics/repair-cr.md` step 5), rounds 4 and 5 and the chained start (dccf89f5 message).

C7 met. `release_notes.py --scan work/release/src/*.html`: exit 0. `grep -E 'CR-[0-9]|batch-[0-9]|<user name>|Users[\\/]|<email>'` on notes and thread: no user name, path, email, CR or batch number (the only hits are `gsemet` repository URLs, the public forge owner). The four images are screen captures, not docs diagrams. Limit: that each was read before its commit leaves no record I can check; I read all four at this head (below).

C8 met. PR body with the raw-image URL prefix removed contains `release-notes.md` and `tweet.md` verbatim (script: `notes True thread True`). The image URLs point at 84d5459, which holds the four files.

C9 met so far. `gh pr view 775`: state OPEN; `git ls-remote --tags origin 'v0.21*'`: empty; `git tag -l`: no v0.21.0; `gh release view v0.21.0`: `release not found`. The after-word half is not due.

## Images (opened at 84d5459)

- `rename.png`: before/after question card, demo data; no user name or home folder.
- `chief.png`: `chantier surface read` output with made-up projects and example.com links; clean.
- `rounds.png`: card showing round 2/3 then 2/5; demo data; clean.
- `share.png`: Dashboard tile of the orchestration share; clean.

## First gate run (`work/gates/20270101-112451.log`, FAIL at 84d5459)

One check failed (gates unit 178/179): "in a stack batch the next merge's gate (the bottom CR) runs before an earlier waiter ...". Judged a timing flake, not a release defect: the same head passed 179/179 on the second local run and CI `scenario` is green; the release commit changes no behaviour (C3); the check is not new since v0.20.0 (`git log -S'runs before an earlier waiter' v0.20.0..HEAD -- scenario`: empty); every unit ran over budget on that machine (gates 928 s against 610 s), and the check depends on sleeps and arrival order (`scenario/run_scenario.py` near line 8417). The exact race was not reproduced, so the root cause is not established.
