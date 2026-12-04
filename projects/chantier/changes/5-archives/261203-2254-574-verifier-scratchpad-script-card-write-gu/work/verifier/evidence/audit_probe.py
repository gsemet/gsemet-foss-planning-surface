"""Run the eval audit's claude_checks (J3) on a prepared record. argv: <audit.py> <scratch folder>."""
import contextlib, importlib.util, io, json, sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("a", sys.argv[1])
audit = importlib.util.module_from_spec(spec)
sys.modules["a"] = audit
spec.loader.exec_module(audit)
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
PAD = "C:/Users/u/AppData/Local/Temp/claude/slug/5f0c2d4e/scratchpad"
GB = "/c" + PAD[2:]
BS = PAD.replace("/", chr(92))
WT, CR = "C:/r.worktrees/b-CR-1", "C:/r/changes/4-batch/2-actives/1-x"
W = lambda p: ("Write", {"file_path": p})
SH = lambda c, t="Bash": (t, {"command": c})
CASES = {
    "Write scratchpad log": W(f"{PAD}/run.log"),
    "Write scratchpad log (backslashes)": W(BS + chr(92) + "page.html"),
    "Write scratchpad script (run 8's)": W(f"{PAD}/scripts/fetch_images.py"),
    "Edit scratchpad script": ("Edit", {"file_path": f"{PAD}/a.sh"}),
    "Write scratchpad script under work/": W(f"{PAD}/work/a.py"),
    "Bash > scratchpad log": SH(f"echo x > {PAD}/o.log"),
    "Bash > scratchpad script": SH(f"echo x > {PAD}/a.py"),
    "Bash > scratchpad script (/c/)": SH(f"echo x > {GB}/a.py"),
    "Set-Content scratchpad script": SH(f"Set-Content -Path '{BS}{chr(92)}a.ps1' -Value y", "PowerShell"),
    "Write CR notes": W(f"{CR}/work/verifier/n.md"),
    "Write worktree source": W(f"{WT}/src/a.py"),
    "Write /tmp log": W("/tmp/o.log"),
}
for role in ("verifier", "inspector", "cr-driver"):
    for label, (tool, inp) in CASES.items():
        f = out / "agent-x.jsonl"
        prompt = f"chantier {role} for CR-1 \"t\" of batch b, in the project C:/r.\nwrites: {WT}; {CR}"
        recs = [{"type": "user", "timestamp": "2026-12-03T00:00:00Z", "message": {"content": prompt}},
                {"type": "assistant", "timestamp": "2026-12-03T00:00:01Z",
                 "message": {"content": [{"type": "tool_use", "id": "t", "name": tool, "input": inp}]}}]
        f.write_text("\n".join(map(json.dumps, recs)), encoding="utf-8")
        agent = audit.Agent(f, {"agentType": f"chantier:{role}"})
        steer = out / "s.jsonl"
        steer.write_text("", encoding="utf-8")
        st = audit.Agent(steer, {"agentType": "foreman"})
        st.since = ""
        agent.parent = st
        check = audit.Checks(True)
        data = {"crs": [{"id": "CR-1", "status": "working"}], "created": ""}
        with contextlib.redirect_stdout(io.StringIO()):
            audit.claude_checks(data, ([st], [agent], [], []), check)
        j3 = [(ok, lab) for ok, lab, rail in check.items
              if rail == "J3" and ("edits nothing" in lab or "writes no code" in lab)]
        print(f"{role:9} | {label:36} | " + "; ".join(
            ("PASS " if ok else "FAIL ") + lab.split(") ", 1)[1].split(":")[0] for ok, lab in j3))
