Head: c68ea050af17c8855ebd7deb55d848cb9ddd9794

# CR-585 verification, description pass, PR 586 (draft)

Previous judgment: VERIFIED at c14ec69, kept whole in `verifier/verify-c14ec69.md`. This pass judges the posted description and what the move touched. No test was run.

Verdict: NOT VERIFIED, on one point (claim 2): the description compares the shards with a run of `main` that is no longer the last run of the base, and the run that is says the opposite on Windows. The code is not in question.

## 0. The move since c14ec69: clean (c68ea05)

`git rev-parse c14ec69^{tree} c68ea05^{tree}`, `git diff --stat c14ec69 c68ea05`, `git range-diff 5d6df653..c14ec69 origin/main..c68ea05`, `git ls-remote origin refs/heads/main`

```
47aa0e0201cbe92d595835c488bda302b9055100
47aa0e0201cbe92d595835c488bda302b9055100
(diff: empty)
1:  16d2a9f0 = 1:  1e181b2f ci: run the macOS and Windows checks in two shards each
2:  c14ec690 = 2:  c68ea050 ci: split the tests into contiguous halves
99d463ebf37c3118f08e0aebf7eef09e6cbe1448	refs/heads/main
```

The tree is the same. The base on `main` moved from 076a3dce to 99d463eb, so the claim about the comparison run is touched.

## 1. The description's CI figures: PASS (c68ea05)

`gh run view 48184377770 --json headSha,conclusion,attempt,jobs`, `gh pr checks 586`: head c68ea050, success, attempt 1, all seven pass.

```
ubuntu 11m32s | windows 1/2 8m46s | windows 2/2 16m17s | macos 1/2 9m41s | macos 2/2 25m42s
scenario 8m10s | eval-dry-run 3m12s
```

The "Second run" column matches. `gh run view 48179835178` (head c14ec690, success, attempt 1): job times 9m55s, 8m51s, 16m12s, 13m00s, 16m17s, the "First run" column. Its counts are those of `verify-c14ec69.md` claim 4. The second run's totals, from `gh api .../jobs/<id>/logs`, are the same:

```
ubuntu 3833 passed, 71 skipped | win 1/2 1930, 22 | win 2/2 1935, 17 | mac 1/2 1903, 49 | mac 2/2 1930, 22
```

The 076a3dce column matches run 48153260238 (656 s, 930 s, 1864 s). "10 min 19 s" is run 48175071197 attempt 2, Windows 2/2 (619 s). "After 45 minutes" is run 48159488124, macOS 2/2 (2701 s). "Passed on the three runs since": macOS 2/2 succeeded at 1e7d520, c14ec69 and c68ea05.

## 2. The comparison with `main` and its conclusion: FAIL (c68ea05)

`gh run view 48184149418 --json headSha,attempt,jobs` and the job logs. This is the push run of `main` at 99d463eb, the base of this head, green, with the same 3904 tests (`gh run list` shows it; it ended at 23:38:18Z).

```
99d463ebf37c3118f08e0aebf7eef09e6cbe1448, attempt 1
just check (ubuntu-latest)   439 s  = 7 min 19 s    3833 passed, 71 skipped = 3904
just check (windows-latest)  1625 s = 27 min 05 s   3865 passed, 39 skipped = 3904
just check (macos-latest)    1116 s = 18 min 36 s   3833 passed, 71 skipped = 3904
```

- The specification (Evidence 4) asks for the durations and totals beside the last run of the base on `main`. That is now 48184149418. The description gives "the last run of `main` at `076a3dce`", with 15 tests fewer.
- Summary: "a gain on macOS and none on Windows". Against 48184149418, Windows gained in both runs (longest shard 16 min 12 s and 16 min 17 s against 27 min 05 s), and macOS was slower in the second (25 min 42 s against 18 min 36 s).
- Known gaps, first bullet: "shard 2 took longer than the whole unsharded job on `main`" holds only against the older run.
- The unsharded jobs of `main` themselves vary: Windows 15 min 30 s and 27 min 05 s, macOS 31 min 04 s and 18 min 36 s. These runs do not support a gain or its absence on either system.

To close: put run 48184149418 in the table (in place of the 076a3dce column, or beside it), and rewrite the Summary's last sentence and the first Known gaps bullet to what both runs of `main` allow.

## 3. The rest of the description: PASS (c68ea05)

`gh pr view 586 --json body,title,headRefOid,baseRefName,isDraft,state,commits`: head c68ea050, base `main`, draft, open.

- Sections in the template's order, one well formed fold, nothing after it, no image. No role is named as the doer. No `STALE` or `UNVERIFIED` mark.
- Commits: `1e181b2f`, `c68ea050` only. `git diff --stat origin/main...HEAD`: `ci.yml`, `CONTRIBUTING.md`, `justfile`, `pyproject.toml`, `uv.lock`, as "Changes" says. Impacts no longer names lower branches, which are merged.
- SHA marks: "c68ea05 (carried from c14ec69)" and "(carried from 1e7d520)" follow `pr-template.md` (`at <head7> (carried from <sha7>)`); the reason is claim 0. "The first run is at c68ea05 (carried from c14ec69)" is a run of c14ec69 on the same tree, and the next words say the second ran on c68ea05 itself.
- Review box: `chantier log CR-585` holds "r2 approved at 51e4d8eb..., committed as 1e7d5208", then clean rebases. "Verified": the log's `carry head=c68ea050... verdict_from=c14ec690...`; this verdict cancels it until the description passes.
- "CI green at c68ea05": claim 1.
- Known gaps keeps the runner loss, the port test, the moving boundary, the local Windows scenario run and the `justfile` guard.

## 4. Carried claims

All carried from c14ec69: the tree is identical (claim 0). Commands and outputs are in `verifier/verify-c14ec69.md`.

| claim | result | SHA judged | command and output |
| --- | --- | --- | --- |
| the split loses nothing | PASS | c14ec69 | `just test --collect-only`, with and without the split: 3904 = 1952 + 1952, none shared |
| the failure of 51e4d8e is gone | PASS | c14ec69 | `test_store_runtime.py` whole in group 2; run 48179835178 green |
| cold Windows run of each shard's steps | PASS | 1e7d520 | logs `cold-1e7d520-windows-shard1.log`, `-shard2.log`: 1923 passed 22 skipped, 1927 passed 17 skipped |
| `just check` green | PASS | c14ec69 | `env -u NO_COLOR just check`: 3865 passed, 39 skipped, exit 0 |
| the diff against "What changes" | PASS, one stated departure | c14ec69 | `git diff 5d6df653..c14ec69`: `duration_based_chunks` instead of `least_duration` |

CI at the head itself was judged again (claim 1): PASS.

No background task was started.

NOT VERIFIED
