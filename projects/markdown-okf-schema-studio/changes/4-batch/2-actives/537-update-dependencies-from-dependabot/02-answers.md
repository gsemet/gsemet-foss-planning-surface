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

Rulings of the Chief of Staff on critic 1 (`work/critic-1.md`, 3 blocking, 8 non-blocking), 2026-12-02:

- deps1202-R11 (B1, ranges): the project's own tool decides: `npm install <pkg>@^X` writes the
  resolved version, so the ranges become what the tool writes the day of the work (`mermaid ^12.4.1`,
  `playwright-core ^1.65.2` today, not Dependabot's `^12.4.0` and `^1.65.1`). The specification states
  the rule, not the numbers; A1 and the `project.guidelines.md` text ("becomes ...") follow the tool's
  result and the Driver writes them from it.
- deps1202-R12 (B2, the caption fix): option (a): if the check shows the double parse on `main`, the
  change carries a committed test that fails on `main` and passes at the head, and an SwRS scenario
  (constitution section 3, AGENTS.md "Requirements"); no fix without both.
- deps1202-R13 (B3, local runs): the specification quotes rule 13 of `ci.guidelines.md` and adds an
  acceptance item: `npm run test:integration` and `npm run test:acceptance` run locally in the
  foreground at the head, in addition to the heavy CI. If a local run cannot be made on the machine,
  the Driver stops and hands back `blocked`, and the Chief of Staff rules; no silent fallback.
- deps1202-R14 (N5, re-rules R7 for `@types/vscode`): the range of `@types/vscode` must keep a minor
  at or below `engines.vscode`, and vsce only checks it when packaging, so a Dependabot range rewrite
  would pass PR CI and break the next release. `.github/dependabot.yml` gets an `ignore` entry for
  `@types/vscode` with `update-types: ["version-update:semver-minor", "version-update:semver-major"]`;
  the lock moves with `just update` and this change. The specification says so and names the reason.
- deps1202-R15 (N4, N6 to N11): all applied as the critic wrote them: name the three `enable-cache:
  auto` uses and the known effect (cache off on a tag push in `release.yml`), keep the `auto` input;
  "R1 to R15" in 3.7 and the template's "Changes" and "Blast radius" sections in the PR body; name
  CR-525 (P3 backlog, rests on `@plantuml/core` 1.2026.9) in section 7; A8 states how the capture run
  is shown when the fixture does not change; A2 pins `@types/vscode` as "the newest 1.x the lock
  resolves, not below 1.146.0", and the MyST patch guard is re-checked at whatever version the lock
  resolves (1.8.1 came out on 2026-12-01): the reviewed numbers in `scripts/myst-patches.mjs` are those,
  or the update is declined with the reason; F3 adds `just audit` and the size and bundle checks;
  the sentence on "a newer Mermaid than the site's" in `project.guidelines.md` is re-checked after
  the floor moves.

- deps1202-R16 (Chief of Staff, 2026-12-02, on the Foreman's A-22): A17 (`npm run test:integration` and
  `npm run test:acceptance` locally at the head, R13) is waived for this machine only. The Driver's
  evidence: both runs fail the same way on `origin/main` f9a111d9 (integration part 1: `STEP failed:
  scroll-sync-suite: the fixture must support inline edits`, after `Failed to fetch dynamically imported
  module ... textMateTokenizationWorker.workerMain.js` in VS Code 1.149.0; acceptance: the 30 s
  timeouts of `trust-004-s1-local-image` and `trust-001-s1-restricted-edit`), so this change is not
  the cause. The proof stands on the heavy CI at the head (real VS Code: integration (1)(2), acceptance
  trust-security, stress (1)(2): run 46879357817 green at f0e7555). The pull request body names the
  waiver and the failures on `main` as a known gap; the machine's failures are filed as an inbox item.
  A waiver is the Chief of Staff's ruling, not a fallback taken by the Driver.
