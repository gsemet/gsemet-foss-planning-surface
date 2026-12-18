import json, re, sys, posixpath
from pathlib import Path
from jsonschema import Draft202012Validator
from okf_schema.okfreq.html_manifest import manifest_schema

S = Path(sys.argv[1])
def rd(p): return json.loads((S / p).read_text(encoding="utf-8"))
m = rd("out-head-chunks/manifest.json")
print("format_version", m["format_version"], "links", m["links"], "keys", list(m))
errs = list(Draft202012Validator(manifest_schema()).iter_errors(m))
print("schema errors:", len(errs))
f = m["figures"]
print(json.dumps(f, indent=1))
print("--- per scope")
for sc in m["scopes"]:
    g = sc["figures"]
    print(sc["id"], {k: g[k] for k in ("coverage_targets","implemented","tested","implemented_percent","fully_traceable","fully_traceable_percent","exemptions","known_issues")}, g["paths"], g["scenarios"], g["stakeholder_test_coverage"], g["retired"], g["lifecycles"])
print("--- requirements")
for rid, r in m["requirements"].items():
    print(rid, r)
# sum of known issues
print("sum known_issues of active reqs:", sum(len(r["known_issues"]) for r in m["requirements"].values() if r["active"]), "figures:", f["known_issues"])
for key in ("coverage_targets","implemented","tested","fully_traceable","known_issues","exemptions"):
    print(key, "sum scopes", sum(sc["figures"][key] for sc in m["scopes"]), "overall", f[key])
# home page body one decimal
home = (S/"out-head-chunks/index.html").read_text(encoding="utf-8")
print("home has 33.3%:", "33.3%" in home, "33.33%:", "33.33%" in home)
print([x for x in re.findall(r"\d+\.\d+%", home)])
