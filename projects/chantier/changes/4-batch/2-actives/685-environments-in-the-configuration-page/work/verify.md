# CR-685 verification: NOT VERIFIED
Result: NOT VERIFIED (PR 745, base 72474399)
Head: 26ef49a1bc7cff5cf3630a58a2a2fe1c08930d6a
open: C2 (heading "C2. Dry run, Save, Cancel"): what is done on the section while a Save is in flight is silently discarded.

Every claim below is judged at `26ef49a1bc7cff5cf3630a58a2a2fe1c08930d6a` (the PR's `headRefOid`; `git status --short` empty in the worktree). "Before" is `72474399ac441a3310a5037b345778944fc04070`.

How the real flow was run (scripts in `verifier/`, scratch surface in its own git repository with a local bare origin and a made-up home):

    export VERIFIED_WORKTREE=<the CR's worktree>
    python verifier/setup.py a
    python verifier/serve.py a                     (host background task)
    uv run --script verifier/sN.py "<url>" a       (Playwright in the browser)

The hand-written root `chantier.yaml` has comments, `surface.slots`, `batch.slots` and three machines: Workstation (main), Laptop, Spare.

## C1. Place of the section

C1: PASS.
- `s1.py`: headings `['Settings','Batches','Driver context','All projects','Environments','Waiting, on T3 Code']`; subtitle and publication line exact; labels Name, Tags, Slots, Note (optional).
- `serve_plain.py` then `s7.py` (no planning surface): headings `['Settings','Batches','Driver context','Waiting, on T3 Code']`, `.envs` count 0, `config.get` 200 with surface None, `config.put environments` dry and write 409 "the configuration is read-only with no planning surface: edit chantier.yaml by hand (the board writes only a planning surface's file)", no root file created.

## C2. Dry run, Save, Cancel

C2: FAILED (the normal flow passes; a Save in flight drops later edits).

Passing part (`s1.py`, `s1b.py`, `s1c.py`, `s2.py`, `s4.py`):
- Add an empty row: name focused, no bar. Partial row: refused on the row, Save disabled. Full row: "1 change: Environments", "A limit applies from the next start or take.".
- Change, remove, rename, mark, unmark: file sha unchanged (`11d3c6cf868e`) until Save. Cancel: original rows, bytes unchanged, journal `[]`.
- Save: the expected list; comments and other keys kept; LF kept; only changed entries differ. CRLF with BOM: "BOM kept: True CR left: False".
- A changed entry is re-rendered (its inner comment is lost, as the specification allows and `docs/chantier-web.md` says). Removing the first entry leaves "# the desk one" above the list (cosmetic).

Failing part (`s8.py`: click Save, act 200 ms later, wait 9 s; dry run about 1.5 s, put 1.6 s, get 1 s on this machine):

    == during the save: note typed   config.put sent: ['WRITE']   the note reverts to "often closed in the evening"; bar None, no notes
    == during the save: Remove       config.put sent: ['WRITE']   the Spare row comes back; bar None, no notes
    == during the save: mark         config.put sent: ['WRITE']   the mark returns to Workstation; bar None, no notes
    == during the save: Add          config.put sent: ['WRITE']   the typed row "Rig" is gone; bar None, no notes

Comparison (`s1d.py`): a number typed in an "All projects" field during a Save stays, with the bar "1 change: Drivers at once, all projects together". The note of a machine: "typed 'typed during the save' / field now: 'often closed in the evening' / bar: None [] / file holds it: False".

So an edit of an environment then makes no dry run and no Save bar, and the user is not told. The specification (section 2) says "Every change goes through the page's dry run and Save bar".

Cause, read in the code (`clients/web/js/views/`): `config-environments.js` queues `ask = () => [{key: ENVIRONMENTS, value: listValue(rows())}]`, evaluated after the Save; `config-save.js` `drop(surface)` and `reload()` call `forgetRows()` first, so `rows()` returns the file's list and the dry run answers "unchanged". The other fields capture their value when the event fires.

## C3. Page-written and hand-written lists

C3: PASS.
- `s3.py`: a hand file (other key order, quotes, block tags, `slots: 0`) shows as written (`Workstation | linux, fast | 3 | BOARD`, `Laptop | mac, a, b | 2 | often closed in the evening`, `Rig | gpu | 0 | under the stairs`); editing one entry kept the other entries' bytes.
- `python -B verifier/cli.py a same` (`chantier environments` on both lists): both exit 0, identical output, "SAME: True".

## C4. Refusals

C4: PASS (`s2.py`, `s2b.py`, `s4.py`; `python -B verifier/cli.py a refusals`). On the row, Save disabled, file unchanged:
- no name: `chantier.yaml:20: environments: an entry has no "name"`;
- two equal names: `:20: environments: "laptop" is described twice (case is not compared)`;
- slots `many`, `-1`, `1.5`: `environments: "slots" is a whole number, 0 or more`; no slots: `environments: "Laptop" has no "slots"`; 0 is accepted;
- two marks sent by a client: 409 `chantier.yaml:14: environments: "main: yes" is on one entry at most`, `rows [{row:1}]`.
- The same hand files give the same words from `chantier environments` (exit 2).
- A wholly emptied row of the file is refused with no file and line: "environments: an entry holds `name:` and `slots:`".
- An invalid list in the file: "The list in chantier.yaml cannot be shown: correct it in the file.", 0 controls, the server's line in the banner; a `surface.slots` change is refused, file unchanged.
- Noted: while a row is refused, Save is disabled even with a project change pending.

## C5. One Save, two files

C5: PASS (`s2.py`, `s2b.py`).
- One Save wrote both files (specifying 4 to 7, `surface.slots` 4 to 5, the list).
- Surface file stale: project written, the other writer's surface kept, "chantier.yaml changed since you read it: reload it" and "The project's changes are saved.", merged rows shown; the second Save wrote them.
- Surface refused (`chantier.yml` beside): project written, surface unchanged, "chantier.yaml and chantier.yml are both present: keep one", changes pending, written once the twin is removed.
- Noted: a stale file with only surface changes pending drops the edits with the stale message, as "All projects" alone does. The PR body's "edits are put on the new list" was seen only with project changes pending too.

## C6. Journal

C6: PASS (`s2.py`, journal `changes/forge-journal.jsonl`).
- A changed list: one `config@1` line, key `environments`, old "Workstation, Laptop, Spare", new "Workstation, Laptop, Rig" (names only, source board).
- A `surface.slots` save added no `environments` line; Cancel and dry runs added none. A change of a machine's slots gives one line with the same old and new names.

## C7. Read-only, keyboard, phone

C7: PASS.
- Keyboard only (`s5.py`): Tab goes name, tags, slots, note, mark, remove on each row, 2 px focus outline; Enter on "Add" focuses the new name; fast typing kept every value; Space toggles the mark; Enter on "Remove Spare" removes and focuses "Add"; Tab to Save and Enter saves.
- Read-only key (`s5.py`): controls enabled as every other field of the page; typing gives "refused: the read-only key acts on nothing: use the private link"; `config.put` dry and write 403; file unchanged.
- Read-only page (`s6.py`, newer board): 18 of 18 controls of the section disabled, no bar, file unchanged.
- 375 px, write and read links (`s5.py`): clientWidth 375 = scrollWidth 375, nothing outside, no sideways scroller, with a very long name and a refusal too; every field has its label.

## C8. Captures and mock

C8: PASS. `just docs-screenshots-pr <out> <checkout> config,config-settings` at base and head; pairs, after-only images and each difference from the mock are in `verifier/evidence/before-after.md`. Differences (a) and (b) are those the specification lists; (c) to (f) (720 px column and clipped note, boxed cross and dashed "Add", placeholders, stacked phone fields) follow the page's own components, and the mock's README says only the place is drawn there: reported, not failed.

Looks: every image of `verifier/evidence/` was opened, and the PR's three `docs/chantier-web/config*.png`: none shows the user name or a home folder. The PR body carries no image.

## C9. Words and tokens

C9: PASS.
- `s5.py` in French: every word of the section is translated, bar "1 changement: Environnements", label "Retirer Portable"; `en-board.js` and `fr-board.js` add the same 15 `config.group_environments*` and `config.env_*` keys.
- `git diff 72474399..26ef49a1`: `config-settings.css` uses existing `var()` tokens only, 0 new declaration; `tests/test_board_design.py` unchanged, run by the green `check` jobs.
- Docs updated: `CONSTITUTION.md`, `docs/server-api.md`, `docs/chantier-web.md`, `docs/configuring-a-project.md`, `references/topics/config.md`, web `DESIGN.md`. The "no setup" bullet of `AGENTS.md` lists no file: nothing to add there.
- Sync (`s9.py`): the origin's commit "chantier: chantier.yaml, docs-portal, mobile-app, shop-api: 5 files" holds the saved list (`slots: 7` for Laptop).

## C10. CI and gates

C10: PASS. `gh pr checks 745 --repo gsemet/chantier` (run 51860008571), exit 0:

    just check (ubuntu-latest)          pass 17m1s
    just check (windows-latest, 1/2)    pass 21m37s   (its one re-run)
    just check (windows-latest, 2/2)    pass 22m25s
    just eval-dry-run (ubuntu-latest)   pass 2m34s
    just eval-dry-run (windows-latest)  pass 10m8s
    just scenario (ubuntu-latest)       pass 10m22s

The local Windows `scenario` has no pass at this head (last log `gates/20261225-234843.log`, first line "gate CR-685 ... head 26ef49a1bc7cff5cf3630a58a2a2fe1c08930d6a", "stopped ... no pass"). It is not owed now: `handoff CR-685` notes the Foreman's decision that only the CR on top of the stack owes it. `just mod` is not owed (no change to `hooks/` or `types/`).
