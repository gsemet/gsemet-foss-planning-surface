# An eval launch syncs the frozen checkout and names which one is frozen

## Goal

An eval launched from chantier's checkout can finish unattended, runs the code it says it
tests, and moves the checkouts it should.

Eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03) shows three traps:

- Its audit starts with `uv sync --locked --check`. The check was red, and the sync was blocked
  (os error 32 on `.venv\Scripts\chantier.exe`) by a board and watchers running from the
  checkout. The audit waited about 5 hours for the user.
- The operator told the sandbox's Foreman "The main checkout must not move for the run's
  length". That sentence is meant for chantier's own checkout. The Foreman never
  fast-forwarded the sandbox (rail J26).
- `uvx --from <checkout>` served a stale cached build while the head under test was `36f7d4b`.
  The run's CLI was old.

Docs, runbooks, cards, and the text pins that guard them. No CLI code (Q1).

## Order

This CR runs after CR-568 `plugin-mode-uvx-build-stays-stale-when-c` (`order after`, Q6). Write
against the head that holds it.

With CR-568, the plugin build of a git checkout holds no copy of the code, only a `.pth` file that
points at the checkout's `skills/chantier/scripts/cli/src`. The installed `chantier` package then
lies in the checkout, not in uv's cache. CR-568 documents no rebuild step, so the launch step
names none.

## What changes

### 1. The launch preparation (`evals/README.md`)

In "A sandbox campaign", "Preparation, before the run", add one step before `sandbox.py` and
`setup.py`. It applies to every host: the Chief of Staff runs it on T3 Code, the user on Claude
Desktop. It runs after the checkout is at the head under test and before the operator starts.
The launch goes on only when all of it passes.

1. **The head.** `git -C <this checkout> rev-parse HEAD` is the head under test, and
   `git -C <this checkout> status --porcelain --untracked-files=no` prints nothing.
2. **The sync.** Follow
   [`sync-checkout.md`](../skills/chantier/references/sync-checkout.md) with this checkout as
   the plugin root: check, list the holders, sync only with none. Then
   `uv sync --locked --check --project <this checkout>` must exit 0. While the sync is pending,
   or on any other failure, the operator does not start.
3. **Processes running from the checkout** (Q2). None is stopped without the user's yes. The
   session that started the run's launch stops only its own board and watcher, on that yes, as
   `sync-checkout.md` says (when, what the offer says, how to stop them). The yes to launch the
   run does not cover this stop. Any other holder is named to the user and waited on. After a
   stop, that session starts its board and watcher again, as `sync-checkout.md` says, whatever
   the sync's result. The launch has no rule of its own for when the stop is offered (Q9): it
   waits as `sync-checkout.md` says.
4. **The served build** (Q4, Q11). The code that `uvx --from <this checkout>` serves must be that
   of the head under test. It passes in two cases only: the served `chantier` package folder is
   the checkout's own source folder (what CR-568's build gives), or it is a copy whose files are
   equal to the checkout's byte for byte. Any other folder stops the launch. The check is an
   inline `python -c` command in the README (Q7), no script. Run it with `<this checkout>` spelled
   with forward slashes both times, as the plugin form of the launch spells it (`launch.py`,
   `plugin_launch`):

   ```bash
   uvx --from <this checkout> python -P -c "import chantier,pathlib,subprocess,sys; c=pathlib.Path(sys.argv[1])/'skills/chantier/scripts/cli/src/chantier'; b=pathlib.Path(chantier.__file__).parent; own=b.samefile(c); s=set() if own else set(subprocess.check_output(['git','-C',str(c),'ls-files'],encoding='utf-8').splitlines()); i=set() if own else {p.relative_to(b).as_posix() for p in b.rglob('*') if p.is_file() and '__pycache__' not in p.parts}; d=sorted(n for n in s|i if n not in s&i or (c/n).read_bytes()!=(b/n).read_bytes()); print(b); print(d[:20] or ('served code is the checkout source' if own else 'served copy matches the checkout')); sys.exit(bool(d))" <this checkout>
   ```

   - The first line printed is the served package's folder.
   - The checkout's own source folder (the same folder on disk): exit 0.
   - Any other folder: every file in it is compared with the files git tracks in the checkout's
     package, byte for byte, both ways (a file missing on either side counts). Exit 0 only when
     none differs.
   - `-P` keeps the working directory off Python's path. Without it, a run from a source folder
     would import that folder instead of the served build and pass.

   Exit 0 goes on. Any other exit, an import failure included, stops the launch: the operator does
   not start, and the user is told what was printed. chantier never cleans the user's uv cache,
   and no other way to run the CLI is tried. The README says what the check does not cover: the
   build's dependency list, a process already running (it keeps the modules it loaded), and, when
   the served folder is the checkout's own source, an untracked file there (step 1 does not list
   untracked files).

   The rule is fixed; the command's wording may change if the Driver's proof shows that it does
   not run as written (see Evidence). It stays an inline `python -c`.

In the same section and in "Prerequisites":

- Step 2 of the preparation ("No board left running from an earlier run") today says to stop any
  `chantier serve` still running. Reword it: no board left running stays the condition, but no
  process is stopped without the user's yes. The launching session stops only its own. Another
  one is named to the user with its PID and the command that stops it, as `sync-checkout.md`
  says, and the launch waits. This step must not contradict the restart in step 3 above: the
  launching session's restarted board is not a board of an earlier run.
- The sentence "The steps of a sandbox campaign, in order" lists the new step.
- The T3 Code launch (Preparation row of the host table, and "The yes covers...") says the sync
  and the build check are part of the preparation, and that a stop of a process takes its own
  yes.
- "The staged campaign" (`claude-planted`) says its launch takes the same step before the
  operator starts, with a link to it. It has no `sandbox.py` step.

The existing audit commands (`uv sync --locked --check`, then `uv run --no-sync`) stay as they
are, everywhere.

### 2. The runbooks

`evals/real-foreman/RUNBOOK.md`, `evals/real-direct/RUNBOOK.md`, `evals/full/RUNBOOK.md` and
`evals/claude-planted/RUNBOOK.md`: at the start of the run ("Start", or where the launch is
described), say that before the operator starts, the checkout is synced and the served build is
checked, with a link to the README step. Each holds the text
`uv sync --locked --check --project <this checkout>` for the launch as well as for the audit,
and names the `uvx --from <this checkout>` check. In `real-foreman`, "no board left running" and
"The yes covers the whole preparation" follow the README wording above.

`copilot` and `ticket-summary` follow the README step through their existing reference to the
common text; add a pointer only if a runbook lists its own preparation.

### 3. Which checkout is frozen (Q3)

- `skills/chantier/references/chief-of-staff.md`, the line "An eval you launch while a batch
  runs": say that the batch is a batch on chantier itself, that the sentence goes to that
  batch's steering session only, never to the eval's operator or its Foreman, and that it reads
  "chantier's own main checkout must not move for the run's length". It also says an eval
  workspace's checkout is still fast-forwarded.
- `skills/chantier/references/topics/main-checkout.md`, step 1: the word that stops the step is
  that new sentence, and it stops only the step on chantier's own checkout. A session whose main
  checkout is another one (an eval's workspace on the sandbox) runs the step, whatever such a
  message says (J26). The note `main checkout: not fast-forwarded: eval running`, "only that word
  stops it" and "Without that word the step runs" stay.
- `evals/README.md`, "A merge": add that the operator never tells its Foreman to hold the
  workspace's checkout still.

### 4. The sync moment and the build check's exception

- `skills/chantier/references/sync-checkout.md`, first paragraph: add "before an eval's launch"
  to the moments a sync runs, and say that a failed or pending sync there means the operator
  does not start. Its rule on when one's own board may be offered a stop stays as it is, with
  no special rule for an eval launch (Q9).
- `AGENTS.md`, the launcher bullet:
  - add the same moment to "(a session's start, a batch's start, after a merge that changes
    `uv.lock`)";
  - the sentence "chantier's own sessions never run `uvx --from <checkout>`" names its one
    exception (Q10): the build check before an eval's launch, which runs no chantier command,
    only `python` in the served build. No other exception.
- `CONTRIBUTING.md` repeats both rules (the dev mode paragraphs; the "never run" sentence stands
  twice there). Each copy says the same moment and the same exception, so the two files do not
  disagree. The texts that CR-568 rewrites about the plugin build of a checkout are not part of
  this change.

### 5. The run 7 report (Q5)

`evals/results/real-foreman-2026-12-03-run7.md`: add a correction note just after the verdict,
dated 2026-12-03. It says:

- the run's CLI was a stale cached `uvx` build, made at 15:59Z from run 6's head `882959a`;
- that head's CLI source is identical to that of `55ae4bba` (the same change before its rebase
  merge, hence the later commit date);
- the head under test was `36f7d4b`, so the run exercised none of the CLI changes after
  `55ae4bba`.

The rest of the report, its figures, scorecard and verdict, stays as written. The note adds no
other claim.

## The decisions

| Decision | Where |
| --- | --- |
| Q1: findings 1 and 11 of run 7; docs, runbooks and cards; no CLI code | all |
| Q2: sync after the head is in place and before the operator; go on only on exit 0; stop a process only on the user's yes, by the session that started it; start the board and watchers again | 1 |
| Q3: the line means chantier's own checkout; a sandbox's is still fast-forwarded | 3 |
| Q4: check the build `uvx --from <checkout>` serves; do not start otherwise | 1, step 4 |
| Q5: correction note on the run 7 report, worded as the recorded precision says | 5 |
| Q6: after `plugin-mode-uvx-build-stays-stale-when-c` | Order |
| Q7: the build check is an inline `python -c` command in the README | 1, step 4 |
| Q8: the text pins may go into `evals/kit/dry_run.py` and `test_card_homes.py` | Evidence |
| Q9: `sync-checkout.md`'s rule on offering a stop stays; no special rule for an eval launch | 1, step 3; 4 |
| Q10: `AGENTS.md`'s "never run `uvx --from <checkout>`" names the build check as its one exception | 4 |
| Q11: the check passes on the checkout's own source or on a copy equal to it byte for byte; any other folder stops the launch; no rule that the folder is in uv's cache | 1, step 4; Evidence |

## Out of scope

- Any change to the CLI's code, the launcher, `evals/kit/audit.py` or `evals/kit/setup.py`.
- A script for the build check (Q7).
- Making a stale `uvx` build rebuild: that is the CR this one runs after.
- Changing when `sync-checkout.md` offers to stop one's own board (Q9).
- The other findings of run 7 (2 to 10, 12, 13).
- A separate checkout dedicated to evals.
- `skills/chantier/references/hosts/t3code.json` and the report's host rows.
- Running a new eval.

## Evidence

- **Text pins read the shipped files at the head** (Q8).
  - `skills/chantier/scripts/cli/tests/test_card_homes.py`: `MAIN_CHECKOUT` today pins
    `"the main checkout must not move for the run's length"` in `chief-of-staff.md`. Pin the new
    sentence, and pin in `topics/main-checkout.md` that it stops only chantier's own checkout.
    Pin in the same file's style the new moment in `sync-checkout.md`, and the exception in
    `AGENTS.md` and `CONTRIBUTING.md`.
  - `evals/kit/dry_run.py`, `DOC_CHECKS` (case `audit-cost-no-uv`): add the launch step's texts
    for the README and the four runbooks (the `uvx --from <this checkout>` check among them).
  - The existing pins on these files (`test_launch_modes.py`, `STALE_BUILD` among them) stay
    green.
- **The build check, proven by running it**, in a throwaway uv cache (`UV_CACHE_DIR`), on the uv
  version of the machine, from a bash shell and from PowerShell. It uses a throwaway clone of the
  head (which holds CR-568) and a throwaway export of the same head with no `.git`, whose build is
  a copy. The user's shared cache is not cleaned. The command is the one copied from the shipped
  README, with only the placeholders filled in (`--from` and the argument differ in the copy
  cases).
  - `--from` the clone, argument the clone: exit 0, and the folder printed is the clone's source.
  - `--from` the export, argument the clone: exit 0, and the folder printed is inside the
    throwaway cache.
  - Then one tracked source file edited in the clone, the same call: non-zero, the file named (a
    stale copy).
  - That stale call run again from inside a source folder of the clone: still non-zero.
  - Back to equal, then one extra file put in the installed package in the cache: non-zero, the
    file named.
  - Nothing the PR shows holds a username or a home folder.
- **The report's note:** `git diff --quiet 882959a 55ae4bba -- skills/chantier/scripts/cli/src`
  exits 0.
- **Read by the Inspector:** each decision above against the diff; the new step never has a
  session stop a process it did not start, or stop one without a yes.
- `just check` on the rebased head; `just eval-dry-run` (the eval kit changes); the pipeline's
  `just scenario (ubuntu-latest)` job green at the PR's head (cards change); the local Windows
  long gate as the batch's mode owes it (`AGENTS.md`).
