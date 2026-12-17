import sys,re,glob,yaml
root=sys.argv[1]
files=[]
for k in("strs","swrs"):
    for s in("workspace","embed","delivery"):
        files+=[f for f in glob.glob(f"{root}/requirements/tiers/{k}/{s}/*.md") if not f.endswith("index.md")]
print(len(files),"files")
bad=0
def fail(f,m):
    global bad;bad+=1;print("FAIL",f.split("/")[-1],m)
for f in sorted(files):
    t=open(f,encoding="utf8").read()
    m=re.match(r"---\n(.*?)\n---\n(.*)",t,re.S)
    fm=yaml.safe_load(m.group(1));body=m.group(2)
    if fm.get("lifecycle")=="retired" or fm.get("status") in("retired",): pass
    d=fm["description"] if "description" in fm else ""
    isstrs="/strs/" in f
    if not isstrs:
        if not re.search(r"Markdown OKF Studio SHALL|the page SHALL|the host SHALL",d): fail(f,"subject: "+d[:80])
        if re.search(r"the (Studio|extension|preview|session|package|site) SHALL",d): fail(f,"old subject")
        if re.search(r"createStudio|setText|\brefresh\b|\bdispose\b|preview[A-Z]\w+",fm["title"]+d): fail(f,"api name")
        if re.search(r"^### (Use case diagram|Rationale)",body,re.M): fail(f,"sections")
        for h in re.findall(r"^### Scenario.*",body,re.M):
            if not re.match(r"### Scenario S\d+ \((nominal|boundary|refusal|failure|[a-z ]+)\):",h): fail(f,h)
        vn=body.find("### Verification notes")
        for o in("### Known issues","### Related requirements"):
            p=body.find(o)
            if vn>=0 and p>=0 and p<vn: fail(f,"order "+o)
    else:
        u=fm["user_need"]
        if not re.match(r"A (writer|reader|reviewer|agent|host application developer|maintainer)\b.* needs .*so that",u,re.S): fail(f,"user_need: "+u[:60])
        if re.search(r"\b(I|me|my|we|our)\b",u): fail(f,"first person")
        pm=re.search(r"### Preserved stakeholder intent\s*\n(.*?)(\n### |\Z)",body,re.S)
        if pm and re.search(r"\b(I|me|my|we|our)\b",pm.group(1)): fail(f,"first person intent")
    h=re.search(r"^## (.*)$",body,re.M)
    if not h or h.group(1).strip()!=fm["title"].strip(): fail(f,"title!=heading")
    nb=re.search(r"### Normative behavior\s*\n(.*?)(\n### |\Z)",body,re.S)
    if nb and not isstrs and " ".join(nb.group(1).split())!=" ".join(d.split()): fail(f,"desc!=normative")
print("bad",bad)
