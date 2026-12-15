"""Run one cache experiment: a headless claude session that starts one timed subagent."""
import json, os, pathlib, subprocess, sys, uuid

HERE = pathlib.Path(__file__).resolve().parent
MODELS = {"haiku": "claude-haiku-5-5", "sonnet": "claude-sonnet-5-5", "opus": "claude-opus-5-5"}
PRE = "This is a timing experiment. First read pad1.txt then pad2.txt (both in your working directory) with the Read tool. Then do exactly these steps, one tool call per turn, no other tool, no commentary.\n"


def steps(arm, arg, tag):
    if arm == "gaps":
        return "".join(f"- Run `python wait.py {s}` in the foreground with timeout 600000.\n" for s in arg.split(","))
    if arm == "block":
        return f"- Run `python wait.py {arg}` in the foreground with timeout 600000.\n"
    if arm == "slice":
        secs, size = arg.split(",")
        return (f"- Run `python job.py {secs} {tag}` with run_in_background true and timeout 7200000.\n"
                f"- Then run `python waitfor.py {tag} {size}` in the foreground with timeout 600000; repeat that same call until it prints FINISHED. Never end before FINISHED.\n")
    raise SystemExit("unknown arm")


def main():
    name, arm, model, arg = sys.argv[1:5]
    extra = json.loads(sys.argv[5]) if len(sys.argv) > 5 else {}
    sid = str(uuid.uuid4())
    task = PRE + steps(arm, arg, name) + "- Reply with the single word done."
    (HERE / f"{name}.task").write_text(task, encoding="utf-8")
    agent = {"description": "timing bench", "prompt": "You run a timing experiment. Follow the steps exactly.",
             "tools": ["Bash", "Read"], "model": MODELS[model], **extra.get("agent", {})}
    agent["prompt"] += f" Run id {sid}."  # unique prefix: no cache shared between runs
    parent = ("Call the Agent tool once with subagent_type \"bench\", run_in_background false, and as prompt the whole "
              "content below, verbatim. When it returns, reply with the word ok.\n\n" + task)
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "AI_AGENT", "DISABLE_PROMPT", "ENABLE_PROMPT"))}
    env.update(extra.get("env", {}))
    cmd = ["claude", "-p", "--session-id", sid, "--model", MODELS["haiku"], "--setting-sources", "",
           "--strict-mcp-config", "--disable-slash-commands", "--output-format", "json", "--permission-mode", "dontAsk",
           "--agents", json.dumps({"bench": agent}), "--max-budget-usd", "3",
           "--allowedTools", "Agent", "Read", "Bash(python wait.py *)", "Bash(python job.py *)", "Bash(python waitfor.py *)",
           *[f"Bash(python {HERE.as_posix()}/{f} *)" for f in ("wait.py", "job.py", "waitfor.py")]]
    if "settings" in extra:
        cmd += ["--settings", json.dumps(extra["settings"])]
    r = subprocess.run(cmd, input=parent, cwd=HERE, env=env, capture_output=True, text=True, encoding="utf-8", timeout=3600)
    (HERE / f"{name}.json").write_text(json.dumps({"name": name, "arm": arm, "model": model, "arg": arg, "extra": extra,
                                                   "sid": sid, "rc": r.returncode, "out": r.stdout, "err": r.stderr[-2000:]}), encoding="utf-8")
    print(name, r.returncode, r.stdout[-300:])


main()
