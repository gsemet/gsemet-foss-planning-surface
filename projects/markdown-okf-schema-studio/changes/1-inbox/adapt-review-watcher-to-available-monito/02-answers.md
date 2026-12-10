Short name: `watcher`

# Answers

Facts read before the grill (main at 9e20055e): `skills/review/scripts/watch.py` is one-shot (exit 0 on a quiet change, 3 on timeout, 540 s by default, 10 s quiet delay) and keeps the last reported content, so a later wait loses no change. It has no streaming mode. `skills/review/SKILL.md` tells the agent to run it as a blocking shell call and names no monitoring tool.
