# CR-690 verification

Result: VERIFIED. C4, C5, C6 and C8 are now proved on dry run 51950645619; C1, C2, C3, C7, C9, C10 hold.
Head: 789b81ab911294e1e19375b2d818b9de2c105a67
open: none
PR description as posted on 829: holds against the diff and the proofs below; 2 wording faults.

Delta pass, 2026-12-26 13:03-13:07 UTC. Base `origin/main` 17f10de5 (`gh api .../commits/main` gives the same). PR https://github.com/gsemet/markdown-okf-schema-studio/pull/829: head 789b81ab, base main, draft, open, one commit, MERGEABLE.
Earlier pass: 6af9f9f8 on 23e0aba0. `git range-diff`: context lines differ only; the added and removed lines of the two diffs are identical (4703 lines). Blobs of `release.yml`, `.github/release-tools/*`, `test/build`, `justfile`, CONTRIBUTING, both guidelines, `dependabot.yml`, `package.json` and the lock are identical at 6af9f9f8 and 789b81ab.
CI: check runs of `commits/789b81ab.../check-runs`: every check that ran is `success`, the others `skipped`, none failed (run 51943430809, merge of 789b81ab into 17f10de5).
Read-only on the forge: nothing dispatched, published or changed. No image to look at. No background task started.

## C1: rights

C1: PASS, carried from 6af9f9f: `release.yml` is the same blob, at head and at base. Now also seen on the runner at 789b81ab: the log of job `package` in run 51950645619 gives `GITHUB_TOKEN Permissions / Contents: read / Metadata: read` (no id-token), and `gh api .../deployments?sha=789b81ab...` gives 0 deployments.

## C2: release tests

C2: PASS, judged at 789b81ab.
- Head: CI job `static` (160598973117) at the head: `check: release-tests passed (84.8 s)`. Driver's log `work/gates/release-tests-789b81a.log` (first line `test session starts`, rootdir the worktree): `1016 passed in 117.76s`. Not run again here.
- Base: `git archive 17f10de5` in a scratch folder, `test/build` of 789b81ab copied over it, the four changed test files run with `pytest -n 2`: `34 failed, 126 passed` (`verifier/evidence/c2-new-tests-on-base-17f10de.log`). Control carried from 6af9f9f: the base's own three files pass on the base.

## C3: workflow lint and security

C3: PASS, judged at 789b81ab. actionlint 1.7.12 (release zip, sha256 equal to the release's checksum list), `-shellcheck= -pyflakes=`: base 17f10de5 exit 0, head exit 0, no output; control with one wrong output name, exit 1 (`verifier/evidence/c3-actionlint-789b81a.log`). CI job `security` (160598973057, `just ci-security`) success.

## C4: the build job on the branch

C4: PASS, judged at 789b81ab.
- Owner's step 1, `gh api .../environments/release`: `"protection_rules":[{..,"type":"branch_policy"}]`, `"custom_branch_policies":true`; `/deployment-branch-policies`: `total_count 2`, `main` (branch) and `v*` (tag). Nothing else.
- Order: owner's word in `log CR-690` 12:54:00Z (A-29, given with the restriction); the Driver's read of the environment 12:54:41 (`evidence/c4-environment-release-restricted.log`); run created 12:54:44Z.
- `gh api .../actions/runs/51950645619`: `workflow_dispatch`, `head_sha 789b81ab...`, this branch, attempt 1, `success`. Jobs: `package` success; `publish` skipped, 0 steps; `comment-issues` skipped, 0 steps. A skipped `publish` after a green `package` means `dry_run` was true.
- Artifacts: `release-files-v1.18.0-attempt-1` (25457663 bytes), `release-notes-v1.18.0`. The log of `Gather the release files` prints 10 sha256 lines and `Set output 'checksums'`; the list equals `evidence/c4-checksums.txt` in substance (C5 and C8 use the runner's list and files).

## C5: the hand-over on real files

C5: PASS, judged at 789b81ab. `verifier/c5-artifact.sh`: the `Check the files` script extracted from `release.yml`, run on my copy of the Driver's download (`work/scratch/artifacts-51950645619/`), with the 10 lines taken from the runner's log (`verifier/evidence/c5-artifact-789b81a.log`). The copy matching the runner's list proves it is the artifact.

| Case | Result |
| --- | --- |
| downloaded files | exit 0 |
| one byte of the VSIX changed (`cmp -l`: 1) | exit 1, the diff names the VSIX only |
| byte restored | exit 0 |
| extra file; missing file; empty list | exit 1 each |
| no `--text` wrapper | exit 1: Git Bash writes `<sha> *./name`, the digests are the same |

Limit: Git Bash on Windows with `sha256sum --text`, not `ubuntu-latest` (no WSL distribution, docker or podman used). The passing of the list and the download by name inside Actions stay for the next release, as the specification says.

## C6: the dry run published nothing

C6: PASS, judged at 789b81ab. `evidence/c6-release-v1.18.0-before.json` equals `-after.json`, and equals `gh api .../releases/tags/v1.18.0` read at 13:04:34Z in body, `updated_at` (2026-12-19T21:50:30Z), and each asset's name, size, digest and update time (9 assets). The latest release is still v1.18.0. `publish`, the only job with publishing rights, ran no step.

## C7: the publish tools alone

C7: PASS, judged at 789b81ab (run again). `package.json` and lock of `.github/release-tools/` from the head in new folders, fresh npm cache (`verifier/evidence/c7-release-tools-789b81a.log`): `npm ci --ignore-scripts` `added 164 packages`, exit 0; with `--os=linux --cpu=x64` the same; `vsce --version` 4.1.1, `ovsx --version` 1.5.0; the `publish` help lists `--oidc`, `--trusted-publishing`, `--skip-duplicate`, `--packagePath`.

## C8: the same published files

C8: PASS, judged at 789b81ab. The artifact's files without `release-notes.md` (9) have the same names as the 9 assets of v1.18.0, all uploaded by `github-actions[bot]`. Also seen: 8 have the same bytes; the VSIX differs in digest (a new build; the claim compares names). The sha256 of `release-notes.md` starts `02febcc287160d08`, as that of the live release body.

## C9: documents

C9: PASS, carried from 6af9f9f: CONTRIBUTING, both guidelines, AGENTS.md's state and `release.yml` are unchanged by the move (the base move touches no release document).

## C10: what the PR body names

C10: PASS, judged at 789b81ab on the body as posted:
- owner's steps: step 1 **Done** (live, see C4), step 2 **Not done** (`.../environments/release/secrets` still lists `COPILOT_GITHUB_TOKEN` and `VSCE_PAT`);
- the two workflows left out; the exception to rule 1 (diff of `ci.guidelines.md`: the three steps already inline plus the two new ones);
- the publish tools still installed and run by the job with the token (164; lock 195);
- what only the next release proves.

## PR description

Read with `gh pr view 829` at 789b81ab (`updatedAt` 13:02:26Z); same text as `work/pr-body.md` but for a final newline. Against the body checked at 6af9f9f, only the lines below changed; the mermaid block, the table and the sections are unchanged (rendering carried from 6af9f9f: renders, no username or home path). No image, no `STALE`, no `issue:` line in the intake, no closing reference. Template sections and boxes present.

| Changed or stated fact | Proof |
| --- | --- |
| "embeddable Studio package"; exception "also covers the three inline steps" | diff 17f10de5..789b81ab |
| step 1 done, step 2 not done | C4, C10 |
| UNVERIFIED gap removed | C4, C5, C6, C8 pass |
| dry run box (green, skipped, artifact, checksums) | C4 |
| file check box, with its Git Bash limit | C5 |
| published nothing; same names | C6, C8 |
| 34 failures on the base, 1016 passed, at 789b81a | C2 |
| requirements box | diff: SwRS-049 new, 006 and 047 updated; CI `static` log `check: requirements-lint passed` |
| changelog box | no `CHANGELOG.md` in the diff |
| publish tools and actionlint box, at 789b81a | C7, C3, both run at the head |
| Review: approved at 789b81a | `log CR-690`: "move 6af9f9f..789b81a (rebase) inspector approved at 789b81a" |
| CI green at 789b81a | check runs above |
| autonomous decisions (`overwrite: true`, ovsx 1.5.0) | `release.yml` line 112; root lock 1.5.0 at 23e0aba0 and 17f10de5 |

Wording: Test plan: "report 34 failures (at 789b81a), and `just release-tests` passes 1016 tests at 789b81a" -> "report 34 failures (at 789b81a)"
Wording: Test plan: "`actionlint` on `release.yml` reports nothing on either side" -> "`actionlint` reports nothing on `release.yml`, on the base branch or on this one"

## Noted, not judged

`brief`/`handoff CR-690` still show the wait w1 (asked 10:35) as open, though the Driver's notes record its answer.
