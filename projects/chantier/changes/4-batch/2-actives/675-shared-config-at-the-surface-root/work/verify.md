# CR-675 verification: VERIFIED

Head: 4a1f600250897e0157999ba131799065c336871e
PR: https://github.com/gsemet/chantier/pull/722 (draft); evidence points 1 to 6 and 8, and D1 to D5, proved.
UNVERIFIED (Point 7, the pass only): the three `just check` jobs at the head were still pending.
Not judged: point 9 (CI and Driver), and the PR's description.
open: none failed

## Method

All claims judged at 4a1f600. `work/verifier/flow.py` runs the worktree's CLI (`uv run --no-sync --project <worktree> chantier`) over a throwaway surface `<scratch>/s` (projects `demo` and `other`, a bare remote) and an in-repository project `<scratch>/r`, with its own config folder. Full output: `work/verifier/flow.log` (not published). `<scratch>` was `work/scratch/v`, removed afterwards. Worktree clean at the head (`git status --porcelain`: empty).

## Decisions of the specification

D1 proved (4a1f600): `--surface` writes the root file; without it the project's (or the repository's) file, as before. See points 1 and 6.
D2 proved by the card's text (4a1f600); no live `/chantier:configure` session was run. `references/configure.md`: "3. **Which projects**, only with an external planning surface and something to change, once: this project (the recommendation), or all the surface's projects." and section 4 names "the surface root's `chantier.yaml`, by the same rules". A root file holding `model`, `effort` and `context.autocompact`, as that card writes them, is accepted: `playbook --host claude` in `other` printed `playbook: chantier.yaml, valid`, `coder: ... model=opus ... [surface] effort=low [surface]`, `context: autocompact 250000 [surface]`, exit 0.
D3 proved (4a1f600): no file under `chantier/board` or `chantier/clients` in `git diff --stat origin/main...HEAD`. On the scratch board: `config.put` of `coder.model` on `demo` returned 200, `wrote projects/demo/chantier.yaml`, the root file's list unchanged; `config.put surface.slots=3` returned 200, `wrote chantier.yaml`, the root's role list kept; `config.get` on `other` gave layer `surface`.
D4 proved: the existing copies are untouched. See point 8.
D5 proved: no root `chantier.yaml` on the owner's surface. See point 8.

## Point 1: creates the root file, a second project reads it (4a1f600)

`models set coder opus sonnet --host claude --surface` (demo), exit 0:

    wrote chantier.yaml
    coder: claude-opus-5-6, claude-sonnet-5-6 (surface)
    applies at the next start

Root file then: `hosts.claude.roles.coder.model: [opus, sonnet]`; `demo/chantier.yaml` and `other/chantier.yaml` absent. `models coder --host claude` in `other`: `coder: claude-opus-5-6, claude-sonnet-5-6 (surface)`.

## Point 2: `surface.slots` and a comment are kept (4a1f600)

Root before: `b'# shared by every project\nsurface:\n  slots: 4 # drivers\n'`. After the same write: those bytes, unchanged, followed by the `hosts:` block. With `chantier.yml` as the only root file (BOM, comment, CRLF): `wrote chantier.yml`, BOM and comment kept, LF endings (as documented), no `chantier.yaml` created; `--reset --surface` then removed the key from it.

## Point 3: the override is named (4a1f600)

With `demo/chantier.yaml` holding `model: haiku`:

    wrote chantier.yaml
    coder: claude-haiku-5-5 (surface project)
    overridden by projects/demo/chantier.yaml
    applies at the next start

`demo/chantier.yaml` unchanged; `other` reads the new root list. With the code repository's file holding the key too: `coder: claude-sonnet-5-6 (repository)`, `overridden by <scratch>/c/chantier.yaml` (the strongest); same when only that file holds it. A project's `model: default` keeps the root's list out (`coder: claude-sonnet-5-6 (defaults)`) and is named as the override. `other`'s file alone holding the key, even as invalid YAML: the write from `demo` succeeds and never names it.

## Point 4: `--reset --surface` (4a1f600)

Key held: `wrote chantier.yaml`, `coder: claude-sonnet-5-6 (defaults)`, the root file back to its `surface` lines. Again: `nothing written: chantier.yaml holds no hosts.claude.roles.coder.model`, every file's bytes unchanged. No root file: `nothing written: chantier.yaml does not exist, so it holds no hosts.claude.roles.coder.model`, none created.

## `--surface --escalation`, no test covers it (4a1f600)

- `set coder opus --escalation`, project holding `model` only: `coder escalation: claude-opus-5-6 (surface)`, no override line.
- Project holding `escalation: sonnet`, `set coder opus fable --escalation`: `wrote chantier.yaml`, `coder escalation: claude-sonnet-5-6 (surface project)`, `overridden by projects/demo/chantier.yaml`; root `escalation: [opus, fable]`; `other` reads it with `(surface)`; the project's file unchanged.
- Code repository's file holding it too: `overridden by <scratch>/c/chantier.yaml`.
- `--reset --escalation`: `wrote chantier.yaml`; again: `nothing written: chantier.yaml holds no hosts.claude.roles.coder.escalation`, bytes unchanged.

## Point 5: refusals, every file's bytes unchanged (4a1f600)

| Case | Exit | Text (start) |
| --- | --- | --- |
| in-repository project, with model, `--escalation`, `--reset` | 2 | `models set --surface: this project plans in its own repository; it has no planning surface` (and `git status` of `r` unchanged) |
| `models coder --surface`, `models --surface --host claude` | 1 | `--reset, --escalation and --surface go with set` |
| no planning sync running | 2 | `models set: the planning sync is not running: nothing written; ...` (same text without `--surface`) |
| unknown model, unknown escalation model, `inherit` on Claude Code | 2 | `chantier.yaml:8: role "coder": model "..." is unknown on Claude Code` |
| model `default` | 2 | `no model is named "default"` |
| models with `--reset`; no `--host` | 1 | usage lines |
| both root files | 2 | `chantier.yaml and chantier.yml are both present: keep one` |
| invalid root YAML | 2 | `chantier.yaml: while parsing a flow sequence` |

On the very first call over the fresh surface the CLI added its usual ignore lines to `demo/changes/.gitignore` (`git diff`: `STATUS.md`, `.lock`, ... `*.tmp`); no configuration file changed, and the next refusal left every byte as it was.

## Point 6: where the write goes (4a1f600)

| Planning | Without `--surface` | With `--surface` |
| --- | --- | --- |
| External surface | `wrote projects/demo/chantier.yaml`, root absent | `wrote chantier.yaml`, project's file absent |
| In the repository | `wrote chantier.yaml` (`r`'s root, `(repository)`, the "yours to commit" line) | refused, exit 2, nothing written |

Also: `models --help` lists `[--surface]` in both set forms and describes the flag. The scratch board's planning sync committed and pushed the root file (`remote main:chantier.yaml` held the list and `surface.slots: 3`; local == remote). Its `blocked: not pushed yet (not-a-branch)` lines came from my scratch remote lacking `origin/HEAD`; after `git remote set-head origin -a` there, state `synced`.

Docs' way to drop a copy (4a1f600): `models set coder --reset --host claude` in `demo` (holding `haiku`) gave `coder: claude-opus-5-6, claude-sonnet-5-6 (surface)`.

## Point 7: existing tests unchanged (4a1f600)

`git diff -U0 origin/main...HEAD -- .../cli/tests` removes only two ceiling constants (`test_help_topics.py`), one docstring line and one import line (`test_models_command.py`); the rest is added. No Configuration page test is in the diff.
UNVERIFIED: that they pass. `gh pr checks 722` at the head: `just check` (ubuntu; windows 1/2 and 2/2) pending; `just eval-dry-run` (ubuntu, windows) pass; `just scenario (ubuntu-latest)` pass. CI owns it and the test suite was not run here. For context only, `work/check-changed.log` ends on `678 passed` but names no SHA.

## Point 8: the real surface's `chantier.yaml` files (read only)

- `ls -a <surface>`: no `chantier.yaml` or `chantier.yml` at the root.
- `git ls-files`: the six `projects/*/chantier.yaml` (agentic-planning-surface, chantier, markdown-okf-schema-studio, mcp-router, okf-schema, print-family-photo).
- `git status --porcelain --untracked-files=all` on those paths and the root names: empty.
- Last commit touching them: `13e187479 2026-12-22 18:45:56 +0100`, before this CR was added (2026-12-24).

## Cleanup and notes

- My board (PID 28024) stopped by `POST /api/v1/call/board.stop` with `<key>`: 200; its `board` entry gone, the address no longer answering, the background task ended (exit 0). Two earlier start attempts exited 4 (no planning folder) and left nothing.
- The stopped earlier Verifier: no process naming the CR's folder or the worktree was found. `work/scratch/` keeps only the Inspector's two patches.
- Not probed, stated by the PR as a known gap: two `--surface` writes at once from two projects are not serialised (`edit_write.py` takes the current project's lock). The specification asks nothing on it.
