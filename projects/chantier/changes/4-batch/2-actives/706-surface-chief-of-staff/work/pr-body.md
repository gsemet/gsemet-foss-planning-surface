## Summary

One deputy above all of a user's projects is to be named **Chief of Staff**. That name is taken by the role that steers one project. This change frees it: the per-project role becomes the **Site Manager**, with the same work, and no role is called Chief of Staff any more. The new Chief of Staff is a later change; this one leaves chantier whole and usable on its own.

## Deliverables

| Before | After |
| --- | --- |
| Chief of Staff | Site Manager |
| `chief-of-staff` (role id, `brief`, `help --for`) | `site-manager` |
| `/chantier:chief-of-staff` | `/chantier:site-manager`, same arguments |
| `[chief-of-staff→foreman]` and the other message prefixes | the same with `site-manager` |
| `[<code>] 💬 Project · CoS` | `[<code>] 💬 Project · SM` |

The cards, skills, agents, host rows, the CLI's messages, the Board and terminal client (English and French), the docs, diagrams and evals follow. There is no alias: the old command and role id are refused, and the message prefixes are the new ones only. What was recorded before is not rewritten; old stored values are read and shown as Site Manager.

Before and after (left `dfb40f9`, right `8558425`):

Notifications page:

![Notifications page, before dfb40f9, after 8558425](https://github.com/user-attachments/assets/f8c86bcb-cd16-4404-a321-c1ee7415a496)

Costs page:

![Costs page, before dfb40f9, after 8558425](https://github.com/user-attachments/assets/4cffe449-740a-438f-8d28-5504e6ae0b99)

Help page:

![Help page, before dfb40f9, after 8558425](https://github.com/user-attachments/assets/d29ea6c2-d9bd-46cb-898c-e3eb253a6dad)

Main diagram:

![Main diagram, before dfb40f9, after 8558425](https://github.com/user-attachments/assets/6362edc5-8e83-4c33-8f9e-c75588f88696)

Batch flow diagram:

![Batch flow diagram, before dfb40f9, after 8558425](https://github.com/user-attachments/assets/466c32cd-0070-4d37-b751-19292dc31443)

**Text for the release notes**

> **The Chief of Staff is now the Site Manager.**
>
> - New name and command: the session you talk to for a project is the Site Manager. Start it with `/chantier:site-manager`; its role id is `site-manager` and its session title ends in `· SM`. The old command and role id (`/chantier:chief-of-staff`, `brief chief-of-staff`) are not accepted. What was recorded before is still read: old stored values show as Site Manager, and recorded text (reports, notes, titles) stays as written.
> - Start every session again: for each project, a new `/chantier:site-manager`, and a new Foreman for a batch that is still running. A session started before still holds the old name.
> - T3 Code: run `scripts/install_t3code_skills.py` again.
> - Your own rules: reword to Site Manager the planning surface's `AGENTS.md`, and any rule file of your own that names the Chief of Staff for a project's work.

## Blast radius

Every role prompt, command name and user-visible text that named the role changes, and every running session has to be started again. No record is rewritten, so a revert restores the old name; records written in between carry `site-manager`.

Grade: 2

## Autonomous decisions

- The session title says `SM`, settled on the user's behalf.
- The eight help topics with the role in their id are renamed with `site-manager`, since none may keep the word `chief`.
- The two pictures of real desktop sessions are kept unchanged (see Known gaps).

## Known gaps

- `docs/direct-mode-session.png` and `docs/status-report-done.png` still show the old name. They are captures of real desktop sessions, to take again from a session under the new name after the merge.
- `test_card_names.py` now lists long-removed card files under the new name. It no longer catches a leftover reference to an old `chief-of-staff-*.md` card; restoring that list is a follow-up.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/roles.yaml`, the role's card, topics, `topics.json` and the host files (capability `message-site-manager`).
- `skills/site-manager/`, both hosts' agent files, `hooks/`, and the CLI, Board and terminal client.
- Reading of old data: the event actor, the cost row type, the stored receipt label, and the eval tools that read saved runs.
- What still holds the old name, outside release notes, eval results and the dated proofs: the readers of old data (`evals/kit/audit.py`, `evals/kit/behaviour.py`, `clients/web/js/model/receipt.js`, `core/steering.py`), their tests and saved-run fixtures.
- The word `chief` alone remains only in internal names (identifiers, record keys, CSS names).

## Human decisions

- The per-project role is renamed Site Manager; the Foreman, the Drivers and the workers are unchanged.
- No backward compatibility; the project's existing history keeps working.
- Merges, releases and the grill stay between the user and the Site Manager.
- Delivery in two stacked changes: the rename, then the new role. The rename reaches `main` after the other changes under way, then every session starts again.

## Impacts

Users start `/chantier:site-manager`; T3 Code users run the install script again. Brief sizes, measured on `brief` output at `dfb40f9` and `8558425`: no ceiling of `test_brief_bytes.py` is raised; the Site Manager's brief grows from 12521 to 12537 bytes and the 21 others shrink by 4 to 22 bytes.

## Test plan

- [x] New or changed tests (they fail on the previous code: at `dfb40f9`, the added old-name cases and 63 of the 72 changed test files fail; the 9 others pass on both): tests follow the new name; added ones read an old stored event actor and an old cost row type
- [x] Local gates at `8558425`: `just check-changed origin/main` passed (5507 passed, 39 skipped); `just mod` passed (137 passed)
- [x] Evidence: before at `dfb40f9`, after at `8558425`
- [x] Review: approved at `8558425`
- [x] Verified at `8558425`
- [x] CI green at `8558425`

</details>

## Internal references

CR-706 `surface-chief-of-staff` of batch-38, first of a stack with `surface-chief-of-staff-role`.
