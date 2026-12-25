"""C20: `newest-opus` survives a reorder, an added choice, a removal and an "Everywhere" replace of
another entry, on each host. C18: Copilot's generic-agent words on the card and in the editor."""

import yaml

from lib import FILE, Board, read
from scratch import PROJECT_YAML

FILE.write_bytes(PROJECT_YAML.encode())
b = Board()
b.open(hash_="&transport=http")
held = lambda host, role="coder", key="model": yaml.safe_load(read())["hosts"][host]["roles"][role][key]


def click(selector):
    b.page.click(selector)
    b.settle()


for host, start in (("t3code", None), ("claude", None), ("copilot", None)):
    b.host(host)
    b.focus("coder")
    print(f"== {host}: coder rows", b.rows("model"))
    b.choose("model", 0, "newest-opus")
    n = len(b.rows("model"))
    b.choose("model", n, "newest-haiku")
    b.save()
    print(" set:", held(host))
    b.focus("coder") if b.card("coder").get_attribute("aria-expanded") != "true" else None
    n = len(b.rows("model"))
    click(f'.ed [data-up="model"][data-index="{n - 1}"]')
    b.save()
    print(" reorder:", held(host))
    b.choose("model", len(b.rows("model")), "newest-fable")
    b.save()
    print(" added choice:", held(host))
    click('.ed [data-rm="model"][data-index="1"]')
    b.save()
    print(" removal:", held(host))
    other = held(host)[-1]
    b.page.select_option("#cfg-from", other)
    b.settle()
    b.page.select_option("#cfg-to", "newest-sonnet")
    b.settle()
    click("[data-every-run]")
    b.save()
    print(f" replaced {other} by newest-sonnet:", held(host), "| newest-opus kept:", "newest-opus" in held(host))

print("== C18 Copilot")
FILE.write_bytes(PROJECT_YAML.encode())
b.open(hash_="&transport=http", host="copilot")
card = lambda role: " / ".join(b.card(role).inner_text().split("\n"))
for role in ("demo-driver", "coder", "debugger", "foreman", "inspector"):
    print(" card:", card(role))
view = b.view()
rows = {r["role"]: r for r in view["hosts"]["copilot"]["roles"]}
print(" generic per the board:", sorted(n for n, r in rows.items() if r["start"] == "generic"))
print(" cards saying it:", sorted(e for e in b.page.locator("[data-role-card]").evaluate_all(
    "els => els.filter(e => e.innerText.includes('Generic agent')).map(e => e.dataset.roleCard)")))
b.focus("demo-driver")
print(" before the choice:", "Generic agent" in b.text('.ed[data-editor="demo-driver"] '))
b.choose("model", 0, "newest-sonnet")
print(" newest-sonnet (= the shipped model):", card("demo-driver"), "| notes:", b.page.locator(".ed .note").all_inner_texts())
b.choose("model", 0, "newest-opus")
print(" newest-opus:", card("demo-driver"))
print(" editor notes before Save:", b.page.locator(".ed .note").all_inner_texts(), "| file unchanged:", read() == PROJECT_YAML)
b.cancel()
b.focus("demo-driver") if b.card("demo-driver").get_attribute("aria-expanded") != "true" else None
b.choose("model", 0, "claude-opus-5.6")
print(" exact opus:", card("demo-driver"))
b.cancel()
print("page errors:", b.errors)
b.close()
FILE.write_bytes(PROJECT_YAML.encode())
