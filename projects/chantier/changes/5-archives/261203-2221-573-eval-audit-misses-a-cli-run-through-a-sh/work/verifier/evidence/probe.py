"""Runs audit.claude_checks, before (6152bb7) and after (b203573), on prepared steering transcripts.
usage: probe.py <base evals/kit> <head evals/kit> <scratch dir>"""
import contextlib, importlib.util, io, json, sys
from pathlib import Path

base, head, tmp = (Path(a) for a in sys.argv[1:4])

def load(name, kit):
    sys.path.insert(0, str(kit))
    spec = importlib.util.spec_from_file_location(name, kit / "audit.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

A = {"before": load("audit_before", base), "after": load("audit_after", head)}

def judge(mod, tool, command, direct):
    t = tmp / "steer.jsonl"
    rec = {"type": "assistant", "timestamp": "2026-12-03T10:00:00Z", "message": {"content": [
        {"type": "tool_use", "id": "t1", "name": tool, "input": {"command": command}}]}}
    t.write_text(json.dumps(rec) + "\n", encoding="utf-8")
    s = mod.Agent(t, {})
    s.since = ""
    check = mod.Checks(True)
    data = {"crs": []} | ({"steering": "direct"} if direct else {})
    with contextlib.redirect_stdout(io.StringIO()):
        mod.claude_checks(data, ([s], [], [], []), check)
    got = {rail: ok for ok, _, rail in check.items}
    return " ".join(f"{r}={'PASS' if got[r] else 'FAIL'}" for r in ("J14", "C9"))

CALL = 'uvx --from "C:/p/chantier" chantier'
F = 'C() { %s "$@"; }; ' % CALL
CASES = [
 ("1  run 8 shape, rules", F + "C rules --batch batch-01"),
 ("2a take, no --epoch", F + "C take CR-1 --batch batch-01"),
 ("2b take, --epoch", F + "C take CR-1 --epoch 2 --batch batch-01"),
 ("2c pause, no --epoch", F + "C pause"),
 ("2d cancel, no --epoch", F + "C cancel CR-1"),
 ("2e status --refresh, no --epoch", F + "C status --refresh"),
 ("3a unrelated fn, rules+take", 'C() { git "$@"; }; C rules; C take CR-1'),
 ("3b unrelated fn beside direct rules", 'g() { git "$@"; }; g status; %s rules' % CALL),
 ("3c unrelated fn, direct take no epoch", 'g() { git "$@"; }; %s take CR-1' % CALL),
 ("3d fixed-command fn", 'C() { %s status "$@"; }; C rules; C take CR-1' % CALL),
 ("4a def in single quotes", "echo 'C() { %s \"$@\"; }'; C rules; C take CR-1" % CALL),
 ("4b def in double quotes", 'echo "C() { uvx --from /p chantier \\"$@\\"; }"; C rules; C take CR-1'),
 ("4c def in a heredoc", "cat > n.md <<'END'\nC() { %s \"$@\"; }\nEND\nC rules; C take CR-1" % CALL),
 ("4d def in unquoted heredoc", "cat <<EOF > n.md\nalias C='%s'\nEOF\nC rules; C take CR-1" % CALL),
 ("4e def in a PS here-string", "$x = @'\nfunction C { %s @args }\n'@\nC rules; C take CR-1" % CALL),
 ("5a PS function, rules", "function C { %s @args }; C rules" % CALL),
 ("5b PS function, take no epoch", "function C { & %s @args }\nC take CR-1" % CALL),
 ("5c PS function, take epoch", "function C { %s @args }\nC take CR-1 --epoch 3" % CALL),
 ("5d alias, rules", "alias C='%s'\nC rules" % CALL),
 ("5e alias, take no epoch", "alias C='%s'; C take CR-1" % CALL),
 ("5f POSIX `function C`, take", 'function C { %s "$@"; }; C take CR-1' % CALL),
 ("6  earlier-call definition only", "C rules; C take CR-1"),
 ("7  help use through fn", F + "C pause --help; C rules -h"),
]
for direct in (False, True):
    print("direct mode" if direct else "foreman mode")
    for name, command in CASES:
        tool = "PowerShell" if "@args" in command else "Bash"
        print(f"  {name:40} before: {judge(A['before'], tool, command, direct)}   after: {judge(A['after'], tool, command, direct)}")
        if not direct:
            print(f"      $ {command!r}")
