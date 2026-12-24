import re,sys
t=open(sys.argv[1],encoding="utf-8").read()
t=re.sub(r"<!--.*?-->","",t,flags=re.S)
lines=[l for l in t.splitlines() if not l.startswith("[Install]") and not l.startswith("<img")]
vis=re.sub(r"<[^>]+>","","\n".join(lines))
print("visible words",len([w for w in vis.split() if re.search(r"\w",w)]))
for b in re.split(r"^### ",t,flags=re.M)[1:]:
    body=b.split("\n",1)[1].split("<img")[0].split("\n## ")[0].strip()
    s=re.split(r"(?<=[.!?])\s+",body)
    print(b.split("\n")[0],"| sentences",len(s),"| words",len(body.split()))
