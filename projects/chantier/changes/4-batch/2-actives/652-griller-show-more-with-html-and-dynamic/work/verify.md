Head: 0290b0959a4ed674df542018cc6f48cb7ba2d5f1

Judged at 0290b09 (worktree head). CI: forge check list at the head, all 8 jobs pass (brief's note). Long gate `scenario`: pass at 0290b0959a4ed674df542018cc6f48cb7ba2d5f1 (brief's gate log 20261217-025705.log). No test, fast gate or check of CI's run by me.

1. Parts 1, 3, 4, 7 found in the files (git diff origin/main...HEAD, read in full)
- Part 1: `references/topics/grill-visuals.md` holds show-unasked, no list of uses ("you choose it"), mock = prototype, current-look default with its single exception ("the one exception is the user explicitly asking for a new look"), variants differ in the change, no-way-to-show offer, `prototypes/NN-<idea>/` + `02-answers.md` path, wide page (scroll or path, no server), recap before each round (first included, same means `host ask-questions`), final question after summary then final mock. `topics.json` declares it, roles chief-of-staff and griller. `griller-skill.md` `## How you grill` line: "it is mandatory, not a rare case". `chief-of-staff.md`: only `grill-visuals` added to `Rare cases:`. `grill-options.md` "Grilled enough?" gains the final mock and `help grill-visuals`.
- Part 3: `griller.md` names `topics/grill-visuals.md` by path, offers file or text, "You have no question tool: your questions stay in your reply"; closing line untouched.
- Part 4: `spec-writer.md` cites the mock path relative to the CR's folder and asks for the comparison in the evidence.
- Part 7: `griller-skill.md` line 18: every question through the host's question tool, from the first, unasked, "grilled enough?" and destination too, several in one call, never a numbered list "1.A, 2.B"; `## Ending` holds both closing forms, the CR states (grilled, specified, placed, not finished), state reached, after `specified`/`triage --ready`. `grill-options.md`: "Only on a host with no question tool, never by choice". Command: `grep -rniE "no question tool|text list|numbered list" references` shows only these three cards, none lets a Griller choose a text list.
- Part 5/6 files present in the diff (concepts, grill-backlog, pr-extras, planning-modes, planning-folder, proofs x3, tests).

2. `help grill-visuals` prints the topic whole (8 bullets above). `help --for griller` and `help --for chief-of-staff` each list `grill-visuals: a visual question in a grill, a mock, the recap before a round`.

3. `brief griller --batch batch-36` (file `none-griller.md`): line 17 "help grill-visuals ... mandatory, not a rare case", line 18 question-tool rule and "Never a numbered list", line 44 both closing forms.

4. Host matrix (`host <cap> --batch batch-36`, batch recorded on t3code; Claude and Copilot rows printed through `load_rows`/`row_lines` of the head code, `-I`):
- t3code `show-visual`: "(proved)", names `html_preview`, `html_render`, "A/B/C switch"; `ask-questions` names `ask_question` and `AskUserQuestion` (at most 4 per call).
- claude: `show-visual (untested)`: "No means to show a page in the chat is recorded on this host." then "Offer an HTML file in the CR's `prototypes/NN-<idea>/`, with its path, or text; do what the user picks."
- copilot: same output.
- board-griller: `brief board-griller --batch batch-36` (file `none-board-griller.md`) line 11 holds part 3's text (grill-visuals.md path, offer file or text, no question tool).

5. `git diff --stat origin/main...HEAD -- skills/chantier/scripts/cli/src` prints nothing: no file under src touched.

Wording: 0 (description not judged in this pass).
No image captured; no background task started.
