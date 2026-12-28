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


for host, start in (("claude", None), ("copilot", None)):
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
    victim = next(i for i, w in enumerate(held(host)) if w != "newest-opus")
    click(f'.ed [data-rm="model"][data-index="{victim}"]')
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

b.close()
FILE.write_bytes(PROJECT_YAML.encode())
