## Summary

Someone running several projects on one planning surface talks to one steering session per project today. This adds one entry point for the whole surface: a Chief of Staff that knows where every project stands, brings the user only what matters and carries their words to the right project's Site Manager. It also gives every talking role one rule: name a thing, link it; make deciding take one word.

## Deliverables

- A new role, started with `/chantier:chief-of-staff` at the surface's root: it reports all projects, relays orders and agreements (merges, release publishing and approvals, and grill answers excepted), and never grills, launches, merges or takes a seat.
- A surface watch: it tells each important event once (blocked, question, approval, merge, end of a batch, budget spent, an ask that needs the user), wakes every 10 minutes while work is open and stops when nothing is left to do; with no Board running, it starts one only on your yes.
- Relayed-agreement rules in the Site Manager's card, and three message prefixes: to a Site Manager, back to the Chief of Staff, and between two Site Managers.
- A shared rule on links and one-word decisions, cited by every talking card.
- A diagram, `docs/multi-project.svg`, and the related docs, host rows and quiz cases.
- Two older images with the role name repainted to the new one, and the card-name test lists the long-removed cards under their original `chief-of-staff-*` names again (the rename had changed them).

The new diagram (new file, after `25d84be`):

![Multi-project diagram, after 25d84be](https://github.com/user-attachments/assets/5f2d1e82-0d7d-49ee-9139-a846e76eca7e)

The two older captures with the role name repainted (before `f4767f4`, after `25d84be`):

![Direct mode session, before f4767f4](https://github.com/user-attachments/assets/17012c0a-9dee-432e-8be5-45ae3f7b8ded)
![Direct mode session, after 25d84be](https://github.com/user-attachments/assets/dc3e0191-bd85-464a-ac42-eb505a711bc3)

![Status report, before f4767f4](https://github.com/user-attachments/assets/525f1edc-d42e-4fcf-964d-0125e26598ae)
![Status report, after 25d84be](https://github.com/user-attachments/assets/6e1192f8-894c-4301-aabf-c2ca4ae6a01c)

Release note text (replaces the one of the rename):

> **The Chief of Staff is now the Site Manager.**
>
> - New name and command: the session you talk to for a project is the Site Manager. Start it with `/chantier:site-manager`; its role id is `site-manager` and its session title ends in `· SM`.
> - `/chantier:chief-of-staff` now starts a different role: the Chief of Staff of the whole planning surface, started at the surface's root, which follows every project and passes your words on to each Site Manager. It is not the old project role, and it is optional.
> - What was recorded before is still read: old stored values show as Site Manager, and recorded text (reports, notes, titles) stays as written.
> - Start every session again: for each project, a new `/chantier:site-manager`, and a new Foreman for a batch that is still running. A session started before still holds the old name.
> - T3 Code: run `scripts/install_t3code_skills.py` again.
> - Your own rules: reword to Site Manager the planning surface's `AGENTS.md`, and any rule file of your own that names the Chief of Staff for a project's work.

## Blast radius

The Board serves two new fields (`surface_events` and `forge_page`), a new read and watch command are added, and every talking card gains one line, the Site Manager's also the relay rules. A revert of the commits restores the previous behaviour.

Grade: 2

## Autonomous decisions

- "An ask that is due and unread" means an ask the watch would tell: an informing line or a not-due ask keeps no watch alive.
- The 10-minute wake is a fixed interval in the code; a longer `events.wake_every` of the user's still spaces the tellings.
- A watch started on a relayed go waits for that batch to open, 30 minutes at most.
- Cost and audit tools tell the new role from the old skill name by a marker in the session's own text.

Settled on your behalf in the specification, yours to overturn:

- An ask that repeats a merge, block, question, approval or budget is told once.
- A link is the forge's (issue, pull request), else the Board's page, else the folder's path.
- Only a status request says whether each Site Manager waits.
- A relayed message stuck behind an open question is reported with the text to paste.
- A host that cannot run the watch says so once, and the surface is read at each message.
- A session holding a project's seat that calls `/chantier:chief-of-staff` stays Site Manager.
- A relayed yes for a model outside the list counts only as the answer to the Site Manager's own question.
- The watch has no idle end while a batch runs or is paused with an open pull request.

## Known gaps

- The watch names a change request that is queued, or whose pull request is in draft, without the words of its title; the whole-surface read gives them.
- When the Board does not start in time, the watch's message shows a literal `{cli}` where the command should be.
- The cost of one wake was measured only in a short headless Claude Code session with no Board, no user settings and a small made-up surface; a real session costs more. T3 Code and Copilot are not measured.
- **UNVERIFIED:** the quiz cases on the new role and on relayed messages were written and never graded.
- A read "blocked" or "question" ask with no open event stays in the whole-surface read until its CR moves.
- An unread question or block ask naming an ended CR is never told, even if it asks something new.
- A go relayed just before the running batch closes, meant for the next one, is no longer awaited at the close; a go that opens no batch, with none running, is awaited up to 30 minutes.
- **UNVERIFIED:** every host row for the new role says "untested"; the trials on Claude Code, T3 Code and Copilot, and the line between two Site Managers, run after the merge.
- The two replaced images are the old captures with the role name repainted, not new captures.

<details>
<summary>Details</summary>

## Changes

- `roles.yaml`, a card and a skill for the role; a brief that runs at a surface's root and stops elsewhere with where to start it.
- Board: the three new events travel in their own field, so the Notifications page is unchanged; ask texts are withheld from the read-only key.
- `watch --surface`, a read of the whole surface, and the memory of what was already told.
- `help talk-to-user`: the shared rule.

## Human decisions

- The role never grills and never launches a batch; it relays. Merges, releases and the grill stay between the user and the Site Manager.
- A relayed go is enough; every relayed agreement counts, merges excepted; publishing a release still takes your own words to the Site Manager.
- Wake every 10 minutes while work is open, none once nothing is left.
- A link to every resource named, and decisions that take as little action as possible.

## Impacts

Cost of one wake with nothing new (read the surface, start the watch again, say nothing), measured with `claude-sonnet-5-6` on a made-up surface of two projects:

| | Wake 1 | Wake 2 |
| --- | --- | --- |
| Cost, USD at list price | 0.0272 | 0.0254 |
| Context, first to last request, tokens | 42,274 to 43,825 | 44,704 to 46,155 |

Per day of open work: 144 wakes at 10 minutes (about 3.7 to 3.9 USD at these figures), against 48 at 30 minutes (about 1.2 to 1.3 USD).

Brief sizes in bytes (run paths counted as one byte):

| Brief | Before | After |
| --- | --- | --- |
| Site Manager | 12,550 | 13,826 |
| Chief of Staff (new) | none | 5,546 |
| Each other talking or driving role (10 briefs) | as before | +75 |

The six worker and specification briefs do not change.


- `/chantier:chief-of-staff` now means the surface role.
- With no such session, a Site Manager works as before.

## Test plan

- [ ] New or changed tests (not run against the previous code)
- [x] Local gates at `25d84be`: long gate `just scenario` pass on Windows
- [x] Evidence: before at `f4767f4`, after at `25d84be` (captured before the last change, the same image files)
- [x] Review: approved at `25d84be`
- [x] Verified at `25d84be`, unchanged claims carried from `13d32ca` (the quiz cases are not graded)
- [x] CI green at `25d84be`

</details>

## Internal references

- CR-708, stacked on CR-706 (merged); it also closes CR-706's two leftovers (the two images, the card-name test).

