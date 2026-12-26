# CR-690 verification

Result: VERIFIED for all that could be run. C4, C5 (real artifact), C6 and C8 are not proved.
Head: 6af9f9f83de8e0a4d728295fec752eac5a1cb90f
Failed: none.
UNVERIFIED: C4 (build job on the runner), C5 (hand-over on the real artifact), C6 (the dry run publishes nothing), C8 (same published files). All four are declared in the PR body's Known gaps.
To fix before the PR's description check: the body says the base reports "33 failures"; at this head it is 34 (see C2).

PR https://github.com/gsemet/markdown-okf-schema-studio/pull/829 (draft); base 23e0aba0. Head read on the forge: `gh pr view 829 --json headRefOid` = 6af9f9f8.
CI: `gh pr checks 829` at 6af9f9f: 18 pass, 10 skipping, none failed (`verifier/evidence/ci-checks-6af9f9f.log`).
Gate: none configured in chantier.yaml; `work/gates/check.log`, first line `6af9f9f8...`, with one release-tests failure (1 failed, 1015 passed), and `release-tests-rerun.log`; `handoff CR-690` carries both notes.
`just release-tests` was run here because the CR adds a file to that recipe (the card's way out).

## C1: rights

C1: PASS, judged at 6af9f9f. `release.yml` parsed with PyYAML (`verifier/probe.py`, `evidence/c1-rights.log`):

```text
job package: permissions={'contents': 'read'} environment=None
job publish: permissions={'contents': 'write', 'id-token': 'write'} environment='release' needs='package' if='${{ !inputs.dry_run }}'
job comment-issues: permissions={contents read, pull-requests read, issues write} environment=None needs='publish'
top-level permissions: {'contents': 'read'}
```

## C2: release tests

C2: PASS, judged at 6af9f9f. `just release-tests`: exit 0, `1016 passed in 88.67s` (`evidence/c2-release-tests-head.log`).
On a copy of the base tree with the head's `test/build`: `34 failed, 126 passed`. All 18 cases of `test_release_split.py` fail, and 16 updated cases of the three other files. Control: the base's own three files on the base, `142 passed`.
The count of 33 in the PR body and in `evidence/c2-new-tests-on-base.log` predates the round 2 test `test_a_re_run_of_the_build_job_replaces_the_notes_artifact_of_the_failed_attempt` (that log's list lacks it; `evidence/c2-release-tests-head.log` of the CR shows 1015, not 1016).

## C3: workflow lint and security

C3: PASS. actionlint 1.7.12 (official release zip, sha256 equal to the release's checksum list) on `release.yml`: base 23e0aba0 exit 0, head 6af9f9f8 exit 0, no output. Control: a head copy with one wrong output name is reported, exit 1 (`evidence/c3-actionlint.log`). shellcheck not installed: the inline scripts were not shellchecked.
`just ci-security`: CI job `security` of run 51933231577 (headSha 6af9f9f8, step `Run just ci-security`): success.

## C4: the build job on the branch

C4: UNVERIFIED. Not run, no workflow dispatched: the environment `release` is not restricted. Read live at 2026-12-26 10:30 UTC: `gh api .../environments/release` gives `"protection_rules":[]`, `"deployment_branch_policy":null`, as `evidence/c4-environment-release.log`. `gh run list --workflow release.yml --limit 4`: the latest run is of 2026-12-19, on main. The specification says nothing is started in this state.

## C5: the hand-over on real files

C5: UNVERIFIED on the real artifact (it needs the run of C4). The two step scripts alone, judged at 6af9f9f, pass: extracted from `release.yml`, run as GitHub runs `shell: bash`, on made-up files (`verifier/c5.sh`, `evidence/c5-script.log`):

| Case | Result |
| --- | --- |
| files from `Gather the release files`, one name with a space | `Check the files` exit 0 |
| one byte of the VSIX changed | exit 1, the diff names the VSIX |
| byte restored | exit 0 |
| extra file, missing file, added copy | exit 1 each |
| empty list | exit 1, `The build job gave no list of checksums` |

Run with Git Bash on Windows, not `ubuntu-latest`; the job output was read from the `GITHUB_OUTPUT` file, not passed by Actions.

## C6: the dry run published nothing

C6: UNVERIFIED. No dry run took place (see C4), so there is nothing to compare before and after.

## C7: the publish tools alone

C7: PASS, judged at 6af9f9f. `package.json` and lock of `.github/release-tools/` taken from the head into two new folders, with a fresh npm cache (`evidence/c7-release-tools.log`):
- `npm ci --ignore-scripts`: `added 164 packages`, exit 0; with `--os=linux --cpu=x64`: `added 164 packages`, exit 0.
- `vsce --version` 4.1.1, `ovsx --version` 1.5.0, as locked. 1.5.0 is the root lock's version at the base 23e0aba0; the specification's 1.4.0 was read at an older base, and the PR body says so.
- `vsce publish --help` lists `--oidc`, `--skip-duplicate`, `--packagePath`; `ovsx publish --help` lists `--trusted-publishing`, `--skip-duplicate`, `--packagePath`.
- Lock: 195 entries. With a given VSIX, both tools read the manifest from the VSIX (`vsce/out/publish.js`, `ovsx/lib/publish.js`), not from the folder they run in.

## C8: the same published files

C8: UNVERIFIED. It compares the artifact of C4 with release v1.18.0, and there is no artifact. Not judged from the workflow text.

## C9: documents

C9: PASS, judged at 6af9f9f, read against `release.yml`:
- CONTRIBUTING "How to Release" step 6 gives the two jobs and their work; "GitHub Configuration" says `publish` holds `id-token: write` and the environment, `package` neither, and gives the restriction as a setting the owner makes; "Recovery and Release Notes" has the six-row table and the dry run command.
- Release guideline steps 6 and 9 name `publish` for the publication; the `VSCE_PAT` sentence matches; the failure links to the recovery section.
- Grep of CONTRIBUTING, AGENTS.md, `.agents/` and `docs/*.md`: no sentence says `package` publishes.
- Emergency commands run in `.github/release-tools/` after `npm ci --ignore-scripts`, as `npx --no-install`; no unpinned `npx` of a publish tool is left.
- `ci.guidelines.md` rule 1 names the exception, its reason and its limit to `release.yml`.

## C10: what the PR body names

C10: PASS, body as posted on PR 829 at 6af9f9f:
- the owner's two steps, "neither was done" on 2026-12-26: true live (no protection rule, no branch policy; `.../environments/release/secrets` lists `COPILOT_GITHUB_TOKEN` and `VSCE_PAT`), as `evidence/c4-environment-release.log` and `evidence/c10-environment-secrets.log`;
- the two workflows left out (`tag` job of `ci.yml`, `copilot-plugin-candidate.yml`);
- the exception to rule 1;
- the publish tools still installed and run by the job that holds the token (164 on Linux x64, 195 lock entries: both confirmed in C7);
- what only the next release proves;
- Known gaps "UNVERIFIED" states truthfully that the dry run, its artifact and checksums, the check on that artifact, that nothing is published and that the files are those of 1.18.0 are not proved.

This is not the description check. One wrong figure seen on the way (C2): "Test plan: ... the release tests report 33 failures" should read 34.

## Also read

- `download-artifact` pin d3f86a1 is the v4.3.0 merge commit; `setup-node` at its pin has the input `package-manager-cache`. Neither runs before the next release.
- Root lock base to head: 53 entries removed, none added, no version changed; `.vscodeignore` leaves `.github/**` out.
- No image to look at. Logs under `verifier/evidence/` have home paths and the username replaced. No background task started; my scratch copies removed; worktree clean.
