# CR-647 verify

Head: 70d6cb09a36daca46f251e48ec74648d8986ca30

Judged at the head above (PR #679). Base for before images: f3b9b2b81f7ebdedbd838bd0f8f84f17f81d5abe.
Method: real Chantier Web served from the head on the demo surface, Playwright/Chromium. Scripts and raw output: verifier/probe1.py, probe2.py, probe4.py, probe5.py and verifier/evidence/*.json, *.md. Images and pairs: verifier/evidence/before-after.md.
Not run by me (owed to CI/Driver, cited): CI green at the head, long gate `scenario` pass at the head (handoff log 20261216-203521.log), note `before first push at 70d6cb0: just check-changed origin/main: pass`.

## Evidence items

1. PASS. 1400 collapsed: every view (10 for shop-api, 6 for All projects) has title and aria-label with its count ("Triage (11)", "Costs ($63.18)"), opens in one click, sets aria-current; project, sync, language and All-projects marks are named. Evidence: probe1.json.
2. PASS. Mark on Notifications when count > 0 (shop-api 3, docs-portal 2, All 5), none for mobile-app (0), none on other views. probe1.json, probe2.json.
3. PASS. Neither state: no icon. WS closed with 4426: `.hico.upgraded`, title "Chantier Board upgraded: reload the page". I killed my own board: `.hico.unreachable`, "Chantier Board unreachable: data 5 s ago"; after restart on the same port the icon went away. probe2.json.
4. PASS. Project menu 260px (left 8..268), sync panel 300px, both whole, hit-tested, usable beside the 60px strip. probe2.json, after-collapsed/picker-pc.png, plansync-pc.png.
5. PASS. Expanded: sidebar 248, main 1152. Collapsed: sidebar 60, main 1340 (gain 188). probe1.json.
6. PASS for nothing-kept=expanded, reload keeps collapsed (folded at DOMContentLoaded and first frame), project change and All projects keep it, single key `chantier.sidebar`; with only that key refused the control works and the reload forgets. UNVERIFIED: the whole-storage refusal. Refusing all of localStorage stops the whole board from booting at the base f3b9b2b too (pre-existing, not CR-647's), so the CR's path cannot be shown in that form. probe2.json, probe3.py.
7. PASS. Tab reaches `#side-fold` in 2 tabs; Enter collapses, Space expands; focus stays on it. probe2.json.
8. PASS. 1400 and 1001: sidebar and control, no bottom bar. 1000, 900, 761, 760, 375: bottom bar and phone bar, no sidebar, no control, for kept open and collapsed, also on a load at 1000. File panel at 1000 and 761 fixed, 680 wide over a dimmed backdrop; at 760 full width, no backdrop, mode switch hidden (page rules stay at 760). probe4.json.
9. PASS. At 1000, 900, 761 and 375, 15 pages scroll to their end with the view bottom at or above the bar top (627); toast above the bar; open file panel not covered. probe4.json.
10. PASS. 1400 to 1000 and back, and load at 1000 then widen: the choice is unchanged (open and collapsed). probe4.json.
11. PASS. `scripts/web_narrow_audit.py` at 900, 1000, 1001, 1400: expanded 128 page-width pairs, 0 defects; collapsed 64 + 64 pairs, 0 defects; all exit 0. evidence/audit-*.md.
12. PASS. Touch contexts at 1000, 900, 761, 375 on batch kanban, timeline, gantt: after scrolling `.main`, `.vframe` is top 0, bottom 627, nav top 627. probe4.json.
13. PASS. French control titles "Replier la barre latérale" / "Déplier la barre latérale", collapsed titles "Français", "Planning sync synchronisé", "Notifications (3)"; keys present in en.js and fr.js. probe2.json.
14. FAIL. "Nothing changes at 1400 expanded or 375 but the control" does not hold. On the Batch page (kanban and graph) at 1400 expanded, the PR column's folder buttons (`fold-open-c:CR-*`) go from 27x17 to 36x36 and the PR column grows (kanban 584 to 597, graph 584 to 660); on Batch Graph at 375 the same buttons also go 27x17 to 36x36. Cause: the new global `.fold` rule in css/sidebar.css (width/height var(--nav-height), place-items center) hits the existing `<span class="fold">` of js/views/batch-pr-card.js:30 (and js/views/prs-row.js:16); css/views/batch-prs.css:119 does not override size. Fix: scope it (`.sidehead .fold`) or rename. Evidence: evidence/geo-head.json vs geo-base.json (probe5.py), before/batch-kanban-pc.png vs after/batch-kanban-pc.png. Other change at 1400 expanded: ws-picker narrows 219 to 179 (the control takes room; subtitle truncates "batch-03 · r..."). web_narrow_audit.py does not catch it.
15. UNVERIFIED. The PR does not carry before/after screenshots and the PR description's merge ask does not state the 1000px change as I could read it in pr-body.md. My own pairs are in evidence/before-after.md.

## pr-body.md claims I could not prove
- "UNVERIFIED: not attached yet" and the Known gaps entry are still in the body; no before/after images, no `No screenshot:` line.
- Test plan boxes unchecked or carrying `<sha7>` placeholders (Evidence/Verified).
- "the desktop pictures of docs/chantier-web/ are retaken": not checked by me.
- Any "nothing else changes at 1400/375" claim is disproved by item 14.

Wording: 0 (description pass not made; full pass).

## Processes
All probe boards started by my scripts were stopped in the scripts (ds.stop); no host background task was started. Detached base worktree batch-36-CR-647-verifier-base removed at the end.
