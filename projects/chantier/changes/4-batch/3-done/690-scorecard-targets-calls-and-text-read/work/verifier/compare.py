"""Reads the two workspaces with a given eval kit (head, or the base export) and compares the figures.

    python compare.py <kit dir> <saved run13.json> <workspace>...

Writes nothing. Prints, per workspace: the keys the kit adds to the saved file, the figures that
differ from it (first workspace only), each agent's brief, help and card characters, and the targets.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import cost_scorecard as cs  # noqa: E402


def walk(saved, now, path, added, differs):
    if isinstance(saved, dict) and isinstance(now, dict):
        added += [f"{path}.{k}" for k in now if k not in saved]
        differs += [f"{path}.{k}: gone" for k in saved if k not in now]
        for k in saved:
            if k in now:
                walk(saved[k], now[k], f"{path}.{k}", added, differs)
    elif isinstance(saved, list) and isinstance(now, list) and len(saved) == len(now):
        for i, (a, b) in enumerate(zip(saved, now)):
            walk(a, b, f"{path}[{i}]", added, differs)
    elif saved != now:
        differs.append(f"{path}: saved {saved!r} | now {now!r}")


saved = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
for n, name in enumerate(sys.argv[3:]):
    ws = Path(name).resolve()
    run, data, events, loaded, lost = cs.read_workspace(ws, Path.home() / ".claude" / "projects")
    results = cs.collect(run, data, events, loaded, lost)
    print(f"== {ws.name} (record: {data.get('record')}, loader failures: {len(lost)})")
    if n == 0:
        added, differs = [], []
        walk(saved["figures"], results["figures"], "figures", added, differs)
        print(f"keys added to the saved figures ({len(added)}):")
        for line in sorted({a.rsplit('.', 1)[-1] for a in added}):
            print(f"  {line}: {sum(a.rsplit('.', 1)[-1] == line for a in added)}")
        print(f"figures differing from the saved file ({len(differs)}):")
        for line in differs:
            print("  " + line)
        print(f"schema: {results['schema']}")
    if hasattr(cs, "text_read"):
        steering, agents = loaded[0], loaded[1]
        read = [cs.read_agent(a, a.role or a.type) for a in steering]
        read += [cs.read_agent(a, a.role or "other") for a in agents]
        print("role | cr | brief | help | card | text_read (highest agent per steering and Driver role)")
        for role in ("foreman", "cr-driver", "stack-driver"):
            group = [a for a in read if a["role"] == role]
            if not group:
                continue
            for a in group:
                c = a["chars"]
                assert cs.text_read(a) == c["brief"] + c["help"] + c["card"]
                print(f"{role} | {a['cr']} | {c['brief']} | {c['help']} | {c['card']} | {cs.text_read(a)}")
            print(f"  highest: briefs+help+cards {max(map(cs.text_read, group))}, "
                  f"briefs+help {max(a['chars']['brief'] + a['chars']['help'] for a in group)}, "
                  f"scope figure {results['figures']['roles'][role]['text_read_highest']}")
        for line in cs.target_lines(results, []):
            if "(targets)" in line or "driver-calls" in line or "driver-commands" in line:
                print(line)
