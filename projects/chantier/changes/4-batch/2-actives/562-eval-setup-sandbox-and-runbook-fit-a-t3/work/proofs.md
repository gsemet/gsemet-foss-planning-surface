# CR-562: the Driver's three on-machine proofs

Machine: Windows 11, uv 0.13.6 (329bf9448 2026-10-26 x86_64-pc-windows-msvc), NO_COLOR unset.
Scratch worktree: `C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof`, detached at 2c4ce9cf.
CR worktree: `C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-562` (read-only here; its uncommitted
`evals/` edits used as they are). Nothing committed; the main checkout and the CR worktree were not edited.
The scratch worktree ends clean (`git status --short` empty) with its `.venv` synced.

| Proof | Result |
| --- | --- |
| A. `uv sync --locked --check` exits 0 synced, non-zero outdated | pass |
| B. Documented audit, `chantier.exe` held, prints a `## Cost` figure, no os error 32 | pass (bonus: old form fails with os error 32) |
| C. `uvx --refresh --from <checkout> chantier --version` makes uvx serve the new build | **fail: step 4 still serves the old build** |

## A. The sync check

The scratch worktree had no `.venv`, so the first check exited 1:

```text
$ uv sync --locked --check --project C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
Using CPython 3.15.2
Would create project environment at: C:\Users\gaeta\Projets\chantier.worktrees\cr-562-proof\.venv
Resolved 33 packages in 0.95ms
Would download 1 package
Would install 33 packages
 + ... (33 packages)
error: The environment is outdated; run `uv sync` to update the environment
exit=1
```

So I ran `uv sync --locked --project <scratch>`, which touched only the scratch's `.venv`. Then I ran the check again:

```text
$ uv sync --locked --project C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
exit=0
$ uv sync --locked --check --project C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
Would use project environment at: C:\Users\gaeta\Projets\chantier.worktrees\cr-562-proof\.venv
Resolved 33 packages in 0.96ms
Checked 33 packages in 6ms
Would make no changes
exit=0
```

Outdated in the scratch only. First try: `"psutil==7.2.2"` became `"psutil>=7.2.0"` in the scratch's `pyproject.toml`:

```text
$ uv sync --locked --check --project C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
Would use project environment at: .venv
Resolved 33 packages in 191ms
Would download 1 package
Would uninstall 1 package
Would install 1 package
 - chantier==0.15.1 (from file:///C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof)
 + chantier @ file:///C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
error: The environment is outdated; run `uv sync` to update the environment
exit=1
```

Side fact: after `git checkout -- pyproject.toml` (content back to the commit), the check still exited 1 with the
same `chantier` reinstall and error, because the file's mtime had changed. A re-sync brought it back to exit 0.
So even a touch of `pyproject.toml` with no content change makes the check stop.

Second try, a pin that conflicts with the lock: `"psutil==7.2.2"` became `"psutil==7.2.1"`. I made this edit after a re-sync whose check exited 0. With the edit in place:

```text
$ uv sync --locked --check --project C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
Would use project environment at: .venv
Resolved 33 packages in 366ms
Would download 2 packages
Would uninstall 2 packages
Would install 2 packages
 - chantier==0.15.1 (from file:///C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof)
 + chantier @ file:///C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
 - psutil==7.2.2
 + psutil==7.2.1
error: The environment is outdated; run `uv sync` to update the environment
exit=1
$ uv lock --check --project C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
Resolved 33 packages in 39ms
error: The lockfile at `uv.lock` needs to be updated, but `--check` was provided.

hint: To update the lockfile, run `uv lock`.
exit=1
```

Note: with `--check`, uv 0.13.6 reports a lock mismatch as `The environment is outdated` (exit 1), not as the
lockfile error. `uv lock --check` confirms the lock no longer matched. Either way the exit is non-zero, so the stop is real.
`uv.lock` was not modified. Restore:

```text
$ git checkout -- pyproject.toml          (scratch)
$ uv sync --locked --project <scratch>    -> ~ chantier==0.15.1 (from file:///...cr-562-proof)
$ uv sync --locked --check --project <scratch>
Checked 33 packages in 6ms
Would make no changes
exit=0
```

Result: **pass**. The flag combination exists in this uv. It exits 0 on a synced checkout and 1 on an outdated one.

## B. The documented audit with `chantier.exe` held

Harness: `work/proof-b.py`. Its full output: `work/proof-b.out.txt`. I ran it from the CR worktree:

```text
$ (cwd CR worktree) uv run --no-sync --project <CR worktree> python <CR folder>/work/proof-b.py <CR worktree> <scratch>
```

The harness stages the dry run's clean T3 Code world with the kit's own helpers: `dry_run.Run(tmp).t3()` inside
`dry_run.dry_environment(tmp)` and `dry_run.t3_host(world)`, the same as `t3code-clean`. It uses a temp folder,
removed at the end (`removed ...: True`). A child Python process holds the CR worktree's
`.venv\Scripts\chantier.exe` with `CreateFileW(GENERIC_READ, share mode 0)`. That child was started and stopped
by its PID (`Popen.terminate`). With the hold in place, opening the file from another process failed. Then the
two documented commands ran, cwd the CR worktree. The workspace is staged, so I added `--projects <staged
transcripts>` to the documented line, as `audit_documented` does.

```text
staged workspace C:\Users\gaeta\AppData\Local\Temp\cr562-proof-b-_hzwlcs9\t3code\ws, batch batch-01 host t3code
holder PID 23900: held C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-562\.venv\Scripts\chantier.exe
open(chantier.exe) from another process: [Errno 13] Permission denied: '...\\batch-33-CR-562\\.venv\\Scripts\\chantier.exe'

$ (cwd CR worktree) uv sync --locked --check --project C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-562
Would use project environment at: .venv
Resolved 33 packages in 0.57ms
Checked 33 packages in 4ms
Would make no changes
exit=0

$ (cwd CR worktree) uv run --no-sync --project C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-562 python evals/kit/audit.py <staged ws> --sandbox --projects <staged projects>
# Batch batch-01 on t3code (sandbox campaign)
...
70/70 checks passed
...
Judge: 3 pass, 0 fail, 0 not run

## Cost

$CHANTIER cost
batch-01: $0.001 over 90 model calls
Foreman: $0.000 (42 calls, 47%)
Driver T3 Code task: $0.001 (43 calls, 48%)
Worker chantier:coder: $0.000 (5 calls, 5%)
Orchestration (steering + Drivers): not measured (no parent link on this host)
Chief of Staff, ... : unknown (the Chief of Staff's thread: not in T3 Code's store)  (x3)

$CHANTIER cost --by cr
batch-01: $0.001 over 90 model calls
foreman: $0.001 (42 calls)
CR-102: $0.000 (28 calls; Driver peak context 1 tokens, 0 compactions)
CR-101: $0.000 (20 calls; Driver peak context 1 tokens, 0 compactions)
...
- **Cost:** batch-01: $0.001 over 90 model calls; `cost --by cr` printed above; `cost --explain` to be run and pasted
[stderr empty]
exit=0 (11 s)

holder PID 23900 stopped, exit 1
```

Result: **pass**. With `chantier.exe` held, the audit printed `## Cost` with a figure ($0.001 over 90 model
calls, on the staged store's synthetic transcripts). No os error 32 appeared, and stderr was empty.

Caveat: the CR worktree's venv was synced, so the old form might not have rebuilt here either. The bonus shows the
failure needs a stale venv, and the new form never rebuilds: `--no-sync`, behind the check.

**Bonus: the old form on the base (scratch, 2c4ce9cf).** I ran it once. First the scratch's `pyproject.toml` was
touched (mtime only, no content change) to make its venv stale, as a code change made run 6's. Then the scratch's
`.venv\Scripts\chantier.exe` was held the same way:

```text
holder PID 10100: held C:\Users\gaeta\Projets\chantier.worktrees\cr-562-proof\.venv\Scripts\chantier.exe
open(chantier.exe) from another process: [Errno 13] Permission denied: '...\\cr-562-proof\\.venv\\Scripts\\chantier.exe'
$ (cwd scratch) uv run --locked --project C:\Users\gaeta\Projets\chantier.worktrees\cr-562-proof python evals/kit/audit.py <staged ws> --sandbox --projects <staged projects>
[stderr]
   Building chantier @ file:///C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
      Built chantier @ file:///C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
error: failed to remove file `C:\Users\gaeta\Projets\chantier.worktrees\cr-562-proof\.venv\Lib\site-packages\../../Scripts/chantier.exe`: Le processus ne peut pas accéder au fichier car ce fichier est utilisé par un autre processus. (os error 32)
exit=2 (1 s)
holder PID 10100 stopped, exit 1
```

The old form fails with os error 32. It fails at the outer `uv run --locked` itself, before `audit.py` starts,
not only in its `cost` call. Afterwards the scratch was re-synced: check exit 0.

## C. The uvx refresh

The call is `chantier --skill <scratch>/skills/chantier help`, the topic listing. Plain `chantier help` under uvx
says `error: cannot find the chantier skill folder: pass --skill <the skill's folder>`. The edited line is
`skills/chantier/scripts/cli/src/chantier/commands/help.py:150`, the listing's header. The version is unchanged.

```text
(1) $ uvx --from <scratch> chantier help          # first call: primes the cache with the old build
   Building chantier @ file:///C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
      Built chantier @ file:///C:/Users/gaeta/Projets/chantier.worktrees/cr-562-proof
Installed 26 packages in 521ms
error: cannot find the chantier skill folder: pass --skill <the skill's folder>
    $ uvx --from <scratch> chantier --skill <scratch>/skills/chantier help | head -1
topics: 193; help <topic> prints one, help --for <role> lists a role's

edit (scratch only):
-        f"topics: {len(topics)}; help <topic> prints one, help --for <role> lists a role's",
+        f"topics (CR-562 proof edit): {len(topics)}; help <topic> prints one, help --for <role> lists a role's",

(2) $ uvx --from <scratch> chantier --skill <scratch>/skills/chantier help | head -1
topics: 193; help <topic> prints one, help --for <role> lists a role's
exit=0                                   # old build served, as expected

(3) $ uvx --refresh --from <scratch> chantier --version
chantier 0.15.1
exit=0                                   # no "Building chantier" line printed

(4) $ uvx --from <scratch> chantier --skill <scratch>/skills/chantier help | head -1
topics: 193; help <topic> prints one, help --for <role> lists a role's
exit=0                                   # STILL THE OLD BUILD
```

Result: **fail**. After `uvx --refresh --from <checkout> chantier --version`, the next `uvx --from <checkout>`
call still served the old build. Step 3 printed no `Building chantier` line. The spec (section 2) says that the CR
stops and says so when this happens. I stopped there and tried no other form.
Restore: `git checkout -- skills/chantier/scripts/cli/src/chantier/commands/help.py` in the scratch. `git status --short` is empty.
