# CR-677 verify
result: NOT VERIFIED
Head: 5e3d40b67778c52b212164edfdbd08469ef1905c
failed (heading "## <id>" below):
- C1: `#limits` and `#timing` in the address do not open the page at their section on load
- C11: both kinds pending and the root file moved: the surface change is dropped with no message
- C16: the first record (`wakes: false`) is told to the Chief of Staff as "newer model in use: ... None -> ..."
open: C1, C11, C16; nothing UNVERIFIED

## How it was checked

Every claim: judged 5e3d40b67778c52b212164edfdbd08469ef1905c (worktree clean, PR 727 head the same), before = b0979ffb. Real flow: `verifier/scratch.py make` (a copy of `docs/demo` under `work/scratch/`, its own repository), `scratch.py board` (head CLI), the page driven by Playwright (`uv run --with playwright python <script>.py "<board url>"`, run from `work/verifier/`), CLI calls by `scratch.py cli ...`. `scratch.py patched ...` is the head CLI with `claude-opus-5-7` and `claude-sonnet-5-7` added to the catalogues (`patched.py`; no file of the worktree edited). The board was stopped (`board.stop` with header `X-Chantier-Board-Key: <key>`): `board` entry gone from the scratch `board.json`, address no longer answering (curl exit 7). Scratch copies and the base worktree removed; `inspector-diff-*.patch` kept.

Cited, not rerun: `work/gates/20261224-220425.log`, first line `gate CR-677 branch chantier/batch-37/cr-677-configuration-on-one-page-role-flows-one head 5e3d40b67778c52b212164edfdbd08469ef1905c`; `$CHANTIER handoff CR-677`: `[x] long gate passed`, note `gh pr checks 727 at 5e3d40b: 6 pass`.

## C1
C1: FAIL. The layout holds; the two addresses do not work on load.
- Holds (`c_layout.py`): no tablist; title, host selector, jump links, banner, "Everywhere", flows specify/build/study/deliver/outside, settings, Save bar in that order; "Team" and "Settings" scroll to their part.
- Fails (`c1_hash.py`, 1400x900 and 375x800): opening `...&v=config#limits` or `#timing` with the key, then `/?p=shop-api&v=config#limits` / `#timing`, then reload: `location.hash` is `''` afterwards and the page stays at the top (`#cfg-settings` top 1589 px PC, 2450 px phone; `#cfg-waiting` 2097 / 3087). Only typing the hash on a page already open scrolls (top 90 / 58).
- Cause (code read): `js/main.js:244` calls `go(..., {replace: true})` at boot; `href()` of `js/core/router.js` builds `?...` only, so the fragment is gone before `config.js` reads `location.hash` at mount. The base reads it after the same rewrite (read, not run).
- `docs/chantier-web.md:143` and `web/DESIGN.md:1241` say these addresses work.

## C2
C2: PASS. `c2_extra_role.py` and `c_layout.py`, hosts t3code, claude, copilot: the 19 roles of `config.get` each have one card (19 cards); Study = `researcher`, `study-reviewer`; no `study-driver`. A role `prepared-newcomer` added to the `config.get` answer gets one card in "Outside the flows", its editor opens; no page error.

## C3
C3: PASS. No click, T3 Code: `Coder / Sonnet 5.6 / High / then Carbon 4`; `CR Driver: Sonnet 5.6 / Medium / then Carbon 4`; `Spec Critic: Fable 5.2 / then Neon 4`. Claude Code: `Coder / Sonnet / Medium`, no fallback line. Equal to `config/chantier.defaults.yml`; provider marks present.

## C4
C4: PASS. `c4_c5.py`: first choice to Newest Opus, add Newest Fable, move up, remove, one escalation change: each one `config.put` with `dry_run: true`, file bytes unchanged, bar `1 change: Coder`; Cancel restores the rows, file unchanged. Save: one writing put, `coder.model [newest-opus, newest-fable, gpt-6.1-sol]`, `escalation [newest-fable, gemini-4-neon, gpt-6.2-astra]`; comments and other keys kept.

## C5
C5: PASS. `c4_c5.py`, `c5_more.py`: X-high shows on the card (file unchanged before Save), Save writes `effort: xhigh`; Claude `low` with T3 `max` saved by one bar (`2 changes`); `scratch.py cli brief coder 142 --batch batch-03` start block `effort: low`; after "Default" and Save both keys are gone and the block says `effort: medium`. Journal keys `hosts.<host>.roles.coder.effort`; the head's `config_text` renders `... effort high -> xhigh; applies at the next start; ...`. `config.put` `ultra` (dry and save): `role "coder": effort "ultra" is not one of low, medium, high, xhigh, max`; any effort on Copilot (dry and save): `Copilot cannot start an agent with an effort (references/hosts/copilot.json, row "effort-at-start"): remove "effort" for coder under hosts.copilot.roles`; file unchanged; 0 effort controls over the 19 Copilot editors.

## C6
C6: PASS. `c6.py`, T3 Code, each replacement one dry run then one Save, the file compared with an expected file computed apart: Sonnet 5.6 -> Newest Opus changes 13 of 22 lists (`13 changes: ...`); Opus 5.6 -> Newest Opus 9; Astra 6.2 -> Newest Opus 9. No other list, host or key changed, no effort key, no model twice; Spec Critic ends `[claude-fable-5-2, gemini-4-neon, newest-opus, gpt-6.1-sol]`. The `debugger` list the repository overrides is written too and its editor says `overridden by projects/shop-api/.repo/chantier.yaml`.

## C7
C7: PASS. `c7.py`: Claude families = `MODELS["claude"]` (opus 5-6, sonnet 5-6, haiku 5-5, fable 5-2); Copilot, 12 families, each the highest GA version computed apart from `copilot-models.json` (`newest-opus` claude-opus-5.6, `newest-sol` gpt-6.2-sol); T3 Code, every family of the shipped lists has an alias at the shipped version or higher; GPT and Gemini equal Copilot's.

## C8
C8: PASS. `scratch.py cli models set coder newest-foo --host <h>` refused on the three hosts with the known families; `anthropic/newest-opus` on t3code: `write newest-<family> alone, with no provider`; `newest-opus` with its own identifier (t3code, copilot, claude): `names the model ... twice`; file unchanged each time.

## C9
C9: PASS. `models set coder newest-sonnet --host t3code` writes `model: newest-sonnet`; `models coder`: `newest-sonnet = claude-sonnet-5-6`; `playbook`: `model=claude-sonnet-5-6 (newest-sonnet: claude-sonnet-5-6, Claude Sonnet 5.6)`; `brief` starts that model; with `[newest-sonnet, gemini-4-carbon]` and `--offered google/gemini-4-carbon`: `model: google/gemini-4-carbon skipped=claude-sonnet-5-6 (not offered)`; alone and not offered: `none of its models is available`.

## C10
C10: PASS. `c10.py`, `c10b.py`: typed `newest-foo`, `batch.slots -1`, `context.maximum 0`: server text in the bar, field or rows go back (4, 400), file unchanged. A `specifying.parallel` the repository overrides shows 7 and `overridden by .../.repo/chantier.yaml: a save here changes nothing until that line is removed`. File edited under the page, at a change and at Save: `projects/shop-api/chantier.yaml changed since you read it: reload it`, the hand edit kept. `c10c.py`, a project with no planning surface: every control disabled on the three hosts (32 / 18 / 12), banner "Edit `chantier.yaml` at the project's root by hand...", no Save bar, no "All projects".

## C11
C11: FAIL. The separate files and a plain refusal hold; a stale root file with both kinds pending does not.
- Holds (`c11.py`): 167500 reads 167.5, `90s` reads 1.5, a save of another key leaves both and the root file byte-identical; with a prepared refusal of the surface put: project written, bar `... The project's changes are saved. | <refusal> | 1 change: Drivers at once...`, the surface change stays pending and the next Save writes it.
- Fails (`c11_stale.py`): `batch.slots 7` and `surface.slots 4` pending, the root `chantier.yaml` changed by another writer, Save. Sent: one writing put, `(200, ['batch.slots'])`; the surface put is never sent; the field goes back to 3, the Save bar disappears, the page says `wrote projects/shop-api/chantier.yaml | slots 4 -> 7: ... | Saved in ...`, with no refusal and no reload message. Control, same move with the surface change alone: 409 and `chantier.yaml changed since you read it: reload it`.
- Cause (code read): `js/views/config-save.js` `reload()`, run after the project write, sets `draft.surface = []` when the surface sha changed, so `write(true)` is skipped.
- Section 4: "If the second is refused, the page says what was saved, shows the refusal and keeps the rest pending. A stale file is handled as today, for the file concerned."

## C12
C12: PASS. `c12.py`: Tab to the Investigator card, Enter, Tab to the first choice, Enter (focus on the first option), Escape gives the focus back, arrows to Newest Haiku, Enter, Tab to Save, Enter: file written; visible focus outline. 375 px: `scrollWidth=375` on three hosts with every editor, Details, both menus and the Save bar; cards two by two, arrows hidden.

## C13
C13: PASS, with three cosmetic differences the specification does not list. Pairs in `verifier/evidence/before-after.md`. Compared with `page.png` and `picker.png`: flows, arrows, cards, editor under its flow, dashed cards, settings, menu and Save bar match; listed differences: no Environments, "Details" and banner, exact versions, real lists, Study flow. Not listed: the Waiting rows keep today's Timing words and help lines (the mock's README calls its words drafts); the wake warning is red text, the mock an amber badge; "Default here: <effort>" under the effort (section 3 asks the control to say what applies).

## C14
C14: PASS. `node c14.mjs <head web> <base web>`: `en keys 181 fr keys 181`, `in en, not fr: [] in fr, not en: []`, 125 new keys (equal in both only for names and units), every literal `config.*` key has a word, `custom properties defined now and not at the base: []`. `tests/test_board_design.py` runs in the CI `check` jobs cited above, green at the head.

## C15
C15: PASS. Read `git diff b0979ffb..HEAD`: `docs/chantier-web.md` "Configuration", `docs/agents-and-models.md` (`newest-<family>`, notice, yes by family, `models`, "shows and changes the effort", update every machine first), `server-api.md`, `planning-folder.md` (`newest@1`), `configure.md`, `watcher-events.md` (one bullet added), `CONSTITUTION.md` (`models`, `brief`), `AGENTS.md` (first sentence unchanged, one added); `floor.md`, `docs/protective-rules.md`, `tests/test_card_homes.py` unchanged; `scripts/docs_screenshots.py` `config` follows the page. `just docs-screenshots-pr <out> <worktree> config,config-settings` ran at the head. The docs' `#limits`/`#timing` sentence is false until C1 is fixed. The release note's "update every machine" line is in `pr-body.md`; the note itself is written at the release.

## C16
C16: FAIL, on section 5's "a record, told to no one". The other points hold.
- Holds: first `brief` with no line: `newest@1`, `old: null`, `wakes: false`; `scratch.py patched brief coder 142 --batch batch-03`: starts `claude-opus-5-7`, no question, one line `old 5-6 new 5-7 wakes true`, notice above the block; a second `brief` appends nothing; the shipped (older) catalogue appends nothing; a role on exact models appends nothing; a read-only journal: `warning: the newest model was not recorded: [Errno 13] Permission denied...`, then the start block; banner `newer model in use since Dec 24: Newest Opus claude-opus-5-6 → claude-opus-5-7 (T3 Code, coder)`.
- Fails: `scratch.py cli watch --after 76` (the watcher) and `watch --once` print the `wakes: false` records: `newer model in use: Newest Opus None -> claude-opus-5-6 (T3 Code, coder); for the Chief of Staff: tell the user, act on nothing` and `... Newest Sonnet None -> claude-sonnet-5.6 (Copilot, demo-driver); ...`. They wake no one (C16's literal words hold) but are told at the next wake, and `watcher-events.md`'s new bullet has the Chief of Staff tell the user a newer model is in use: false, and with "None".
- Cause (code read): `playbook/newest.py` writes the record with the default audience `project`; the watcher and `watch --once` tell every line for them, waking or not.

## C17
C17: PASS. File `coder.model [newest-opus, claude-opus-5-7]`. Shipped catalogue: `models coder` `newest-opus = claude-opus-5-6, claude-opus-5-7`, no warning. `patched`: `newest-opus = claude-opus-5-7` and one `config warning: projects/shop-api/chantier.yaml:13: role "coder": "model" names the model "claude-opus-5-7" twice: the later entry is ignored` (also once in `playbook` and `rules`); `patched models set demo-driver newest-sonnet --host t3code` writes.

## C18
C18: PASS. `c18_c20.py`: on Copilot only the roles the view marks generic say "Generic agent, every tool" (`coder` on terra; `demo-driver` on `newest-opus` or exact `claude-opus-5.6`); `demo-driver` on `newest-sonnet` (= its shipped model) says nothing; the editor warns before Save. `patched brief demo-driver ... ` on a Copilot batch: `newer model in use: Newest Sonnet claude-sonnet-5.6 -> claude-sonnet-5.7 (Copilot, demo-driver); the role now starts as a generic agent, with every tool; ...`, record `generic: true`.

## C19
C19: PASS. Claude Code menu: "Claude Code picks the version of a family.", Newest Opus / Sonnet / Haiku / Fable; no "now", no pin, no typed entry.

## C20
C20: PASS. `c18_c20.py`, `c20b.py`: `newest-opus` stays in the file through a reorder, an added choice, a removal of another entry and an "Everywhere" replace of another entry, on t3code, claude and copilot.

## C21
C21: PASS. No "Other settings", no "Files read". "Details" closed by default; Coder: agent field, "Starts as: named agent", each layer's value; Researcher (a session): no agent field.

## Observations, no claim fails on them

- "Everywhere, replace" preselects the first other family, not the source's.
- The pinned menu's inherit entry reads "Parent's model"; section 3 quotes "Use the parent's model".
- `handoff` says `rounds: 3 of 3`.

## Images, each opened once

No username and no home folder in any: `verifier/evidence/before/` (6), `verifier/evidence/after/` (8), the PR's `docs/chantier-web/config-pc.png`, `config-phone.png`, `config-settings-pc.png`, `config-settings-phone.png`, the CR folder's `evidence/after/` (9, `config-copilot-pc.png` and `menu-pc.png` included: each shows what its name says), `prototypes/02-one-page/page.png` and `picker.png`. The CR folder's `evidence/before/` was not opened (not captured here, not in the PR).
