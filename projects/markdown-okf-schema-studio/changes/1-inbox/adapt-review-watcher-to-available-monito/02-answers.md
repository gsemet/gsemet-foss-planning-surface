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
