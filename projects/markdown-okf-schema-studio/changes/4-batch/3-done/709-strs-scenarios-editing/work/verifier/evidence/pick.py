import json, random
from pathlib import Path
here = Path(__file__).parent
def load(name):
    data = json.loads((here / name).read_text(encoding="utf-8-sig"))
    def walk(node):
        if isinstance(node, dict):
            if "scenario_markers" in node:
                return node["scenario_markers"]
            for value in node.values():
                found = walk(value)
                if found is not None:
                    return found
        return None
    return walk(data)
def key(m):
    return (m["id"][-3:], m["fragment"], m["file"])
base = {key(m) for m in load("trace-base.json") if "-EDIT-" in m["id"] and m["file"].replace("\\", "/").startswith("test/") and "/integration/" not in m["file"].replace("\\", "/") and "/visual/" not in m["file"].replace("\\", "/")}
head = {key(m): m for m in load("trace-head.json")}
listed = ("pageToHost", "insertion.test", "htmlToMarkdown", "blockReq.requirements", "paletteReq", "runtimeBlockEditor.test", "editActions.test", "inlineCodeAction", "slashMenu", "textEditing")
pool = sorted(k for k in base if k in head and not any(x in k[2] for x in listed))
random.seed(709)
for k in random.sample(pool, 20):
    print(f"{k[0]}:{k[1]} {head[k]['file']}:{head[k]['line']}")
print("pool", len(pool))
