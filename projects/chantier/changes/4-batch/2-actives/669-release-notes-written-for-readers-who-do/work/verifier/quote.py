import sys,subprocess,json
def rd(p): return open(p,encoding="utf-8").read().replace("\r\n","\n")
ba=rd(sys.argv[1]); pub=rd(sys.argv[2]); sm=rd(sys.argv[3])
def sec(t,h,stop):
    i=t.index(h); j=t.find(stop,i+len(h)); return t[i:j if j>=0 else len(t)].strip()
p=sec(pub,"## \U0001F3AC","\n## ")
print("published item in before-after (docs folder):",p in ba)
r=subprocess.run(["gh","release","view","v0.19.0","-R","gsemet/chantier","--json","body,isDraft,publishedAt"],capture_output=True,text=True,encoding="utf-8")
j=json.loads(r.stdout); body=j["body"].replace("\r\n","\n")
print("release isDraft",j["isDraft"],"publishedAt",j["publishedAt"])
print("published item in before-after (GitHub release):",sec(body,"## \U0001F3AC","\n## ") in ba)
a=sec(ba,"### Get a guided demo","\n## ")
b=sec(sm,"### Get a guided demo","\n## ")
print("rewrite equals the sample item:",a==b)
