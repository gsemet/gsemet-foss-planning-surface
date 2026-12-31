# CR-708 verification: NOT VERIFIED

Head: 13d32ca1d665c20209e01c7ed3b829fbdfba71ab

Failed: C42 (the data for the whole surface): a CR with an issue and no PR is not linked to its issue.

UNVERIFIED: C15, C30, C40, C41, C44, C45, C48 (quiz criteria, never graded); C17, C18, C19, C27 (after the merge, D23).

## How it was judged

All claims judged at SHA 13d32ca (13d32ca1d665c20209e01c7ed3b829fbdfba71ab), base f4767f4 (origin/main).
`<WT>` the CR's worktree, `<V>` `work/verifier`, `<S>` `work/scratch`.

- Probes: `python -I <V>/vprobe.py <head|base> <folder> <args>` runs `uv run --no-sync --project <code> chantier <args>` on a made-up surface `v` (projects harbor and orchard, built from `<S>/make_surface.py` and removed at the end). Masked outputs: `<V>/probes.txt`.
- Targeted tests (Windows, Python 3.15.2): `uv run --no-sync --project <WT> --directory <WT> python -B -m pytest -p no:cacheprovider` on `test_watch_surface.py test_brief_surface.py test_surface_marks.py test_card_names.py test_roles_data.py test_host_rows.py test_help_topics.py test_brief_bytes.py test_watch_seatless.py`: `220 passed in 96.65s`. Called "T" below.
- Forge: `gh pr checks 773 --repo gsemet/chantier`, PR head 13d32ca: `just check` ubuntu-latest, windows-latest 1/2 and 2/2, `just eval-dry-run` ubuntu and windows, `just scenario (ubuntu-latest)`: all `pass`.
- Local long gate: `work/gates/20261231-193759.log`, first line `gate CR-708 branch chantier/batch-38/cr-708-a-multi-project-chief-of-staff-with-its- head 13d32ca1d665c20209e01c7ed3b829fbdfba71ab`, `result: pass at 13d32ca1...` (one WARN: `direct (github)` 307.0 s over its 245 s budget). `handoff CR-708`: PR 773, head 13d32ca, gate long passed.
- The test suite, the fast gate and `just mod` were not rerun.

## Claims

C42 FAILED at 13d32ca. The spec asks for "its link by D26's order", and D26 gives "the forge's when there is one (issue, PR), else the Board's page, else the folder's path". In `v`, orchard CR-3 is queued, has no PR, and its `01-intent.md` holds `issue: https://github.com/acme/orchard/issues/7`. `vprobe.py head v surface read` prints (`<V>/surface-read-issue-cr.txt`, no Board running):
`CR-3 "Sort the search results" [queued]: <S>/v/projects/orchard/changes/4-batch/2-actives/003-sort-the-search-results`
The folder, not the issue. With a Board, the same row is the batch page (`probes.txt`: `CR-3 "Sort the search results" [queued]: http://127.0.0.1:8766/?p=orchard&v=batch&b=batch-04`). Cause: `board/surface_links.py` `link(pr, base, project, batch, folder)` knows a PR, a Board page and a folder; no surface code reads the CR's issue (`git grep -i issue` in `surface_links.py`, `surface_events.py`, `surface_read.py`, `watch_surface.py`: no match). The watch's lines for a CR with no PR go through the same function. `test_surface_read_names_each_item_with_its_link_whatever_the_project` has no issue case. The other parts hold: title, PR link, and the seat's session per project.

C10 VERIFIED at 13d32ca. `vprobe.py head v watch --surface` (after `--start-board`) printed one line each for: batch ended, batch budget, approval (CR-6), question (CR-5), blocked (CR-1), release amount (`the release CR-7 "Publish the plugin" of batch-04 spent its own amount ($6.00 of $5.00)`), asks A-3 and A-4 (refused push), each with project, CR or batch and link; the first run also told `CR-2 ... is ready to merge (1 of 1 in the merge order): https://example.com/orchard/pull/12` (`probes.txt`). T: `test_each_source_is_told_once...` passes for 8 sources. Gap, not a failure: its `SOURCES` list has no release-amount case (`RELEASE` is defined and unused); the real run above covers it.

C11 VERIFIED at 13d32ca. T: `test_what_does_not_matter_prints_nothing` (progress and heartbeat, merged CR with its `merged` ask, empty paused batch, informing asks) and the "told once" assertions. A planning sync line cannot arrive: `forge/watch_surface.py` subscribes the `board` topic only (`TOPIC = "board"`, lines 41, 52, 141). Real run: the watch started again with nothing changed printed nothing for 45 s.

C12 VERIFIED at 13d32ca. On a second surface `w`: `sha256sum` of every file under `projects/` before and after `watch --surface --start-board`, `surface read` and the Board's stop: `diff` empty, 4 files (`<V>/whash-before.txt`, `whash-after.txt`). T: `test_it_takes_no_seat_writes_nothing...` and `test_it_links_to_the_board_taken_over_and_leaves_a_projects_watcher_alone` (the project's watcher stays held).

C25 VERIFIED at 13d32ca. With no Board, `watch --surface` printed `no Chantier Board runs for this planning surface; none started; ended: ask the user once this session whether to start it`. With `--start-board`: `started the board (PID 19648)`, its entry `"seatless": true`, no seat file (`surface read`: `no Site Manager seat recorded`). T: the takeover test (new PID linked, `run.told() == []`).

C26 VERIFIED at 13d32ca. With a budget exceeded, an end of batch and asks open, `board.get` `needs_you` is identical from the head's Board and the base's: `diff <V>/needs-base.json <V>/needs-head.json` empty (harbor none; orchard approval CR-6, blocked CR-1, question CR-5). The base has no `surface_events` field; `git diff --stat f4767f4..HEAD -- .../cli/src/chantier/clients` shows no web change to the Notifications page.

C28 VERIFIED at 13d32ca. T: `test_an_occurrence_is_told_again_and_an_old_one_never`, `test_a_batch_closed_between_two_reads_is_told_and_one_closed_before_is_not`, "a restarted watch repeats nothing". Real run: restart silent, then only the new ask A-6 told, exit 0.

C29 VERIFIED at 13d32ca. Probe `<V>/c29_probe.py` (the tests' clock, run with the tests' `conftest`): `4 passed`. Alpha running, beta running, alpha paused with an open PR: `at 10812 s: end=None wakes=17 wake_s=600.0 (still watching)`. Nothing open: `at 72 s: end=idle`, with the line `no work of the surface is known to be open ... arm no further wake and no watch`. The claim's second sentence ("ends after 2 h") is older than D24 and the spec's "When it ends" (no 2 h idle wait), which the code follows.

C35 VERIFIED at 13d32ca. T: block and refused push told once with their text, `test_an_ask_that_repeats_an_event_is_told_once_with_it` (merge, block, question, approval, budget), `QUIET` informing forms, occurrences, `test_surface_marks.py`, and `test_a_push_the_site_manager_judges_not_legitimate_is_recorded_as_an_ask`. `topics/refused-push-site-manager-more.md` records the ask in both modes. `surface read` lists read asks apart and omits the finished CR-4's read ask.

C36 VERIFIED at 13d32ca. PR 773 "Impacts": wake $0.0272 and $0.0254, context 42,274 to 46,155 tokens, 144 wakes a day at 10 min (about $3.7 to 3.9), 48 at 30 min (about $1.2 to 1.3). Measured only on headless Claude Code (Known gaps). The figures were not measured again.

C13 VERIFIED at 13d32ca. `brief chief-of-staff` at the surface's root, in `projects/orchard`, with `--project` naming a project, and from a folder outside with `--project`: exit 0, `session title: [Battle] 💬 All projects · CoS`. In a folder with no surface: exit 2, `a project with no surface has its Site Manager, /chantier:site-manager`. At the root `brief site-manager` and `status`: exit 2, `pass --project <name>`. Base: `unknown role 'chief-of-staff'`.

C37 VERIFIED at 13d32ca. In a checkout declaring a surface, `brief chief-of-staff`: exit 2, `this project plans in the surface https://example.com/acme/planning.git, projects/harbor (AGENTS.md): start /chantier:chief-of-staff in <S>/v`. `brief site-manager` there: exit 0 with a warning.

C38 VERIFIED at 13d32ca. A session holding harbor's seat: exit 2, `this session holds harbor's seat, so it stays its Site Manager; start /chantier:chief-of-staff in a session of its own at the surface's root`; another session's seat: exit 0. Reload: `hooks/register.test.tsx` holds the cases (`chief-of-staff` alone reloads as it, `site-manager` then `chief-of-staff` reloads the Site Manager), run by `just mod` (C8).

C14 VERIFIED at 13d32ca. T: `test_its_role_data_lets_it_change_nothing`: commands are `brief, surface, watch, seat, help, host`, started by the user only, no role's `started_by` names it.

C15 UNVERIFIED at 13d32ca: quiz criterion, never graded (PR Known gaps).

C44 UNVERIFIED at 13d32ca: quiz criterion, never graded.

C30 UNVERIFIED at 13d32ca: quiz criterion, never graded. The relay table in `site-manager.md` was read and matches the spec; that is not the quiz.

C40 UNVERIFIED at 13d32ca: quiz criterion, never graded.

C41 UNVERIFIED at 13d32ca: quiz criterion, never graded.

C45 UNVERIFIED at 13d32ca: quiz criterion, never graded.

C48 UNVERIFIED at 13d32ca: quiz criterion, never graded. The watch side is under C29.

C16 VERIFIED at 13d32ca. `just scenario`: local gate log above, `result: pass`; `just scenario (ubuntu-latest)` pass at the PR's head.

C31 VERIFIED at 13d32ca. T: `test_roles_data.py` (`23 roles, 17 wrappers on 2 hosts agree`). `install_t3code_skills.py`, `version.py` and `.github/plugin/plugin.json` name `chief-of-staff`; `docs/hosts.md` says "seven skills"; no doc, script or host row counts six (`git grep`; two test comments speak of the six skills that share one launch paragraph). The `session-link`, `own-session-id`, `skills` and `load-skill` rows of the three hosts name the role.

C39 VERIFIED at 13d32ca. `<V>/vhosts.py <WT>`: every row the role joins says untested for it on claude-code, t3code and copilot, by its mark or, on a proved row, by its own way; other roles' marks equal the base's. `docs/proofs/` names a trial per row. PR Known gaps: the trials and the line between two Site Managers run after the merge.

C43 VERIFIED at 13d32ca. PR 773's release note: `/chantier:chief-of-staff` "now starts a different role: the Chief of Staff of the whole planning surface", `/chantier:site-manager` the project's.

C20 VERIFIED at 13d32ca. `<V>/evidence/multi-project-after-13d32ca.png`, opened: Chief of Staff, Chantier Board "All projects" page, Site Managers of alpha and beta, the dashed line between them; no login name or home folder. It matches `docs/multi-project-texts.md`; `README.md:147` and `docs/planning-modes.md:160` display it. The PR carries the SVG; its description holds no image yet (for the description pass).

C8 VERIFIED at 13d32ca, cited and not rerun. `just mod` is not in the forge's checks; PR 773's test plan says `Local gates at 13d32ca: ... just mod pass`, and `work/conflict-resolver/conflicts.md` has `just mod -> pass, exit 0` on the rebased tree.

C21 VERIFIED at 13d32ca. The forge's six checks above all pass; local `scenario` gate passes on Windows at the same head.

C22 VERIFIED at 13d32ca. `pytest test_brief_bytes.py -s` at base and head: Site Manager 12,451 to 13,727 bytes (+1,276: the talk-to-user line, D34, and the relay lines), Chief of Staff 5,546; other talking or driving briefs +75 each; worker and spec briefs unchanged. The PR gives 12,550 and 13,826 (99 bytes above this run), the same growth and the same 5,546.

C17 UNVERIFIED at 13d32ca: after the merge (D23), holds back neither PR nor merge.

C18 UNVERIFIED at 13d32ca: after the merge (D23).

C19 UNVERIFIED at 13d32ca: after the merge (D23).

C27 UNVERIFIED at 13d32ca: after the merge (D23).

C46 VERIFIED at 13d32ca. `topics/talk-to-user.md` holds the rule; the steering and talking cards and the two ask formats cite `help talk-to-user`. T: `test_every_card_that_talks_to_the_user_leads_to_the_shared_link_rule`, which also checks no card copies the lines.

C47 VERIFIED at 13d32ca. `topics/talk-to-user.md` holds "Name it, link it." and "One word to decide." verbatim from D35, and "Merging, publishing, dropping and deleting stay the user's."; reached as in C46.

## Looks and cleanup

- Images opened: the five in `<V>/evidence/` (`before-after.md`); none shows a login name or a home folder. The two docs PNGs after the change name the Site Manager.
- The three scratch Boards (PIDs 19648, 36368, 43672) were stopped by their stop call and no longer answer; the two background tasks of this role ended. The Verifier's scratch surfaces and files were removed; its scripts and masked outputs are in `<V>/`.
