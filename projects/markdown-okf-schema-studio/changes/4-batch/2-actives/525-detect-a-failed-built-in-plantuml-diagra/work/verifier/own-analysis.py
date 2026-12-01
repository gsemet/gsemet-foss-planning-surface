# Verifier's own analysis of out/cr525/results (independent of the probe's candidate code).
import gzip, json, re, sys, collections
res = sys.argv[1]
R = json.load(open(f"{res}/results.json", encoding="utf8"))
P = {}
for line in gzip.open(f"{res}/pictures.jsonl.gz", "rt", encoding="utf8"):
    o = json.loads(line); P[o["key"]] = o["svg"]
cases = {c["id"]: c for c in R["cases"]}
# 1. counts and truth per group
cnt = collections.Counter()
bad = []
for k, r in R["renders"].items():
    cid, mode = k.rsplit("@", 1)
    c = cases[cid]
    cnt[(c["group"], mode, r["truth"].split(" ")[0] + " " + (r["truth"].split(" ")[2] if r["truth"].startswith("error") else ""))] += 1
    if c["group"] == "fail" and not r["truth"].startswith("error picture"): bad.append(k)
    if c["group"] == "drawn" and r["truth"].startswith("error picture"): bad.append(k)
print("renders", len(R["renders"]), "cases", len(cases))
for k, v in sorted(cnt.items()): print(k, v)
print("fail renders not an error picture / drawn renders that are one:", bad[:20], len(bad))
# 2. mark sets (own definition): every tag with attrs (name=value), tag+attrnames, parent>child, PI target, tag count; text and PI content excluded
def marks(svg):
    m = set()
    svg2 = re.sub(r"<\?plantuml-src.*?\?>", "<?plantuml-src?>", svg, flags=re.S)
    m.add("pi:" + ",".join(re.findall(r"<\?(\S+?)[ ?]", svg2)))
    stack = []
    counts = collections.Counter()
    for t in re.finditer(r"<(/?)([a-zA-Z][\w:-]*)([^<>]*?)(/?)>", svg2):
        close, tag, attrs, selfc = t.groups()
        if close:
            stack.pop() if stack else None; continue
        names = tuple(sorted(re.findall(r'([\w:-]+)=', attrs)))
        parent = stack[-1] if stack else "^"
        m.add(f"el:{tag}"); m.add(f"pair:{parent}>{tag}"); m.add(f"names:{tag}:{','.join(names)}")
        for a, v in re.findall(r'([\w:-]+)="([^"]*)"', attrs):
            m.add(f"attr:{a}"); m.add(f"val:{tag}@{a}={v}"); m.add(f"anyval:{a}={v}")
        counts[tag] += 1
        m.add(f"depth:{len(stack)}:{tag}")
        if not selfc: stack.append(tag)
    for t, n in counts.items(): m.add(f"count:{t}={n}")
    m.add("seq:" + " ".join(re.findall(r"<([a-zA-Z][\w:-]*)", svg2)))
    return m
M = {k: marks(s) for k, s in P.items()}
kinds = collections.defaultdict(list)
for k in M:
    cid = k.rsplit("@", 1)[0]
    c = cases[cid]
    if c["group"] == "fail":
        kinds[R["renders"][k]["truth"].split(" ")[2]].append(k)
drawn_nontwin = [k for k in M if cases[k.rsplit("@",1)[0]]["group"] == "drawn"]
twins = [k for k in M if k.startswith("twin_")]
print("groups in cases:", collections.Counter(c["group"] for c in cases.values()))
for kind, ks in sorted(kinds.items()):
    shared = set.intersection(*(M[k] for k in ks))
    holders = [k for k in drawn_nontwin if shared <= M[k]]
    print(f"kind {kind}: failures {len(ks)} renders; marks every failure shares: {len(shared)}; drawings (C-drawn) carrying all of them: {len(holders)} e.g. {holders[:3]}")
    # per single mark: any mark in shared that no drawing carries?
    single = [m for m in shared if not any(m in M[k] for k in drawn_nontwin)]
    print(f"   single marks shared by all failures of the kind and carried by no C-drawn render: {len(single)}  {sorted(single)[:12]}")
    tw = [k for k in twins if shared <= M[k]]
    print(f"   twins (drawn sources imitating) carrying all of them: {tw}")
# 3. twins vs base: equal outside PI content and <text> text
def strip(svg):
    s = re.sub(r"<\?plantuml-src.*?\?>", "<?plantuml-src?>", svg, flags=re.S)
    return re.sub(r"(<text\b[^>]*>).*?(</text>)", r"\1\2", s, flags=re.S)
def strip_text_keep(svg):
    return re.sub(r"<\?plantuml-src.*?\?>", "<?plantuml-src?>", svg, flags=re.S)
for kind in ["banner", "unsupported", "json", "yaml", "ebnf"]:
    for mode in ["light", "dark"]:
        b, t = P[f"base_{kind}@{mode}"], P[f"twin_{kind}@{mode}"]
        print(f"twin {kind} {mode}: states base={R['renders'][f'base_{kind}@{mode}']['truth']!r} twin={R['renders'][f'twin_{kind}@{mode}']['truth']!r}; "
              f"equal outside PI and <text> text: {strip(b)==strip(t)}; equal outside PI only: {strip_text_keep(b)==strip_text_keep(t)}; identical: {b==t}")
