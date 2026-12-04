# CR-569 investigation (head 33a8fb0f, which holds CR-568)

Read only. The worktree is unchanged and clean. No `uv sync` in the main checkout. Every `uvx` and `uv run` of mine used a throwaway `UV_CACHE_DIR` under `work/scratch/investigate` (builds deleted after, helper scripts kept).

**Verdict:** the specification can be built as written, docs and pins only. One thing it does not mention will turn `just check` red (A1). Six points are not borne out by the code or cards as stated (B).

## A. Read first

1. **The Chief of Staff brief has 20 bytes left.** `tests/test_brief_bytes.py` caps it at `9_400`; it measures **9,380** at this head. The card line `chief-of-staff.md:35` must grow (my draft: +144 bytes). Raise the figure (9_600 holds the draft) and add the reason to the module docstring, as each earlier raise did. The specification does not name this file. The Foreman's brief (6,907 of 7,000) is not touched.
2. **`DOC_CHECKS` matches raw text** (`evals/kit/dry_run.py:2496-2500`, no whitespace flattening). A pinned phrase must sit on one line of the hard-wrapped runbook. `uv sync --locked --check --project <this checkout>` is already pinned through `NEW_AUDIT`, so it cannot tell the launch step from the audit: pin a launch-only text too (`uvx --from <this checkout>`; in the README, `python -P -c`).
3. **The user's environment already sets `UV_CACHE_DIR` to the shared cache.** Each proof call must override it itself. Under `work/scratch` a clone also needs `git -c core.longpaths=true`.

## B. Not borne out as stated

1. **"named with its PID and the command that stops it, as `sync-checkout.md` says"** (section 1, step 2 of the preparation). `sync-checkout.md` gives a stop command only for a server `webui` started (no `--seat`). Another session's seated board or a watcher is only waited on. So the README step has to give the command itself (`taskkill /PID <n> /T /F`, `kill <n>`), for the user to run by hand, and must not say the card supplies it for every board. `topics/board-restart.md` agrees: a board's stop command is never run by the session.
2. **The check command is not spelled as `plugin_launch` spells the path.** `launch.py:122-125` uses forward slashes **and double quotes**. The specification's block is unquoted: run on a path with a space it fails (`Distribution not found`, exit 1). Quoted in both places it passes. Choose: ship `"<this checkout>"` quoted (my advice; allowed, since it did not run as written for such a path), and pin the same spelling. The evals README's other commands are unquoted.
3. **`sync-checkout.md` says "go on" where the launch must stop.** Step 4 says "go on unsynced"; the last paragraph says an ordinary failure at a batch's start or after a merge lets you go on. The new first-paragraph sentence must say explicitly that before an eval's launch a pending or failed sync means the operator does not start.
4. **The run 7 note is a little too wide.** Borne out: the sessions and the board ran the stale build (the operator too: 38 `uvx --from` shell calls, 0 of the dev form, although `evals/README.md:204` says the operator uses the dev form). Not borne out for the kit: `setup.py:452` (`chantier init`) and the audit, its cost child included, run from `.venv`, which is the head's code. Advice: say "the CLI the run's sessions and board ran". Also give the date of the build: **2026-12-02** 15:59Z, the day before the run.
5. **The holder list is not "processes running from the checkout".** `name-env-holders` lists processes under `<plugin root>/.venv` only. A board or watcher started by `uvx --from <checkout>` (a sandbox's, another project's) runs from uv's cache: it does not block the sync, and after CR-568 it reads the checkout's source. The "no board left running" step (ports, `server.json` of the old workspace) is what covers an earlier run's board.
6. **The check proves what sessions run only when the host loads the plugin from the checkout.** True here (directory marketplace; every `uvx --from` of run 7's shell calls named the checkout). A host that runs a plugin copy would run that copy, which the check does not look at. Advice: one more line in the README's "does not cover".

Two smaller points:
- **No allow rule covers the check.** P10's rule is `uvx --from "<plugin root>" chantier *`; the check runs `python`. On T3 Code or in auto mode it may be prompted or refused. A refusal stops the launch and is reported (floor 9). No code or settings change is in scope: have the README say the owner may be asked.
- On Claude Desktop the **user** runs the preparation, while `sync-checkout.md` is written for "the session that syncs" and names `$CHANTIER host` rows. The README step should still read for a person: no session, so no own board to offer to stop.

## C. Borne out

- **CR-568's build** (`scripts/hatch_build.py`, `pyproject.toml`): `uvx --from <clone>` installs `_chantier_checkout.pth` plus the dist-info, no code. The `.pth` appends the clone's `skills/chantier/scripts/cli/src`, and the served folder is that source. A source with no `.git` (the export) gets a copy in `<cache>/archive-v0/…/site-packages/chantier`. A source under a folder with `CACHEDIR.TAG` also gets a copy (read, not run).
- **The check command as written** (path with no space), uv 0.13.6, Windows, bash and Windows PowerShell 5.1:

| Case | Result (bash) | PowerShell |
| --- | --- | --- |
| from the clone | exit 0, clone source | same |
| from the export | exit 0, folder in the throwaway cache | same |
| tracked `cli.py` edited in the clone | exit 1, `['cli.py']` | same |
| same, run from the clone's `…/cli/src` | exit 1 | not run |
| control without `-P`, from there | **exit 0, wrong pass**: `-P` is needed | not run |
| back to equal | exit 0 | same |
| extra file in the installed package | exit 1, named | not run |
| file missing there | exit 1, `['rails.py']` | not run |
| argument folder absent | exit 1, `FileNotFoundError` | not run |

  `core.autocrlf=true` here: clone and `git archive` export are equal byte for byte. The run leaves the clone's `git status` clean.
- **Run 7's report note:** `git diff --quiet 882959a 55ae4bba -- skills/chantier/scripts/cli/src` exits 0. The folder that run 7's `server.json` names as `source` still exists in the shared cache (read only): made 2026-12-02T15:59Z, equal to `882959a` and `55ae4bba` (line endings aside), 25 files differ from `36f7d4b`.
- The card line, `main-checkout.md` step 1 and the `MAIN_CHECKOUT` pin read as the specification says.
- Baseline: `test_card_homes`, `test_launch_modes`, `test_command_names`, `test_brief_bytes`: 72 passed. `just check` and `just eval-dry-run` not run.

## D. Files and the smallest change

| File | Where | Change |
| --- | --- | --- |
| `evals/README.md` | 47-51 "The steps … in order" | list the sync and build check |
| | 93-102, Preparation row (95) | T3 Code: sync and check are part of it; a stop takes its own yes |
| | 108-118 | "the owner's yes … covers … them all … two limits": a process stop is not covered |
| | 119-162, numbered steps | new step before "The sandbox": steps 3, 4 become 4, 5. No other text cites the numbers |
| | 127-132, step 2 | reword (B1); the launching session's restarted board is not an earlier run's |
| | 229-245 "A merge" | the operator never tells its Foreman to hold the workspace's checkout still |
| | 318-331 staged campaign | same launch step, with a link (anchor `#a-sandbox-campaign`) |
| `evals/real-foreman/RUNBOOK.md` | 25-42 (Desktop), 44-55 (T3 Code, "The yes covers the whole preparation", "no board left running") | launch step text and README link |
| `evals/real-direct/RUNBOOK.md` | 18-24 | same; its Desktop part too |
| `evals/full/RUNBOOK.md` | 26-55; the preparation list at 47-49 says "no board left" | same, and word "no board left" as the README does |
| `evals/claude-planted/RUNBOOK.md` | 39-55 "Start" (the Audit row at 62 stays) | same |
| `evals/ticket-summary/RUNBOOK.md` | 28-32 "Setup, by the operator" | **needs the pointer**: it lists its own preparation, run by the operator, while the new step comes before the operator starts |
| `evals/copilot/RUNBOOK.md` | | none: it lists no preparation of its own |
| `skills/chantier/references/chief-of-staff.md` | 35 | new sentence (A1) |
| `…/topics/main-checkout.md` | step 1 (line 6) | keep verbatim the four texts `test_card_homes.py:318-321` pins |
| `…/sync-checkout.md` | line 3 | moment and "operator does not start" (B3); name no `gh`/`glab`; keep line 4 of the steps starting `4. With any holder` |
| `AGENTS.md` | 350-351 (moments), 362 (never run) | moment and the one exception |
| `CONTRIBUTING.md` | 83-87 and 262-268 | both copies: moment and exception (the second has no moment list yet: add it). Leave the CR-568 paragraph after 268 byte for byte (`test_launch_modes.py` pins it) |
| `evals/results/real-foreman-2026-12-03-run7.md` | after line 7 | the dated note (B4) |
| `skills/chantier/scripts/cli/tests/test_card_homes.py` | 299-328 | new pins. `MAIN_CHECKOUT` matches raw text per card; the `help main-checkout` page is flattened |
| `…/tests/test_brief_bytes.py` | `BRIEF_BYTES["chief-of-staff"]`, docstring | A1 |
| `evals/kit/dry_run.py` | 2459-2465 `DOC_CHECKS`; case summary line 44 and its return string | launch texts for the README and four runbooks |

Not to change: the five `SKILL.md` launch paragraphs (they say "wherever the cards name one"), `docs/web-board.md`, the host JSON, any CLI code. `docs/protective-rules.md` B19 quotes texts that stay.

## E. Risks

- CLI `src/` untouched, so only the brief size is a derived value (searched: no other size cap on these cards or docs).
- Cards change: the ubuntu `just scenario` job is owed; the eval kit changes: `just eval-dry-run`. Stack batch: the Windows long gate is owed by the top of the stack part only (`AGENTS.md`).
- The check prints the served folder, which holds the home folder: mask it in every shown output. A failure's traceback shows paths too.
- A first `uvx` in an empty cache downloads packages (network).

## F. Questions for the user

None. B2, B4 and B6 are wording choices for the Driver, taken with the cautious default.

## G. Evidence plan

Kind: docs, cards and text pins; nothing visual, no screenshot.
- **Pins, before and after:** the new `test_card_homes.py` pins and `dry_run.py --case audit-cost-no-uv` red on the base's docs, green at the head.
- **Build check:** copy the command from the shipped README; fill only the placeholders. Throwaway `UV_CACHE_DIR`, clone and `git archive` export of the head, bash and PowerShell, the specification's cases (table in C); log with paths masked.
- **Report note:** the `git diff --quiet` line and its exit 0.
- **Brief size:** `pytest -s test_brief_bytes.py -k chief-of-staff` prints the new byte count.
- `just check`, `just eval-dry-run`, the ubuntu scenario job at the PR's head.
- **Cannot be shown:** a real eval launch (a new run is out of scope), so the stop-and-restart of a board on the user's yes, and whether the host prompts for the check command.
