# CR-694 verification: VERIFIED

Result: VERIFIED, C1 to C15; restack onto CR-693 judged, every claim carried from ed1b0cd.
Head: 0198b3a03de6cdb889f9259959f3239396cd65db
open: none
CI at this head: the six jobs were still pending when read. Long gate at this head: not run by the Verifier.
Not run for real: a forge repository creation, `glab`, a second drive (C12 is simulated).

## Restack (judged at 0198b3a03de6cdb889f9259959f3239396cd65db)

- `git rev-parse HEAD` gives that SHA, `git status --porcelain` is empty, and `gh pr view 754 --json headRefOid,state,baseRefName` gives the same SHA, `OPEN`, base `chantier/batch-37/cr-693-native-spec-writer-and-critics-on-t3-cod`.
- `git range-diff 12993046..ed1b0cd3 d46ebab5..0198b3a0`: one commit, one differing hunk, in `tests/test_help_topics.py` (the two ceilings and their comment).
- `git diff --stat ed1b0cd3 0198b3a0` lists the same 15 files as `git diff --stat 12993046 d46ebab5` (CR-693's cards, `hosts/t3code.json`, docs and two tests): no CLI source.
- `git diff --quiet ed1b0cd3 0198b3a0 -- <cli>/src roles.yaml pyproject.toml uv.lock CONSTITUTION.md docs/planning-modes.md references/init.md references/topics/session-start-surface.md tests/test_migrate*.py tests/test_store_reads.py`: `diff exit 0`.
- Resolved conflict: committed blob sizes (`git ls-tree -r -l`, summed; the measure `test_the_cards_stay_within_their_totals` takes) against the ceilings. Base d46ebab: topics 396437, references 752658. Head 0198b3a: topics 396624 <= `TOPICS_TOTAL` 396_700, references 753978 <= `REFERENCES_TOTAL` 754_000, each the next hundred, as the test's message asks. CR-693's two comment lines are kept, CR-694's follows. The test itself was not run.
- CR-693 changes when `work/specifying` is written (before the start, the id added when the host gives it): the marker C10 relies on still exists while a specification is being written.
- `gh pr checks 754`, read twice: `pending` for all six (`just check` ubuntu and windows 1/2 and 2/2, `just eval-dry-run` ubuntu and windows, `just scenario` ubuntu), run 51908379580. No pass is claimed for this head.

## Basis of the carried claims

- Every claim below was judged at `ed1b0cd3b7622ce657690b9ba07169f8549e6641`. `git rev-parse HEAD` gives it, `git status --porcelain` is empty, and `gh pr view 754 --json headRefOid,state` gives the same SHA, `OPEN`.
- Gate log `gates/20261226-061535.log`, first line: `gate CR-694 branch chantier/batch-37/cr-694-surface-init-create-the-repository-migra head ed1b0cd3b7622ce657690b9ba07169f8549e6641`; last line: `result: pass at ed1b0cd3...`. `handoff CR-694` shows `[x] long gate passed`.
- `gh pr checks 754`: `pass` for all six (`just check` ubuntu and windows 1/2 and 2/2, `just eval-dry-run` ubuntu and windows, `just scenario` ubuntu), run 51898432402.
- The probes run the worktree's CLI on temporary local repositories with bare remotes, under `scratch:`, removed since. In the outputs `<tmp>` is that root, `<worktree>` the CR's worktree. `$M` stands for `uv run --no-sync --project <worktree> chantier --project <tmp>/s/projects/<name> migrate`.
- Scripts: `verifier/*.py`. Kept outputs: `verifier/evidence/`. No image: the change is plain command text and docs.

## Claims

C1: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). `init --project <tmp>/s/projects/r1` (no remote, nothing at the path), against the base 12993046, which prints the first two lines only (`evidence/before-after.txt`):

    left: no remote: create one, then run init again with --remote <url>
    left: nothing at <tmp>/r1: edit repo: and worktrees: in projects/r1/checkout.yml
    left: to create it, on the user's yes: gh repo create r1 --private --add-readme
    left: (on GitLab instead: glab repo create r1 --private --readme --skipGitInit)
    left: then clone it: git clone <the URL it printed> "<tmp>/r1"
    left: then run: uvx --from "<worktree>" chantier --skill "<worktree>/skills/chantier" --project "<tmp>/s/projects/r1" init --remote <the URL it printed>
    -> exit 0

  It runs neither: an audit hook on a fresh `init` saw `processes started: 7`, `programs: ['git']`, `any with gh, glab or a git clone: []`, and the clone path does not exist after (`evidence/C1-C3-spawned.txt`).

C2: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). Same `init` on base and head (`evidence/before-after.txt`): a repository at the path with no origin `same output: True` (no creation line); a remote with the clone missing `same output: True`; a remote with the clone present `same output: True`.

C3: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). `gh --version` 2.103.3; `gh repo create --help` (whole output in `evidence/C1-C3-spawned.txt`) lists `--add-readme` and `--private`: `--private is a listed flag: True`, `--add-readme is a listed flag: True`. No repository was created on a forge.

C4: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). `init` with CRs in the clone and none in the surface's project (`evidence/C4-C5-C6-C7-C13-move.txt`):

    left: 6 CRs still in <tmp>/code/.agents/changes/: run migrate: uvx --from "<worktree>" chantier --skill "<worktree>/skills/chantier" --project "<tmp>/s/projects/demo" migrate

  Surface project holding a CR: `init lines about migrate or creation: none`. Clone with no CR and no batch record: `none`. `init` again after the move: no such line.

C5: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). `$M` (demo, CRs in every stage and the trash), same file:

    dry run: nothing changed; on the user's yes: ... migrate --yes
    would move 6 CRs: 1-inbox 1, 2-backlog/P1 1, 2-backlog/P4 1, 3-ready 1, 5-archives 1, 6-trash 1
    would move: 1 batch record, restored.json, .batch-number, issues.json
    would move, unknown to chantier: kept-notes.md, my-folder/
    would delete, not moved: .closing-batch-00, .gitignore, .lifecycle.lock, STATUS.json, STATUS.md, arrivals-told.json, board-seen.jsonl, forge-journal.jsonl, seat.json
    would delete <tmp>/code/.agents/changes
    -> exit 0
    clone unchanged, every byte, .git too: True
    surface project unchanged: True

C6: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). `$M --yes`, exit 0, `moved 6 CRs`, `deleted <tmp>/code/.agents/changes`; digests compared before and after:

    source folder exists: False
    C6: entries that must move: 53, missing or different in the target: []
    in the target and not moved from the source: ['.gitignore', '.lifecycle.lock']
    target .gitignore differs from the source's: False

  The two extra entries are the target's own; no machine state file of the source root or `4-batch/` is in the target. `sync now`: `planning sync: synced, pushed`.

C7: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). `validate` on the source before and on the target after: both `7 gap(s) in 6 CRs`, the same seven lines. Filing and opening one CR on a copy of the source and on the moved plan gives both `opened batch-02`, `CR-108 Number probe`, `.batch-number: 2` (`evidence/C7-numbers.txt`).

C8: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). `$M` and `$M --yes` (`evidence/C8-batches.txt`):

    error: migrate: batch-01 is running in <tmp>/code/.agents/changes: nothing written; end the batch and close it from a session in the clone, then run migrate again
    -> exit 2
    error: migrate: batch-01 is paused in <tmp>/code/.agents/changes: nothing written; end the batch and close it from a session in the clone, then run migrate again
    -> exit 2
    fingerprint of the source and the target unchanged: True

  After `close --batch 1 --yes --unpriced` the same command passed (the C5 and C6 runs).

C9: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). A target with one CR in `1-inbox`, `2-backlog/P1`, `5-archives` or `6-trash` (`evidence/C9-C10-refusals.txt`), each with and without `--yes`:

    error: migrate: <tmp>/s/projects/t/changes already holds a plan (6-trash/900-other): nothing written; migrate merges nothing, and no command moves one plan into another
    -> exit 2
    clone and surface project unchanged: True

  A target holding only what `init` creates is accepted (the C5 and C6 runs).

C10: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). Each row, `$M` and `$M --yes`, refused; `unchanged: True` on source and target (`evidence/C9-C10-refusals.txt`, `evidence/C10-no-write.txt`, `evidence/C10-interrupted-copy.txt`, batch rows as C8):

    no --project (exit 1): no --project names a project of a planning surface: nothing written; run migrate --project <surface>/projects/<name>
    missing project folder (1): no project folder <tmp>/s/projects/nope: nothing written; create it first: init --project "<tmp>/s/projects/nope"
    no clone (2): no clone of the project at <tmp>/t (...): clone it there: nothing written; clone the project there, or set repo: in <tmp>/s/projects/t/checkout.yml to its checkout
    no CR, no record (2): no CR and no batch record in <tmp>/t/.agents/changes: nothing written; there is nothing to migrate
    CR left under 4-batch/ (2): ... 4-batch/2-actives/alpha: nothing written; move each to 3-ready/ or 5-archives/ by hand, then run migrate again   (done so: the dry run passes)
    batch trace in the target (2): already holds a plan (5-archives/batches/batch-07.json) | (.batch-number): nothing written; ... no command moves one plan into another
    file in the way (2): <tmp>/s/projects/t/changes/kept.md already exists: nothing written; remove or rename it, or the source's one, then run migrate again   (renamed: passes)
    clone is a linked worktree (2): <tmp>/t-wt is a linked worktree of <tmp>/t: nothing written; set repo: in checkout.yml to the main checkout, <tmp>/t
    surface is a linked worktree (2): <tmp>/s-wt is a linked worktree of <tmp>/s: nothing written; pass --project <<tmp>/s>/projects/t
    link (.agents/changes; 5-archives/batches of source or target) (2): <path> is a link, which migrate does not follow: nothing written; put ... in its place, then run migrate again
    profile (1): migrate runs on the machine that holds the clone and the planning surface, not through a profile: run it there, or here with --profile local   (with --profile local: the dry run passes)
    planning sync off (2): the planning sync is not running: nothing written; for the Chief of Staff: start the watcher, ...
    planning sync stopped (2): the planning sync is stopped: prepared by the verifier; ...: nothing written
    live Board (2): a Chantier Board of <tmp>/t runs (PID n, 127.0.0.1:n): nothing written; stop it (Ctrl-C where it runs, or taskkill /PID n /T /F on the user's yes), then run migrate again
    live watcher, both lock kinds (2): a watcher of <tmp>/t runs (session ...): nothing written; end that watcher or its session, then run migrate again
    specification being written (2): ... (work/specifying: alpha): nothing written; end it, or remove a marker no agent writes under, then run migrate again
    target of a copy stopped halfway (2): ... the source holds every byte of that plan, so remove <tmp>/s/projects/x/changes, then run migrate again   (done so: moved 2 CRs, exit 0, synced)

  The Board row was also seen with a real Board and a real seatless watcher; their own writes changed the clone there, so its "nothing written" is proven with a prepared Board entry of a live process. No command stopped a process.

C11: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). (`evidence/C11-C12-faults.txt`). Failure during the copy (byte-range lock on a source file), then release:

    error: migrate: the copy failed ([Errno 13] Permission denied): the source is whole and what this run copied was removed; fix the cause, then run migrate again
    -> exit 4
    source byte-identical: True
    target as before, no CR: True
    (second run) moved 3 CRs ... -> exit 0

  Failure in the deletion (a source file held open):

    not complete: the plan is in <tmp>/s/projects/d/changes, but <tmp>/d/.agents/changes is not empty
    could not delete, do it by hand:
      <tmp>/d/.agents/changes/1-inbox/beta/intake/request.md
    -> exit 4
    plan whole in the target: True

C12: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). With rename, replace, link and `shutil.move` forced to fail across the two folders (`probe: rename across the two folders raises EXDEV`): `moved 3 CRs`, exit 0, `every file in the target: True`, `source folder exists: False`. Real junctions in the source are named and their targets untouched: `link shared: not followed and not moved; its target is untouched`, `outside the link: ['kept.txt']`.

C13: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). Tracked files: `left: removal: git tracks 4 files of .agents/changes/ in <tmp>/code: commit the removal on a branch, from a worktree of the clone, and open a PR; ... restore none`, and `clone HEAD, refs and index bytes unchanged: True`. Ignored folder: `git tracks no file of .agents/changes/ in <tmp>/c: there is nothing to commit`, `clone status before and after: '' ''`.

C14: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). (`evidence/C14-real-run.txt`). After `migrate` and `migrate --yes`: four ` D` lines in the main checkout; `git worktree add`, `git rm -qr .agents/changes`, commit, push, merge into `main` on the bare remote; then:

    $ git pull --ff-only
    Updating 6a4fd9b..dda74c4
    Fast-forward
    $ git status --short --branch
    ## main...origin/main
    $ git ls-files .agents          (nothing)
    .agents/changes exists in the main checkout: False

C15: VERIFIED, carried from ed1b0cd: the CR's patch is unchanged but the test ceilings (above). `git diff 12993046 ed1b0cd3 -- CONSTITUTION.md skills/chantier/references docs`, read against the runs:

    init.md: "`init` prints the commands and runs none ... run the printed command, a dry run that changes nothing ... run it with `--yes`" (C1, C5, C6)
    session-start-surface.md: "CRs still in the clone's `.agents/changes/` ... `init --project <surface>/projects/<name>` says `run migrate`" (C4)
    CONSTITUTION.md, "No setup": "`migrate --yes` also deletes the `.agents/changes/` of that project's clone, once all of it is in the project's folder" (C6, C11)
    CONSTITUTION.md, "init" and "migrate": commands only printed; dry run writes nothing; "A failed copy removes what that run wrote, and a link is never followed"; "What changed or appeared since stays, is named"; "It runs no git write and no forge call"; the list of refusals (C1, C5, C8 to C13)

  "Stays and is named" was run too: a file changed and a file added during the move are listed under `kept, changed or new since the copy`, exit 4, the late line kept (`evidence/during-move.txt`).

## Processes

The Boards and the watcher started by the probes were stopped (`evidence/boards-stopped.txt`: answer 200, entry gone, address refused; the watcher ended through its own handle). No process with the scratch root in its command line remains. `work/scratch/v` is removed.

## Observations (no claim fails on them)

- The way out of the linked surface refusal prints angle brackets around a real path (`pass --project <C:/.../s>/projects/t`, `commands/migrate.py` line 96): a user who copies it must remove them.
- `session-start-surface.md` does not say that `init` prints `run migrate` only while the surface's project holds no plan.

## Wording

From the description pass at ed1b0cd; the description is not judged in this pass.

Wording: Known gaps: "- **UNVERIFIED:** the whole flow on real repositories (bare remote, removal merged, fast-forward pull) was not run." -> "- The whole flow (bare remote, removal merged, fast-forward pull) was run by the Verifier on temporary local repositories, not on a forge."
