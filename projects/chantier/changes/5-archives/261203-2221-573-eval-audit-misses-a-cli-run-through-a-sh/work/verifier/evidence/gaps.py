"""The remaining statements of the description, on followed(). usage: gaps.py <head evals/kit>"""
import sys; sys.path.insert(0, sys.argv[1]); import audit as a
F = 'C() { uvx --from /c chantier "$@"; }; '
def show(label, cmd, call="take"):
    r = a.followed(cmd); rx = a.EPOCH_COMMANDS if call == "take" else a.RULES_COMMAND
    print(f"{label:46} {call}={bool(rx.search(r))!s:5} $ {cmd!r}")
show("help call does not count", F + "C take --help")
show("comment is not a command", F + "ls # ; C take X")
show("timeout <n> body followed", 'C() { timeout 60 uvx --from /c chantier "$@"; }; C take X')
show("eval body followed", 'C() { eval uvx --from /c chantier "$@"; }; C take X')
show("gap: single-quoted $( ) inside double quotes", F + "echo \"'$(C take X)'\"")
show("gap: -h in a substitution reads as help", F + "C take $(du -h f)")
show("gap: case pattern", F + "case x in x) C take X;; esac")
show("gap: nohup", 'C() { nohup uvx --from /c chantier "$@"; }; C take X')
show("gap: bash -c", "C() { bash -c 'uvx --from /c chantier \"$@\"' _ \"$@\"; }; C take X")
show("gap: timeout --signal", 'C() { timeout --signal KILL 5 uvx --from /c chantier "$@"; }; C take X')
show("gap: eval with escaped inner quotes", 'C() { eval "uvx --from \\"/c\\" chantier \\"$@\\""; }; C take X')
show("gap: no launcher", "chantier --project p rules", "rules")
c = F + "C take X; echo --epoch"
print("gap: --epoch asked anywhere in the command      owes and lacks:", bool(a.EPOCH_COMMANDS.search(a.followed(c))) and "--epoch" not in c, f"$ {c!r}")
