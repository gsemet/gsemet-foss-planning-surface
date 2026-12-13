Short name: `watcher`

# Answers

Facts read before the grill (main at 9e20055e): `skills/review/scripts/watch.py` is one-shot (exit 0 on a quiet change, 3 on timeout, 540 s by default, 10 s quiet delay) and keeps the last reported content, so a later wait loses no change. It has no streaming mode. `skills/review/SKILL.md` tells the agent to run it as a blocking shell call and names no monitoring tool.

1. watcher-Q1: **Continuous mode.** A `--stream` option in `watch.py`; the skill picks it when the agent has a tool that wakes it on each output line, else the one-shot wait.
2. watcher-Q2: **Without a monitoring tool.** A background command is allowed (user: "Arrière-plan permis"), if the end of a command wakes the agent promptly.
3. watcher-Q3: **Quiet delay.** 3 s (10 s today).
4. watcher-Q4: **The late wake.** The user: it was late only because that tool wakes the agent at the end of the command. Confirmed for now: Copilot has no equivalent of Claude Code's `Monitor` tool.

Destination: running batch batch-14.
Spec critic: yes (the behaviour depends on what each agent host really does).

The owner (2026-12-10), at watcher-Q6: "Ça c'est pour chantier par pour toi. Je suis en train de le griller avec chantier". This session stops here: no critic, no `order add`; the folder stays in the inbox.

The owner (2026-12-10) then said to finish the watcher here ("Le watcher, ici"): it joins batch-14 after all.

5. watcher-Q6: **Stream mode with no change.** The stream does not apply `--timeout`: it runs until the limit of the monitoring tool.
6. watcher-Q7 (settled by the Chief of Staff): **No end-of-report line.**
7. watcher-Q8 (settled by the Chief of Staff): **No manual Copilot run required** for the pull request; the one-shot wait is covered by tests.

Destination: running batch batch-14.

## Spec critic questions (2026-12-10)

- watcher-Q10: **`--timeout` applies when passed.** No timeout by default in stream mode, but `--timeout` applies when passed with `--stream` (chosen: "Appliqué si passé"). This refines watcher-Q6.
- watcher-Q11: **No marker.** No end-of-report line; the skill says a report may come in several notifications and a new one starts at a `changed:` or `deleted:` line (chosen: "Sans marqueur").
- watcher-Q9: **Order of choice, by the agent's own tools.** 1. a Monitor-like tool that notifies per line → `--stream`; 2. else a shell tool whose own description says the end of a background command notifies the agent → background one-shot wait; 3. else a blocking shell call (chosen: "Oui, cet ordre").

## Spec critic findings that change no behaviour (apply as written, 2026-12-10)

- F4: add to the skill's required points: when leaving (steps 4 and 7), stop the stream with the tool's own stop.
- F5: whenever the stream ends without the agent stopping it, start it again without `--fresh`; exit code 2 stops the review.
- F6: SwRS-MDOKFSTUDIO-REVIEW-232 states the 3 s default (normative text or a scenario); name the scenario the default-delay test points at.
- F7: do not call the two waits "forms" (SwRS-234 and StRS-019 already use "two forms" for chat and inline); say "stream wait" and "one-shot wait" in the spec, the SwRS text and the skill.
- watcher-Q12 (settled by the Chief of Staff): a `--timeout` passed with `--stream` counts from the start, then again from each report.

## Second spec critic (2026-12-10)

- watcher-Q13: **No background wait.** The background form of the one-shot wait is dropped: without a per-line monitoring tool, the skill always uses a blocking shell call (chosen: "Supprimer"). This replaces watcher-Q2 and the second step of watcher-Q9.
- watcher-Q14: **Refusal on stdout too.** With `--stream`, the refusal line is also printed on stdout, so it arrives as an event (chosen: "Aussi sur stdout").
- Apply as written (no behaviour): F3: each file's part of a report starts at a `changed:` or `deleted:` line and one report may hold several (spec, SwRS-232, skill). F4: SwRS-234's normative text and description gain the same clause as its S1. F5: SwRS-234 (text and S1) and the skill-text test also require the order of choice, the restart without `--fresh` and the stop on leaving.
