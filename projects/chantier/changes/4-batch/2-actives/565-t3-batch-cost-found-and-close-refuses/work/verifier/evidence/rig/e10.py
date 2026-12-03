"""Blast radius "a plain revert restores": the base code reads a planning folder the head closed
with --unpriced (one new record key, one new page key)."""
from w import BASE, World

w = World("head", "j-revert")
w.open("Held", steer=None)
w.env["CHANTIER_BATCH"] = w.record()["id"]
w.drop_all()
code, out, err = w("close", "--unpriced", "--yes")
print(f"[head] close --unpriced --yes -> exit {code}; closed_unpriced in record: {'closed_unpriced' in w.archived()[0]}")
skill = BASE / "skills" / "chantier"
w.env |= {"CHANTIER_SKILL_DIR": str(skill), "CHANTIER_PLUGIN_ROOT": str(BASE),
          "PYTHONPATH": str(skill / "scripts" / "cli" / "src")}
w.env.pop("CHANTIER_BATCH")
for args in (("status",), ("validate",), ("cost", "--batch", "batch-01"),
             ("open", "--default-branch", "main", "--mode", "parallel")):
    code, out, err = w(*args, CLAUDE_CODE_SESSION_ID="uuid-chief")
    text = (err or out).splitlines()
    print(f"[base after revert] {' '.join(args)} -> exit {code}: {w.clean(text[0])[:170] if text else ''}"
          + ("  TRACEBACK" if "Traceback" in err else ""))
