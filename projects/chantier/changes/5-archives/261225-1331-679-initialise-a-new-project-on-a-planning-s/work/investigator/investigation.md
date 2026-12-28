# CR-679 investigation (base 98be76df)
Smallest change: new `commands/surface_init.py`, with `--remote`, a "new project" mode of `Repo.find`, one `Remote:` reader, an `init`-only write with no planning sync, `init` in `FULL_OUTPUT`; cards, docs, rules, tests.
open: none for the user
- Risk 1: the output is cut at 10 lines
- Risk 2: existing tests would reach the network
- Risk 3: writes happen before the refusals
- Risk 4: git walks up to the surface's `origin`
- Risk 5: credentials from the surface's `origin`, and in git's prompts
- Risk 6: `ls-remote` bound on Windows
- Risk 7: existing folders outside `projects/<name>`
- Risk 8: size limits have no headroom
- Risk 9: a second project changes the bare invocation
- Risk 10: proposed line the reader cannot read back

## Files and entry points

Under `skills/chantier/scripts/cli/src/chantier/`:

| File | Change |
| --- | --- |
| `declare/intake.py:17-24` | `--remote <url>`, help text |
| `commands/intake.py:35-56` `init` | find read-only; `--remote` without surface is `EXIT_USAGE`; refusals; then surface part. In-project lines unchanged |
| `commands/surface_init.py` (new) | checks, remote, four paths (exclusive `open("x")`), stages, `differs`, `propose`, `left:` |
| `core/repo.py:100-160` `find`/`_external` | a flag for `init` alone: missing folder accepted, git run from the nearest existing ancestor |
| `core/repo.py:217-231` `missing_clone` | the shared `Remote:` reader: same line regex as today, then the URL of `[..](url)` (greedy to the last `)`, paths may hold spaces or brackets) or the first word |
| `store/surface.py:38-65` | a flag like `take_unpublished`: with no sync, `init` calls `lines.wrote_unpublished` instead of refusing |
| `plansync/lines.py:24` `REFUSED` | name `init`; keep the substring `tests/test_plansync_lines.py:70` asserts |
| `commands/declared_surface.py` | split the reader: instructions to `Declared`, usable when `repo.external` (today returns None there) |
| `cli.py` `FULL_OUTPUT` | add `"init"` |

Reused: `origin_of_folder`/`normalize_origin` (`core/origin.py`), `load_long_gate` (`playbook/long_gate.py`), `lines.refused`, `end_tree` (`board/griller_host.py:225`). A comments-only `chantier.yaml` parses as an empty map (run here): valid.

Text: `references/init.md`, `chief-of-staff.md:34`, `topics/planning-sync.md:3`, `docs/planning-folder.md:64`, `planning-modes.md` (:91, :134, :170, "Setting one up" :195), `protective-rules.md:213`, `use-cases.md` (:53, :239), `CONSTITUTION.md` (index and a section `init`), `AGENTS.md`.

## Risks

### Risk 1: the output is cut at 10 lines
`cli.cut` keeps `MAX_LINES = 10`; in-project `init` prints 8. A surface run prints 11 paths plus `differs`, `propose`, `left:`: the `left:` lines would vanish. In-process tests see the cut too.

### Risk 2: existing tests would reach the network
The `surface` fixture's clone has `origin` `git@gitlab.example.com:acme/demo.git` and no `project.md`. `test_session_folder.py:182` and the `init bare` row of `test_store_command_table.py:84` would then run `ssh` and the real `glab`. Stub both seams in `conftest.py` (autouse).
The store-table test also requires: `check_publish` before the first write, `ensure_gitignore` through the store, and calls on one `Repo.store` only. Rebuild `Repo` after `checkout.yml` is written for reads only.

### Risk 3: writes happen before the refusals
`Repo.find()` without `readonly` calls `ensure_gitignore` before `init` refuses anything. Use `readonly=True`, call it after the refusals.
`session_checkout` looks at the session's cwd, not at `--project`: a linked worktree of the surface named from the main checkout passes. For C9 check the target root's git-dir against its common dir.

### Risk 4: git walks up to the surface's `origin`
`origin_of_folder(projects/<name>/.repo)` on an empty or non-git folder answers the surface's `origin`, which would be published as the project's remote. Read it only when `<clone>/.git` exists.

### Risk 5: credentials from the surface's `origin`, and in git's prompts
The specification refuses credentials in the project's remote only. The proposed `- planning:` line holds the surface's `origin`, which may hold a token and goes into the code repository: strip the userinfo there. Also pass `--` before the URL (a `Remote:` line starting with `-` is an option to git).

### Risk 6: `ls-remote` bound on Windows
`core/git.git` has no timeout; `subprocess.run(timeout=)` kills git but `git-remote-https` may keep the pipes open. Use `Popen` and kill the tree. `GIT_TERMINAL_PROMPT=0` does not stop the credential manager's window or ssh: add `GCM_INTERACTIVE=never`, `SSH_ASKPASS_REQUIRE=never`, stdin `DEVNULL`, and ssh `BatchMode=yes` only when the user set no ssh command. An empty remote answers nothing: branch "to be filled in", not "unreachable".

### Risk 7: existing folders outside `projects/<name>`
Today `init --project <any folder in a git repo>` is accepted; it would now write `project.md`, `checkout.yml`, `chantier.yaml` there (a code repository's root included). Apply the form check and the `.agents/changes/` refusal to every surface-mode `init`, new folder or not (C9's wording). The owner's surface has `.agents/` but no `.agents/changes/`: not refused.

### Risk 8: size limits have no headroom
`test_help_topics.py`: references are at about 730,899 of 730,900, topics about 385,602 of 385,700: both figures need a raise. CR-675 (unmerged) raises them to 731,400 and 385,800: recompute after the rebase. `AGENTS.md` is 16,712 B (16,898 with CR-675), hard limit 18,000, never raised.

### Risk 9: a second project changes the bare invocation
A surface with one project is taken without `--project`; after `init` adds a second, such calls get `SurfaceChoice`. Expected; worth a sentence in `init.md` or `planning-modes.md`.

### Risk 10: proposed line the reader cannot read back
`DECLARATION` takes `scheme://` or `user@host:path` only. A surface `origin` that is a local path or `alias:path` gives a `propose` that never disappears. C7 needs a URL-form `origin`; write a local path as `Path.as_uri()`.

## Questions for the user

None. Risks 5 and 7 are stricter readings the Coder takes; the Inspector judges them.

## Evidence plan

Kind: CLI behaviour, plus cards, docs and rules. No screenshot: `init` prints plain text and no board page or diagram changes.

Before (base): `init --project <tmp surface>/projects/new` exits 2 with `no project folder`; C14's preflight line on a linked `Remote:` shows `<owner>/<repo>](<url>)`. After: the tests and C12 at the head.

Technique: `tests/test_surface_init.py`, in-process. A local bare repository (default branch `trunk`) is the remote. For GitHub-shaped URLs, `url.<bare>.insteadOf` set by `GIT_CONFIG_COUNT/KEY_0/VALUE_0`, and the forge tool faked at its Python seam (no script on PATH, so both OSes).

| Claim | Proof |
| --- | --- |
| C1 | list of created paths and contents; branch `trunk`; comments-only `chantier.yaml`; also none written beside a `chantier.yml` |
| C2 | `validate`, `playbook`, `Repo.find` clone and worktrees paths, `archive_in_pr` false |
| C3 | byte snapshot around run 2; the two partial shapes parametrized; assert past 10 lines (Risk 1) |
| C4 | `differs` for clone `origin` and `project.md`; none for https against ssh; exit 0; bytes unchanged |
| C5 | clone at `.repo`, no `checkout.yml`: file says `.repo/`; also an empty `.repo` (Risk 4) |
| C6 | one case per `left:` row and `left: nothing`; unreachable is a missing local path; `gh` absent and logged out, faked |
| C7 | both `propose` texts, files unchanged, gone once in place; read back with the split reader; token `origin` stripped (Risk 5) |
| C8 | off and `stopped` entry: files written, "not published" line, `triage --ready` refused |
| C9 | parametrized refusals with a tree snapshot; URL password absent from stdout and stderr; new root accepted and named; another command on a missing folder |
| C10 | the three named files pass, with the conftest stub (Risk 2) |
| C11 | read by Inspector and Verifier against `surface_init.py`: every written path, `ls-remote`, `gh`/`glab auth status` |
| C12 | by hand, once, at the head; see below |
| C13 | three runs; exact lines printed, then no `differs` |
| C14 | missing-clone line: URL alone for a link and for a bare URL |
| C15 | `state_line` off and stopped names `init` |

C12: a temporary surface (`git init`, a made-up `origin` such as `https://github.com/example/surface.git`, never fetched), `--profile local`, remote `https://github.com/octocat/Hello-World` (default `master`, not `main`), real `gh`. Run `init`, the printed `git clone`, `init` again. Keep outputs in `evidence/`, with the temporary parent replaced by `<tmp>` and no account name; say so in the file.

Host and OS: no host matrix (nothing depends on Claude, Copilot or T3 Code). OS matters (paths, `checkout.yml`, quoting of the clone path, process kill): the PR's ubuntu and Windows `check` jobs cover it, macOS runs after the merge; no manual matrix. Gates: CI `just scenario (ubuntu-latest)`; the local Windows `scenario` as `AGENTS.md` asks for a stack.

Cannot be shown: the `glab auth status` form against a real `glab` (the specification says so), that no credential window ever opens, and publication by a real planning sync (C12 runs without one).
