# CR-679 verification

Result: NOT VERIFIED (C1 to C15 proved; the posted PR description fails, no code change asked)
Head: 78921b14e04feb7af8bb17c70c0724982b9a0d84
PR: https://github.com/gsemet/chantier/pull/728
Failed: "PR description, Changes"; "PR description, Test plan"
open: PR description only

## Failed

### PR description, Changes

Posted: "`init.md`, the other texts about writes with no planning sync, `CONSTITUTION.md` and
`AGENTS.md` describe the files and network reads." The diff at the head does not touch `AGENTS.md`:
`git diff --name-only 3e5aa98..78921b14 | grep -c AGENTS` gives 0, and `grep -n -E
"\binit\b|ls-remote|checkout\.yml|project\.md" AGENTS.md` finds nothing. The rebase moved both
additions to `CONSTITUTION.md`, "No setup, the files written and the network".
Fix: drop "and `AGENTS.md`" (write "`init.md`, ... and `CONSTITUTION.md` describe ...").

### PR description, Test plan

- A `STALE` mark is left on the Evidence box (real run at `824f590`). The run is done again at
  `78921b1`: `evidence/c12-real-run.md`. Fix: "[x] Evidence: ... at `78921b1`".
- "the local Windows long gate is not run at this head" is no longer true: it passed during this
  pass (see "Gates"). Fix: say it passed at `78921b1`.

## Wording (posted description)

Wording: Deliverables: "" -> "- A remote URL that holds a user name or a password is refused: nothing is written and the URL is not printed."
Wording: Known gaps: "a password holding a space in certain positions can pass the check" -> "a password holding a space can pass the check on credentials: with no scheme (`user:pa ss@host:path`) it is then written to `project.md`; on a bare `Remote:` line the part before the space is printed"
Wording: Known gaps: "" -> "- CI's `just check` on ubuntu and on Windows shard 1 stops at lint, on two errors from #725: the tests of those two jobs did not run at this head."
Wording: Test plan: "a related-tests run fails on two lint errors and three tests" -> "lint fails on two errors and a related-tests run on three tests"

## Rest of the description, as posted

Posted body equals `work/pr-body.md` (one trailing blank line apart). It renders (sections, fold);
no image. Deliverables, Autonomous and Human decisions match the diff and the specification
(Q13 to Q17); no `issue:` line in the CR. "Review: approved at `78921b1`": `log CR-679` holds "move
1250da9..78921b1 (conflict) inspector approved at 78921b14...". The three `UNVERIFIED` gaps are
this file's own limits. "Tests fail on the previous code": the head's `test_surface_init.py` and
`test_surface_remote.py`, run at `78921b1` against the base's source (`git archive 3e5aa98` of
`cli/src` in `PYTHONPATH`): `ImportError: cannot import name 'surface_init' from
'chantier.commands'`.

## Gates

Long gate, run by this pass: `work/gates/20261225-003856.log`, first line `gate CR-679 branch
chantier/batch-37/cr-679-initialise-a-new-project-on-a-planning-s head
78921b14e04feb7af8bb17c70c0724982b9a0d84`, last line `result: pass at 78921b14...`; every unit
all checks ok, seven over their time budget (warnings). `handoff CR-679`: "[x] long gate passed".

Forge check list (`gh pr checks 728`, head `78921b14...`): `just scenario (ubuntu-latest)` pass,
`just eval-dry-run` ubuntu and windows pass, `just check (windows-latest, 2/2)` pass. `just check`
ubuntu and windows 1/2 fail at recipe `lint`, "Found 2 errors": `commands/leftover.py:82` and
`status/words.py:177`, neither in this CR's diff; the parent PR #725 fails the same two jobs.

## How

Real CLI of the worktree (`.venv`, 0.19.0) on throwaway surfaces under `work/scratch` (removed
after), never the owner's. Tests: the card's exception (the CR adds or changes these checks), and
asked by the Driver. At `78921b14...`:

- T: `pytest` on `test_surface_init.py`, `test_surface_remote.py`, `test_board_writes.py`,
  `test_help_topics.py`: `118 passed in 77.55s`.
- I: `pytest -k init` on `test_cli_runs.py`, `test_session_folder.py`,
  `test_store_command_table.py`: `3 passed in 7.35s`.
- P: `verifier/probe_r3.py`, output `verifier/probe-r3.txt`.
- R: `verifier/probe_c12.py`, output `evidence/c12-real-run.md`.

Delta since `824f590`: `git range-diff 98be76d..824f590 3e5aa98..78921b1`: commit 1 differs only in
`AGENTS.md`/`CONSTITUTION.md` and `test_help_topics.py` (and context); commit 2 (`78921b14`) is
`core/origin.py` and two test files.

## Claims

C1 proved at `78921b14...`. T: `test_a_new_project_is_created_from_its_remote_and_completed_by_a_second_run`. R: `init --remote` exit 0, `created` for `projects/`, the three files and the 8 stage folders; `- Default branch: \`master\`.`.

C2 proved at `78921b14...`. R: `validate` exit 0 "no error, no gap (0 CRs)", `playbook` exit 0 "valid", `Repo.find` gives `clone <scratch>/Hello-World`, `worktrees <scratch>/Hello-World.worktrees`, `archive_in_pr False`.

C3 proved at `78921b14...`. R: second run 11 `exists`, "changed no byte of the surface: True". T: `test_a_half_initialised_project_is_completed_and_nothing_is_overwritten`.

C4 proved at `78921b14...`. T: `test_what_differs_is_said_and_left_as_it_is`. P section E: ssh, scp-like, port and https forms of a remote accepted.

C5 proved at `78921b14...`. T: `test_a_clone_already_at_repo_stays_the_project_s`.

C6 proved at `78921b14...`. T: `test_the_missing_things_until_none_is_left`, `test_the_remote_s_missing_things` (forge tool a fake). R: `left: clone missing`, `no long gate command`, `planning sync not running`. Carried from 824f590 for the real `gh` rows ("not found", "not logged in"): `surface_remote.py` and `_left` are unchanged.

C7 proved at `78921b14...`. T: `test_the_two_files_init_never_writes_are_proposed_until_they_hold_the_line`. P section D: a password of seven forms in the surface's `origin`, never in the output; line `- planning: https://github.com/a/plan.git, projects/demo`.

C8 proved at `78921b14...`. T: `test_with_no_planning_sync_init_writes_and_says_it_is_not_published`. R: "written on this machine, not published".

C9 proved at `78921b14...`. P section F, each "unchanged True": `other/x`, `projects/a/b`, `.hid`, `-x`, a name with a space, the surface root, a linked worktree (exit 2), a root with `.agents/changes/` (exit 2), `--remote` with no surface; another command on a missing folder "no project folder"; a root with neither is accepted and named. Credentials: see "Passwords". T: `test_init_refuses_before_any_write`.

C10 proved. I at `78921b14...`: 3 passed. In-project output unchanged: carried from 824f590: the rebase leaves this CR's patch of `intake.py` as it was, and `98be76d..3e5aa98` changes none of `intake.py`, `repo.py`, `filing.py`, `lines.py`, `preflight.py`.

C11 proved at `78921b14...`. Read `init.md`'s diff, `CONSTITUTION.md` (section `init`, index, "No setup, the files written and the network") and `AGENTS.md` against `surface_init.py` and `surface_remote.py`: the three files and stage folders, only inside `projects/<name>/`, `git ls-remote --symref <url> HEAD` bounded and never prompting, `gh`/`glab auth status --hostname`, no git write, clone or forge write. `AGENTS.md` equals the base's and points to that section, as specification section 7 allows.

C12 proved at `78921b14...`. R: real `gh`, `init --remote https://github.com/octocat/Hello-World` exit 0, the printed `git clone` run as printed (exit 0), `init` again exit 0. No user name or home folder in the file.

C13 proved at `78921b14...`. T: `test_a_later_remote_prints_the_lines_to_put_in_project_md`.

C14 proved at `78921b14...`. R: `P8 FAIL no clone of the project at <scratch>/Hello-World (remote https://github.com/octocat/Hello-World): clone it there`. T: `test_the_missing_clone_line_gives_the_remote_s_url_alone` (bare URL too).

C15 proved at `78921b14...`. T (as C8). P section A output: P13 "... and what `init` creates, kept on this machine unpublished".

## Passwords (round 3), at `78921b14...`

P, seven password forms (raw `#`, `?`, `/`, `@`, space, plain, all marks):

- `--remote` and a clone `origin`, each as `https://`, `ssh://` and with no scheme: refused, nothing
  written, not repeated, but for the space with no scheme (below).
- `Remote:` line as a Markdown link: refused in all seven. As a bare or backticked URL, `ssh://`, or
  with no scheme: refused in six; never printed or written elsewhere.
- `git@host:path`, `ssh://git@host[:22]/path`, https with no user: accepted. Prose with a URL and an
  e-mail address is shown as written.

Left, only with a space in the password (outside C9: git reads none of these as a URL with
credentials; the same patterns took no space at `824f590`):

- `--remote "git:pa s3cret@github.com:owner/repo.git"`: exit 0, written to `project.md` and printed.
- the same as a clone's `origin`: exit 0, written to `project.md`
  (`- Remote: [pa s3cret@...](git:pa s3cret@github.com:...)`), not printed on that run.
- a bare `Remote: https://u:pa s3cret@host/...` (also backticked, `ssh://`): `init` exit 0, the first
  word `https://u:pa` is taken as the remote and printed in `left:` and preflight's P8.
- the same with no scheme: `init --remote` prints the whole line in `differs`.
