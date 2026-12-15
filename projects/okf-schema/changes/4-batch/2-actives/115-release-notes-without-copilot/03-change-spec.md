# Release from reviewed notes in the version PR, without Copilot

## Goal

The user has no Copilot credit left. Since then, each release started by CI publishes to PyPI,
creates no GitHub release and ends red until someone dispatches it again with hand-written notes.

The user's words: "dans ce cas on va faire comme Markdown Studio une PR de release avec la release
note inline et dans la description puis publication automatique sans besoin de copilot".

After this change, the release notes are a file written and reviewed in the version pull request.
Once the user merges that pull request, the tag, the build, the PyPI publication and the GitHub
release follow automatically, and the GitHub release shows the reviewed file. Copilot is not
involved.

The model is the repository `gsemet/markdown-okf-schema-studio`: `docs/releases-notes/`,
`scripts/release_notes.py --prepare` and `--check`, and its release guideline. This document says
which parts are taken.

## Current behaviour (read on `origin/main` at 5b974d5)

- `scripts/release_notes.py` generates notes with `gh copilot` (`--to-ref`, `--from-ref`,
  `--output`) and validates a file (`--validate`).
- `.github/workflows/publish.yml` generates the notes with `continue-on-error: true`, or takes them
  from the dispatch input `release_notes`. Without notes it still publishes to PyPI, skips the
  GitHub release and fails at the end.
- `.github/workflows/release-notes.yml` generates notes by hand for an existing tag and creates a
  draft release.
- `.github/workflows/ci.yml`, job `tag-release`, runs on a push to `main` after the `preflight` and
  `cross-platform` jobs, which both run `just preflight`. It tags a changed version and dispatches
  `publish.yml` with the tag.
- `just preflight` checks nothing about release notes.
- The project version is 0.19.0. Tag and GitHub release `v0.19.0` exist; no notes file does.

## What changes

### 1. The notes file

- One file per version: `docs/releases-notes/YYYY-MM-DD-vX.Y.Z/release-notes.md`.
- The date is the day the version pull request is prepared. It may differ from the tag's date, and
  nothing compares the two.
- The format stays the one `validate_notes` accepts today: only the `##` headings `New Features`,
  `Enhancements`, `Bug Fixes`, `Breaking Changes`, `Examples`, `Documentation` and `Maintenance`,
  with flat `- ` bullets, no empty or repeated section, no repeated bullet, `Maintenance` alone or
  absent, and links as inline HTTPS Markdown links. The Studio's title line, images and
  announcement thread are not taken: today's headings are kept.
- This change adds `docs/releases-notes/2026-11-26-v0.19.0/release-notes.md`, holding the text of
  the published GitHub release `v0.19.0`. The check below looks at the project's current version,
  which is 0.19.0: without this file, every other pull request would fail as soon as this one is
  merged. That text passes today's validator (checked).

### 2. `scripts/release_notes.py`

The Copilot generator goes: `git`, `release_context`, `final_answer`, the prompt, the retries, and
the options `--to-ref`, `--from-ref` and `--validate`. `HEADINGS` and the rules of `validate_notes`
stay. The script has two modes, exactly one per call:

- `--check`: read `[project] version` in `pyproject.toml`, find that version's notes file and
  validate it. On success it prints `release-notes: <path> ok` and exits with 0.
- `--prepare vX.Y.Z [--output release-notes.md]`: accept a stable `vX.Y.Z` tag only, find that
  version's notes file, validate it and write it to the output. It makes no other change to the
  text.

Both refuse with exit code 1 and one line on stderr, `release-notes: <reason>`:

- no file, or more than one dated folder for the version:
  `Expected one docs/releases-notes/YYYY-MM-DD-vX.Y.Z/release-notes.md, found <n>`;
- an invalid file: the reason given by `validate_notes`, with the file's path;
- `--prepare` with something other than a stable tag: `Expected a stable vX.Y.Z tag`.

A refused `--prepare` writes no output file. Files are read and written as UTF-8 with LF line
endings on every system: the check now also runs on Windows, where Python's default encoding may
differ. The script needs only the standard library, no Git history, network or token.

### 3. `justfile`

- Remove the recipe `release-notes FROM_REF TO_REF OUTPUT`.
- Add the recipe `release-notes-check`, which runs `scripts/release_notes.py --check`.
- `preflight` runs `just release-notes-check` right after `just requirements-lint`. CI needs no new
  job: its `preflight` and `cross-platform` jobs run the same recipe, on pull requests and on
  `main`.

A version bump without its notes file therefore fails locally, in the pull request and on `main`,
where `tag-release` needs both jobs: no tag is created. A pull request that does not change the
version passes, because the current version already has its file.

### 4. `.github/workflows/publish.yml`

- Remove the dispatch input `release_notes`, the steps `Generate user-facing release notes`,
  `Validate manually supplied release notes` and `Report release note generation failure`, and the
  use of `COPILOT_GITHUB_TOKEN`.
- Add the step `Prepare the reviewed release notes`, after `Verify release tag` and before
  `uv build`: `uv run python scripts/release_notes.py --prepare "$RELEASE_TAG"`. It has no
  `continue-on-error`, so a tag without valid notes (one pushed by hand, for example) stops the run
  before anything is built or published.
- `Upload validated notes` and `Attach distributions to GitHub release` lose their `if:` conditions.
  The GitHub release keeps `body_path: release-notes.md` and the distributions.
- Unchanged: the triggers, the `tag` input, the checks of `Verify release tag`, the `pypi`
  environment, the permissions and `skip-existing: true`.

`ci.yml` does not change: `tag-release` already dispatches `publish.yml` with the tag alone.

### 5. Copilot removed

- Delete `.github/workflows/release-notes.yml`.
- Remove every use of the repository secret `COPILOT_GITHUB_TOKEN` of `gsemet/okf-schema` (areas 2
  and 4, and the deleted workflow). No session deletes the secret itself: the user does it on GitHub
  after the merge, because the workflows on `main` use it until then. It is set at repository level,
  not in the `pypi` environment. The pull request's description says that the secret is now unused
  and that the user deletes it after the merge.
- Remove the documentation of the generator, the secret and the manual workflow (area 6).

### 6. Documentation and guidelines

- `CONTRIBUTING.md`, "How to Release": after the version commit, write the notes file, commit it in
  the same pull request, run `just preflight`, then open the pull request with the same notes in its
  description. After the merge, everything is automatic. Step 5 describes the new `publish.yml`.
- `CONTRIBUTING.md`, "GitHub Configuration": remove the secret and the `gh copilot` runner
  paragraph. Keep the `pypi` environment, the Trusted Publisher and the token rules.
- `CONTRIBUTING.md`, "Recovery and Release Notes": rewritten. Recovery goes through the same file:
  rerun the failed job, or run `gh workflow run publish.yml --ref main -f tag=vX.Y.Z`, which reads
  the notes committed at the tag. PyPI skips files already uploaded. Do not move the tag or bump
  again just to retry. A tag older than this change has no notes file and is refused before
  publication.
- New `.github/guidelines/release-process.guidelines.md`, kept short (this repository has no release
  guideline today): where the notes file goes and its format, notes written for
  users from the commits since the previous release, the version pull request's description holding
  the same notes as the file, the description updated whenever the file changes in review, and the
  user's merge as the act that publishes. It points to `CONTRIBUTING.md` for the commands instead
  of repeating them.
- `AGENTS.md`: register that guideline in "Registered Guidelines", and add the notes check to what
  "Preflight Validation" says `just preflight` covers.

No automatic check compares the pull request's description with the file: the answers ask the
guideline and the documentation to say it.

### 7. Product surfaces that do not change

`AGENTS.md` asks for a reason for each. The runtime (`src/okf_schema/`), `docs/source/`, `skills/`,
the scaffold data, `requirements/` and `examples/` describe the shipped tools. This change affects
only how this repository is released, and none of them describes that. The pull request states this.

## Decisions carried from `02-answers.md`

1. Q1: notes written and reviewed in the version pull request, as a committed file and in the
   description; tag, build, PyPI and GitHub release then run automatically through the existing
   `tag-release` job, with no Copilot. Areas 1, 4 and 6.
2. Q2: the case "file and Copilot both present" does not exist, since the generation goes away.
   Area 2.
3. Q3: no notes file for the version makes the check fail before the tag. Area 3.
4. Q4: the file is `docs/releases-notes/YYYY-MM-DD-vX.Y.Z/release-notes.md`. Area 1.
5. Q5: `just preflight` and CI fail when the current version has no valid notes file, with the same
   headings as now; without a version change nothing blocks other pull requests. Areas 1 to 3.
6. Q6: Copilot is removed completely: the generation script, `release-notes.yml`, the
   `COPILOT_GITHUB_TOKEN` secret and their documentation; manual recovery goes through the same
   file; the version pull request's description holds the same notes as the file, and the release
   guideline and the docs say so. Areas 2 and 4 to 6.
7. Q7: the user deletes the secret `COPILOT_GITHUB_TOKEN` on GitHub after the merge; no session
   deletes it. This change only removes its uses and says so in the pull request. Area 5.
8. Q8: create `.github/guidelines/release-process.guidelines.md`, short: notes written in the version
   pull request, the same notes in its description. Area 6.
9. Q9: add a notes file for the published 0.19.0, taken from the text of its GitHub release, so that
   the check of Q5 passes on every other pull request. Area 1.
10. Destination: the running batch, batch-02.

## Out of scope

- Publishing a release, or bumping the version.
- Deleting the secret `COPILOT_GITHUB_TOKEN`: the user does it after the merge.
- Notes files for versions before 0.19.0, and any edit of existing GitHub releases.
- `scripts/version.py`, the `tag-release` job and the generation of `CHANGELOG.md`.
- The Studio's title line, images, announcement thread and placeholder notes.
- The skill evaluation recipe `copilot-cli-eval-okf-schema`, its documentation, and the support of
  Copilot as a target of `install-skills`: they have nothing to do with releases.

## Evidence

### Automated tests, in a new `tests/test_release_notes.py`

They run in `just test`, following `.github/guidelines/python-unittest.guidelines.md`.

On the shipped files, read at the head under test:

- `scripts/release_notes.py --check`, run at the repository root, exits with 0 and names the file
  of the version in `pyproject.toml`.
- `--prepare` with the current version's tag writes exactly the committed notes.
- `publish.yml`, parsed as YAML: the prepare step comes before `uv build` and the PyPI step, has
  neither `continue-on-error` nor `if:`; the GitHub release step has no `if:` and its `body_path`
  is the prepared file; the dispatch has the `tag` input and no `release_notes`.
- `.github/workflows/release-notes.yml` does not exist, and neither `COPILOT_GITHUB_TOKEN` nor
  `gh copilot` appears in `.github/workflows/`, `scripts/`, `justfile` or `CONTRIBUTING.md`.
- The `preflight` recipe of `justfile` runs `release-notes-check`.

In a temporary folder with a prepared `pyproject.toml` and notes, only for cases the shipped files
cannot hold:

- a bumped version without a notes file, then two dated folders for one version: exit code 1 and
  the message of area 2;
- an invalid file: a heading outside the list, an empty section, a repeated bullet, `Maintenance`
  next to another section;
- `--prepare` with `1.2.3`, `v1.2` and `v1.2.3rc1`: refused, with no output file;
- notes with non-ASCII characters keep their exact bytes through `--prepare`.

### Commands at the head under test

- `just preflight` passes, with the line `release-notes: <path> ok` in its output.
- In a disposable copy with the version bumped and no notes file, `just release-notes-check` fails
  with the expected message. With a valid file added, it passes.

### Host matrix of the check

| Host | Proof |
|---|---|
| Windows, local | `just preflight` before the push |
| Linux, Python 3.12 and 3.13 | CI jobs `preflight` |
| macOS, Python 3.12 | CI job `cross-platform (macos-latest)` |
| Windows, Python 3.12 | CI job `cross-platform (windows-latest)` |

The CI jobs check out one commit without tags or history; the check needs neither.

### What only the next real release proves

`publish.yml` runs on `ubuntu-latest` with the `pypi` environment, PyPI Trusted Publishing and the
right to create releases, none of which exists locally. The next release shows that one run started
by CI ends green, with the version on PyPI and a GitHub release whose text is the committed file.
This change does not trigger it.

### In the pull request

- Its description says that `COPILOT_GITHUB_TOKEN` is unused and left for the user to delete after
  the merge. Whether the secret still exists is not evidence for this change.
- The text of `docs/releases-notes/2026-11-26-v0.19.0/release-notes.md` equals the body printed by
  `gh release view v0.19.0 --repo gsemet/okf-schema --json body --jq .body`, apart from blank lines
  at the end.

## Questions for the Chief of Staff

None: Q7 to Q9 answered the last three.

For information, outside this change: the last two `main` runs of CI failed because
`cross-platform (macos-latest)` got no runner (GitHub capacity), so `tag-release` was skipped. If
that happens on a version merge, the release does not start until the failed job is rerun.
