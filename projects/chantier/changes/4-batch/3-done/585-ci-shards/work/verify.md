Head: c68ea050af17c8855ebd7deb55d848cb9ddd9794

# CR-585 verification, second description pass, PR 586 (draft)

Previous judgments: NOT VERIFIED on the description at c68ea05 (`verifier/verify-c68ea05-description-1.md`), VERIFIED at c14ec69 (`verifier/verify-c14ec69.md`). This pass judges the posted description only. No test was run; test ids were collected again.

## 0. Head and code unchanged: PASS (c68ea05)

`git rev-parse HEAD c14ec69^{tree} c68ea05^{tree}`, `git status --porcelain`, `git ls-remote origin refs/heads/main`

```
c68ea050af17c8855ebd7deb55d848cb9ddd9794
47aa0e0201cbe92d595835c488bda302b9055100
47aa0e0201cbe92d595835c488bda302b9055100
(status: empty)
99d463ebf37c3118f08e0aebf7eef09e6cbe1448	refs/heads/main
```

## 1. The comparison with `main`, failed last pass: PASS (c68ea05)

`gh run list --branch main`: the two last runs are 48184149418 (99d463eb) and 48153260238 (076a3dce), both green. `gh run view <id> --json headSha,attempt,jobs` and `gh api --allow-escape-sequences .../jobs/<id>/logs`:

| job | 48179835178 (c14ec690) | 48184377770 (c68ea050) | 48153260238 (076a3dce) | 48184149418 (99d463eb) |
| --- | --- | --- | --- | --- |
| ubuntu | 595 s; 3833+71 | 692 s; 3833+71 | 656 s; 3818+71 | 439 s; 3833+71 |
| Windows 1/2 | 531 s; 1930+22 | 526 s; 1930+22 | 930 s; 3850+39 | 1625 s; 3865+39 |
| Windows 2/2 | 972 s; 1935+17 | 977 s; 1935+17 | same job | same job |
| macOS 1/2 | 780 s; 1903+49 | 581 s; 1903+49 | 1864 s; 3818+71 | 1116 s; 3833+71 |
| macOS 2/2 | 977 s; 1930+22 | 1542 s; 1930+22 | same job | same job |

- Every duration and count of the table matches. 076a3dce has 3889 tests (15 fewer), 99d463eb has 3904 (the same).
- Summary and first Known gaps bullet now say the gain is not established, which is what these runs allow. The pairs quoted there (16:12, 16:17 against 15:30, 27:05; 16:17, 25:42 against 31:04, 18:36) match.
- "About 8 minutes for the longest job is not reached": the longest jobs are 977 s and 1542 s; the specification's estimate is 8.2 min.

## 2. CI claims: PASS (c68ea05)

- `gh pr checks 586`: all seven pass at c68ea05 (five `just check`, `just scenario`, `just eval-dry-run`).
- First run: c14ec690 has the same tree (claim 0), so "c68ea05 (carried from c14ec69)" holds.
- Runner loss: `gh api .../runs/48159488124/attempts/1/jobs` and the job's annotations: macOS 2/2 failure after 2701 s, "The hosted runner lost communication with the server", head 51e4d8e (first version). Since: macOS 2/2 success in 48175071197, 48179835178, 48184377770 (three runs).
- Port test: `work/ci-48175071197.log` (attempt 1, Windows 2/2): `FAILED ...test_serve_webui.py::test_a_default_port_held_walks_to_the_first_free_port_above_it[case0]`, port 57174 instead of 57173, `1 failed, 1926 passed, 17 skipped`; `gh api .../runs/48175071197/attempts/2/jobs`: Windows 2/2 success.

## 3. Diff, choices and local figures: PASS (c68ea05)

- `git diff origin/main...HEAD`: `ci.yml`, `CONTRIBUTING.md`, `justfile`, `pyproject.toml`, `uv.lock`; job names, runners, steps, `duration_based_chunks`, `continue-on-error` for macOS, the removed "main requires it" comment and the `justfile` comment are as described. `scenario` and `eval-dry-run` are not in the diff.
- `just test --collect-only`, with and without `--splits 2 --group 1|2 --splitting-algorithm duration_based_chunks` (output in `scratch/collect-c68ea05/`): `3904, 1952, 1952; common 0; union==all True; concat==all True`; the only file in both halves is `test_live_mouse.py`. The saved lists of `collect-c14ec69/` are 30 lines short of these counts (that note says lines naming a home folder were removed); this fresh collection is the proof.
- Boundary tests independent: carried from c14ec69 (same tree), file read whole then.
- `just check` 3865 passed, 39 skipped: `tail` of `just-check-c14ec69.log`, carried from c14ec69 (same tree).
- Cold shards 1923/22 in 120.04 s and 1927/17 in 161.70 s: `cold-1e7d520-windows-shard1.log` and `-shard2.log`, carried from 1e7d520 as the body says.
- The one failing test of `least_duration`: carried from the judgment at 51e4d8e (`verifier/evidence/repro-exemption.txt`).
- "`main` has no required status check": the specification's reading of 2026-12-08; it forbids another reading.
- Local Windows scenario not made: `chantier handoff CR-585` shows the long gate unchecked, `work/gates/` holds `just check` logs only.

## 4. Form, SHA marks, Review box: PASS (c68ea05)

- `gh api .../pulls/586` `body_html`: every section heading, both tables and the fold render; no image; no local path. `diff` with `work/pr-body.md`: one blank line only.
- Each Test plan proof names c68ea05 with `carried from c14ec69` or `1e7d520`; no `STALE` or `UNVERIFIED` mark; no role is named as the doer.
- Review box: `chantier log CR-585` holds "r2 approved at 51e4d8eb..., committed as 1e7d5208", then clean rebases to c14ec69 and c68ea05.
- "Verified at c68ea05 (carried from c14ec69)": the log's `carry head=c68ea050 verdict_from=c14ec690`; this pass restores it after the NOT VERIFIED of the first description pass.
- Known gaps is not "None" and lists the open points above.

No background task was started.

VERIFIED
