"""C4 and C5 by the page: every change judged by a dry run (file unchanged), Save writes the list
and keeps comments, Cancel writes nothing; effort saved, on the card, refused where it must be."""

import json

from lib import FILE, Board, read
from scratch import PROJECT_YAML

FILE.write_bytes(PROJECT_YAML.encode())
b = Board()
puts = []
b.page.on(
    "request",
    lambda r: r.url.endswith("/config.put") and puts.append(json.loads(r.post_data)),
)
b.open(hash_="&transport=http", host="t3code")
b.focus("coder")
ORIGINAL = read()


def step(label):
    print(f"-- {label}")
    print("   model rows:", b.rows("model"))
    print("   escalation rows:", b.rows("escalation"))
    print("   card:", " / ".join(b.card("coder").inner_text().split("\n")))
    last = puts[-1] if puts else None
    if last:
        print("   last put dry_run:", last["dry_run"], [(c["key"], c["value"]) for c in last["changes"]])
    print("   file unchanged:", read() == ORIGINAL, "| puts that wrote:", sum(1 for p in puts if not p["dry_run"]))
    print("   dock:", b.dock())


def acts(label):
    step(label)


step("page opened")
b.choose("model", 0, "newest-opus")
step("first choice changed to newest-opus")
b.choose("model", 3, "newest-fable")
step("a choice added (newest-fable)")
b.page.click('.ed [data-up="model"][data-index="3"]')
b.settle()
step("fourth moved up")
b.page.click('.ed [data-rm="model"][data-index="1"]')
b.settle()
step("second removed")
b.choose("escalation", 0, "newest-fable")
step("escalation first choice changed")
b.cancel()
step("Cancel")

print("== again, then Save")
b.focus("coder")
b.choose("model", 0, "newest-opus")
b.choose("model", 3, "newest-fable")
b.page.click('.ed [data-up="model"][data-index="3"]')
b.settle()
b.page.click('.ed [data-rm="model"][data-index="1"]')
b.settle()
b.choose("escalation", 0, "newest-fable")
step("before Save")
b.save()
print("-- after Save\n   dock:", b.dock())
print("   puts that wrote:", [[(c["role"], c["key"], c["value"]) for c in p["changes"]] for p in puts if not p["dry_run"]])
print("---- chantier.yaml ----")
print(read())
print("-----------------------")

print("== C5 effort")
saved = read()
b.focus("coder")
pressed = lambda: b.page.locator('.ed [data-effort][aria-pressed="true"]').all_inner_texts()
print("buttons:", b.page.locator(".ed [data-effort]").all_inner_texts(), "| pressed:", pressed())
print("hint:", b.text(".ed .eff-box .hint"))
b.page.click('.ed [data-effort="xhigh"]')
b.settle()
print("after X-high (dry run): pressed", pressed(), "| card:", " / ".join(b.card("coder").inner_text().split("\n")))
print("   file unchanged:", read() == saved, "| last put dry_run:", puts[-1]["dry_run"], "| dock:", b.dock())
b.save()
print("after Save: dock:", b.dock())
print("---- chantier.yaml ----")
print(read())
print("-----------------------")

print("== refusals by config.put")
now = read()
sha = b.view()["sha256"]
for label, change in (
    ("unknown effort t3code", {"host": "t3code", "role": "coder", "key": "effort", "value": "ultra"}),
    ("effort on copilot", {"host": "copilot", "role": "coder", "key": "effort", "value": "high"}),
):
    for dry in (True, False):
        status, body = b.put([change], sha, dry)
        print(label, "dry" if dry else "save", status, json.dumps(body.get("data", body))[:260])
print("   file unchanged by the refusals:", read() == now)

b.host("copilot")
found = {}
for role in b.page.locator("[data-role-card]").evaluate_all("els => els.map(e => e.dataset.roleCard)"):
    b.focus(role)
    found[role] = b.page.locator(".ed [data-effort]").count()
print("copilot effort controls per role:", sum(found.values()), "over", len(found), "roles")
print("page errors:", b.errors)
b.close()
