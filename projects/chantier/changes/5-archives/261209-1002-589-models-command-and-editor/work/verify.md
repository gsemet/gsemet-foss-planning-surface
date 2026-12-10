# CR-589 verification

Head: 55d52e3ce8f33e6ae31197e246d0b697af978f0a

All runs from the worktree's own code (`uv run --no-sync --project <worktree> chantier ...`, the worktree's `.venv` imports the worktree's `chantier`), against throwaway repositories of mine under `scratch:` (removed at the end). Judged SHA of every claim: 3787a1a, carried to 55d52e3 (second verification: `git show --stat 55d52e3` touches only `css/views/config-models.css` and `DESIGN.md`) unless a section below says it was re-run at 55d52e3.

## Gates and PR (cited, not rerun)

- Long gate: `work/gates/20261209-085712.log`, first line `gate CR-589 branch chantier/batch-34/cr-589-chantier-models-command-and-the-board-s- head 3787a1af6d8f8ff76108cd9a43a20e487db80829`, last line `result: pass at 3787a1af6d8f8ff76108cd9a43a20e487db80829`; `handoff CR-589` prints `result: pass at 3787a1af...` too.
- `gh pr checks 599` at this head: just check macos 1/2 and 2/2, ubuntu, windows 1/2 and 2/2, `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`: all `pass`. The Driver's note: rules say no pre-push checks, CI is the gate.
- PR body (`work/pr-body.md`) Known gaps say the browser and real-run evidence is UNVERIFIED: the runs below are that evidence.

## 1a. `models`, `models set`, `models set --reset` in a throwaway in-project repository (3787a1a) - PASS

Fresh repo, no chantier.yaml, cwd = the repo:

```text
$ models --host t3code coder
models (t3code)
coder: claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-sol (defaults)
coder escalation: claude-opus-5-5, gemini-4-neon, gpt-6.2-astra (defaults)
[exit 0]
```
After this read the tree held only `.git` (a read writes nothing).

```text
$ models set coder gemini-4-neon claude-opus-5-5 --host t3code
wrote chantier.yaml
coder: gemini-4-neon, claude-opus-5-5 (repository)
chantier.yaml is in the code repository: it is yours to commit; until it is committed, the main checkout may not be fast-forwarded after a merge
applies at the next start
[exit 0]
```
Created file (diff against nothing):
```text
+hosts:
+  t3code:
+    roles:
+      coder:
+        model:
+          - gemini-4-neon
+          - claude-opus-5-5
```
`git status`: `?? chantier.yaml` and `?? .agents/` (the store's lock folder: `.agents/changes/.gitignore` and `.lifecycle.lock` only; the spec allows it). No forge-journal.jsonl anywhere under the repo.

`models set coder --reset --host t3code` -> `wrote chantier.yaml` / `coder: claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-sol (defaults)` / the commit caveat / `applies at the next start`; the file is left at 0 bytes (the key removed).

Second repo with `chantier.yml`, a BOM, comments (`# my settings`, two `# keep`), keys `batch.slots`, `hosts.t3code.roles.verifier.effort`:

- `set coder --reset --host t3code` (key absent): `nothing written: chantier.yml holds no hosts.t3code.roles.coder.model` then the list in effect; `cmp` before/after: unchanged.
- `set verifier claude-opus-5-5 gemini-4-neon --host t3code`, then `set verifier inherit --host t3code`, `set coder claude-opus-5-5 --escalation --host t3code`, `set coder claude-opus-5-5 gemini-4-neon --host t3code`: each `wrote chantier.yml`, no `chantier.yaml` created, BOM still the first three bytes (`357 273 277`). Final diff against the original, additions only (comments and keys kept):
```text
8a9,14
>         model: inherit
>       coder:
>         escalation: claude-opus-5-5
>         model:
>           - claude-opus-5-5
>           - gemini-4-neon
```
(`inherit` written as the model; one-entry escalation written as a value.)
- A first attempt on a file of mine holding `limits: {}` was refused `chantier.yml:2: flow mappings (`{}`) are not accepted: use a block mapping`, exit 2, bytes unchanged (a problem in the file blocks the write).
- Refusals, each followed by `cmp` against the pre-run bytes = `BYTES UNCHANGED` (checked after the whole series and after the both-names case):
  - no `--host`: `error: models set needs --host (one of claude, copilot, t3code): it writes one host's list` exit 1
  - unknown role: `error: chantier.yml:15: role "nosuchrole" is not one of the plugin's roles: board-griller, coder, ...` exit 2
  - unknown model on Claude Code: `model "x" is unknown on Claude Code; known: claude-opus-5-5 (Claude Opus 5.5), ...` one line per entry, exit 2
  - duplicate: `"model" names the model "claude-opus-5-5" twice` exit 2
  - `inherit` in a list on T3 Code: `"inherit" stands alone, with no other model` exit 2; `inherit` on Claude Code: `model "inherit" is unknown on Claude Code` exit 2
  - `--escalation` on verifier: `"escalation" is set only on a role whose shipped defaults carry one: coder, conflict-resolver, debugger` exit 2
  - `default`: `error: no model is named "default": to take the value back, run `models set coder --reset --host claude`` exit 2
  - models with `--reset`: `models set takes models and --reset together: ...` exit 1; neither: `models set takes neither models nor --reset: ...` exit 1
  - both `chantier.yaml` and `chantier.yml`: `error: chantier.yaml and chantier.yml are both present: keep one` exit 2
- Read: `models --host claude zzz` -> `error: no role `zzz` on Claude Code` exit 1. With the host environment of this session stripped (`env -i`), `models verifier` printed one block per host (`models (claude)`, `(copilot)`, `(t3code)`), nothing refused.
- Not tried: `set` typed from a git worktree of the repo (I may not create one), `--reset` of a file holding other keys (only the absent-key case and the empty-result case).

## 1b. The same with an external planning surface (3787a1a) - PASS

Throwaway surface repo with a bare remote, project `demo`, clone `.repo` carrying a root `chantier.yaml`.

- Writer not running: `models set coder claude-opus-5-5 --host claude` -> `error: models set: the surface's writer is not running: nothing written; for the Chief of Staff: start the watcher, ...` exit 2; no `chantier.yaml` in the project folder. A read worked (`models (claude)`).
- Board started as a host background task over the scratch surface (`serve --port 0 --stop-idle`), writer `syncing` -> `synced`. Then:
  - `set coder gemini-4-neon claude-opus-5-5 --host t3code` -> `wrote projects/demo/chantier.yaml`, `coder: gemini-4-neon, claude-opus-5-5 (surface project)`, `applies at the next start`. File: `hosts: t3code: roles: coder: model: [- gemini-4-neon, - claude-opus-5-5]` (block sequence).
  - `set coder claude-haiku-5-5 --escalation --host claude`, `set coder claude-opus-5-5 claude-sonnet-5-5 --host claude`: file gains `claude: roles: coder: escalation: claude-haiku-5-5 / model: [- claude-opus-5-5, - claude-sonnet-5-5]`.
  - `set coder --reset --host claude` -> key removed, `coder: claude-sonnet-5-5 (defaults)`; file keeps `escalation: claude-haiku-5-5` only. `set foreman --reset --host claude` -> `nothing written: projects/demo/chantier.yaml holds no hosts.claude.roles.foreman.model`.
  - `overridden by`: with the clone's root `chantier.yaml` holding `hosts.t3code.roles.verifier.model: gpt-6.1-sol`, `set verifier claude-sonnet-5-5 gemini-4-neon --host t3code` printed `wrote projects/demo/chantier.yaml` / `verifier: gpt-6.1-sol (repository)` / `overridden by projects/demo/.repo/chantier.yaml` / `applies at the next start`; the clone's file untouched. Same line after `set verifier inherit --host t3code`.
  - Copilot: `set coder gpt-6.1-terra --host copilot` and `set coder acme-model-9 --host copilot` accepted (any well-formed id); `set coder inherit --host copilot` refused `model "inherit" is not valid on Copilot: expected a model identifier, letters, digits and . _ : @ - with no space (not inherit)`. T3 Code: `anthropic/claude-x` accepted, `"bad id!"` refused `expected inherit, <model> or <provider>/<model>`; `set foreman ... --escalation --host t3code` refused (`"escalation" is not set on a session`).
  - Journal: the first line of the project's `forge-journal.jsonl` is seq 1, written by my first browser save; none of the ~14 `models set` runs before it (08:17-08:19) appended a line.
- The writer's own commits (`chantier: demo: N files`) pushed to the bare remote once `git remote set-head origin -a` was run in my scratch surface (my setup, `not-a-branch` until then); the writer state read `synced`.
- Not tried: `set` through a profile (`chantier login`): UNPROVEN. No agent start on a list set this way: not tried.

## 2. The board in a real browser (Chromium 159 driven by Playwright, scratch surface) (3787a1a)

Driven as: add, reorder, remove, Save, "use the inherited value" on Claude Code `coder`; T3 Code typed add, parent's-model action, add on `inherit`, duplicate; the overridden `verifier`; desktop 1400x900 and phone 375x812. Text of the cell after each step was printed; page text replaced the home folder and user name before each shot; I opened every kept image: no username or home folder.

- Add (select `claude-haiku-5-5`) then Save: cell `1 claude-sonnet-5-5 | 2 claude-opus-5-5 | 3 claude-haiku-5-5`, `inherited: claude-sonnet-5-5 (defaults)` + `use the inherited value`, notes `wrote projects/demo/chantier.yaml` / `applies at the next start` - PASS.
- Reorder (move 3 up) + Save: `sonnet, haiku, opus` - PASS (`evidence/02-claude-coder-reordered-pc.png`).
- Remove x2 + Save: one entry left, remove button disabled (`is_disabled() == True`) - PASS.
- "use the inherited value" + Save: cell back to `from defaults: a change writes the whole list in the project file`, `in effect: claude-sonnet-5-5 (defaults)`, key gone - PASS.
- T3 Code: typed `openai/gpt-6.1-sol` added and saved (3 entries); "use the parent's model" + Save wrote `inherit` in place of the whole list (`in effect: inherit (surface project)`); typing `claude-opus-5-5` on `inherit` + Save gave `1 claude-opus-5-5` (replaces `inherit`); a duplicate was refused with `projects/demo/chantier.yaml:7: role "coder": "model" names the model "claude-opus-5-5" twice` and the cell kept the page's list - PASS (`evidence/05-t3-parent-model-pc.png`).
- Overridden role: `t3code/verifier`: editor shows the project's `inherit`, then `in effect: gpt-6.1-sol (repository)` and `overridden by projects/demo/.repo/chantier.yaml` - PASS (`evidence/06-t3-verifier-overridden-pc.png`).
- Host matrix on the page: Claude Code add = select (catalogue models not listed) only; T3 Code add = typed input + add + parent's-model action; Copilot add = select (1) and typed input (1) - PASS.
- `config@1` lines for list saves: seq 2 `old: "claude-sonnet-5-5, claude-haiku-5-5"`, `new: "claude-haiku-5-5, claude-sonnet-5-5"` (a pure reorder keeping a different first entry; the lines are the whole lists joined by ", ") - PASS.
- Phone width (3787a1a): FAIL, 140 px tall add controls (superseded by the re-run below, kept for the record).

## 2b. Second verification at 55d52e3 (re-run) - PASS

Patch since 3787a1a (`git show --stat 55d52e3`): `config-models.css` (+7: inside `@media (max-width: 760px)`, `.config .madd select, .config .madd input[type="text"] { flex: 0 0 auto; width: 100% }`) and one sentence of `DESIGN.md` ("each at its normal control height"). Nothing else: every claim above not re-run here is carried from 3787a1a for that reason.

Throwaway surface (scratch repo + bare remote, project `demo`), board started as a host background task `serve --port 0 --stop-idle`, writer `synced`; Chromium driven by Playwright, private key in the URL (not recorded).

- 375x812, Playwright `bounding_box`, `reference .btn height 32`:
  - Claude Code `coder`: `.madd select` w 267 h 30 (was 140), `.madd` h 30.
  - T3 Code `coder`: `.madd input[type="text"]` w 267 h 28 (was 140), add button h 32, parent's-model button h 32, `.madd` h 64; all visible and enabled.
  - Reachable: on the phone page, selecting `claude-haiku-5-5` gave `['claude-sonnet-5-5', 'claude-haiku-5-5']`; typing `openai/gpt-6.1-sol` + add on T3 Code gave 4 entries; the Save bar appeared (`[data-save]` count 1).
  - Images (opened, no username or home folder): `verifier/evidence/11-claude-coder-phone-r3.png`, `verifier/evidence/12-t3-coder-phone-r3.png`.
- 1400x900 desktop, Claude Code `coder`: start `[sonnet]`; add haiku, add opus -> `[sonnet, haiku, opus]`; move 3 up -> `[sonnet, opus, haiku]`; remove first -> `[opus, haiku]`; Save: notes `wrote projects/demo/chantier.yaml` / `applies at the next start`, cell `[opus, haiku]`, file `hosts: claude: roles: coder: model: [- claude-opus-5-5, - claude-haiku-5-5]`. Select h 30 (w 274-291). Image `verifier/evidence/13-claude-coder-desktop-saved-r3.png`.
- Gates at 55d52e3 (cited, not rerun): the brief says CI (8 jobs) and the local long gate are green at this head, the Driver's statement; I did not re-read the log or the forge's list here (UNCHECKED by me; the patch is CSS and one doc sentence).
- A first phone try in which my script fired `change` on the select twice added nothing: my double event against the re-rendered select, not the page; without it the pick added as shown.

Observation, not charged to this CR: a change made less than about 2 s after a Save is sometimes refused `projects/demo/chantier.yaml changed since you read it: reload it` (Playwright run: the page's `config.put` went out with the sha of the previous file while the re-read `config.get` was still in flight; the server's `config.get` right after a put returns the new sha, checked over HTTP). `git diff` of the base shows this CR changes neither `judge` nor `save`'s sha handling.

## Matrix (quoted from the runs above)

| Host | Shipped list | User list | `models set` accepts | Board add |
|---|---|---|---|---|
| Claude Code | `claude-sonnet-5-5 (defaults)` | `(surface project)` / `(repository)` | the four catalogue models | catalogue select |
| T3 Code | `claude-sonnet-5-5, gemini-4-carbon, gpt-6.1-sol (defaults)` | its layer | `<model>`, `<provider>/<model>`, `inherit` alone | typed + parent's model |
| Copilot | `gpt-6.1-sol (defaults)` | its layer | catalogue or any well-formed id | select and typed |

| Planning | `models set` | Board |
|---|---|---|
| External, writer running | surface project file (shown) | editable, same file (shown) |
| External, writer not running | refused, nothing written (shown) | not tried (save refused as today) |
| In-project | root `chantier.yaml`/`.yml`, uncommitted (shown) | read-only: not tried |

## Cleanup

Second run: board stopped with `POST /api/v1/call/server.stop` (header `X-Chantier-Board-Key: <key>`): `{"ok":true,"status":200,"data":{"stopping":true,"pid":21712}}`; the `server` entry is gone from the scratch `server.json`, the address answers nothing (`000`), PID 21712 gone (`tasklist`); my background task ended by itself (exit 0). Scratch folder removed. (First run: as before, stopped with `TaskStop`.)

## Verdict

VERIFIED at 55d52e3: the phone-width failure is fixed (controls 28 to 32 px tall, reachable and usable), the desktop editor flow is unchanged, and every other claim is carried from 3787a1a.
