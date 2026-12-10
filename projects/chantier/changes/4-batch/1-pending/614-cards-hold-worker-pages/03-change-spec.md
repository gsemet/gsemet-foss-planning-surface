# Change Specification: put the pages every worker reads into its card

## Goal

Simpler cards and less context (the user, 2026-12-10: « S'il reste du nettoyage il faut le lancer
maintenant »). In the cost eval's run 11 (`evals/results/cost-real-foreman-2026-12-09-run11.json`)
18 Verifiers out of 18 read `help verifier-description`, 17 read `help pr-images`, 11 Inspectors
out of 11 read `help inspector-audit`, and `help worker-shell` was read 16 times. That is start
text placed behind an extra call, not a rare case. This CR moves it into the cards that read it
every time, and trims `worker-shell` to what no card or the floor already says.

Scope: the section "CR A" of `intake/fable-recheck.md` (answer cards-pages-Q1), nothing more.

Expected gain (estimate, to be confirmed by the batch's closing cost eval): about 45 `help` calls
fewer per run (89 requests down to about 45, under the target of 60) and about 60,000 characters
fewer read. The Verifier's brief grows by about 1.5 KB and the Inspector's by about 0.8 KB: this is
wanted, that text is read anyway.

## What changes

All paths are under `skills/chantier/` unless named otherwise.

### 1. Inspector: `inspector-audit` enters `references/inspector.md`

- The three bullets of `references/topics/inspector-audit.md` (`pr-body.md`, matrix, carry) become
  a short section of `references/inspector.md`, placed with the judging rules (before `Never:`),
  under no "rare" wording: they apply to every round. Every rule of the page is kept (table below).
- The line `Rare cases: $CHANTIER help inspector-audit (…)` is removed from `inspector.md`.
- `references/topics/inspector-audit.md` is deleted and its `inspector-audit` entry removed from
  `references/topics.json`.

### 2. Verifier: `verifier-description` and the look of `pr-images` enter `references/verifier.md`

- The rules of `references/topics/verifier-description.md` enter `references/verifier.md` as a
  section on the PR description pass, condensed to what the Verifier judges. Every rule is kept
  (table below); the wording may be shortened, not the rule.
- The look at an image, as the Verifier uses it (on its own captures and on the images the PR
  carries), enters `verifier.md` in a few lines: what the username and the home folder are (both
  forms of the username, the home folder in any form, inside a longer path too), that a scratch
  project under `work/scratch` sits under the home folder, opening the image as an image, a failing
  capture of its own captured again with made-up paths and none kept meanwhile, and a PR image that
  fails the look is `NOT VERIFIED` with `verify.md` naming it. The Driver's parts of
  `pr-images` (the user's own screenshot, a leak found after an upload, "the Verifier's that fails:
  ask the Verifier again", upload kinds) stay only in the page.
- Target for sections 2's two pieces together: about 1.5 KB of card text (the recheck's aim), for
  3.8 KB of pages today.
- `references/topics/verifier-description.md` is deleted and its entry removed from `topics.json`.
- `references/topics/pr-images.md` stays as a page, unchanged, for `cr-driver`, `stack-driver`,
  `qa-driver` and `release-driver`; `verifier` is removed from its `roles` in `topics.json`.
- The Verifier's other pages stop sending it to `pr-images`: `references/topics/verifier-before-after.md`
  ("give each the look (`help pr-images`)") and `references/topics/verifier-scratch.md` ("(`help
  pr-images`)") point at the look in the Verifier's card instead.
- The `Rare cases:` line of `verifier.md` keeps `verifier-scratch`, `verifier-delta-matrix` and
  `verifier-before-after` (they depend on the pass asked) and drops `verifier-description` and
  `pr-images`.

### 3. `worker-shell`: trimmed, and the cards say when to read it

- `references/topics/worker-shell.md` loses what the `Shell:` line of the cards and the floor
  already say:
  - bullet 2, "A `$CHANTIER` that cannot run is a stop (floor 4)": the floor holds it; the page
    keeps only what the floor does not ("end your turn with its error as text"; a missing skill or
    tool is not a stop: say so in your notes, never work around it by another means);
  - bullet 3: "Write `$CHANTIER` out", "no leading assignment (`X=1 cmd`)", "no `cd` into a CR
    folder", "`git -C <worktree>`, absolute paths" are on the `Shell:` line; the page keeps only
    what the line lacks: `Set-Location` and `pushd` count as `cd`, alone or chained, at any stage;
    `gh --repo`, `glab -R`; on Windows a process inside a folder keeps it from being moved;
  - bullet 7 (the Write or Edit tool for `01-intent.md`, `02-answers.md`, `03-change-spec.md`,
    `work/specifying`): `spec-writer.md` already says it for the one of those files a worker writes
    (`03-change-spec.md`); the other three are written by sessions, which read `session-shell`.
    The bullet goes, and the `topics.json` trigger loses "a CR file to write (the CLI counts grill
    work by the Write tool)".
  - The other bullets stay as they are (no wait or polling, a probe stopped by its id, a gate shell
    stopped with `gate <cr> --stop`; read before overwrite, edit rather than rewrite, UTF-8 and BOM;
    a raw log's place; the language of repository text).
- In the ten cards that carry the `Shell:` line (`coder.md`, `conflict-resolver.md`,
  `debugger.md`, `demo-explorer.md`, `inspector.md`, `investigator.md`, `verifier.md`,
  `retro-critic.md`, `spec-critic.md`, `spec-writer.md`), the ending "rare: `help worker-shell`"
  becomes a short "when": read `help worker-shell` before a wait or a background task, a file to
  overwrite, or a raw log to keep. The same words in the ten cards, as today.

### 4. Tests (`skills/chantier/scripts/cli/tests/`)

- `test_help_topics.py`:
  - `_FIGURES`: remove `inspector-audit` and `verifier-description`; set `worker-shell` to its new
    printed size, rounded up (the existing rule: a figure set in the same PR);
  - `CUT_FROM`: drop its `inspector-audit` and `verifier-description` keys (their figures no longer
    exist), keep the other two;
  - `test_the_verifier_names_pr_images_for_the_look_of_an_image` is replaced by a test that the
    Verifier holds the look itself: `verifier.md` holds the look's pinned phrases (the username's
    two forms, the home folder in a longer path, open the image as an image, `NOT VERIFIED` for a PR
    image that fails); `verifier.md`, `topics/verifier-before-after.md` and
    `topics/verifier-scratch.md` name neither `pr-images` nor `pr-extras`; `verifier` is not in
    `pr-images`'s roles and the four Drivers still are;
  - a new test, read at the head under test from the shipped files: `inspector-audit` and
    `verifier-description` are no topic and no file under `references/topics/`, and each rule of
    the two removed pages is found in its card by a pinned phrase (the table below gives one per
    rule); `worker-shell.md` no longer holds "Write `$CHANTIER` out" nor the Write tool bullet, and
    still holds `Set-Location`, `gh --repo` and the gate's `--stop`.
- `test_brief_bytes.py`: `inspector` and `verifier` raised to their new measure, rounded up to the
  next 100; the ten cards whose `Shell:` line changed set to their measure if it moved past; the
  module's docstring gains one sentence naming this CR's raise ("the Inspector's and the
  Verifier's by the audit and description pages their cards now hold").
- `test_help_pages.py`: `MIN_POINTERS` (360) needs no change (479 pointers today; this CR removes
  fewer than ten).

### 5. Docs

- `docs/protective-rules.md` rows that name `topics/pr-images.md` (P8/A16/D3, A17) stay true: the
  page keeps those rules. No row names the two removed pages; none changes. If a row is found
  naming them at the tested head, its home moves to the card.
- `docs/incidents.md` line 72 links `topics/worker-shell.md` for a worker's background task: that
  bullet stays, so the link stays true.

## Rules of the removed pages and their new place

Each line is a rule that must be found in its new home (the new test pins one phrase per line).

| page | rule | new home |
|---|---|---|
| inspector-audit | On a CR's round, read `<work folder>/pr-body.md` with the diff | `inspector.md` |
| inspector-audit | Audit it against the project's PR template and rules, else `pr-template.md`'s audit list | `inspector.md` |
| inspector-audit | For a grilled CR, `02-answers.md` (the work folder's parent) for Human decisions | `inspector.md` |
| inspector-audit | A missing `pr-body.md` is `blocking` | `inspector.md` |
| inspector-audit | A failed item is `blocking` only as `pr-template.md`'s "Blocking:" line or the project's rule says, else `minor`, as `pr-body.md: <section>: <fault>; <words to change>` | `inspector.md` |
| inspector-audit | A host and default matrix the spec or prompt names needs per cell a test or check in the diff running its real flow; none, or one on a hand-built record or configuration, is `blocking` | `inspector.md` |
| inspector-audit | Given a move, review only what it changed: `git range-diff` for a rebase or restack, the diff for a resolved conflict | `inspector.md` (merged with the card's "After a move" sentence) |
| verifier-description | The description as posted is a claim | `verifier.md` (already said: "The PR's description … is a claim too") |
| verifier-description | `NOT VERIFIED` when it does not render (breaks, sections, fold, images that resolve; an empty section left out is no fault) | `verifier.md` |
| verifier-description | … when it differs from the diff at the pushed head (a claimed change missing, a delivered one unmentioned) | `verifier.md` |
| verifier-description | … when a claim stated as fact has no proof, a checked box with no recorded proof, a `STALE` mark left, a proof the head moved past | `verifier.md` |
| verifier-description | … when a gap is left out (an `**UNVERIFIED:**` claim, a pair `before-after.md` says was not captured, a failed claim accepted) | `verifier.md` |
| verifier-description | … when a decision is invented or dropped, or a ticket of an `issue:` line is missing | `verifier.md` |
| verifier-description | … when the Review box is checked or says approved with no Driver's note of an approved pass at its SHA (`$CHANTIER log <cr>`: reviewed `head`, `committed as`, the move's head, `carried from`) | `verifier.md` |
| verifier-description | … when an image fails the look, or a project rule refuses the PR for the fault | `verifier.md` |
| verifier-description | Every other fault leaves the verdict (the list of wording faults) and is written `Wording: <section>: "<as posted>" -> "<replacement>"`, with one reply line `Wording: <count>, in <file>` | `verifier.md` |
| verifier-description | Given only the description, check only it | `verifier.md` |
| verifier-description | A `NOT VERIFIED` description cancels an earlier `VERIFIED` at that head until a later pass says `VERIFIED` | `verifier.md` |
| pr-images (the Verifier's part) | The username: login name and last part of the home folder's path, check both | `verifier.md` |
| pr-images (the Verifier's part) | The home folder in any form, inside a longer path too; a scratch project under `work/scratch` is under it | `verifier.md` |
| pr-images (the Verifier's part) | Open the image as an image and look for both; none kept until it passes; yours that fails is captured again with made-up paths | `verifier.md` |
| worker-shell bullets 2-3 (parts removed) | `$CHANTIER` that cannot run is a stop; `$CHANTIER` written out; no `X=1 cmd`; no `cd` into a CR folder; `git -C`, absolute paths | floor 4 and every card's `Shell:` line (unchanged) |
| worker-shell bullet 7 | Grill files written with the Write or Edit tool | `spec-writer.md` (unchanged) for the worker's file; `session-shell` for the sessions |

Note: the Verifier's reply format gains no line beyond the existing `Wording:` line the page
already asked for; the card's ten-line limit stays.

## Out of scope

- The CR Driver's path pages (recheck CR B), the size totals and the `review_by` mark (CR C),
  `pr-template.md`'s split (CR D): their own CRs.
- `verifier-before-after`, `verifier-delta-matrix`, `verifier-scratch` stay pages (they depend on
  the pass asked), but for their `pr-images` pointer.
- `pr-images` stays a page for the four Drivers, unchanged in text.
- `chief-of-staff.md`, `cr-driver.md` and any steering card: not touched (five CRs of batch-35
  already change `chief-of-staff.md`).
- The agent files under `agents/` and `com.github.copilot/agents/`: unchanged (the cards are
  references).
- No CLI code changes.

## Evidence

- `just check-changed <base>` and the PR's `check` jobs green, `test_help_topics.py`,
  `test_brief_bytes.py` and `test_help_pages.py` included (their figures read the shipped files at
  the head under test).
- The new test of section 4 proves each rule of the table is in its card and the two pages are gone.
- `chantier help --for verifier` lists `worker-shell`, `verifier-scratch`, `verifier-delta-matrix`,
  `verifier-before-after` and no `verifier-description` or `pr-images`; `chantier help --for
  inspector` lists `worker-shell` only; `chantier help pr-images` still prints the page whole.
- The Verifier's and Inspector's brief sizes before and after (`brief-bytes role=… bytes=…`
  printed by `test_brief_bytes.py`), and the printed size of `help worker-shell` before and after,
  stated in the PR.
- A change to the cards only: the long gate `scenario` (AGENTS.md: a change to the cards passes
  it before its PR).

## Questions for the Chief of Staff

None. The grill's one answer sets the scope to the recheck's section; the choices above (which
parts of `pr-images` the Verifier keeps, the removal of `worker-shell`'s Write tool bullet as
already held by `spec-writer.md`) follow the recheck's "reduced to what it judges" and "remove what
the card and the floor already say". If the Chief of Staff reads either differently, say so before
the round.
