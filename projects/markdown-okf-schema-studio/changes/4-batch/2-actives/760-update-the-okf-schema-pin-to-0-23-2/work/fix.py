import sys,re
p=sys.argv[1]
t=open(p,encoding='utf-8').read()
# unwrap prose paragraphs
out=[]
for block in t.split('\n\n'):
    if not re.match(r'\s*([#|\-*]|Grade|🤖)', block):
        block=' '.join(block.split('\n'))
    out.append(block)
t='\n\n'.join(out)
for a,b in [('only okf-schema and the minimum asked for it change, no other package moves.','the only changes are the okf-schema entry and the minimum version asked for it; no other package moves.'),
 ('`just requirements-update` changes no file\n','`just requirements-update` changes no file at b66873f32\n'),
 ('`just check` passes (17 of 17 steps); `uv lock --check` passes\n','`just check` passes (17 of 17 steps) and `uv lock --check` passes at b66873f32\n')]:
    assert a in t,a
    t=t.replace(a,b)
open(p,'w',encoding='utf-8',newline='\n').write(t)
