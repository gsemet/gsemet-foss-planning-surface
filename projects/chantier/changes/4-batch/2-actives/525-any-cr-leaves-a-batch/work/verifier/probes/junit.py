import sys, xml.etree.ElementTree as ET, collections
def load(p):
    out = {}
    for tc in ET.parse(p).getroot().iter("testcase"):
        key = (tc.get("classname", "").split(".")[-1], tc.get("name", ""))
        kids = [k.tag for k in tc]
        st = "failed" if "failure" in kids else "error" if "error" in kids else "skipped" if "skipped" in kids else "passed"
        msg = ""
        for k in tc:
            if k.tag in ("failure", "error"):
                msg = (k.get("message") or "")[:150].replace("\n", " ")
        out[key] = (st, msg)
    return out
head, base = load(sys.argv[1]), load(sys.argv[2])
files = collections.defaultdict(collections.Counter)
for (f, n), (st, _) in head.items():
    files[f]["head_" + st] += 1
for (f, n), (st, _) in base.items():
    files[f]["base_" + st] += 1
for f in sorted(files):
    print(f, dict(files[f]))
print()
if len(sys.argv) > 3:
    print("== new-file tests that PASS at base:")
    for (f, n), (st, m) in sorted(base.items()):
        if st == "passed" and f.startswith(("test_release_", "test_releases_")):
            print("  ", f, n)
