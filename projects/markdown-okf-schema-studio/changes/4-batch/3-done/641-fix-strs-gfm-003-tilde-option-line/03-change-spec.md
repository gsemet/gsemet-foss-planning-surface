# Fix the stale tilde option line of StRS-MDOKFSTUDIO-GFM-003

## Goal

The approved requirement StRS-MDOKFSTUDIO-GFM-003 ("A reader reads GitHub Flavored Markdown as on
GitHub, safely") still says, in its Path S1, that "a single tilde pair and tildes in code stay
literal". Since CR-635 `~x~` strikes, and since CR-639 a single tilde between two letters or digits
(`5~10`) stays text. The requirement must say what the Studio does, as SwRS-MDOKFSTUDIO-GFM-014
already does. The owner approved the change on 2026-12-18.

This is a requirements-only change: one line of one approved StRS, its approval stamp and a log
entry. No code, no test, no SwRS changes.

## Owner agreement (approved requirement changed)

- Requirement: StRS-MDOKFSTUDIO-GFM-003, `req_lifecycle: approved`, owner `gaetan@xeberon.net`
  (`default_owner_email`).
- Agreement: given by the owner on 2026-12-18 in the Chief of Staff chat, answers "Oui, approuvé"
  and "Ok pour le 003" (`01-intent.md`, `02-answers.md` item 1). This specification records it,
  as "Approved requirements" of `requirements/guidelines/project.guidelines.md` asks.

## What changes

### `requirements/tiers/strs/gfm/StRS-MDOKFSTUDIO-GFM-003.md`

1. Path S1, step 2, the option line of SwRS-MDOKFSTUDIO-GFM-014. Replace

   ```
      - Option SwRS-MDOKFSTUDIO-GFM-014 (boundary): a single tilde pair and tildes in code stay literal
   ```

   with

   ```
      - Option SwRS-MDOKFSTUDIO-GFM-014 (boundary): three or more tildes, a single tilde between letters or digits, and tildes in code stay literal
   ```

   Same indentation, same prefix `Option SwRS-MDOKFSTUDIO-GFM-014 (boundary): `; only the text after
   the colon changes, word for word as above (`01-intent.md`).
2. Frontmatter approval, per "Approved requirements": `approved_by` stays `gaetan@xeberon.net`;
   `approved_at` is set to the date and time of the change with its UTC offset (ISO 8601, for
   example `2026-12-18T15:00:00+01:00`), the time the coder makes the edit. `verified` is not
   edited by hand: `just requirements-update` regenerates it from `approved_by` and `approved_at`.
3. Nothing else in the file changes: title, `description`, `user_need`, Normative behavior,
   Preserved stakeholder intent, Rationale and constraints, the Mermaid diagram, Path S2, the
   scenarios, `derived_by` and the generated Links block stay as they are (`01-intent.md`: "The
   description stays unchanged. Nothing else changes.").

### `requirements/tiers/log.md`

A new `###` entry under the existing `## 2026-12-18` heading (no second date heading; the log
rules of `requirements/guidelines/project.guidelines.md`, "Log headings"). It says:

- the title names the change and the requirement, for example: `### StRS-MDOKFSTUDIO-GFM-003: the
  tilde option line follows SwRS-MDOKFSTUDIO-GFM-014; no SwRS changed`;
- Reason: the option line disagreed with SwRS-MDOKFSTUDIO-GFM-014 after CR-635 (`~x~` strikes)
  and CR-639 (a single tilde between two letters or digits stays text); the earlier 2026-12-18
  entry left it waiting for the owner;
- Approved requirement changed, with the owner's agreement of 2026-12-18 ("Oui, approuvé", "Ok pour
  le 003") recorded in the change specification: the old and the new option line, and the new
  `approved_at` stamp;
- Known limit, named, not fixed here: a real e-mail address whose domain starts with a digit
  (`ana@163.com`) is no longer linked (the CR-639 rule of SwRS-MDOKFSTUDIO-GFM-013);
- No SwRS, code or test change; known issues: none added, none removed.

The earlier 2026-12-18 entry ("Not changed: StRS-MDOKFSTUDIO-GFM-003 is approved ... waits for the
owner") is history and stays as written.

### `CHANGELOG.md`

No line. The guidelines ask a `## Unreleased` line only for a `feat` or `fix` change
(`.agents/guidelines/change-requests-lifecycle.guidelines.md`, "Code";
`.agents/guidelines/pull-request.guidelines.md`, "CHANGELOG line"). This change is a `docs`
change of the requirements with no user-facing effect, so the PR's Changelog checkbox says "No
user-facing change".

### Commit and pull request

- One `docs` commit (the project's recent requirements-only commits read `docs(requirements): …`),
  per `.agents/guidelines/git-commit-message.guidelines.md`, explicit paths only.
- The PR body follows `.github/PULL_REQUEST_TEMPLATE.md` and
  `.agents/guidelines/pull-request.guidelines.md`, and holds a section "Approved requirements
  changed" listing StRS-MDOKFSTUDIO-GFM-003 with the old and the new option line side by side; the
  agent that opens it requests the owner's review on the PR ("Approved requirements"). Test plan:
  Requirements "No behaviour change", Changelog "No user-facing change". Blast radius 1.

## Decisions (from `02-answers.md`)

1. Scope: only the one option line of StRS-MDOKFSTUDIO-GFM-003, plus the approval record and the
   log entry (owner, 2026-12-18).
2. No SwRS, code or test change; `just requirements-update` and `just requirements-lint` pass.
3. The known limit stays named, not fixed: real addresses whose domain starts with a digit
   (`ana@163.com`) are no longer linked (CR-639 gap). It is named in the log entry and in the PR
   body.
4. Shared file with other CRs: `requirements/tiers/log.md`. It is `merge=union`; after any rebase,
   `just requirements-update` puts the dates back in shape, and the coder reads the new entries
   against both branches (the log rules of the project guidelines).

## Out of scope

- Any change to SwRS-MDOKFSTUDIO-GFM-013, GFM-014 or any other SwRS, to code, tests, the CFM pages
  (`docs/cfm/`) or the writing skill.
- Linking addresses whose domain starts with a digit (the `ana@163.com` gap).
- Any other wording of StRS-MDOKFSTUDIO-GFM-003 (description, rationale, diagram, Path S2).
- The test titles that say "a single tilde pair" (`test/core/render/mystFeatures.test.ts`,
  `test/page/modules/toggleStrikethrough.test.ts`): they describe `~x~` correctly and stay.

## Evidence

1. `git diff origin/main -- requirements/tiers/strs/gfm/StRS-MDOKFSTUDIO-GFM-003.md` at the head
   under test shows exactly: the one option line replaced by the text above, `approved_at` changed,
   and the `verified.at` line regenerated to the same value; no other line.
2. `git grep -n "a single tilde pair and tildes in code" -- requirements/tiers/strs` at that head
   finds nothing; `git grep -n "three or more tildes, a single tilde between letters or digits, and
   tildes in code stay literal" requirements/tiers/strs/gfm/StRS-MDOKFSTUDIO-GFM-003.md` finds the
   one line.
3. The frontmatter of the shipped file at that head has `req_lifecycle: approved`,
   `approved_by: gaetan@xeberon.net`, an `approved_at` on 2026-12-18 or later with a UTC offset,
   and `verified.at` equal to `approved_at`.
4. `requirements/tiers/log.md` at that head has a single `## 2026-12-18` heading, and under it the
   new entry naming the owner's agreement of 2026-12-18, the old and new lines and the
   `ana@163.com` known limit.
5. `git diff --stat origin/main` lists only `requirements/tiers/strs/gfm/StRS-MDOKFSTUDIO-GFM-003.md`
   and `requirements/tiers/log.md` (plus any file `just requirements-update` regenerates; a change
   outside `requirements/` is a finding).
6. `just requirements-update` leaves no further diff after a second run, and `just
   requirements-lint` passes. `just preflight` passes (AGENTS.md "Completion gate"; on Windows its
   static and security stages, CI runs the others).
7. The PR body has the "Approved requirements changed" section and the owner is requested as
   reviewer.

## Questions for the Chief of Staff

None. The answers and the project guidelines settle every point (the `approved_at` value follows
the "Approved requirements" rule: the time of the change).
