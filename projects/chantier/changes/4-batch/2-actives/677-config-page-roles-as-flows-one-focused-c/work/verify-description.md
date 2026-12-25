# CR-677 description pass (PR 727, posted text)
result: NOT VERIFIED
Head: 268ed758d16f8babc515c4c53d1cef5b6f0bde38
failed (heading "## <id>" below):
- F1 render: `<family>` in Human decisions is swallowed, the page reads `A "Newest " choice`
- F2 false fact: Known gaps says an older chantier refuses `newest-` on Copilot; it accepts it
- F3 checked box with no recorded proof: "New or changed tests (they fail on the previous code)"
- F4 decision dropped: Claude Code offers families only, with no pin (taken without the user)
open: F1, F2, F3, F4; no UNVERIFIED claim of the CR
Also in the diff, not only the description: `docs/agents-and-models.md:193-195` states F2's false fact.
Wording: 7, at the end.

## What was judged
The body and title as posted (`gh pr view 727 --json title,body,headRefOid,...`: head 268ed758d16f8babc515c4c53d1cef5b6f0bde38, base main, OPEN, draft; the body reads as `work/pr-body.md`) and as rendered (`gh api repos/gsemet/chantier/pulls/727 -H "Accept: application/vnd.github.full+json" --jq .body_html`).

## F1
F1: FAIL at 268ed75. Posted, Human decisions: `- A "Newest <family>" choice is used at once ...` (no backticks). `body_html`: `<li>A "Newest " choice is used at once when chantier knows a newer model, ...`.
Fix: `A "Newest <family>" choice` -> ``A "Newest `<family>`" choice``. The other `<family>` occurrences are in backticks and render.

## F2
F2: FAIL at 268ed75. Posted, Known gaps: "an older chantier refuses it on Claude Code and Copilot and takes it for a model's name on T3 Code".
`verifier/desc_older.py` (the base 938b345 CLI, `coder.model: newest-opus` on the scratch demo project, `models coder --host <h>`):
- claude: `model "newest-opus" is unknown on Claude Code; known: ...`, exit 2
- copilot: `coder: newest-opus (surface project)`, exit 0
- t3code: `coder: newest-opus (surface project)`, exit 0
Last release v0.19.0 has the same `UNLISTED_MODEL_HOSTS = frozenset({"copilot"})` in `playbook/models.py:45`, which takes an unknown name as written.
Fix: "an older chantier refuses it on Claude Code and takes it for a model's name on T3 Code and Copilot."
The same sentence is in `docs/agents-and-models.md:193-195` at the head (and in section 5 of the specification, where it comes from): fixing the docs moves the head. No claim C1-C21 tests it.

## F3
F3: FAIL. Posted box checked. No run of the new or changed tests on the previous code is recorded in `verify.md`, `verifier/verify-5e3d40b.md`, the gate logs, the evidence, the Coder notes or the Inspector reports (searched for "fail on", "previous code", "red before", "without the fix", "at the base").
Fix: record such a run with its SHA, or uncheck the box, say it is `**UNVERIFIED:**` and list it in Known gaps. No test was run by this pass.

## F4
F4: FAIL. `02-answers.md` ("From the critic, told to the owner by the Griller (not the owner's own answers)") and D13 of the specification: on Claude Code the page offers families only, with no pin. Neither Autonomous decisions nor any other section says it (Known gaps only says nothing is told about a newer model there). It is delivered (C19, `verify.md`).
Fix: add to Autonomous decisions: "On Claude Code the page offers families only, with no exact version to pin, since Claude Code picks the version of a family."

## What holds
- Images: `verifier/desc_images.py`: the 8 posted images answer 200 `image/png` and are byte-identical to `verifier/evidence/before/` and `after/` captures (config-pc, config-phone, config-limits-pc/config-settings-pc, menu-pc, savebar-pc). The look: carried from 5e3d40b: unchanged files, each opened then, no username or home folder. Downloads removed.
- Sections in the template's order, fold renders, no empty section; `issue:` line: none in the specification or the intent, so no Issues References.
- Title matches the diff. Deliverables against `verify.md`: C1-C2 (one page, jump links, flows, five with "Outside the flows" in `config-flows.js`), C5 (effort), C7, C9, C20 (alias), C16 (journal line, `brief`, banner). No network in the resolution: imports of `playbook/models.py` and `newest.py`.
- "On Claude Code nothing is told": `newest.py` `UNTOLD_HOSTS = ("claude",)`. Root model lists read-only: `SURFACE_CHANGES = ("surface.slots", "surface.reservation")`. "Not working yet" gap: `verify.md` "Observations".
- Gates: `work/gates/20261225-122857.log` (head 268ed75, pass). CI: `gh pr checks 727`: 6 pass. Verified: verdict VERIFIED at 268ed75, 12:28Z. Review: log note "r5 approved at 2d8bc54, committed as e00cc97"; `git range-diff f9f9156..e00cc97 938b345..268ed75`: three commits `=`.

## Wording
Wording: Deliverables: "a line printed by `brief`, and a banner on the page." -> "a line printed by `brief`, the same notice to the sessions watching the project, and a banner on the page."
Wording: Known gaps: "" -> "- The \"Waiting\" rows keep today's words, the long-wake warning is red text where the mock has an amber badge, and the effort control adds \"Default here: `<effort>`\"."
Wording: Human decisions: "that is the yes, by family, to the rule that no model outside a role's list is used." -> "that is the yes, by family, to the rule that no model outside a role's list is used. An exact version can be pinned."
Wording: Blast radius: "must be edited back." -> "must be edited back; the `newest@1` lines left in a journal are then of an unknown type and wake no one."
Wording: Test plan: "(carried from `e00cc97`)" -> "(carried from `e00cc97`: the same patches restacked onto main)"
Wording: Test plan: "(carried from `5e3d40b`)" -> "(carried from `5e3d40b`: the page is unchanged)"
Wording: Internal references: "stacked above CR-675 and CR-676." -> "after CR-675, CR-676 and CR-680, all on main."
