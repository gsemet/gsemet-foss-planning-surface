"""C6: "Everywhere, replace" on T3 Code, by the page. The expected lists are computed here from the
view before; the written file is compared with them."""

import yaml

from lib import FILE, SURFACE, Board, read
from scratch import PROJECT_YAML

REPO = FILE.parent / ".repo" / "chantier.yaml"
held_repo = REPO.read_text(encoding="utf-8")
FILE.write_bytes(PROJECT_YAML.encode())
# a list of T3 Code the repository's file overrides: it must be written too, and said overridden
REPO.write_text(
    held_repo + "  t3code:\n    roles:\n      debugger:\n        model: [claude-sonnet-5-6]\n",
    encoding="utf-8",
)

b = Board()
b.open(hash_="&transport=http", host="t3code")


def lists(view, host):
    out = {}
    for row in view["hosts"][host]["roles"]:
        for key in ("model", "escalation"):
            layers = row[key].get("layers") or {}
            value = next(
                (layers[l] for l in ("surface project", "surface", "defaults") if layers.get(l) not in (None, "reset")),
                None,
            )
            if value is not None:
                out[(row["role"], key)] = [value] if isinstance(value, str) else list(value)
    return out


def effective(view):
    return {
        (h, r["role"]): ([m.get("alias") or m["id"] for m in r["model"]["list"]], (r.get("effort") or {}).get("effective"))
        for h, host in view["hosts"].items()
        for r in host["roles"]
    }


NEWEST = "claude-opus-5-6"  # what newest-opus reads as on T3 Code (the menu's "now 5.6")


def replace(before, source, target):
    out = {}
    for key, words in before.items():
        ids = [NEWEST if w == "newest-opus" else w for w in words]
        hit = [w == source for w in words]
        if not any(hit):
            continue
        seen, new = set(), []
        for w, h in zip(words, hit):
            w = target if h else w
            i = NEWEST if w == "newest-opus" else w
            if i not in seen:
                new.append(w)
            seen.add(i)
        out[key] = new
    return out


def options(name):
    return b.page.locator(f"#cfg-{name} option").evaluate_all("o => o.map(e => e.value)")


def run(source, target):
    view = b.view()
    before = lists(view, "t3code")
    eff_before = effective(view)
    doc_before = yaml.safe_load(read()) or {}
    print(f"== replace {source} -> {target}")
    print("from options:", options("from"))
    b.page.select_option("#cfg-from", source)
    b.settle()
    b.page.select_option("#cfg-to", target)
    b.settle()
    puts = []
    seen = lambda r: r.url.endswith("/config.put") and puts.append(r.post_data_json)
    b.page.on("request", seen)
    b.page.click("[data-every-run]")
    b.settle(2500)
    print("requests on Replace:", [p["dry_run"] for p in puts], "| file unchanged:", (yaml.safe_load(read()) or {}) == doc_before)
    print("dock:", b.dock())
    b.save()
    print("requests in all (dry_run):", [p["dry_run"] for p in puts])
    b.page.remove_listener("request", seen)
    doc = yaml.safe_load(read())
    expected = replace(before, source, target)
    written = {
        (role, key): value
        for role, keys in doc["hosts"]["t3code"]["roles"].items()
        for key, value in keys.items()
        if key in ("model", "escalation")
    }
    held = {
        (role, key): value
        for role, keys in ((doc_before.get("hosts") or {}).get("t3code", {}).get("roles") or {}).items()
        for key, value in keys.items()
    }
    want = held | expected
    print("lists expected to change:", len(expected), "of", len(before), "| written file matches:", written == want)
    for k in sorted(set(written) | set(want)):
        if written.get(k) != want.get(k):
            print("  differs", k, "written", written.get(k), "expected", want.get(k))
    print("effort keys in the file:", sum("effort" in keys for keys in doc["hosts"]["t3code"]["roles"].values()))
    print("other hosts in the file unchanged:", {h: v for h, v in doc["hosts"].items() if h != "t3code"} == {h: v for h, v in (doc_before.get("hosts") or {}).items() if h != "t3code"},
          "| other keys:", sorted(doc))
    after = effective(b.view())
    print("effective effort changed:", [k for k in after if after[k][1] != eff_before[k][1]])
    print("other hosts' effective lists changed:", [k for k in after if k[0] != "t3code" and after[k] != eff_before[k]])
    twice = [k for k, v in lists(b.view(), "t3code").items()
             if len({NEWEST if w == "newest-opus" else w for w in v}) != len(v)]
    print("lists naming a model twice:", twice)


run("claude-sonnet-5-6", "newest-opus")
b.focus("debugger")
print("debugger editor:", " | ".join(b.text('.ed[data-editor="debugger"]').split("\n"))[:420])
b.focus("spec-critic")
print("spec-critic rows before the next:", b.rows("model"))
run("claude-opus-5-6", "newest-opus")
print("spec-critic rows:", b.rows("model"))
run("gpt-6.2-astra", "newest-opus")
print("spec-critic rows:", b.rows("model"))
print("spec-critic in the file:", yaml.safe_load(read())["hosts"]["t3code"]["roles"]["spec-critic"])
print("page errors:", b.errors)
b.close()
REPO.write_text(held_repo, encoding="utf-8")
