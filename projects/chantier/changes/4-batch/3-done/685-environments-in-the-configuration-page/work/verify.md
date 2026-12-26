# CR-685 verification: VERIFIED
Result: VERIFIED (PR 745, base 72474399; second normal pass)
Head: 6dc4df23e3a73bcf089f91338d3664aed6b424ec
open: none

`6dc4df23` is the PR's `headRefOid`; `git status --short` is empty in the worktree. The delta from the first pass is `git diff 26ef49a1..6dc4df23`: `js/views/config-save.js`, `js/model/environments.js`, one sentence of `DESIGN.md`, two test files. A claim marked "carried" keeps its SHA.

Real flow (scripts in `verifier/`, Playwright on a board over a scratch planning surface with a made-up home; surfaces removed and both boards stopped, `board.stop` 200, `board.json` empty, address refused):

    export VERIFIED_WORKTREE=<the CR's worktree>
    python verifier/setup.py <a|b>
    python verifier/serve.py <a|b>                   (host background task)
    uv run --script verifier/sN.py "<url>" <a|b>

`NOCAPTURE=1` was set for `s1`, `s2`, `s4`, `s5`, so their images are the first pass's.

## C1. Place of the section

C1: PASS, judged at `6dc4df23` (`s1.py`: headings `['Settings','Batches','Driver context','All projects','Environments','Waiting, on T3 Code']`, subtitle, publication line and labels exact). Absent with no planning surface: carried from 26ef49a1: no view file is in the interdiff (`s7.py`).

## C2. Dry run, Save, Cancel

C2: PASS, judged at `6dc4df23`. The first pass's failure (edits made during a Save were dropped) is fixed.

- Normal flow, `s1.py`: add, change, remove, rename, mark, unmark each leave the file sha `11d3c6cf868e`; Cancel: original rows, bytes unchanged, journal `[]`; Save: the expected list, comments and other keys kept.
- `s8.py` (the script that failed): typed note, Remove, mark, Add each stay on screen with "1 change: Environments". For "mark" only `WRITE` was logged: the write outlasted its 9 s wait on this machine, so `s10.py` waits until no call is out.
- `s10.py`, the same four and a rename, each call timed: `WRITE>; act; <WRITE; config.get; dry>; <dry` in all five (the write answered 3.1 to 11.5 s after the click). Each action stays on screen, is named in the bar, is not in the file before the next Save, and is in it after: `about: typed during the save`; Spare gone; `main: yes` on Laptop only; `- name: Rig`; `- name: Portable`.
- `s11.py rename added-removed added-edited`: renamed before the Save and renamed again during it: `Portable` written, then `Notebook`, one entry. A row added before the Save and removed during it: written, then removed by the next Save. The same row's slots changed during it: `slots: 2`, then `7`, one entry.
- `s11.py surface-slots project-moved`: an edit during a `surface.slots` save, and during a project-only save with the surface file changed by another writer (`ByHand` kept): kept, then written by the next Save.
- `s12.py`: 54 characters typed from before to after the file's write: whole text in the field, focus and caret kept (`env-e1-about caret=54`), Tab moves to the mark, Save writes it. Cancel after an edit made during a Save: the file's rows, no bar, the Save's write kept, the cancelled text not written.

## C3. Page-written and hand-written lists

C3: PASS. The page's side judged at `6dc4df23` (`s4.py`: the hand file shows as written, `Workstation | linux, fast | 3`, `Laptop | mac, a, b | 2`, `Rig | gpu | 0`; untouched entries' bytes kept; BOM kept, LF after a CRLF file as at the first pass). `chantier environments` equality: carried from 26ef49a1: no CLI file is in the interdiff (`cli.py a same`, "SAME: True").

## C4. Refusals

C4: PASS, judged at `6dc4df23` (`s2.py`, `s2b.py`, `s4.py`). On the row, Save disabled, "file unchanged: True": no name (`:20:` added row, `:14:` file row), `"laptop" is described twice`, `"slots" is a whole number, 0 or more` (`many`, `-1`, `1.5`), `"Laptop" has no "slots"`, a wholly emptied row; 0 accepted; two marks sent by a client: 409, `"main: yes" is on one entry at most`, dry and write. An invalid list in the file: "cannot be shown", 0 controls, file unchanged. The CLI's words for the same files: carried from 26ef49a1: no CLI file changed.

## C5. One Save, two files

C5: PASS, judged at `6dc4df23` (`s11.py`, project `batch.slots` plus surface).

- No edit during the Save (`two-moved-idle`, `two-refused-idle`): project written; surface file unchanged; "The project's changes are saved." and "chantier.yaml changed since you read it: reload it" (or "chantier.yaml and chantier.yml are both present: keep one"); the rest pending, merged rows with `ByHand`; the next Save writes `slots: 9`.
- Edit during either write (`two-first`, `two-second`, `two-refused`): kept and written by the next Save, with the change made before the click.
- Edit during the Save, surface file changed by another writer (`two-moved`, `two-moved-second`): surface unchanged by the first Save; rows show the user's changes on the other writer's list; the next Save writes both and keeps `ByHand`.
- One file: `stale` with an edit keeps the whole list as shown, merged, nothing written before a second Save; `stale-idle` drops the edits with the stale message, as before; `refused`, `refused-idle` keep them pending.

Noted, not failed:

- With an edit made during a stale or refused Save, the queued dry run clears the earlier messages (`two-moved` ends with the bar and no note). An "All projects" field edited during a refused save does the same (`refused-allprojects`: "2 changes", no note), so it is the page's way, and the PR draft lists it under "Known gaps".
- `two-refused` with an edit: while `chantier.yml` sits beside, the section says "The list in chantier.yaml cannot be shown: correct it in the file." with the refusal; the rows and the edit return with the next Save once it is removed (file holds `slots: 9` and the typed note). The refusal branch that does this is unchanged by the interdiff.

## C6. Journal

C6: PASS, judged at `6dc4df23` (`s1.py`, `changes/forge-journal.jsonl`): none after Cancel; one `config@1` line `environments`, old "Workstation, Laptop, Spare", new "Workstation, Laptop, Rig" (names only); a `surface.slots` save adds only its own line; a slots-only change of a machine adds one with equal old and new names.

## C7. Read-only, keyboard, phone

C7: PASS, judged at `6dc4df23` (`s5.py`): Tab through every control with a 2 px outline, Enter on "Add" focuses the new name, fast typing keeps every value, Space toggles the mark, "Remove Spare" by Enter, Save by Enter. Read-only key: `config.put` dry and write 403, file unchanged. 375 px, both links: clientWidth 375 = scrollWidth 375, nothing outside.
Read-only page (newer board), 18 of 18 controls disabled: carried from 26ef49a1: no view or markup file in the interdiff (`s6.py`).

## C8. Captures and mock

C8: PASS, judged at `6dc4df23`: `just docs-screenshots-pr <scratch> <worktree> config,config-settings` gives the same bytes as `verifier/evidence/after/` for `config-settings-pc`, `config-settings-phone`, `config-phone`; `config-pc` differs by 47 pixels of 2.1 million. Both `config-pc` images were opened: the same to the eye, no user name or home folder.
The comparison with the mock and the looks of the other images: carried from 26ef49a1: no view, style or word file changed, so no image changed. The pairs and the four files the PR should carry are in `verifier/evidence/before-after.md`.

## C9. Words and tokens

C9: PASS. `s5.py` in French at `6dc4df23`: every word of the section translated, bar "1 changement: Environnements".
Keys in both languages, no new token, `tests/test_board_design.py` unchanged, documents updated: carried from 26ef49a1: the interdiff touches no i18n, CSS, `docs/` or that test. Its one `DESIGN.md` sentence ("What is done to the rows while a save is under way stays on screen...") is what `s10.py` and `s11.py` show.

## C10. CI and gates

C10: PASS, judged at `6dc4df23`. `gh pr checks 745 --repo gsemet/chantier` (run 51871113968), exit 0:

    just check (ubuntu-latest)          pass 15m59s
    just check (windows-latest, 1/2)    pass 23m59s
    just check (windows-latest, 2/2)    pass 21m38s
    just eval-dry-run (ubuntu-latest)   pass 4m35s
    just eval-dry-run (windows-latest)  pass 11m53s
    just scenario (ubuntu-latest)       pass 9m32s

The local Windows `scenario` is not owed: `handoff CR-685` notes the Foreman's decision that only the CR on top of the stack owes it (last gate log `gates/20261225-234843.log`, at 26ef49a1, "no pass"). `just mod` is not owed (no `hooks/` or `types/` change).
No test suite, fast gate or lint was run by this pass.
