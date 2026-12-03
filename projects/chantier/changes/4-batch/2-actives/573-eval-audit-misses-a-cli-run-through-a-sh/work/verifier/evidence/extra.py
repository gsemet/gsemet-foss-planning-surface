"""The pull request's other claims, and wider use shapes, on followed(). usage: extra.py <head evals/kit> <transcripts root>"""
import sys, time, json
from pathlib import Path
kit, root = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(kit)); import audit as a
C = 'uvx --from /c chantier'
F = 'C() { %s "$@"; }; ' % C
def show(label, cmd):
    r = a.followed(cmd)
    print(f"{label:34} rules={bool(a.RULES_COMMAND.search(r))!s:5} take={bool(a.EPOCH_COMMANDS.search(r))!s:5} $ {cmd!r}")
print("-- uses where a command starts")
for l, u in [("&&", "true && C take X"), ("||", "false || C take X"), ("pipe", "echo | C take X"), ("subshell", "(C take X)"),
             ("group", "{ C take X; }"), ("$( )", "x=$(C take X)"), ("quoted $( )", 'echo "$(C take X)"'),
             ("for do", "for i in 1; do C take X; done"), ("else", "if x; then :; else C take X; fi"),
             ("newline", "ls\nC take X"), ("background &", "ls & C take X"), ("redirect", "C take X 2>&1 | head -3")]:
    show(l, F + u)
print("-- bodies")
show("global option before args", 'C() { %s --project "/s/p" "$@"; }; C take X' % C)
show("variable as the call", 'K="%s"; C() { $K "$@"; }; C take X' % C)
show("body pipes its output", 'C() { %s "$@" 2>&1 | tail -5; }; C take X' % C)
show("multi-line body", 'C() {\n  %s "$@"\n}\nC take X' % C)
show("fixed command (not followed)", 'C() { %s status "$@"; }; C take X' % C)
show("no args passed on", 'C() { %s; }; C take X' % C)
show("latest def wins (cli last)", 'C() { git "$@"; }; %sC take X' % F)
show("use before the def", 'C take X; ' + F)
show("name only as an argument", F + "echo C take X; which C")
show("longer name", F + "C2 take X; C-x take X")
print("-- known gaps as the description states them (expected take=False)")
show("elif", F + "if x; then :; elif C take X; then :; fi")
show("while", F + "while C take X; do :; done")
show("backticks", F + "x=`C take X`")
show("env", 'C() { env %s "$@"; }; C take X' % C)
print("-- robustness: followed() on every shell command of the local transcripts")
n = bad = changed = 0; worst = 0.0
for p in root.glob("*chantier*/**/*.jsonl"):
    for line in p.open(encoding="utf-8", errors="replace"):
        if '"tool_use"' not in line: continue
        try: content = json.loads(line)["message"]["content"]
        except Exception: continue
        for x in content if isinstance(content, list) else []:
            if isinstance(x, dict) and x.get("type") == "tool_use" and x.get("name") in ("Bash", "PowerShell"):
                c = x.get("input", {}).get("command", ""); n += 1
                s = time.perf_counter()
                try: o = a.followed(c); changed += o != c; bad += not o.startswith(c)
                except Exception: bad += 1
                worst = max(worst, time.perf_counter() - s)
print(f"commands: {n} | exceptions or rewritten input: {bad} | with lines added: {changed} | slowest: {worst:.2f}s")
