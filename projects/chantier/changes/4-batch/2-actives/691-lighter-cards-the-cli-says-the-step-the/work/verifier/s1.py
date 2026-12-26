"""C1 (stack), C5 (stack rows), C6."""

import sys

from h import ch, record, transcript
from st import build, ready

sys.stdout.reconfigure(encoding="utf-8")
repo, ids, n = build("s")
for tokens in (400000, 400001):
    transcript("a-stack", tokens)
    print(f"--- stack agent at {tokens}")
    for args in (("next", "stack", "--lease", n), ("stack",), ("lease", "stack", "renew", "--lease", n)):
        ch(repo, *args)
    ch(repo, "next", "stack", "--lease", n, base=True)

print("--- C6: stack with no CR and next stack")
a = ch(repo, "stack", show=False)[1]
b = ch(repo, "next", "stack", "--lease", n, show=False)[1]
print("same lines:", a == b, "| next: lines:", [x for x in a + b if x.startswith("next:")])
base = ch(repo, "stack", base=True, show=False)[1]
print("head and base `stack` differ only after `maximum reached`:",
      [x.split("; maximum reached")[0] for x in a] == [x.split("; maximum reached")[0] for x in base])

transcript("a-stack", 1000)
print("--- C5: stack <crs>, on working CRs")
ch(repo, "stack", *ids, "--lease", n)
ready(repo, ids)
print("--- C5: stack <crs> without --lease given")
ch(repo, "stack", *ids)
print("--- C5: stack --out-of-draft, stack --draft")
ch(repo, "stack", "--out-of-draft", *ids, "--lease", n)
ch(repo, "stack", "--draft", *ids, "--lease", n)
print("--- refused writing forms print no next: line")
ch(repo, "stack", "--out-of-draft", ids[1], "--lease", n)
ch(repo, "stack", "--draft", "--lease", n)
ch(repo, "stack", *ids, "--lease", n + 7)
print("--- the chantier commands the lines name, as written")
ch(repo, "forge-stack", "show")
ch(repo, "help", "stack-gate", show=False)
for topic in ("stack-gate", "stack-restack", "release-end", "merge-under-grant"):
    code, out, _ = ch(repo, "help", topic, show=False)
    print("help", topic, "-> exit", code, "|", out[0][:80] if out else "")
