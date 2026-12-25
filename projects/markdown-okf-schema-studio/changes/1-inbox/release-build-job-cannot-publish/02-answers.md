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
