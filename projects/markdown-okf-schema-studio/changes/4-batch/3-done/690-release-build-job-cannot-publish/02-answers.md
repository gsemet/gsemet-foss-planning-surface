# Answers

Short name: `release-split`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended (this item is one of them): "ok pour 2 , a griller tout de suite et mettre dans le batch"

No question to the owner on behaviour: the release publishes the same files to the same places.

Routine points (Griller):

1. Two jobs in `release.yml`. The build job has a read-only token, no `id-token`, no environment. The publish job has `environment: release`, `id-token: write` and `contents: write`, installs no project dependency, runs no project script, and takes the VSIX and the embed package as artifacts.
2. The publish job checks the sha256 of each file against the value the build job printed, before any publication.
3. The publish tools (`vsce`, `ovsx`) run in the publish job from the lock file, with install scripts off, or from a pinned version: the specification picks one and says why; they never run from an unpinned download.
4. The Marketplace policy and the Open VSX trusted publisher match on workflow `release.yml` and environment `release`: both stay. The job name may change.
5. The tag checks of today (strict `vX.Y.Z`, HEAD, ancestor of `main`, version equal to `package.json` and the locks) stay before the build.
6. Proof before the next release: workflow lint, and one run of the build job on a branch that shows the artifact and its checksum; the publish job cannot be rehearsed. The specification says what the release Driver does when the publish job fails (run it again alone on the same artifact: `--skip-duplicate` makes it safe).
7. "GitHub Configuration" in CONTRIBUTING.md is brought in line. The environment's protection rules and the two stored secrets are the owner's, in the GitHub settings: named in the pull request as the owner's step, not done by the change.
8. The tag job of `ci.yml` and `copilot-plugin-candidate.yml` are out; the pull request names them as the same shape, not done.

Spec critic: due (the release workflow: a shared, irreversible step that only the next release proves).

Griller (2026-12-25), on the first specification: reviewed against the eight points, nothing dropped. Its choice for point 3 is a lock file of its own for the publish tools (`.github/release-tools/`). Its question, a routine point:

9. The `dry_run` input of `release.yml`, off by default, is accepted: point 6 asks for a run of the build job on a branch, and without the input that run would publish.

One point waits for the critic and then goes to the owner: the proof C4 dispatches the release workflow itself on a branch with an existing tag (`v1.18.0`); who starts that run, and on whose word.

Owner's answers (2026-12-25), after the critic:

10. release-split-Q1: **Who starts the dry run, and behind which guard.** The owner chose "A. Environnement restreint d'abord": the owner first restricts the GitHub environment `release` to the default branch and `v*` tags (the owner's step 1, done before the proof instead of after the merge). The Driver then starts the run of C4 (`release.yml` on the change's branch, tag `v1.18.0`, `dry_run=true`) on the owner's word; a branch run cannot publish even with a wrong flag or condition. Why: today the environment accepts any branch, so the flag alone would keep the run from rewriting the GitHub release v1.18.0, replacing its VSIX and commenting the issues. The Driver checks, read-only, that the restriction is in place before it asks for the word, and never changes a GitHub setting. Options not taken: the Driver on the owner's word with the flag as the only guard; the owner starts the run.
11. release-split-Q2: **How far the dry run goes.** The owner chose "A. Tel quel, publish sauté": in a dry run the job `publish` is skipped whole. Its first steps (tools install on the runner, artifact download by the job output, checksum list between the jobs, file check) join "What only the next release proves"; the check is replayed by hand on the artifact of the dry run (C5). Option not taken: `publish` runs up to the file check in a dry run (a branch run would then enter the `release` environment with `id-token: write`).

Spec critic (2026-12-25): 7 points, 5 fixes applied without the owner, 2 questions (Q1 and Q2 above). The fixes, for the writer's next run:

- Finding 3: the emergency paragraphs of CONTRIBUTING.md (a `vsce publish` and an `ovsx publish` run by hand) stay, and their commands run from `.github/release-tools/` after its `npm ci --ignore-scripts`, never from an unpinned `npx` download. Part 5 says so.
- Finding 4: the two inline scripts added to `release.yml` (checksums, file check) conflict with rule 1 of `ci.guidelines.md` ("No inline scripts in the workflow beyond these calls"), while point 1 forbids a project script in `publish`. The specification reports the conflict, names the exception, and adds `ci.guidelines.md` to part 5 so that the guideline states it, as the standing exception `Verify release tag` already is.
- Finding 5: `SwRS-MDOKFSTUDIO-DELIV-006` (step order, `files` paths) and `SwRS-MDOKFSTUDIO-DELIV-042` (the set of jobs) are listed in "Requirements": their tests change with their intent kept.
- Finding 6: "Coordination" also names the #797 part of CR-683 (an `ignore` in the npm entry of `/` in `.github/dependabot.yml`): both edits stay, and the count in that file's header comment ("four locked dependency sets") is corrected.
- Finding 7: "What the change does not promise" and C10 say that the job that holds the token still installs and runs the packages of the publish tools (about 195).

The critic does not run again: both answers are options it drafted, and the first one adds a guard, not a behaviour of the workflow.

Griller (2026-12-25), on the second specification: reviewed against points 1 to 11 and the critic's five fixes; nothing dropped, no question left. Kept from the writer: the exception to rule 1 of `ci.guidelines.md` also names the two steps of `release.yml` that are already inline; "Coordination" also names the `ignore` CR-683 adds to the uv entry of `dependabot.yml`. Read on GitHub by the writer on 2026-12-25: the environment `release` has no branch restriction yet, so the proof C4 waits for the owner's step 1. The specification is final.

## Owner step and dry run (2026-12-26)

The owner asked the Chief of Staff to do both. Step 1 is done: the environment `release` now has a custom branch policy that allows only the branch `main` and the tags `v*`. The owner gave the word for the dry run of C4: the Driver runs it on the CR branch and records the evidence of C4, C5, C6 and C8.
