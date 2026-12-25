# CR-677 verify
result: VERIFIED (second pass; C1, C11 and C16, failed at 5e3d40b, hold)
Head: 268ed758d16f8babc515c4c53d1cef5b6f0bde38
failed: none; UNVERIFIED: none
open: none
To know, no claim fails on it: with both files changed by another writer, one more project change (not Save) drops the pending surface change with no word about it (see "## Observations").

## How it was checked

Judged 268ed758d16f8babc515c4c53d1cef5b6f0bde38 (worktree clean; `gh pr view 727`: `headRefOid` the same, OPEN, MERGEABLE), base 938b345. `git range-diff` of the brief: commit 1 is `=` (c875867f); new are aacfe326 and 268ed758, which touch the save flow (`config-save.js`), the router's fragment, the untold filter (`board/api/topics.py`, `forge/journal.py`, `forge/schemas_newest.py`, a docstring in `playbook/newest.py`), their tests and docs. No i18n, CSS or markup file. What the base brought (CR-680) touches none of the claims' proofs.

Real flow: `verifier/scratch.py make` (a copy of `docs/demo` under `work/scratch/`, its own repository), `scratch.py board` (head CLI), the page driven by Playwright (`uv run --with playwright python <script>.py "<board url>"` from `work/verifier/`), CLI calls by `scratch.py cli ...`; `scratch.py patched ...` is the head CLI with `claude-opus-5-7` and `claude-sonnet-5-7` added to the catalogues (no worktree file edited). Board stopped by `POST /api/v1/call/board.stop` with `X-Chantier-Board-Key: <key>` (`{"stopping":true,"pid":36356}`), then curl exit 7 and no `board` entry in the scratch `board.json`; scratch copies removed, `inspector-diff-*.patch` kept. First pass's proofs: `verifier/verify-5e3d40b.md`.

Cited, not rerun: `work/gates/20261225-122857.log`, first line `gate CR-677 branch chantier/batch-37/cr-677-configuration-on-one-page-role-flows-one head 268ed758d16f8babc515c4c53d1cef5b6f0bde38`, last `result: pass at 268ed758...` (two over-budget WARN lines); `gh pr checks 727` at this head: 6 pass (`just check` ubuntu and windows 1/2, 2/2; `eval-dry-run` ubuntu and windows; `scenario` ubuntu); `handoff CR-677`: `[x] long gate passed`.

## C1
C1: PASS at 268ed75. `c1_hash.py` at 1400x900 and 375x800, first load with the key, later load, reload, typed hash: `location.hash` stays `#limits` / `#timing` and the page scrolls (at base of the failure it was `''`). `r2_c1.py` also at 500 px high: with no hash the inner scroller is at 0; `#limits` puts Settings at the top (top 58-90); `#timing` shows "Waiting" (598 of 900, 198 of 500, 390 of 800, 90 of 500), at the top or with the scroller at its end. "Team" and "Settings" still jump; a move to another view drops the fragment (`?p=shop-api&v=home`); no page error. No tab bar and the parts' order: carried from 5e3d40b: no markup in the delta (seen again in the head's captures, C15).

## C2
C2: PASS carried from 5e3d40b: flows and cards not in the delta. `c2_extra_role.py`, `c_layout.py`: 19 roles, 19 cards on t3code, claude, copilot; Study = `researcher`, `study-reviewer`; no `study-driver`; a prepared role lands in "Outside the flows".

## C3
C3: PASS carried from 5e3d40b: card drawing not in the delta. T3 Code `Coder / Sonnet 5.6 / High / then Carbon 4`, `CR Driver: Sonnet 5.6 / Medium / then Carbon 4`, `Spec Critic: Fable 5.2 / then Neon 4`; Claude Code `Coder / Sonnet / Medium`; equal to `config/chantier.defaults.yml`.

## C4
C4: PASS at 268ed75 (`save()` changed, so run again). `c4_c5.py`: first choice to Newest Opus, add, move up, remove, one escalation change: each `dry_run True`, file unchanged, 0 writing puts, bar `1 change: Coder`; Cancel restores the rows, file unchanged. Save: one writing put, `coder.model [newest-opus, newest-fable, gpt-6.1-sol]`, `escalation [newest-fable, gemini-4-neon, gpt-6.2-astra]`; comments and other keys kept.

## C5
C5: PASS at 268ed75 for the page and `config.put`: `c4_c5.py`: X-high on the card before Save (file unchanged), Save writes `effort: xhigh`; `ultra` refused at dry run and save with `effort "ultra" is not one of low, medium, high, xhigh, max`, any effort on Copilot refused with the `effort-at-start` text; file unchanged; 0 effort controls over 19 Copilot editors. `brief`'s start block, the journal's "at the next start" and "Default" removing the key: carried from 5e3d40b: the delta touches neither.

## C6
C6: PASS carried from 5e3d40b: the replacement and a one-file Save are unchanged (`write(false)` as before). `c6.py`: Sonnet 5.6 -> Newest Opus 13 lists, Opus 5.6 9, Astra 6.2 9, each by one Save, no other list, host or key, no model twice.

## C7
C7: PASS carried from 5e3d40b: resolution unchanged (`playbook/newest.py` docstring only). `c7.py`: Claude families = `MODELS["claude"]`; Copilot's the highest GA version per family; T3 Code equal or higher than shipped, GPT and Gemini as Copilot's.

## C8
C8: PASS carried from 5e3d40b: not in the delta. `models set coder newest-foo` refused on three hosts with the known families; `anthropic/newest-opus` refused; `newest-opus` with its identifier: `names the model ... twice`; file unchanged.

## C9
C9: PASS carried from 5e3d40b: not in the delta. `models set coder newest-sonnet --host t3code` keeps the alias; `models`, `playbook` show the model; `brief` starts it, or the next entry under `--offered`.

## C10
C10: PASS at 268ed75 (the stale path changed). `c10.py`, `c10b.py`: typed `newest-foo`, `batch.slots -1`, `context.maximum 0`: server text, rows and fields go back (4, 400), file unchanged; the repository override of `specifying.parallel` shows 7 and `overridden by .../.repo/chantier.yaml`; a file edited under the page, at a change and at Save: `projects/shop-api/chantier.yaml changed since you read it: reload it`, the hand edit kept. Read-only project with no planning surface: carried from 5e3d40b: `load()` and the controls unchanged.

## C11
C11: PASS at 268ed75.
- `c11.py`: 167500 reads 167.5 and `90s` 1.5, a save of another key leaves them and the root file byte-identical; both pending with a prepared refusal of the surface put: project written, `The project's changes are saved. | prepared refusal of the surface file | 1 change: Drivers at once...`, root unchanged, the next Save writes `slots: 3`.
- `r2_c11.py`, both kinds pending (`batch.slots 7`, `surface.slots 4`), another writer changes the same key, one Save:
  - root moved (to 9): sent `WRITE batch.slots 200`, `WRITE surface.slots 409`, `dry 200`; bar `wrote ... slots 3 -> 7 | The project's changes are saved. | chantier.yaml changed since you read it: reload it | 1 change: Drivers at once...`; root still 9; a second Save: `surface.slots 9 -> 4`.
  - project moved (to 8): sent `WRITE batch.slots 409` only; bar `projects/shop-api/chantier.yaml changed since you read it: reload it | 1 change: Drivers at once...`; the field shows 8, the file keeps 8, root untouched; the surface change stays pending, the second Save writes it. The project's change is dropped with its refusal, as before the CR ("a stale file is handled as today").
  - both moved: bar says `projects/shop-api/chantier.yaml changed since...` and `chantier.yaml changed since...`; nothing written (8 and 9 kept); the surface change stays pending; only a second Save writes 4.

## C12
C12: PASS carried from 5e3d40b: no markup, CSS or key handling in the delta. `c12.py`: keyboard from card to Save; at 375 px `scrollWidth=375` on three hosts.

## C13
C13: PASS carried from 5e3d40b: no markup, CSS or word changed. Pairs in `verifier/evidence/before-after.md`; three cosmetic differences the specification does not list: the Waiting rows keep today's words and help lines, the wake warning is red text where the mock has an amber badge, "Default here: <effort>" under the effort.

## C14
C14: PASS carried from 5e3d40b: no i18n or CSS file in the delta. 181 keys in en and in fr, no new custom property; `tests/test_board_design.py` in the CI `check` jobs, green at 268ed75.

## C15
C15: PASS at 268ed75. `just docs-screenshots-pr work/scratch/shots <worktree> config,config-settings`: `wrote config-pc.png`, `config-settings-pc.png`, `config-phone.png`, `config-settings-phone.png`, exit 0 (asyncio `ConnectionResetError` traces on stderr). The delta's docs, read against the runs: `chantier-web.md` and `DESIGN.md` on a two-file Save (C11), `planning-folder.md`, `server-api.md` and `CONSTITUTION.md` on the untold first record (C16); the `#limits`/`#timing` sentence is now true (C1). Other docs of section 7: carried from 5e3d40b.

## C16
C16: PASS at 268ed75 (T3 Code; scratch batch's `host` set to `t3code`). `r2_c16.py`, with the Notifications page's "Recent activity" and `chantier live`'s own `Link`, `Model` and plain renderer (the command wants a terminal) open before the starts; the script labels the page's lines "web Home lines".
- First records (`newest-haiku`, `newest-sonnet`; `newest-opus`, `newest-fable` before): journal `old None, wakes False`; page lines `[]`, live lines `[]`.
- `patched brief coder 142 --batch batch-03`: `model: claude-sonnet-5-7`, no question, the notice above the block; journal `claude-sonnet-5-6 -> claude-sonnet-5-7, wakes True`; page and live show that line and no other. Same for Opus 5.6 -> 5.7.
- A second patched start and a shipped (older) one append nothing.
- `events` topic over `POST /api/v1/poll`, `after: 0`: `newest@1` lines seq 14 and 17 only (the two that wake); records 11, 13, 15, 16 not sent.
- `watch --after 10` and `watch --once --after 10`: the two `newer model in use` lines, no `None ->`.
- Banner: `newer model in use since Dec 25: Newest Sonnet claude-sonnet-5-6 → claude-sonnet-5-7 (T3 Code, coder)`.
- Exact models append nothing, a read-only journal leaves the start block: carried from 5e3d40b: `note`'s code is unchanged.

## C17
C17: PASS carried from 5e3d40b: not in the delta. Shipped catalogue: no warning; patched: one `config warning: ... the later entry is ignored`, `models set demo-driver newest-sonnet` writes.

## C18
C18: PASS carried from 5e3d40b: not in the delta. `c18_c20.py`: only the roles the view marks generic say "Generic agent, every tool"; the `newest@1` line says so (`generic: true`).

## C19
C19: PASS carried from 5e3d40b: not in the delta. Claude Code menu: families only, the line on the version, no pin, no "now".

## C20
C20: PASS carried from 5e3d40b: list changes not in the delta. `c18_c20.py`, `c20b.py`: `newest-opus` kept through reorder, add, removal and replace on three hosts.

## C21
C21: PASS carried from 5e3d40b: not in the delta. No "Other settings", no "Files read"; "Details" closed, agent field (none for Researcher), each layer's value.

## Observations

- Both files changed by another writer while both kinds are pending, then one more project change instead of Save (`r2_c11.py`, last case): the bar shows the project's refusal only, the Save bar goes, and `surface.slots` reads the other writer's 9: the pending 4 is dropped unsaid. Nothing is written or overwritten. Cause (code read): `judgeFile` calls `reload()` without `hold`, which empties `draft.surface` when the surface file moved; the same line was there at 5e3d40b. No claim covers this path (C11 and the docs speak of Save).
- Carried from 5e3d40b: "Everywhere, replace" preselects the first other family; the pinned menu's inherit entry reads "Parent's model" where section 3 says "Use the parent's model".

## Images, each opened once

The four captures of this pass (`work/scratch/shots/`, removed with the scratch copies): no username, no home folder; each shows the single page or its Settings. The PR's and the first pass's images are unchanged in the delta: carried from 5e3d40b.
