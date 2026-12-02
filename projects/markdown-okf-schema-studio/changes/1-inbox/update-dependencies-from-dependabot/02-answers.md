# Answers

Short name: `deps1202`

- 2026-12-02, the owner, verbatim: "Mets à jour toi-même et clos toutes ces PR dependabot". Applied:
  this CR does the updates of #578 to #585 itself; the Dependabot pull requests are closed, not
  merged.

Rulings of the Chief of Staff in the owner's name (2026-12-02, CoS autonomy on routine gaps):

- deps1202-R1: all eight updates are taken unless one cannot be: a major with a breaking change this
  repository cannot absorb in this change, or a type package that does not match the runtime
  (`@types/node` 26 against the Node 24 of `.nvmrc` is the suspected case: check and state the fact).
  A declined update gets its reason in the pull request body and an `ignore` entry in
  `.github/dependabot.yml` for that version only.
- deps1202-R2: one CR, one pull request, one change on the current `main`.
- deps1202-R3: lock files regenerated with the project's tools (`npm`, `uv lock`), never by hand; the
  actions stay pinned to a commit SHA with the tag in a comment, as `.github/dependabot.yml` says.
- deps1202-R4: proof: `just preflight` in the foreground at the head, and the heavy CI
  (`gh workflow run ci.yml --ref <branch> -f heavy=true`) green at the head, since a workflow change
  is proved only by a real run.
- deps1202-R5: the Chief of Staff closes the Dependabot pull requests, not the Driver.
- deps1202-R6: no new setting, no user-facing change: `CHANGELOG.md` gets no line unless a
  user-visible dependency matters (the specification says which, if any).

Rulings of the Chief of Staff on the writer's open questions (2026-12-02):

- deps1202-R7 (Q1, ignore scope): `@types/node` follows the runtime major, so its `ignore` entry
  covers every major update (`update-types: ["version-update:semver-major"]`), as `just update` does,
  not only 26.6.11. For `@types/vscode`, no `ignore` entry unless the specification shows a version
  that vsce would refuse again; the range stays `^1.95.0` and the lock moves.
- deps1202-R8 (Q2, release-only paths): accepted. `tag-release`, `release.yml` and `deploy-pages` are
  proved at the next release; the pull request body says so as a known gap, with the SHA-versus-tag
  check done in this change as the available proof.
- deps1202-R9 (Q3, setup-uv cache): keep the new default of the action (no `with:` change); the
  pull request body names the larger uv cache as a known effect.
- deps1202-R10 (Q4, CHANGELOG): no line unless the Verifier shows the MyST double parse of inline
  directive options on `main`; the specification states the check and what the line says if it shows.

Spec critic: asked by the Chief of Staff after these rulings.
