# Griller shows more: mocks in the current look, recap, clear ending

## Goal

In a grill, the user sees what is being discussed instead of only reading about it. When a question is visual, the Griller shows a rendering in the chat without being asked. A mock of a change to an existing interface reads as the real page, in its current look. Before each round of questions a short recap lets a user who left and came back see where the discussion stands. The last question of a grill always comes after a summary of what will be done and the final mock.

The user answers in the host's question form, several questions at once, and never has to type "1.A, 2.B" or ask for the form. When a Griller's own session ends, its last message says plainly whether the session can be closed or what remains first.

This CR changes instructions and host data: cards, host rows, docs and the tests that guard them. It changes no CLI code.

Paths below that start with `references/` are under `skills/chantier/`; tests are under `skills/chantier/scripts/cli/tests/`. `01-intent.md`, `02-answers.md`, `intake/` and `prototypes/` are in this CR's folder, and their paths are relative to it.

## What changes

### 1. One shared file of rules: `references/topics/grill-visuals.md`

The rules below live in one new help topic, `grill-visuals`, and nowhere else (Q13). The two rules of part 7 are not about visuals and live in the Griller's own card. The wording is the Coder's, in the cards' short style; every rule must be there.

- `references/topics.json` declares it with that one reading, the roles `chief-of-staff` and `griller`, and a trigger such as "a visual question in a grill, a mock, the recap before a round".
- **The Griller must read it.** `references/griller-skill.md`, `## How you grill`, gets one line that makes `$CHANTIER help grill-visuals` mandatory before the first question of a session, not a rare case to look up. The Griller's brief opens with its whole card, so the brief carries the same obligation.
- **The Chief of Staff can read it.** `references/chief-of-staff.md` only gains the topic's name in its `Rare cases:` line. Nothing else in that card changes.

**Show (Q1, Q6).**
- As soon as a question is visual, show a rendering in the chat without waiting to be asked. This is neither limited to interface changes nor kept for when the user asks.
- The file recommends favouring visual supports so that the human understands, and leaves the choice of the most effective one to the Griller. It gives no list of uses.
- The means are the host's: `$CHANTIER host show-visual` (part 2).

**A mock is a prototype (Q15).**
- The two words mean the same thing in the file.
- It is a static HTML page, or a dynamic HTML page, reduced, that shows one or several states of the app.
- It is clearly explained: what each state is, how to switch between them, what is not real.

**Current look by default (Q2, Q10).**
- A mock of a change to an existing interface starts from the real page. The Griller reads the real client's styles and components (its `DESIGN.md` when it has one, its classes and colours), reuses them as they are, and changes only what the CR changes.
- Default rule: a mock respects the product's current theme and visual, with the same look and the same components. It never proposes something completely different.
- The one exception: the user explicitly asks for a new look. The Griller does not offer one on its own.
- Variants differ in the change asked, not in the style.

**No way to show it (Q4).**
- On a host that shows nothing in the chat, the Griller offers the user the options it has there: an HTML file in the CR's folder, given by its path and opened by the user's own means, or text. It does what the user picks, decides neither itself, and invents no host means.

**Keep the mock (Q5, Q16).**
- Every mock the Griller makes goes in `prototypes/NN-<idea>/`, the existing home of prototypes, under its existing rules: one folder per version, with a `README.md`. The retained version is the one that goes in the PR's archive, when the project asks for an archive.
- `intake/` holds only a mock that arrived with the request, and is never edited.
- `02-answers.md` names the retained mock by its path, with the variant the user chose when there were several. The path is relative to the CR's folder, because the folder moves with the CR.

**A page too wide for the chat (Q12).**
- Make it fit the chat's width with horizontal scrolling, or give the file's path. Start no local server for it.

**Recap (Q7, Q8).**
- Before each round of questions, the first one included, write a short recap in the chat: what is decided, what is open, what the next question settles. Add a small, up-to-date visual when the subject is visual.
- It comes before the questions' own text, and is sent by the same means as that text (`$CHANTIER host ask-questions`), so that it stays readable above the questions.
- The full restatement before "grilled enough?" stays as it is. The recap does not replace it.

**The final question (Q14).**
- The final question ("grilled enough?" and the destination) always follows two things in the chat: a summary of what will be done (the full restatement), then the final version of the mock, when the CR has one.
- The mock shown there is the one that is kept and that the specification cites, not an earlier version.
- On a host that shows nothing in the chat, the offer of Q4 applies to the final mock too.
- `references/topics/grill-options.md` says "'Grilled enough?' follows the complete restatement". That sentence gains the final mock and points to `help grill-visuals`; its options and formats do not change. Part 7 edits another line of the same file.

### 2. A new host row, `show-visual`: `references/hosts/*.json`

Add one row, `show-visual`, named "Show a visual in the chat", roles `chief-of-staff` and `griller`, right after `ask-questions` in all three files. `test_host_rows.py` requires every host to hold the same capabilities in the same order. So the answer "Other hosts: no row today" (Q3) becomes a row on those hosts that says no means is recorded and points to the offer of Q4; it names no tool.

| File | What its means say |
| --- | --- |
| `t3code.json` | Write the page in the CR's `prototypes/NN-<idea>/`, check it with `html_preview` (`path`; it returns a PNG and `contentHeight`), then show it with `html_render` (`path`, `title`, and `contentHeight` as `height`, at most 2000). Variants: one interactive page with an A/B/C switch, not one page each. The chat is about 728 px wide; a wider page scrolls horizontally, or its path is given; no local server. The T3 browser tab (`preview_open`, then `preview_snapshot` to capture it) is only for a page that already has an address, such as the real Board on localhost. The product's own colours and background go in a box inside the page: `html_render` wants no background on `html` and `body`. |
| `claude-code.json` | No means to show a page in the chat is recorded on this host. Offer the user an HTML file in the CR's `prototypes/NN-<idea>/`, with its path, or text; do what they pick. |
| `copilot.json` | The same as Claude Code. |

Each row has 2 to 4 means of at most 160 characters, with no date, CR number or history. The T3 Code row is marked `proved`: the trials under "Evidence" exercised each of its means. The Claude Code and Copilot rows are marked `untested`.

### 3. The Board's headless Griller: `references/griller.md`

A run started from the board follows `## How you grill`, but may run neither `$CHANTIER help`, `$CHANTIER host` nor any command beyond its four. It may read the plugin's skill folder. Add to `## Started from the board`: read `topics/grill-visuals.md` by its path before the first question; this chat shows no page, so for a visual question, and for the final mock, offer an HTML file in the CR's `prototypes/NN-<idea>/`, with its path, or text, and do what the user picks. It has no question tool either, so its questions stay in its reply (the exception of part 7). Its closing line `[griller→board] grilled enough: …` does not change. Its permissions and commands do not change.

### 4. From the mock to the specification: `references/spec-writer.md`

Add one rule: when `02-answers.md` names a mock, read it and cite its path in the specification as the visual reference. The path is relative to the CR's folder, as in `02-answers.md` (Q16). The evidence section then asks for the result to be compared with it, so that the Coder and the Verifier find it again (Q5). The Coder's and Verifier's cards do not change: both already work from the specification.

### 5. Where mocks live: the pages that describe the CR folder

`prototypes/NN-<idea>/` is the one home of mocks and prototypes (Q16), and its rules stay as they are. No second folder is created. These pages already name it for prototypes; each only gains the few words that say a mock is one:

- `references/concepts.md`: the CR folder tree.
- `references/topics/grill-backlog.md`: "Artifacts".
- `references/topics/pr-extras.md`: the retained prototype in the PR's archive.
- `docs/planning-modes.md`: the same archive.
- `docs/planning-folder.md`: what a CR's folder may hold.

### 6. Proof files and tests

- `docs/proofs/claude-code.md`, `copilot.md` and `t3code.md`: a `## show-visual` section right after `## ask-questions`. T3 Code's records the trials listed under "Evidence", with what they leave unproved, and without the Board's link or key. The two others say that nothing was tried.
- `docs/proofs/t3code.md`, `## ask-questions`: add that `AskUserQuestion` asked one question in a Claude session on T3 Code (2026-12-16) and the user answered it, and that several questions in one call of that tool were not tried.
- `test_host_rows.py`: `KNOWN` goes from 57 to 58.
- `test_brief_bytes.py`: raise the figures the new text passes, with the docstring's usual line. Measured today: `griller` 7,214 of 7,300; `chief-of-staff` 11,596 of 11,600; `board-griller` 3,046 of 3,100; `spec-writer` 3,203 of 3,300.
- `test_help_topics.py`: raise `TOPICS_TOTAL` (370,011 of 370,500 today) and `REFERENCES_TOTAL` (701,396 of 701,500) for the new topic.
- Re-measure at the CR's base: other CRs of the batch may have moved these figures. Raise each only to its new measure, rounded up as the file says.
- Add one short test on the shipped cards, read at the head under test. It checks that `grill-visuals.md` points to `host show-visual`, states the current-look default with its one exception, asks for the recap before each round, and puts the summary and the final mock before the final question; that `grill-options.md` points to it; that `griller-skill.md` makes the topic mandatory and `chief-of-staff.md` names it; that `griller.md` names the file by its path; and that `spec-writer.md` cites the mock. For part 7, it checks that `griller-skill.md`'s `## How you grill` asks through the host's question tool, several questions in one call, and never as a list to answer by reference; that its `## Ending` holds both forms of the closing message and the CR's state; and that `grill-options.md` keeps the answer by reference only for a host with no question tool.

### 7. How the Griller asks and ends: `references/griller-skill.md`

**Ask through the tool (Q18), in `## How you grill`.** The line "One series of questions at a time" gains these rules:
- Every question to the user goes through the host's question tool (`$CHANTIER host ask-questions`), from the first one, without the user having to ask for it. "Grilled enough?" and the destination are included.
- Several questions ready at once go in one call, up to the host's figure. The existing limits stay: independent questions only, one CR per call (`help grill-series`).
- Never a numbered text list that the user answers with "1.A, 2.B".

The text sent before the call stays (`help grill-series`, "Text first"): it carries the recap, the context and the reason for the recommendation. It asks for no typed answer, and the tool call follows it in the same turn.

`references/topics/grill-options.md` has the line "No question tool on the host: the same text, ending with how to answer by reference". It stays as the one exception, worded so that it applies only when the host has no such tool, never by choice.

`references/hosts/t3code.json`, row `ask-questions`, names only `ask_question` today. It gains one mean: in a Claude session the tool is `AskUserQuestion`, at most 4 questions per call. The row keeps its mark.

**End with a clear message (Q17), in `## Ending`.** A Griller in a session of its own ends with a message that the user cannot misread. It is the last thing in the reply, in the user's language, and takes one of two forms:
- "My work is done, you can close this session."
- "Careful, before you close this session, X and Y remain", with each thing that remains named, and who does it.

In both forms it names each CR the session worked on and its state, in plain words:
- grilled;
- specified;
- placed: in the next batch, in the running batch with the Chief of Staff told, or left in the backlog;
- not finished.

The state is the one reached, not the one intended. The first form is used only when nothing remains. For example, these remain: a question with no answer, a spec-writer or spec-critic still running, a `specified` line whose send was refused, a worktree's files the Chief of Staff has not placed yet. The message replaces no existing step of `## Ending`: the `specified` line or `triage --ready` comes first.

### Files shared with other CRs

No dependency: whichever CR lands second rebases and measures the figures again.

| CR | Shared files |
| --- | --- |
| CR-645 | `griller-skill.md`, `griller.md`, `chief-of-staff.md`, `concepts.md`, the figures of `test_help_topics.py` |
| CR-640 | `test_help_topics.py` |
| CR-642 | `docs/planning-folder.md`, `concepts.md` |
| CR-649 | `docs/planning-folder.md` |
| CR-650 | `hosts/t3code.json`, `docs/proofs/t3code.md`, `test_host_rows.py`, `test_help_topics.py` |
| CR-651 | `test_help_topics.py` |

## Decisions

| Answer | Decision | Part |
| --- | --- | --- |
| Q1 | Show as soon as a question is visual, unasked | 1 |
| Q2 | Start from the real page, reuse its styles and components, change only what the CR changes | 1 |
| Q3 | Per host, in the host rows. T3 Code: one `html_render` page with an A/B/C switch, file kept. Q12 settles the browser tab | 2 |
| Q4 | Nothing shown in the chat: offer the options, the user picks, no invented means | 1, 2, 3 |
| Q5 | Keep the mock, name it in `02-answers.md`, cite it in the specification | 1, 4, 5 |
| Q6 | Recommend visual supports, list no uses, the Griller chooses | 1 |
| Q7 | Recap before each round, besides the full restatement | 1 |
| Q8 | Short recap in the chat, with a small visual if useful | 1 |
| Q9 | Grilled enough; running batch (batch-36); CLI code and existing mocks out of scope | Out of scope |
| Q10 | The current look is the default; a new look only on the user's explicit request; variants keep the style | 1 |
| Q11 | Replaced by Q16. Still true: `intake/` only for a mock that arrived with the request | 1 |
| Q12 | Too wide: horizontal scrolling at 728 px, or the path; the browser tab only for a page that already has an address; no local server | 1, 2 |
| Q13 | The rules in one file: mandatory for the Griller, readable by the Chief of Staff, whose card only points to it | 1, 3 |
| Q14 | The final question follows a summary of what will be done and the final mock, shown in the chat, the one kept and cited | 1, 3 |
| Q15 | Mock and prototype are the same: static HTML, or reduced dynamic HTML on one or several states, explained | 1, 5 |
| Q16 | One home, `prototypes/NN-<idea>/`; paths relative to the CR's folder | 1, 2, 3, 4, 5 |
| Q17 | A Griller in its own session ends with a clear message: done, close the session, or what remains first; each CR's state in plain words | 7 |
| Q18 | Always ask through the host's question tool, several questions in one call, unasked; never a text list answered "1.A, 2.B" | 7 |

## Out of scope

- The CLI's code (`skills/chantier/scripts/cli/src/`), Chantier Web included.
- The mocks already made in other CRs: not moved, renamed or redone.
- The Chief of Staff's card, beyond the topic's name.
- The Board Griller's permissions, and its hidden Grill button.
- The closing message for the Board's headless Griller and the issue Griller: each has its own card and its own ending.

## Evidence

1. `just check` is green on the three systems. The CR changes cards, so it also passes the long gate `scenario`: the pipeline's ubuntu job, and the local Windows run the project's rules ask for.
2. The Verifier reads the files at the head and finds each rule of parts 1, 3, 4 and 7, with Q10's default and its single exception stated outright and no list of uses. No card or topic still lets a Griller choose a text list where the host has a question tool.
3. `chantier help grill-visuals` prints the topic whole, and `help --for` lists it for `griller` and `chief-of-staff`. The brief written by `chantier brief griller` holds the mandatory line, the rule on the question tool and both forms of the closing message.
4. Host matrix, one check per cell. Nothing here depends on a configured value.

| Cell | Result to show |
| --- | --- |
| T3 Code | `chantier host show-visual`, run with that host, prints the row, marked `proved`, naming `html_preview`, `html_render` and the A/B/C switch; `chantier host ask-questions` names both `ask_question` and `AskUserQuestion` |
| Claude Code | the same command prints that no means is recorded, then the offer (file with its path, or text) |
| Copilot | the same as Claude Code |
| Board's headless Griller | its brief, written by `chantier brief board-griller`, holds the text of part 3 |

5. The diff touches no file under `skills/chantier/scripts/cli/src/`.
6. **Trials on T3 Code**, already run (2026-12-16) and recorded in `02-answers.md`; the files are in `prototypes/01-html-render-trial/`. `docs/proofs/t3code.md` carries both lists below.

Proved:

- `trial-html-render.html`, a card in three states built with Chantier Web's real tokens: checked with `html_preview`, shown with `html_render`. The user confirmed that the page is visible while a question is open and that its A/B/C buttons work.
- On T3 Code's dark theme, the product's white look holds in a box with its own background.
- `trial-wide.html`, a 1400 px page: it scrolls sideways in the chat's 728 px, as the user confirmed.
- The real Board opened in the T3 browser tab with `preview_open`, and `preview_snapshot` captured it (seen by the agent).

Not proved:

- The recap staying visible while a question is open was not tested separately.
- "Reads as the real page" was judged by the user on the trial card only, not on a mock of a whole page.
- Several questions in one `AskUserQuestion` call on T3 Code: the trial asked one.
- The closing message and the unasked use of the question tool: no Griller session has run with the new card. The tests and the Verifier prove the text, not how a Griller behaves.

The proved points are enough to mark `show-visual` `proved`: they cover every means the row names. The others are not about that row's means. The PR's Known gaps name them.
