"""Build the Appendix A finance bundle (from the shipped okf-v0.3.md) in argv[1] and read it with a fixed clock."""
import re, sys, pathlib, datetime as dt
import okf_schema.validator as v
from okf_schema import api

root = pathlib.Path(sys.argv[1]); ref = pathlib.Path(sys.argv[2])
text = ref.read_text(encoding="utf8")
app = text[text.index("## Appendix A"):text.index("## Appendix B")]
blocks = re.findall(r"(?ms)^(`{3,4})\n(.*?)^\1\s*$", app)
want = {"index.md": "okf_version", "metrics/income-statement.md": "type: Metric",
        "computations/revenue.md": "title: Revenue for fiscal year",
        "computations/profit.md": "title: Gross profit for fiscal year"}
for fence, body in blocks:
    for rel, key in want.items():
        if body.startswith("---\n") and key in body.split("---\n")[1] and not (root / rel).exists():
            if rel == "index.md" and "okf_version" not in body:
                continue
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text(body, encoding="utf8", newline="\n"); break
for rel, c in {"references/skills/run-on-bq.md": "# Run on BigQuery\n", "references/skills/run-dbt.md": "# Run dbt\n",
               "references/attesters/sql-equality.py": "# attester\n", "references/attesters/dbt-binding.py": "# attester\n"}.items():
    (root / rel).parent.mkdir(parents=True, exist_ok=True); (root / rel).write_text(c, encoding="utf8")
print("files:", sorted(str(p.relative_to(root)).replace("\\", "/") for p in root.rglob("*") if p.is_file()))

def at(iso):
    t = dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    v._utcnow = lambda: t
    out = {}
    for c in ("metrics/income-statement", "computations/revenue", "computations/profit"):
        d = api.show_bundle(root, c)
        out[c.split("/")[1]] = (d.trust_tier if hasattr(d, "trust_tier") else getattr(d, "trust", None), "stale" if d.stale else "fresh")
    return out
for iso in ["2026-06-14T23:59:59Z", "2026-06-15T00:00:00Z", "2026-09-01T12:00:00Z", "2026-12-30T23:59:59Z", "2026-12-31T00:00:00Z"]:
    print(iso, at(iso))
