# CR-679 verification

Result: VERIFIED (C1 to C15)
Head: 824f590550406153d133657ef2df7251531373c4
PR: https://github.com/gsemet/chantier/pull/728
open: none
Gap outside the claims, for the Driver: a password with a raw `/`, `#` or `?` (an invalid URL)
passed as `--remote` is written to `project.md` and printed (see "Passwords").

## How

Real CLI of the worktree (`.venv`, 0.19.0) on throwaway `git init` surfaces under `work/scratch`,
never the owner's surface; `<scratch>` is that folder. Full masked outputs, all at
`824f590550406153d133657ef2df7251531373c4`: `verifier/probe-real.txt` (R),
`verifier/probe-claims.txt` (C), `verifier/probe-secrets.txt` (S), `verifier/probe-rest.txt` (T).
The test suite, the fast gate, lint and types were not run: they are CI's.

Forge check list (`gh pr checks 728`, PR head `824f590550406153d133657ef2df7251531373c4`): `just
check` ubuntu, windows 1/2, windows 2/2; `just eval-dry-run` ubuntu, windows; `just scenario
(ubuntu-latest)`: all six pass.

Local Windows long gate, `work/gates/20261224-223701.log`, first line `gate CR-679 branch
chantier/batch-37/cr-679-initialise-a-new-project-on-a-planning-s head
824f590550406153d133657ef2df7251531373c4`; `handoff CR-679`: "[x] long gate passed", "result: pass
at 824f590...". It warns that unit "stack (github)" ran 802.6 s over its 750 s budget.

## Claims

All judged at `824f590550406153d133657ef2df7251531373c4`.

C1 proved. `--project <scratch>/c1/s/projects/widget init --remote <bare repo, default branch trunk>` (C): exit 0; `created` for `project.md`, `checkout.yml`, `chantier.yaml` and the 8 stage folders; `changes/.gitignore` there; `- Default branch: \`trunk\`.`; `chantier.yaml` is comments only.

C2 proved. On the C12 project (R): `validate` exit 0 "no error, no gap (0 CRs)"; `playbook` exit 0 "valid"; `Repo.find` gives `clone <scratch>/c12/Hello-World`, `worktrees <scratch>/c12/Hello-World.worktrees`, `archive_in_pr False`.

C3 proved. Second run (C): 11 `exists`, 0 `created`, "surface unchanged True" (also R, C12). A project holding only `changes/1-inbox/idea/request.md`, only `project.md`, or only `chantier.yml` is completed, the held file "kept byte for byte True"; beside `chantier.yml` no `chantier.yaml` is made.

C4 proved. (C) Other clone `origin`, other `Remote:` and branch: three `differs` lines, "both files unchanged True", exit 0. `git@github.com:...` and `ssh://git@...` against https: "differs lines []".

C5 proved. (C) Clone at `.repo`, no `checkout.yml`: `'repo: .repo/\nworktrees: .worktrees/\n'`. An empty `.repo` is not taken: `../../../demo/`, "Remote: to be filled in".

C6 proved. (C) One `left:` line seen for each row: no remote; "nothing at <path>: edit repo: and worktrees:"; "remote unreachable" (missing path; a local 401 ended in about 1 s with "Cannot prompt because user interactivity has been disabled"; a silent address "no answer in 20 s"); "clone missing" with the `git clone`; "planning sync not running"; "gh not found" (PATH without gh); "gh is not logged in on github.com" (empty `GH_CONFIG_DIR`, real `gh`); GitLab remote "glab not found" (none installed; the logged-out `glab` form is not proved, as the spec says). "no long gate command": R, C12 second run. Complete project with a recorded live planning sync: `left: nothing`. With no remote `project.md` says "Default branch: to be filled in."

C7 proved. (C) Both `propose` lines; "neither file changed True"; with each text put in place, no `propose` line; the declaration reader reads `https://github.com/acme/plan.git demo`; a token in the surface's `origin` is not in the line; with no `origin` the line says one is needed.

C8 proved. (T) Planning sync off, then stopped: `init` exit 0 and "written on this machine, not published"; `triage 1-inbox/an-idea --ready` exit 2, "planning sync is not running" (stopped: "is stopped"), "surface unchanged by them True". The states are entries recorded in the scratch surface's `board.json`, no real board.

C9 proved. (C) Refused with "unchanged True": `other/x`, `projects/a/b`, `.hid`, `-x`, a name with a space, the surface root, credentials in `--remote` ("password repeated False"), a linked worktree, a root with `.agents/changes/`, `--remote` with no surface; another command on a missing folder "no project folder". A root with neither is accepted and named ("created projects/ in ..., taken as the planning surface"). Limit on "credentials": see "Passwords".

C10 proved. In-project `init` twice, base `98be76d` against head (C): "output and files identical at base and head: True". The three named test files run in the `just check` jobs, pass at the head.

C11 proved. Read `references/init.md`, the `CONSTITUTION.md` section `init` and the `AGENTS.md` bullet at the head against `surface_init.py` and `surface_remote.py`: the three files and stage folders, `projects/`, `git ls-remote --symref <url> HEAD` (bounded, 20 s), `gh`/`glab auth status --hostname` for GitHub or GitLab hosts, no clone, no git or forge write. Run (T): only `projects/Hello-World` new in the surface, "new in the surface's git folder: []", "clone unchanged: True".

C12 proved. R and `evidence/c12-real-run.md` (rewritten at this head): real `gh`, `init --remote https://github.com/octocat/Hello-World` exit 0, the printed `git clone` run as printed, `init` again exit 0, "second run changed no byte of the surface: True", default branch `master`. No user name or home folder in the file.

C13 proved. (C) No remote, then `--remote`: `differs` prints the exact `- Remote: [...](...)` and ``- Default branch: `trunk`.`` lines, "project.md unchanged byte for byte True"; with them in place, the third run prints no `differs`.

C14 proved. (C) `preflight` P8 gives `(remote https://github.com/octocat/Hello-World)` for the link `init` wrote and for a bare URL; base prints `octocat/Hello-World](https://...)` on the link.

C15 proved. (T) `sync` and `preflight` P13, off and stopped: "... and what `init` creates, kept on this machine unpublished".

## Clone at `../../../<name>` read on the first run

(R, real GitHub, no `--remote`, no `checkout.yml`) b1 (folder and repository `Hello-World`), b2 (clone and folder `hw`, another repository name), b3 (clone named as `project.md`'s `Remote:` repository, folder `other`): the first run reads the clone's `origin`, writes `checkout.yml` pointing at it (`../../../Hello-World/`, `../../../hw/`, `../../../Hello-World/`), prints no "no remote" and no "clone missing"; b1 and b2 write the `Remote:` line and `master`.

## Passwords

(S) 13 `Remote:` forms of a valid URL or `user:password@host` (https, upper case, token as user, backticks, angle brackets, link, ssh, scp-like, no scheme, `@` in the password, a second URL later on the line, bold label), each through `init`, `init --remote`, `validate`, `playbook`, `preflight`, `status`: "password in the output of: none". `init` refuses and writes nothing, except the second-URL-later form, whose first URL is clean. `--remote` and a clone `origin` with a password are refused, not printed, surface unchanged.

Does not hold for a password with a raw `/`, `#` or `?`, which makes the URL invalid (git answers "URL rejected"):

- on a `Remote:` line, printed by `init` (all three), `init --remote`'s `differs` (`/`) and `preflight`'s missing-clone line (all three) (S);
- as `--remote`, "exit 0; password written to project.md True; printed True" for each (T). `project.md` is a published file.

With a space in the password nothing was printed. Judged outside C9 and the spec's rule ("an http(s) URL that holds a user name or a password"): the string is not such a URL to git or `core/origin.py`. The round 2 inspector noted it as minor (`work/inspector-r2.json`). The base already printed a `Remote:` line's first word as written. A fix would be to refuse an http(s) `--remote` with an `@` after its authority.
