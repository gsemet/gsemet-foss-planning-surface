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

Spec critic: not asked by the Chief of Staff.
