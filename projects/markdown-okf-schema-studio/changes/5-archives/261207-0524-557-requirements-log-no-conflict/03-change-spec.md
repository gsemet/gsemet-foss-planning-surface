# No merge conflict on the requirements log, no requirement id collision

## Goal

Changes that run in parallel each add an entry to the requirements log,
`requirements/tiers/log.md` (3,072 lines, newest date first). The file has no merge attribute in
`.gitattributes`, so every rebase of one change on another stops on a conflict in it. Separately,
two branches each created `SwRS-MDOKFSTUDIO-DIAG-138` (CR-528 and CR-535, 2026-12-02): the
collision was found only at the rebase, and fixing it meant renumbering CR-528's requirement to
DIAG-143 and following it through 16 files.

After this change:

1. Two branches that each add log entries rebase onto each other without a conflict in
   `tiers/log.md`, and after `just requirements-update` the log still passes `okfreq lint --check`.
2. A check in `just ci-static` fails, before any rebase, when a requirement id that the branch adds
   is also added by `origin/main` or by an `origin/chantier/*` branch, and names that branch.
3. The requirements tooling works as before: `just requirements-lint`, `just requirements-update`,
   `just requirements-report`, `okfreq new` and `okfreq retire`.

Source: the owner-approved plan of 2026-12-06 (wave 2, cost), `intake/request.md`; decisions:
`02-answers.md` (Chief of Staff, 2026-12-06). Budget: 2 rounds.

## Decisions (from `02-answers.md`)

- D1. Mechanism: `merge=union` on `requirements/tiers/log.md` plus a normaliser (Option A). Local
  rebases honouring the attribute are enough; GitHub's own merge need not honour it.
- D2. The normaliser merges repeated dates, orders dates newest first and restores blank lines. It
  runs inside `just requirements-update`; its `--check` mode runs in `just requirements-lint`.
- D3. The collision check compares the branch with `origin/main` and every `origin/chantier/*`
  branch, read from local refs (as fresh as the last `git fetch`).
- D4. The collision check runs in `just ci-static`, next to `check-no-merge-commits`, not in
  `just check`.
- D5. No SwRS: these checks guard the development process, not a behaviour of the extension.
- D6. A line edited on both branches (union keeps both versions) is named as a limit in the
  guideline, not detected.

## Facts this specification relies on

- `.gitattributes` has `* text=auto eol=lf`, the CRLF fixture rules, the LFS rules and `vendor/**`;
  nothing for `requirements/`.
- The log format is a rule: `## YYYY-MM-DD` headings, newest first, one per date; topics are
  `### Topic` sub-headings (`requirements/guidelines/project.guidelines.md`, "Log headings").
  `okfreq lint --check` (second line of `just requirements-lint`, a step of `just check`) fails
  with `W5` on a heading that is not a date and `W18` on a repeated date or a date out of
  newest-first order.
- okfreq requires the log to be the single file `tiers/log.md`, and reads every other `*.md` under
  `requirements/tiers/` (except `index.md`, `_schema/` and `guidelines/`) as a requirement.
  `okfreq retire` appends to `tiers/log.md` itself. The change therefore adds no file under
  `requirements/tiers/`.
- A requirement's file is named after its id
  (`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-138.md`). `okfreq new` allocates the
  number after the highest one used on the branch, so two branches from the same base get the same
  number and add the same path. The constitution (section 1) forbids hand-allocated ids: a
  collision is fixed with `okfreq new` on one side and the markers followed.
- A trial of the built-in `merge=union` driver on a copy of the log format (scratch repository,
  `git rebase`, Git for Windows): two branches that each add a `### Topic` under the same new date,
  or one under a new date and one under an existing date, rebase without a conflict and keep one
  date heading; the blank line between the end of one entry and the next `### ` heading was lost.
  Union puts one side's lines before the other's whatever their dates, so two branches that add
  two different new dates can give an out-of-order log (`W18`), and it keeps both versions of a
  line both branches edited.
- `just requirements-update` runs `okfreq update-coverage requirements`, then
  `okfreq lint requirements --prose ...`; `just requirements-lint` runs `okfreq validate`,
  `okfreq lint --check`, `okfreq update-coverage --check` and
  `uv run --no-sync --group requirements python scripts/check_main_paths.py requirements`.
- `just ci-static` runs `just check-no-merge-commits "$base"` first, with `base` from the private
  target `_merge-check-base` (`origin/<GITHUB_BASE_REF>` or the GitLab equivalent, else
  `origin/main`), then the format check, `just check`, `just audit`, `just sphinx-check` and
  `just requirements-report`. Both `static` jobs (`ubuntu-latest` and `windows-latest`,
  `.github/workflows/ci.yml`) check out with `fetch-depth: 0`, which fetches every branch as
  `origin/*`; on a pull request, HEAD is the forge's test merge, whose second parent is the
  branch's head.

## What changes

### 1. The log merges without a conflict (D1, D2, D6)

- `.gitattributes`: one line, `requirements/tiers/log.md merge=union`, with a comment above it in
  the style of the file's other comments: parallel changes each add a log entry, so a rebase keeps
  both sides' lines; `just requirements-update` puts the dates back in order; a line both branches
  edited keeps both versions and must be read after the rebase.
- New script `scripts/requirements_log.py`, run as
  `uv run --no-sync --group requirements python scripts/requirements_log.py [--check] requirements/tiers/log.md`.
  It edits the log in place:
  - merges repeated `## YYYY-MM-DD` sections into one, under the first heading of that date,
    keeping the `###` entries of each in their file order;
  - orders the date sections newest first (the text before the first date heading stays first);
  - restores exactly one blank line before each `##` and `###` heading;
  - changes no other text, and prints `requirements-log: fixed <n> repeated dates, <n> moved, <n> blank lines`
    or `requirements-log: unchanged`.
  With `--check` it writes nothing and fails, naming the first line it would change
  (`requirements-log: line <n>: <reason>; run just requirements-update`), then
  `requirements-log: FAILED`; otherwise `requirements-log: passed`.
- `justfile`:
  - `requirements-update`: runs the script (without `--check`) first, before
    `okfreq update-coverage requirements`, so the command every change already runs after a rebase
    fixes the log;
  - `requirements-lint`: runs the script with `--check`, before `okfreq lint ... --check`, so a log
    union left unordered fails with the script's message rather than only `W18`.

### 2. Requirement id collisions between branches are found before a rebase (D3, D4)

- New script `scripts/check_requirement_ids.py` (Git only: no network, no forge API), run as
  `uv run --no-sync --group requirements python scripts/check_requirement_ids.py [BASE]`
  (default `origin/main`):
  - fails, with the fetch hint wording of `scripts/check-no-merge-commits.sh`, when BASE does not
    resolve;
  - the branch's ids: the requirement files added in `merge-base(BASE, HEAD)..HEAD`
    (`git diff --name-only --diff-filter=A ... -- requirements/tiers/strs requirements/tiers/swrs`),
    read as ids from their file names;
  - the refs compared: BASE, `origin/main` and every `refs/remotes/origin/chantier/*` (D3), each
    once; a ref whose commit is already in HEAD's history is skipped (HEAD's own branch, the
    branches below it in a stack, and on a pull request the branch under the forge's test merge);
  - for each ref R, its ids: the requirement files added by the commits of
    `git rev-list --right-only --cherry-pick --no-merges HEAD...R`, so commits R shares with HEAD,
    or copies of them (a branch stacked on an earlier version of this one), are not counted;
  - fails when an id is on both sides, with one line per collision:
    `check-requirement-ids: <ID> is also added by <ref> (<short commit>); renumber one side with okfreq new and follow its markers`,
    then `check-requirement-ids: FAILED`; otherwise
    `check-requirement-ids: passed (<n> ids added, <m> refs compared)`.
- `justfile`:
  - new target `requirements-ids-check BASE="origin/main"`, with a one-line comment in the
    justfile's style, that runs the script;
  - `ci-static` (D4): runs `just requirements-ids-check "$base"` right after
    `just check-no-merge-commits "$base"`, in the same `&&` chain; the comment above `ci-static`
    names the new step. `just check` does not run it.
- The CI workflow does not change: the `static` jobs already have the full history and every
  branch (rules 1 to 3 of `.agents/guidelines/ci.guidelines.md`: the logic stays in the
  justfile, `just ci-static` gives the same result locally).

### 3. Guidelines and docs say how it works (D6)

- `requirements/guidelines/project.guidelines.md`, "Log headings": two or three sentences: a
  parallel change adds its entries as before; after a rebase, `just requirements-update` merges
  repeated dates and puts them back in order; a line that both branches edited keeps both
  versions after the rebase and is fixed by hand (the limit of D6). No process role and no process
  document named there (constitution section 8; `test/build/test_guideline_isolation.py`).
- `.agents/guidelines/stacked-prs.guidelines.md`, line 6: the log no longer makes independent PRs
  conflict; the generated indexes still do.
- `AGENTS.md`: "Main targets", requirements line: add `just requirements-ids-check [BASE]`; the CI
  jobs line: `just ci-static` also runs it.
- `requirements/tiers/log.md`: no entry (D5: no requirement changes).

## Out of scope

- The generated index blocks (`requirements/tiers/swrs/<scope>/index.md` and others): they still
  conflict on rebase and are still resolved by `just requirements-update`.
- GitHub's own merge honouring `merge=union` (D1).
- Detecting a line edited on both branches (D6).
- Renumbering automatically on a collision: the check reports; a person or agent renumbers with
  `okfreq new` and follows the markers.
- The collision check in `just check` (D4), and refs other than `origin/main` and
  `origin/chantier/*` (D3).
- Any change to okfreq itself (the `okf-schema` package) or to the chantier tool.
- Rewriting existing log entries, except what the normaliser changes on its first run (expected:
  nothing, since the current log passes `W5`/`W18`; any change it makes is listed in the PR).
- Collisions of other numbered ids (visual scenario ids, lock numbers).
- A new SwRS or markers on the new scripts (D5).

## Evidence

Each item is a test or a command the PR's Test plan lists with its result. Tests that guard a
shipped file read that file at the head under test.

1. `test/build/test_requirements_log.py`, added to the pytest list of `just release-tests`:
   - a scratch Git repository whose `.gitattributes` is the repository's own file read at the head
     under test (not a copy), with a log made of the first date sections of the repository's
     `requirements/tiers/log.md`; two branches each add an entry under the same new date:
     `git rebase` exits 0 with no conflict marker, and after the normaliser the log has one heading
     per date and no finding from `okf_schema.validator.log_heading_findings` (`W5`, `W18`);
   - same with one branch adding a new date and the other an entry under the existing newest date;
   - same with two branches adding two different new dates, rebased in the order that puts the
     older first: no conflict; `--check` fails before the normaliser and passes after it, dates
     newest first;
   - the normaliser with `--check` on the repository's `requirements/tiers/log.md` at the head
     under test passes and writes nothing;
   - a prepared text, named as such because the shipped log cannot hold it: a log with a repeated
     date, an out-of-order date and a missing blank line is fixed, and `--check` on it fails naming
     the first line.
2. `test/build/test_check_requirement_ids.py`, added to the same list, on scratch repositories with
   an `origin` remote:
   - a base and two branches `chantier/b/x` and `chantier/b/y` that each create
     `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-900.md` (the CR-528/CR-535 case): the
     script fails with the collision line naming `origin/chantier/b/y`;
   - with different ids it passes;
   - BASE already holds the id (the other branch merged): it fails naming BASE;
   - a branch stacked on this one, and a copy of this branch's commit on another ref (cherry-pick):
     no collision; HEAD's own ref and refs already in HEAD's history are skipped;
   - a forge-style test merge as HEAD (first parent the base, second the branch): same results as
     on the branch head;
   - an unresolved BASE fails with the fetch hint;
   - a ref outside `origin/chantier/*` (for example `origin/feature`) that adds the same id is not
     compared (D3).
3. `just requirements-lint` and `just requirements-update` on the branch: pass, and
   `requirements-update` leaves `tiers/log.md` unchanged.
4. `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .`
   passes: the change adds no file under `requirements/tiers/`.
5. `just requirements-ids-check` on the branch, after `git fetch origin`: passes, and prints the
   number of refs compared.
6. `just check`, `just ci-static`, then `just preflight` (on Windows, its static and security
   stages; CI runs the others), pass.
7. Only the PR's first CI run can prove: `requirements-ids-check` in the Linux and Windows `static`
   jobs, on the forge's test merge, with the refs a `fetch-depth: 0` checkout has.

Host matrix (the scripts call Git; nothing depends on a configured value):

- Windows, Git for Windows: evidence 1, 2, 5, 6 locally, and the `static-windows` job.
- Linux: the `static` job (evidence 7).

## Questions for the Chief of Staff

- Q1. A branch stacked on an earlier version of this one, whose copied commits were since changed
  (for example a conflict resolved differently), is not recognised by `--cherry-pick` and would be
  reported as a collision on the ids they share. Accept this as a known false report (the fix is to
  restack the upper branch), or should the check also skip a ref whose shared id file has the same
  content on both sides?
