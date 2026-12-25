# Release: build the VSIX in a job that cannot publish

Source: performance and security review of 2026-12-23, checked again on `main` at `ab2b3c5a` (2026-12-25).

In `.github/workflows/release.yml` the job `package` (line 30) runs in the `release` environment with `id-token: write` and `contents: write` (lines 31-35). The same job builds (`npm run package`, line 101: tsc, esbuild, vsce and the code of the locked build dependencies) and publishes to the Marketplace and to Open VSX with the OIDC token (lines 106 and 120). A compromised build dependency can so ask for the token during the build and publish its own VSIX, or change the one about to be published. `--ignore-scripts` only removes install scripts. `pages.yml` already splits build and deploy in two jobs.

Wanted: the code that builds the VSIX runs in a job that cannot publish (no `id-token`, no `release` environment, read-only token). A second job, with no checkout of dependencies and no build, takes the VSIX as an artifact, checks it is the file the build made (sha256), and publishes. The Marketplace policy and the Open VSX trusted publisher still match (workflow `release.yml`, environment `release`). The GitHub release and the comment on the closed issues work as today.

Risk: the publication cannot be rehearsed; the next release is the proof. The specification says what is checked before (workflow lint, the build job run on a branch, the artifact hand-over) and what the release Driver does if the publish job fails.

Not in this change (the owner's, in the GitHub settings): the `release` environment has no protection rule and no branch restriction, and still holds `VSCE_PAT` and `COPILOT_GITHUB_TOKEN`, which no workflow reads. "GitHub Configuration" in CONTRIBUTING.md says the environment allows the default branch and `v*` tags only; this change brings that section in line with what the workflow needs.
