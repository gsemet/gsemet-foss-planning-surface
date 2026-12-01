import json,sys
from pathlib import Path
R=Path(sys.argv[1])/'skills/chantier/references'
pages='host-allow-extra host-allow-not-add host-allow-rules host-allow-rules-copilot host-auto-mode host-auto-mode-steering host-auto-mode-trials host-configuration host-configuration-copilot host-for-you host-for-you-sessions host-foreman-worktree host-reuse-foreman host-sessions-more host-surfaces host-write-guard host-write-guard-shell merge-stack-gitlab stack-run release-thread direct-mode-p1 direct-mode-p3 direct-mode-epoch-p2 verifier-images worker-shell checkpoints cr-proof matrix pr-gitlab'.split()
removed='worker-shell verifier-images checkpoints cr-proof matrix pr-gitlab merge-stack-gitlab host-configuration host-allow-rules host-allow-extra host-allow-not-add host-auto-mode host-auto-mode-steering host-auto-mode-trials host-write-guard host-write-guard-shell host-sessions-more host-surfaces host-foreman-worktree host-reuse-foreman host-for-you host-for-you-sessions'.split()
assert len(pages)==29 and len(removed)==22
p=R/'topics.json'; d=json.loads(p.read_text(encoding='utf-8')); T=d['topics']
for n in removed: del T[n]
dead={f'topics/{x}.md' for x in pages}
for n,t in T.items():
    new=[]
    for r in t['readings']:
        if isinstance(r,dict):
            if any(v in dead for v in r.values()): print('HOSTMAP-DEAD',n,r)
            new.append(r)
        elif r not in dead: new.append(r)
        else: print('reading removed',n,r)
    t['readings']=new
    if not new: print('EMPTY',n)
T['session-shell']['roles']+= 'coder conflict-resolver debugger investigator verifier demo-explorer inspector'.split()
T['pr-extras']['roles'].append('verifier')
p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
for x in pages: (R/f'topics/{x}.md').unlink()
