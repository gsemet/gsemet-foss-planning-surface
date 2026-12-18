# Change Specification: validate PR 742, Copilot canvas

Short name: `pr-742`. Destination: batch-15, in the stack directly before the release CR (CR-640).

## 1. Goal

A Copilot App user can open a workspace Markdown file in a `markdown-studio` canvas and edit and
comment on it with the real Studio editor. The owner wrote this feature in pull request
[#742](https://github.com/gsemet/markdown-okf-schema-studio/pull/742), "feat: add Markdown Studio
canvas for GitHub Copilot App". It ships in the next release.

This change request writes no feature code. It shows the owner whether #742 can be merged:

- a Verifier proves at the pushed head that the pull request does what its description says;
- CI at that head is green;
- the pull request follows the project rules (requirements and markers, CHANGELOG line, PR body,
  commit).

It reports each gap it finds and fixes none. This change request does the same work for #742 that
CR-613 did for #706, except that it writes no code.

### State on 2026-12-18 (when this specification was written)

| Item | Value |
| --- | --- |
| Branch | `az02065-irn77543-studio-copilot-canvas`, one commit, head `e26f5e2d245c9b1b7605a3b09309bdee4bb69e7a`. It is the owner's branch, not a `chantier/*` branch |
| Base | merge base `56fb1560`; `origin/main` is at `6216f60f`, 4 commits ahead |
| Size | 39 files, +2405 / -27 |
| Pull request | open, **draft** |
| Screenshot branch | `az02065-irn77543-studio-copilot-canvas-assets` at `a1d5a005` (the images in the body) |
| CI at the head | `static`, `static-windows`, `security`, `visual-scope`, `visual` 1 to 4, `viewer-graph`, `embed`, `report`, `checks`: green. `integration`, `acceptance`, `stress`, `perf`: **skipped, never run** |
| Author's local gates | listed in the body's Test plan, **not verified** |

These values will change before the owner says "ready". The head under test is the one at that
moment, and its SHA is written in the evidence.

## 2. Decisions

### Owner, in the grill (`02-answers.md`)

| Id | Decision | Where |
| --- | --- | --- |
| 1 Scope | Validation only: a Verifier at the pushed head, a reading of CI, the guideline checks. A gap is reported. It is not fixed. | 4, 5 |
| 2 Start | The CR starts only when the owner says #742 is "ready". The Chief of Staff holds the CR until then. | 3 |
| 3 Branch | The pull request's own branch. Never pushed to. A rebase happens only after the owner says yes. | 3 |
| 4 Stack | Directly before CR-640. | 3 |
| 5 Release | CR-640 waits for this CR. If the owner's pull request is not ready "in the morning", it leaves the stack, and the release PR body names it. | 3, 6 |

### From `01-intent.md`

- Small fixes the Verifier finds are listed for the owner. This change request does not write them
  unless the owner asks it to (see 4.6).

## 3. How the work runs

1. **Hold.** The CR does not start while #742 is a draft and the owner has not said "ready". The
   Chief of Staff holds it.
2. **Head under test.** When the owner says "ready", record the head SHA of #742 and the SHA of
   `origin/main`. If the head does not contain `origin/main`, the Chief of Staff asks the owner to
   rebase or to allow a rebase. Nobody rebases without the owner's yes. Nobody pushes to
   `az02065-irn77543-studio-copilot-canvas` or to its `-assets` branch.
3. **Worktree.** The Verifier checks out that exact head in a detached worktree of its own (no new
   branch, nothing pushed) and runs `just dev` first, per
   `.agents/guidelines/local-worktree.guidelines.md`.
4. **Proof.** The Verifier proves section 5 and writes its verdict (`Verdict: VERIFIED` or not)
   with the findings (section 4.6).
5. **Head moves.** If the owner pushes a new head before the merge, the proof is run again at the
   new head. A verdict covers only the head it names.
6. **Stack.** #742 is the stack element directly below CR-640. The release CR is restacked on #742
   only if the owner has rebased it or allowed a rebase. If #742 is not ready "in the morning"
   (answer 5), the Chief of Staff takes it out of the stack. CR-640 then goes ahead without it, and
   the release PR body says #742 is not in the release.
7. **Merge.** Only the owner merges #742 and marks it ready (`gh pr ready`). This CR does neither.

**This CR opens no pull request.** Its output goes into the CR folder:

- `evidence/verifier-report.md`: the verdict, the head SHA and the base SHA, the proof of each
  claim in section 5, and the commands with their output;
- `evidence/findings.md`: one entry per gap (what, where with file and line, which rule or claim,
  how severe, the smallest fix suggested). The Chief of Staff passes it on to the owner.

## 4. What is checked, area by area

No product file changes. Each area below is read at the head under test, never in a copy.

### 4.1 What the PR body says it delivers

The Verifier checks each claim of the body's "Deliverables", "Changes" and "Impacts" sections
against the code and tests, and checks that a test proves it. The claims are:

- **Packaging.** `npm run package:copilot` and `npm run build:canvas` (`scripts/copilot-canvas.mjs`)
  build the extension under `com.github.copilot/extensions/markdown-studio/`. That folder holds the
  manifest `extension.json`, the runtime entry `extension.mjs` and the browser assets in the
  gitignored `build/`. `.vscodeignore` keeps `com.github.copilot/**` out of the VSIX. The proof
  builds a VSIX with `just package` and lists its contents: no `com.github.copilot/` path.
- **Loopback server.** `src/node-services/copilotCanvas/server.ts` listens on `127.0.0.1`, port 0,
  and nowhere else. It serves `GET /frame?id=<uuid>` with a strict content security policy. An
  unknown or malformed id is refused.
- **Workspace confinement.** `src/node-services/copilotCanvas/files.ts` and
  `src/host-web/webFiles.ts` refuse anything outside the workspace: `..`, absolute paths, encoded
  separators, and symbolic links or junctions that leave the workspace (Windows included). Asset
  sizes are bounded. Binary files (images) are served with their MIME type, and the binary `stat()`
  fix in `webFiles.ts` holds.
- **Guarded save.** `src/node-services/copilotCanvas/document.ts`: a `POST /save` with a stale
  `expectedVersion` (SHA-256) returns 409, does not touch the file and keeps the draft. A save with
  the right version writes atomically and leaves a backup in `.studio-recovery/`. A save never moves
  an older revision forward, also when an open editor or comment popover delays a live refresh.
- **External change.** When the file changes on disk, the watcher refreshes the canvas. A refresh
  delayed by an open editor or popover is applied once it closes, guarded by the version.
- **Annotations.** "Notify Copilot on annotations" is off by default. When on, each saved comment
  sends at most one prompt, also after a restart (the anti-replay journal). The `reply` action
  (`{ threadId, commentId, body }`) appends an attributed Copilot reply to the same thread and can
  be repeated safely (idempotent).
- **Canvas client.** `src/host-web/canvasClient.ts` and `webPanel.ts`: a one-row header (file path,
  checkbox, `Reload`), no permanent status banner, theme from `prefers-color-scheme` and from the
  host, a conflict draft bar.
- **No change for VS Code users.** The changes to `src/host-web/webPanel.ts`, `webFiles.ts`,
  `scripts/check-browser-build.mjs`, `scripts/embed-package.mjs` (`thirdPartyNotices` exported with
  a package name) and the `test:embed` script change nothing for the VS Code extension or for the
  public API of the embeddable Studio (`just embed-api-check`).

The tests named in the body are `test/node-services/copilotCanvas.test.ts`,
`test/host-web/webFiles.test.ts`, `test/embed/copilotCanvas.test.ts` (Chromium and WebKit) and
`test/build/test_plugin_manifests.py`. The body also names `test/build/test_review_skill.py` and
`test/core/render/writingSkill.test.ts`, which the PR does not change. The Verifier says whether
those two tests cover the skill text the PR adds, or whether the body claims more than it delivers.

For each of the four requirement groups in section 4.2, the constitution's rule ("a behaviour
change comes with a test that fails on the previous code") is shown on one representative test
that fails at the merge base `56fb1560` (or the base after a rebase). The Verifier chooses which
test.

### 4.2 Requirements and markers

Rules: constitution section 1, `requirements/guidelines/requirements.guidelines.md`,
`requirements/guidelines/project.guidelines.md`.

- New StRS `StRS-MDOKFSTUDIO-DELIV-005`, `-006`, `-007` and SwRS `SwRS-MDOKFSTUDIO-DELIV-042` to
  `-045`: created by `okfreq new` with `req_lifecycle: proposed` (never `draft`, never `approved`).
  No id is hand-allocated or reused, and no generated field or index block is edited by hand. The
  head has `proposed`; the Verifier confirms it is still so at the head under test.
- They describe what the code does today, as checked against the source. Each SwRS scenario has an
  `@implements_req` at the code that produces it and a `@tests_req` in the test that checks it,
  each at its own code point and never as a list at the top of a file.
- `@accepts_req` for DELIV-005 to -007 is on `test/embed/copilotCanvas.test.ts`, as the PR's
  amendment of `project.guidelines.md` says.
- `requirements/tiers/log.md` has a dated entry for the change.
- `just requirements-lint`, `just requirements-ids-check` and `just check-markers` are green.
- **Rule changes for the owner's attention.** The PR changes a project guideline
  (`requirements/guidelines/project.guidelines.md`, about the place of `@accepts_req`) and a check
  (`ACCEPTANCE_OUTSIDE_VSCODE` in `scripts/check-marker-companions.mjs`, widened from
  `DELIV-002|003|004` to `DELIV-00[2-7]`). The findings list both explicitly. The amended
  guideline says "a live Copilot App discovery, open and action walkthrough additionally checks the
  SDK integration; browser tests alone do not prove it". That walkthrough is Q2 of section 8.
- The glossary entry "Copilot canvas" in `.agents/glossary/common.md` is in alphabetical order.
  Today it sits before "Companion marker file", which is out of order.

### 4.3 CHANGELOG line

Rule: "CHANGELOG line" in `.agents/guidelines/pull-request.guidelines.md`. The line under
`## Unreleased` starts with `feat:`. It ends with one group of references, in order, with no
`commit` item (the release adds that). Today it ends with `(PR #742, issue #605)`, which is the
form for a pull request opened directly. Whether a `CR-<n> pr-742` item belongs there is Q4 of
section 8. The line describes what a user gets, and that agrees with what section 4.1 proves.

### 4.4 Pull request body and commit

- The body follows `.github/PULL_REQUEST_TEMPLATE.md`, in English, for a reader outside the team,
  with no internal ids. The Summary ends with `Fixes #605`. The template comment of "Blast radius"
  asks for one grade with its explanation; today the three-grade list is still there above the
  grade. The Test plan ticks "Review" and "CI green" while the PR is a draft and the heavy jobs have
  not run. The Verifier says which ticks the facts support.
- The screenshots in "Impacts" come from the `-assets` branch, as "Screenshots in the PR" asks.
  They show what the head under test displays: a canvas in light mode and one in dark mode. Per
  floor rule 8, the Verifier also checks that no image shows a username or a home folder.
- The Mermaid diagrams of the body match the code, including the file names they show.
- Commit: Conventional Commits with an allowed scope (`.agents/guidelines/git-commit-message.guidelines.md`,
  `git-commit-allowed-scopes.md`) and an `Assisted-by:` line. The head has
  `Assisted-by: Google:Gemini 4 Neon`. Linear history: `just check-no-merge-commits`.

### 4.5 Constitution and project gates

- Architecture: `just check-boundaries`. The new `src/node-services/copilotCanvas/` and the
  `src/host-web/` changes import only lower layers, and no dependency-cruiser exception is added.
  File size: `just check-limits`.
- Dependencies: `package.json` adds scripts only. The lock files bring no new dependency. If
  `com.github.copilot/extensions/markdown-studio/extension.mjs` or the build imports a package
  that is not in the lock files, it is reported.
- Writing skill: `skills/writing-for-markdown-okf-schema-studio/SKILL.md` changed. It stays
  self-contained (no link into the repository) and minimal, and its examples still render
  (writing skill test). `skills/review/SKILL.md` changed too.
- Security: `just security-scan` is green at the head (`security` job). The loopback server is
  read for what 4.1 lists.
- Completion gate: `just preflight` (on Windows: the static and security stages; CI runs the
  others).

### 4.6 Findings

Each gap goes into `evidence/findings.md`. Nothing is fixed in #742, in another branch or in a
follow-up PR by this CR. If the owner asks for a fix, that is a new decision, recorded in
`02-answers.md`, and the Chief of Staff decides how to run it (on the owner's branch only with the owner's
leave).

## 5. Evidence

All of it is at the head under test, recorded by SHA in `evidence/verifier-report.md`.

| # | Claim | Proof |
| --- | --- | --- |
| 1 | The canvas is packaged and kept out of the VSIX | `npm run package:copilot` output, the folder listing; the VSIX of `just package` listed with no `com.github.copilot/` path; `test/build/test_plugin_manifests.py` green |
| 2 | The server listens on loopback only and confines paths | `test/node-services/copilotCanvas.test.ts` and `test/host-web/webFiles.test.ts` green, with the confinement cases of 4.1 named (or reported missing); `just security-scan` green |
| 3 | A stale save is refused and keeps the draft; a good save writes a backup | The 409 and backup tests named; one shown failing at the merge base |
| 4 | An external change refreshes the canvas, also after a delayed refresh | The watcher and deferred-refresh tests named |
| 5 | A notification is sent at most once and the reply is idempotent and attributed | The notification and reply tests named |
| 6 | The canvas opens editable in a real browser, in both themes | `just ci-embed` green (Chromium and WebKit, `test/embed/copilotCanvas.test.ts`). The screenshots in the body are compared with the Verifier's own run at the head |
| 7 | Nothing changes for VS Code users or the embed API | `just embed-api-check` green; `visual` 1 to 4 green with no reference image changed; the heavy jobs if Q1 says so |
| 8 | Requirements and markers follow the rules | Each point of 4.2 checked; `just requirements-lint`, `just requirements-ids-check`, `just check-markers` green |
| 9 | CHANGELOG line, PR body and commit follow the rules | Each point of 4.3 and 4.4, as true/false with a quote |
| 10 | CI at the head is green | `gh pr checks 742` at the head SHA, job by job; skipped jobs named as skipped, never as green |
| 11 | Project gates | `just check`, then `just preflight` (Windows: static and security stages) |
| 12 | Copilot App integration | Q2 decides who walks through it in a real Copilot App. Until then the report says browser tests do not prove the SDK integration |

The verdict is `VERIFIED` only if each row holds or has a finding the report calls minor. Each red
gate and each body claim the code does not hold is reported, never retried or weakened to turn
green.

## 6. Out of scope

- Writing or pushing any fix to #742, its `-assets` branch or any other branch, or opening a pull
  request.
- Rebasing #742 without the owner's yes; marking it ready; merging it.
- The release itself (CR-640) and its notes. This CR only says whether #742 can be in it.
- A comment on issue #605 (Q3).
- Any new feature or redesign of the canvas.

## 7. Host and default matrix

Not applicable to the code: this CR writes none. The claim "macOS, Windows and Linux" in the body
is checked only on the machines that run: the Verifier's Windows machine, and the Linux CI jobs and
`static-windows`. macOS is reported as not checked unless CI covers it.

## 8. Questions for the Chief of Staff

- **Q1 Heavy CI.** `integration`, `acceptance`, `stress` and `perf` have never run on #742. Should
  the CR dispatch them with `gh workflow run ci.yml --ref az02065-irn77543-studio-copilot-canvas -f heavy=true`?
  That command does not push, but it acts on the owner's branch. The PR changes `src/host-web/`
  and the `test:embed` script. The answers say only "CI read".
- **Q2 Live Copilot App walkthrough.** The guideline the PR amends says browser tests alone do not
  prove the SDK integration. Who walks through it (discovery, open, `comments`, `reply`) in a real
  Copilot App: the owner, or nobody before the release?
- **Q3 Issue #605.** The PR says `Fixes #605`. Should the CR carry an `issue: #605` line, so that
  a comment on the issue is proposed to the owner? Today it has none.
- **Q4 CHANGELOG CR item.** The guideline adds `CR-<n> <short name>` "when the change has one".
  Does a validation CR count, giving `(CR-<n> pr-742, PR #742, issue #605)`, or does the line stay
  `(PR #742, issue #605)`?
- **Q5 "In the morning".** Answer 5 says #742 leaves the stack if it is not ready "in the
  morning". Which date, and who checks at that time?
