# CR-675 verification: VERIFIED

Head: 57d35d0a3539d6c120425215ca1f3de045b2d551
PR: https://github.com/gsemet/chantier/pull/722 (draft); D1 to D5 and evidence points 1 to 9 proved.
Repeat pass after the restack on CR-674's head c034d63 (before: head 4a1f600, base c1505b8).
Not judged: the PR's description.
open: none

## What moved (57d35d0)

`git range-diff c1505b8..4a1f600 c034d63..57d35d0`: one commit, one difference, the size ceilings in `tests/test_help_topics.py`.

    +# CR-675 raised both by `models set --surface` in the `config` topic, and the references one by
    +# `configure.md`'s question on which projects a change is for.
    +TOPICS_TOTAL = 385_800
    +REFERENCES_TOTAL = 731_400      (was 731_300 on the old base)

`git diff --stat 4a1f600 57d35d0`: 7 files, those of CR-674's commit (`git diff --stat c1505b8..c034d63`): `CONSTITUTION.md`, `CONTRIBUTING.md`, `topics.json`, `commands/help.py`, `declare/help.py`, `test_help_pages.py`, `test_help_topics.py`. None of the CR's models, write or card files differs, nor `test_models_command.py`. No conflict marker at the head (`git grep` over `AGENTS.md CONSTITUTION.md CONTRIBUTING.md docs skills`: no match). `git status --porcelain`: empty.

CR-674 changes how `help` serves topics, so the served text was read again at 57d35d0: `help config` prints "`models set` writes one list, on the user's word only: in the project's file, or with `--surface` in the surface root's, for all its projects. A setting meant for every project goes there, never copied into each." `models --help` lists `[--surface]` in both set forms and "the planning surface root's chantier.yaml, for all its projects".

## Proof carried

Reason for every claim marked "carried from 4a1f600" below: the code, cards and tests it rests on are byte-identical at 57d35d0 (above). Method then: `work/verifier/flow.py` ran the worktree's CLI (`uv run --no-sync --project <worktree> chantier`) over a throwaway surface `<scratch>/s` (projects `demo` and `other`, a bare remote) and an in-repository project `<scratch>/r`, with its own config folder. Full output: `work/verifier/flow.log` (not published).

## Decisions of the specification

D1 proved, carried from 4a1f600: `--surface` writes the root file; without it the project's (or the repository's) file, as before. See points 1 and 6.
D2 proved by the card's text, carried from 4a1f600; no live `/chantier:configure` session was run. `references/configure.md`: "3. **Which projects**, only with an external planning surface and something to change, once: this project (the recommendation), or all the surface's projects." and section 4 names "the surface root's `chantier.yaml`, by the same rules". A root file holding `model`, `effort` and `context.autocompact`, as that card writes them, is accepted: `playbook --host claude` in `other` printed `playbook: chantier.yaml, valid`, `coder: ... model=opus ... [surface] effort=low [surface]`, `context: autocompact 250000 [surface]`, exit 0.
D3 proved (57d35d0): `git diff --stat c034d63..57d35d0` holds no file under `chantier/board` or `chantier/clients`. Board probe carried from 4a1f600: `config.put` of `coder.model` on `demo` returned 200, `wrote projects/demo/chantier.yaml`, the root file's list unchanged; `config.put surface.slots=3` returned 200, `wrote chantier.yaml`, the root's role list kept; `config.get` on `other` gave layer `surface`.
D4 proved (57d35d0): the existing copies are untouched. See point 8.
D5 proved (57d35d0): no root `chantier.yaml` on the owner's surface. See point 8.

## Point 1: creates the root file, a second project reads it

1 proved, carried from 4a1f600. `models set coder opus sonnet --host claude --surface` (demo), exit 0:

    wrote chantier.yaml
    coder: claude-opus-5-6, claude-sonnet-5-6 (surface)
    applies at the next start

Root file then: `hosts.claude.roles.coder.model: [opus, sonnet]`; `demo/chantier.yaml` and `other/chantier.yaml` absent. `models coder --host claude` in `other`: `coder: claude-opus-5-6, claude-sonnet-5-6 (surface)`.

## Point 2: `surface.slots` and a comment are kept

2 proved, carried from 4a1f600. Root before: `b'# shared by every project\nsurface:\n  slots: 4 # drivers\n'`. After the same write: those bytes, unchanged, followed by the `hosts:` block. With `chantier.yml` as the only root file (BOM, comment, CRLF): `wrote chantier.yml`, BOM and comment kept, LF endings (as documented), no `chantier.yaml` created; `--reset --surface` then removed the key from it.

## Point 3: the override is named

3 proved, carried from 4a1f600. With `demo/chantier.yaml` holding `model: haiku`:

    wrote chantier.yaml
    coder: claude-haiku-5-5 (surface project)
    overridden by projects/demo/chantier.yaml
    applies at the next start

`demo/chantier.yaml` unchanged; `other` reads the new root list. With the code repository's file holding the key too: `coder: claude-sonnet-5-6 (repository)`, `overridden by <scratch>/c/chantier.yaml` (the strongest); same when only that file holds it. A project's `model: default` keeps the root's list out (`coder: claude-sonnet-5-6 (defaults)`) and is named as the override. `other`'s file alone holding the key, even as invalid YAML: the write from `demo` succeeds and never names it.

## Point 4: `--reset --surface`

4 proved, carried from 4a1f600. Key held: `wrote chantier.yaml`, `coder: claude-sonnet-5-6 (defaults)`, the root file back to its `surface` lines. Again: `nothing written: chantier.yaml holds no hosts.claude.roles.coder.model`, every file's bytes unchanged. No root file: `nothing written: chantier.yaml does not exist, so it holds no hosts.claude.roles.coder.model`, none created.

## `--surface --escalation`, no test covers it

Carried from 4a1f600.

- `set coder opus --escalation`, project holding `model` only: `coder escalation: claude-opus-5-6 (surface)`, no override line.
- Project holding `escalation: sonnet`, `set coder opus fable --escalation`: `wrote chantier.yaml`, `coder escalation: claude-sonnet-5-6 (surface project)`, `overridden by projects/demo/chantier.yaml`; root `escalation: [opus, fable]`; `other` reads it with `(surface)`; the project's file unchanged.
- Code repository's file holding it too: `overridden by <scratch>/c/chantier.yaml`.
- `--reset --escalation`: `wrote chantier.yaml`; again: `nothing written: chantier.yaml holds no hosts.claude.roles.coder.escalation`, bytes unchanged.

## Point 5: refusals, every file's bytes unchanged

5 proved, carried from 4a1f600.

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

On the very first call over the fresh surface the CLI added its usual ignore lines to `demo/changes/.gitignore`; no configuration file changed, and the next refusal left every byte as it was.

## Point 6: where the write goes

6 proved, carried from 4a1f600.

| Planning | Without `--surface` | With `--surface` |
| --- | --- | --- |
| External surface | `wrote projects/demo/chantier.yaml`, root absent | `wrote chantier.yaml`, project's file absent |
| In the repository | `wrote chantier.yaml` (`r`'s root, `(repository)`, the "yours to commit" line) | refused, exit 2, nothing written |

The scratch board's planning sync committed and pushed the root file (`remote main:chantier.yaml` held the list and `surface.slots: 3`; local == remote). Its `blocked: not pushed yet (not-a-branch)` lines came from the scratch remote lacking `origin/HEAD`; after `git remote set-head origin -a` there, state `synced`.

Docs' way to drop a copy: `models set coder --reset --host claude` in `demo` (holding `haiku`) gave `coder: claude-opus-5-6, claude-sonnet-5-6 (surface)`.

## Point 7: existing tests pass unchanged

7 proved (57d35d0). `git diff -U0 c034d63..57d35d0 -- skills/chantier/scripts/cli/tests` removes only the two ceiling constants (`test_help_topics.py`), one docstring line and one import line (`test_models_command.py`); the rest is added. No Configuration page test is in the diff. They pass in CI: `gh pr checks 722` at head 57d35d0 (`gh pr view 722` headRefOid): `just check (ubuntu-latest)` pass 15m43s, `just check (windows-latest, 1/2)` pass 14m55s, `(2/2)` pass 14m37s. This run also proves the resolved ceilings. The test suite was not run here.

## Point 8: the real surface's `chantier.yaml` files (read only)

8 proved (57d35d0).

- `ls -a <surface>`: no `chantier.yaml` or `chantier.yml` at the root.
- `git ls-files "*chantier.yaml" "*chantier.yml"`: the six `projects/*/chantier.yaml` (agentic-planning-surface, chantier, markdown-okf-schema-studio, mcp-router, okf-schema, print-family-photo).
- `git status --porcelain --untracked-files=all` on those paths and the root names: empty.
- Last commit touching them: `13e187479 2026-12-22 18:45:56 +0100`, before this CR was added (2026-12-24).

## Point 9: the checks of `AGENTS.md`

9 proved (57d35d0). Same `gh pr checks 722`: the three `just check` jobs pass, `just eval-dry-run (ubuntu-latest)` pass 3m32s, `(windows-latest)` pass 11m5s, `just scenario (ubuntu-latest)` (the long gate) pass 9m17s. The local Windows run of the long gate is not owed here: in a stack only the top CR owes it, and CR-675 is below CR-676.

## Notes

- This pass started no board or server. Its CI watch was one foreground `gh pr checks --watch` that hit the tool's timeout, was moved to the background and stopped by `TaskStop` (bc389gh30); the second watch returned in the foreground.
- Not probed, stated by the PR as a known gap: two `--surface` writes at once from two projects are not serialised (`edit_write.py` takes the current project's lock). The specification asks nothing on it.
- No image in this pass.
