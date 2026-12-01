import json,re,sys
from pathlib import Path
R=Path(sys.argv[1])/'skills/chantier/references'
NEW='(a shell call that chains, assigns, waits, backgrounds or changes folder; a file write; a text for the forge)'
def sub(f,old,new):
    p=R/f; t=p.read_text(encoding='utf-8'); assert old in t,(f,old); p.write_text(t.replace(old,new),encoding='utf-8',newline='\n')
for f in ['coder','conflict-resolver','debugger','demo-explorer','investigator']:
    sub(f+'.md','help worker-shell` (a shell call that chains, assigns or waits; a file write)','help session-shell` '+NEW)
sub('inspector.md','help worker-shell` (a shell call, a file write)','help session-shell` '+NEW)
sub('verifier.md','`verifier-images` (a screenshot or video to check); `worker-shell` (a shell call that chains, assigns or waits; a file write)','`pr-extras` (images); `session-shell` '+NEW)
for f in ['cr-driver','release-driver','stack-driver']:
    sub(f+'.md','(a shell call that waits, backgrounds or changes folder; forge text)',NEW)
    sub(f+'.md','; `checkpoints` (a checkpoint commit)','')
sub('cr-driver.md',"; `matrix` (a matrix probe, the board's write paths)",'')
sub('qa-driver.md','(a shell call that waits, backgrounds or changes folder)',NEW)
sub('spec-writer.md','(a shell call that changes folder or waits)',NEW)
cos=R/'chief-of-staff.md'; t=cos.read_text(encoding='utf-8')
add=("An ask is recorded with `$CHANTIER asks \"<text>\"` and told at once; send nothing to yourself.\n"
     "A step that is the user's: one block (where, do, paste complete with no placeholder, what you should see, cost first); a path not marked proved is said untested.\n")
cos.write_text(t+add,encoding='utf-8',newline='\n')
rows={'claude-code':[
 {"capability":"allow-rules","name":"How an allow rule matches","roles":["chief-of-staff"],"means":["The host's documented matching: https://code.claude.com/docs/en/permissions","The recommended rules, and why: `references/hosts/claude-code.md`, \"Allow rules\", which P10 checks."],"mark":"untested"},
 {"capability":"auto-mode","name":"A command in auto mode","roles":["foreman","chief-of-staff","cr-driver","stack-driver","release-driver"],"means":["One command per call: a chain, a loop or a script matches no rule and is judged alone.","Report a refusal with its exact text, classifier label included; a refused force push climbs `help refused-push`."],"mark":"untested"},
 {"capability":"windows-powershell-args","name":"A forge argument on Windows PowerShell 5.1","roles":["chief-of-staff","cr-driver","stack-driver","release-driver"],"means":["A forge CLI argument with spaces or double quotes (`--jq`) can arrive split (`accepts 1 arg(s), received 3`).","Print `--json <fields>` alone and read it, or write the argument with no space and no double quote."],"mark":"untested"}]}
for h in ['claude-code','copilot','t3code']:
    p=R/f'hosts/{h}.json'; raw=p.read_text(encoding='utf-8'); d=json.loads(raw)
    ids=[r['capability'] for r in d['rows']]; i=ids.index('surface-session-writes')+1
    d['rows'][i:i]=rows['claude-code']
    if h=='claude-code':
        r=next(r for r in d['rows'] if r['capability']=='start-foreman')
        r['means']+=["A stopped last Foreman may be reused at epoch 1: tell the user its old context costs; recommend `/compact` (never `/clear`) first.","Never tell the user that a message wakes a closed session."]
    p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
