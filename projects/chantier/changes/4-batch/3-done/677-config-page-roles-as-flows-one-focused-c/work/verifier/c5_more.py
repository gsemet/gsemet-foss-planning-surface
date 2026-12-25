"""C5: an effort set from the page on each host, the card, then "Default" removing the key.
Usage: c5_more.py <url> set|default"""

import sys

from lib import Board, read

b = Board()
for host, effort in (("claude", "low"), ("t3code", "max")):
    b.open(hash_="&transport=http", host=host) if host == "claude" else b.host(host)
    b.focus("coder")
    want = effort if sys.argv[2] == "set" else "default"
    b.page.click(f'.ed [data-effort="{want}"]')
    b.settle()
    print(host, "clicked", want, "| card:", " / ".join(b.card("coder").inner_text().split("\n")),
          "| hint:", b.text(".ed .eff-box .hint"))
b.save()
print("dock:", b.dock())
print("---- chantier.yaml ----")
print(read())
print("page errors:", b.errors)
b.close()
