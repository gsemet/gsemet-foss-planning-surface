Short name: `config-flows`

# Answers

Subject: the Configuration page (Models tab) of Chantier Web, drawn as flows of role cards. Mock: `prototypes/01-flows/index.html` (draft, first round).

- Owner (before Q1): likes model choices named by family, "latest Opus", "latest Neon", as in the reference ("Newest Opus"): it keeps the choice simple. No such alias was found in chantier's model lists today (they hold identifiers); to be specified.
- Owner: wants to reorganise the Configuration page together, starting from the page as it is (`prototypes/00-current/`). Q1 to Q4 of the first series are not answered yet.

## Answers of 2026-12-24 (asked by the Chief of Staff)

- What the owner does most on this page: change a model. The page is shaped for choosing the model and effort of a role, or of a model family everywhere.
- Timing and Limits: one single page; they become sections under the flows.
- A role card shows, without a click: the role, the model, the effort and also the first fallback.
- "latest Opus / Sonnet" (an alias that follows the shipped catalogue): yes, in this CR.
- Owner (2026-12-24): the configuration pages are too long and too complex. Reorganise the whole configuration UI, not the Models tab alone, after the reference picture, so that it is simple and direct to use. A free hand for the mock: `prototypes/02-one-page/`. What the mock proposes is not yet approved.
- The other Griller (CR `run-drivers-on-other-t3-code-environment`), 2026-12-24: this CR goes first and owns the page's layout and components; an "Environments" section comes after it, in a small CR of its own, under Settings. Agreed between the two Grillers, for the owner to confirm. This CR's destination is not decided.
- The same Griller, 2026-12-24: the section writes the `environments` key of the surface root's `chantier.yaml` (`name`, `tags`, `slots`, `about`, and `main` on the entry that runs the Board; the mock marks it). They declare the dependency. They relay that the owner asked for both CRs to go to the running batch once the two Grillers agree; the owner has not confirmed it in this session yet.

## Go of 2026-12-24, 13:27 (asked by the Griller)

The Griller showed mock 02 (then with two tabs, and no fallback on the cards) and asked three questions, each with its recommendation. The owner answered "ok lance", read as yes to all three:

- Which mock holds (the specification's Q1): `prototypes/02-one-page/` is the reference; `01-flows` is not any more. It was then changed to keep the owner's answers to the Chief of Staff of the same day: one single page (Team and Settings are jump links, not tabs), the first fallback on each card, a model replaced everywhere on the host shown.
- "Newest <family>": a newer model is used at once when chantier knows it, with a notification to the owner; no yes is asked first. An exact version can be pinned. This is the owner's yes, by family, to the rule "no model outside the role's list".
- Order (Q2): this CR first, the "Environments" section in the later small CR of `run-drivers-on-other-t3-code-environment`.
- The model replaced everywhere (Q3): on one host at a time, as drawn. The effort is set per role in the editor; the mock offers none in that line.

Destination: running batch batch-37.
Spec critic: yes, once the second pass is written (it changes what the user sees, the models' names and what a start uses).
- Owner (2026-12-24, asked by the Chief of Staff): the CR follows `prototypes/01-flows`, not `02-one-page` (Q1 of the specification).
- Owner (same ask): "change a model everywhere" is the replacement the specification describes, on the shown host only (Q3).
- Chief of Staff, not the owner's answers: the specification's other defaults are taken.

## Answers after the spec critic, 2026-12-24, 13:45 to 14:00 (question tool, in the Griller's session)

In `03-change-spec.md` since its third pass, written by the Griller (`brief spec-writer` refuses a CR already in the batch). These lines win over the "01-flows" line above.

- Mock: the corrected `prototypes/02-one-page/` is the reference, not `01-flows` (asked again with the corrected page described: one single page, the fallback on each card).
- "Newest" on T3 Code, for GPT and Gemini: the highest version chantier's catalogue knows, the same meaning on every host ("Newest Sol" is 6.2 today, "Newest Astra" 6.3). If T3 Code does not offer it, the next entry of the list is taken.
- "Newest" on Copilot: offered, with a warning. The card and the notification say when a role becomes a generic agent, with every tool.
- Notification: at the first start that uses the newer model, and on the Configuration page.
- What the mock does not show: one closed "Details" per role (the agent, where each value comes from). "Other settings" and "Files read" leave the page.

From the critic, told to the owner by the Griller (not the owner's own answers):

- The Study flow follows CR-676: Researcher › Study Reviewer. This CR needs CR-676's result.
- Claude Code: chantier starts an agent there with `opus` or `sonnet`, and Claude Code picks the version. The page offers families only on that host, says so in one line, and offers no pin.
