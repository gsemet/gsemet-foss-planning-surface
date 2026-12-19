"""Verifier evidence 2: searches the script cannot see, on the editing folders (run from the worktree root)."""
import re, glob
from collections import Counter
from ruamel.yaml import YAML

y = YAML(typ="safe")
files = sorted(glob.glob("requirements/tiers/strs/editing/*-EDIT-*.md") + glob.glob("requirements/tiers/swrs/editing/*-EDIT-*.md"))
print(len(files), "files")
bad = []


def b(k, f, d=""):
    bad.append((k, f.split("/")[-1], d))


for f in files:
    t = open(f, encoding="utf8").read()
    m = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
    fm, body = y.load(m.group(1)), m.group(2)
    kind = fm["type"]
    d = " ".join(str(fm["description"]).split())
    title = str(fm["title"])
    if not re.search(r"(Markdown OKF Studio|the page|the host) SHALL", d):
        b("subject", f, d[:80])
    if re.search(r"the (Studio|extension|preview) SHALL", d, re.I):
        b("badsubject", f)
    if re.search(r"markdownOkfSchemaStudio\.|preview[A-Z]", title + " " + d):
        b("keyname", f)
    if "`" in title + d:
        b("backtick", f)
    h2 = re.search(r"^## (.+)$", body, re.M)
    if not h2 or h2.group(1).strip() != title.strip():
        b("title!=heading", f, str(h2 and h2.group(1)))
    n = re.search(r"### Normative behavior\n\n(.*?)\n\n###", body, re.S)
    if not n or " ".join(n.group(1).split()) != d:
        b("desc!=normative", f)
    heads = re.findall(r"^### (.+)$", body, re.M)
    if kind == "StRS":
        un = " ".join(str(fm.get("user_need", "")).split())
        if not re.match(r"A [a-z ]+ needs ", un) or "so that" not in un:
            b("user_need form", f, un[:70])
        if re.search(r"\b(I|me|my|we|our|My|Our|We)\b", un):
            b("first person need", f, un[:70])
        p = re.search(r"### Preserved stakeholder intent\n\n(.*?)\n\n###", body, re.S)
        if p and re.search(r"\b(I|me|my|we|our)\b", p.group(1)):
            b("first person intent", f, p.group(1)[:70])
        order = ["Normative behavior", "Preserved stakeholder intent", "Rationale and constraints", "Use case diagram", "Main paths"]
        idx = [order.index(h) for h in heads if h in order]
        if idx != sorted(idx):
            b("strs order", f, str(heads))
    else:
        for h in heads:
            if h in ("Use case diagram", "Rationale"):
                b("swrs forbidden " + h, f)
        for s in re.findall(r"^### Scenario S\d+(.*)$", body, re.M):
            if not re.match(r" \((nominal|boundary|refusal|failure)\): [A-Z0-9\"'\[(`]", s):
                b("scenario heading", f, s)
        ids = re.findall(r"^### Scenario (S\d+)", body, re.M)
        fid = [s["id"] for s in fm.get("scenarios") or []]
        if ids != fid:
            b("scenarios list mismatch", f, f"{ids} vs {fid}")
        if "Verification notes" not in heads:
            b("no verif notes", f)
        else:
            vn = heads.index("Verification notes")
            for h in ("Known issues", "Related requirements"):
                if h in heads and heads.index(h) < vn:
                    b("order " + h, f)
            vt = re.search(r"### Verification notes\n(.*?)(\n### |\n<!-- okf:links|\Z)", body, re.S).group(1)
            if "<!--" in vt or len(vt.strip()) < 20:
                b("verif template/empty", f, vt[:60])
print(Counter(k for k, _, _ in bad))
for x in bad[:60]:
    print(x)
