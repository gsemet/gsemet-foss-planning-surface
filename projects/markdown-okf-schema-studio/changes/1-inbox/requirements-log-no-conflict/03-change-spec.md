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
   `tiers/log.md`, and the result still passes `okfreq lint --check`.
2. A check fails, before any rebase, when a requirement id that the branch adds is also added by
   another branch, and names both branches.
3. The requirements tooling works as before: `just requirements-lint`, `just requirements-update`,
   `just requirements-report`, `okfreq new` and `okfreq retire`.

Source: the owner-approved plan of 2026-12-06 (wave 2, cost), `intake/request.md`. Budget: 2
rounds.

There is no `01-intent.md` or `02-answers.md` for this CR. Every choice below comes from the
request, the repository's rules or facts read in the repository. Each choice the request leaves
open is a question at the end, not a decision.

## Facts this specification relies on

- `.gitattributes` has `* text=auto eol=lf`, the CRLF fixture rules, the LFS rules and `vendor/**`;
  nothing for `requirements/`.
- The log format is a rule: `## YYYY-MM-DD` headings, newest first, one per date; topics are
  `### Topic` sub-headings (`requirements/guidelines/project.guidelines.md`, "Log headings";
  `requirements/guidelines/requirements.guidelines.md`, the bundle rules). `okfreq lint --check`
  (part of `just requirements-lint`, a step of `just check`) fails with `W5` on a heading that is
  not a date and `W18` on a repeated date or a date out of newest-first order.
- okfreq requires the log to be the single file `tiers/log.md`: `log.md` is a reserved file name
  that must be at the bundle root, and `load_requirements` reads every other `*.md` under
  `requirements/tiers/` (except `index.md`, `_schema/` and `guidelines/`) as a requirement with an
  `id` in its frontmatter. A folder of entry files inside `requirements/tiers/` would therefore
  break `okfreq validate`. `okfreq retire` appends to `tiers/log.md` itself.
- A requirement's file is named after its id (`requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-138.md`).
  Two branches that create the same id therefore add the same path; `okfreq new` allocates the
  number after the highest one used on the branch, so two branches from the same base get the same
  number. The constitution (section 1) forbids hand-allocated ids: a collision is fixed with
  `okfreq new` on one side and the markers followed.
- A trial of the built-in `merge=union` driver on a copy of the log format (scratch repository,
  `git rebase`, Git for Windows): two branches that each add a `### Topic` under the same new date,
  or one under a new date and one under an existing date, rebase without a conflict and keep one
  date heading; the blank line between the end of one entry and the next `### ` heading was lost.
  `merge=union` also keeps both versions of a line that both branches edited, without telling
  anyone, and puts one branch's lines before the other's whatever their dates, so two branches
  that add two different new dates can give an out-of-order log (`W18`).
- CI checks out with `fetch-depth: 0` in the `static` jobs (`.github/workflows/ci.yml`), and
  `just ci-static` runs `just check-no-merge-commits` with the base from `_merge-check-base`; the
  same base resolution exists for a new Git-only check.

## What changes

### 1. The log merges without a conflict

Mechanism: one of the two the request names; question Q1.

- Option A, `merge=union`: one line in `.gitattributes`,
  `requirements/tiers/log.md merge=union`, with a comment above it in the style of the file's
  other comments (why: parallel changes each add an entry; what it does not cover: a line both
  branches edit keeps both versions). Plus a normaliser for what union leaves behind (question Q2):
  a script `scripts/requirements_log.py` that reads `tiers/log.md` and, in place, merges repeated
  `## YYYY-MM-DD` sections into one, orders date sections newest first (keeping the order of the
  `###` entries inside a date), and restores one blank line before each heading; it changes no
  other text. `just requirements-update` runs it before `okfreq update-coverage`, so the command
  every change already runs after a rebase fixes the log; `just requirements-lint` runs it with
  `--check` (read-only, fails and names the line) so `just check` reports a log it would change.
- Option B, one file per entry: entries live in their own files outside `requirements/tiers/`
  (okfreq reads every Markdown file there as a requirement) and a script assembles
  `tiers/log.md`. `tiers/log.md` is then a generated file, and a generated file still conflicts on
  rebase (as the generated indexes do today, per
  `.agents/guidelines/stacked-prs.guidelines.md`); the conflict is resolved by regenerating, not by
  reading. It also changes the authored-history rule of the guidelines (the log "is authored
  history: lint must never regenerate or overwrite it") and `okfreq retire`, which writes to
  `tiers/log.md` directly. This specification describes Option B only to this level; if Q1 picks
  it, the specification is completed before the batch.

### 2. Requirement id collisions between branches are found before a rebase

- A script `scripts/check_requirement_ids.py` (Git only, no network, no forge API; Python run by
  `uv run --no-sync --group requirements python`, like `scripts/check_main_paths.py`):
  - lists the requirement files the branch adds: `git diff --name-only --diff-filter=A
    <merge-base(BASE, HEAD)>..HEAD -- requirements/tiers/strs requirements/tiers/swrs`, read as ids
    from their file names (and checked against the frontmatter `id`);
  - for each other branch in the set of question Q3, lists the files that branch adds since its own
    merge-base with BASE, and also the files that BASE itself added since the branch's merge-base;
  - fails when an id appears on both sides, with one line per collision:
    `check-requirement-ids: <ID> is also added by <ref> (<commit>); renumber one side with okfreq new and follow its markers`,
    then `check-requirement-ids: FAILED`; otherwise `check-requirement-ids: passed`;
  - fails, with the same fetch hint wording as `scripts/check-no-merge-commits.sh`, when BASE does
    not resolve;
  - skips HEAD's own branch and any ref that points at a commit already in HEAD's history.
- A justfile target `requirements-ids-check BASE="origin/main"`, with a one-line comment in the
  justfile's style, that runs the script.
- Where it runs: question Q4.

### 3. Guidelines and docs say how it works

- `requirements/guidelines/project.guidelines.md`, "Log headings": one or two sentences on how a
  parallel change keeps the log valid (Option A: add entries as before; after a rebase,
  `just requirements-update` merges repeated dates). No process role and no process document named
  there (constitution section 8; `test/build/test_guideline_isolation.py` checks it).
- `.agents/guidelines/stacked-prs.guidelines.md`, line 6: the log no longer makes independent PRs
  conflict; the generated indexes still do (if Option A).
- `AGENTS.md`, "Main targets", requirements line: add `just requirements-ids-check [BASE]`.
- `requirements/tiers/log.md`: no entry. This change touches no requirement (see "Out of scope"),
  and the guidelines ask for a log entry only after substantive requirement changes.

## Out of scope

- The generated index blocks (`requirements/tiers/swrs/<scope>/index.md` and others): they still
  conflict on rebase and are still resolved by `just requirements-update`.
- Renumbering automatically on a collision: the check reports; a person or agent renumbers with
  `okfreq new` and follows the markers.
- Any change to okfreq itself (the `okf-schema` package) or to the chantier tool.
- Rewriting existing log entries, except what the normaliser of Option A changes on its first run
  (expected: nothing, since the current log passes `W5`/`W18`; any change it makes is listed in
  the PR).
- Collisions of other numbered ids (visual scenario ids `v35`-`v38`, lock numbers) seen in the same
  rebase of CR-528.
- A new SwRS: the change is build tooling for developers and touches no behaviour of the
  extension; question Q5.

## Evidence

Each item is a test or a command the PR's Test plan lists with its result. Tests that guard a
shipped file read that file at the head under test.

1. `test/build/test_requirements_log.py` (Option A), added to the pytest list of
   `just release-tests` in the justfile:
   - builds a scratch Git repository whose `.gitattributes` is the repository's own file read at
     the head under test (not a copy), with a log made of the first sections of the repository's
     `requirements/tiers/log.md`; two branches each add an entry under the same new date: `git
     rebase` exits 0 with no conflict marker, and after the normaliser the log has one heading per
     date and gives no finding from `okf_schema.validator.log_heading_findings` (`W5`, `W18`);
   - same with one branch adding a new date and the other an entry under the existing newest date;
   - same with two branches adding two different new dates, rebased in the wrong order: the rebase
     has no conflict, the normaliser puts the dates newest first;
   - the normaliser run on the repository's `requirements/tiers/log.md` at the head under test
     changes nothing (`--check` passes);
   - a prepared text, named as such because the shipped log cannot hold it: a log with a repeated
     date and a missing blank line is fixed, and `--check` on it fails naming the line.
2. `test/build/test_check_requirement_ids.py`, added to the same list: a scratch repository with a
   base and two branches that each create `requirements/tiers/swrs/diagrams/SwRS-MDOKFSTUDIO-DIAG-900.md`
   (the CR-528/CR-535 case): the script fails with the collision line naming the other ref; with
   different ids it passes; when BASE already holds the id (the other branch merged), it fails; an
   unresolved BASE fails with the fetch hint; HEAD's own ref and refs already in HEAD's history are
   skipped.
3. `just requirements-lint` and `just requirements-update` on the branch: pass, and
   `requirements-update` leaves `tiers/log.md` unchanged (Option A).
4. `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .`
   passes: the change adds no file under `requirements/tiers/`.
5. `just check`, then `just preflight` (on Windows, its static and security stages; CI runs the
   others), pass.
6. Only the first CI run of the PR can prove: the check in the Linux and Windows `static` jobs
   (if Q4 places it there), with the refs a full-history CI checkout has.

No host or default matrix: nothing here depends on the host or on a configured value, except
Git for Windows versus Linux Git, which the two `static` jobs cover.

## Questions for the Chief of Staff

- Q1. Which mechanism: Option A (`merge=union` plus a normaliser) or Option B (one file per entry,
  `tiers/log.md` assembled)? The facts above favour A: B keeps a conflict on the assembled file and
  changes the authored-history rule and `okfreq retire`. Does GitHub's own merge (rebase merge,
  `gh stack merge --rebase`) need to honour `merge=union`, or is it enough that local rebases
  (where the conflicts happen today) do?
- Q2. With Option A, is the normaliser wanted (repeated dates, date order, blank lines), and is it
  right to run it inside `just requirements-update`? Without it, `merge=union` alone still avoids
  the conflict but some rebases give a log that `okfreq lint --check` refuses (`W18`).
- Q3. Which branches does the collision check compare with: every remote-tracking branch
  (`refs/remotes/origin/*`), only the batch branches (`origin/chantier/*`), or another list? The
  check reads local refs only, so it is as fresh as the last `git fetch`.
- Q4. Where does the check run: as a step of `just check` (every local check and `ci-static`, both
  OSes), only in `just ci-static` next to `check-no-merge-commits`, or only on demand? In CI a pull
  request's checkout sees the other branches only if they are pushed.
- Q5. Confirm that no SwRS is needed: these checks guard the development process, not a behaviour
  of the extension. Some build scripts do carry markers (`scripts/package_secret_scan.py`,
  `scripts/changelog_refs.py`), because what they guard ships.
- Q6. Should a line that both branches edit in an existing log entry be detected (union keeps both
  versions silently), or is that rare enough to name as a limit in the guideline sentence?
