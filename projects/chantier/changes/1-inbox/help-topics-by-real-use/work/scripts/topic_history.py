"""The topics and their bytes at each commit that changed `references/`, since 2026-11-20.

    python topic_history.py <chantier worktree> <out.json>     (git reads only)
"""
import json
import subprocess
import sys

root, out = sys.argv[1], sys.argv[2]
R = "skills/chantier/references"


def git(*a):
    return subprocess.run(["git", "-C", root, *a], capture_output=True, check=True).stdout.decode("utf-8", "replace")


log = [x.split(" ", 1) for x in git("log", "--first-parent", "--reverse", "--since=2026-11-20", "--format=%H %cI", "--", R).splitlines()]
born, gone, hist, prev = {}, {}, [], set()
for sha, when in log:
    try:
        topics = json.loads(git("show", f"{sha}:{R}/topics.json"))["topics"]
    except (ValueError, subprocess.CalledProcessError):
        continue
    sizes = {}
    for line in git("ls-tree", "-r", "-l", sha, R + "/").splitlines():
        head, path = line.split("\t", 1)
        sizes[path[len(R) + 1:]] = int(head.split()[3])
    now = set(topics)
    for t in now - prev:
        born.setdefault(t, when)
        gone.pop(t, None)
    for t in prev - now:
        gone[t] = when
    prev = now

    def size(t):
        return sum(sizes.get((r["claude"] if isinstance(r, dict) else r).split("#")[0], 0) for r in topics[t]["readings"])
    cards = {n: b for n, b in sizes.items() if "/" not in n}
    hist.append({"sha": sha[:8], "when": when, "topics": {t: size(t) for t in now}, "cards": cards})
json.dump({"born": born, "gone": gone, "history": hist}, open(out, "w", encoding="utf-8"))
print(len(log), "commits;", len(born), "topics seen;", len(gone), "gone")
