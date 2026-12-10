import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert a in s, a
    s=s.replace(a,b,1)
rep("exact, except where a link's `(…)` part","exact, except words under a heading inside the item, or where a link's `(…)` part")
rep("[the review comments page](docs/user/review-comments.md)","[the review comments page](https://github.com/gsemet/markdown-okf-schema-studio/blob/41ddfae0dc986cf48c5d1f23e6fc240e43bab63c/docs/user/review-comments.md)")
rep("## Autonomous decisions",'- "Copy as Markdown" of words under a heading that opens a tight list item (`- ## Title`, then words) copies the heading line instead of the words; the previous release does the same.\n\n## Autonomous decisions')
base="https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/57b0b66f7dc23994816f28e6a1282d55a610bc03/"
rows=[("Second item of a tight list","tight-two-line-item"),("Cell of a quoted table","quoted-table"),("Word of a footnote definition","footnote-words"),("Paragraph before `$$` math","paragraph-before-math"),("Indented heading","indented-heading"),("Image closing a note, under an HTML comment (no more extra space)","img-note-under-html-comment")]
t="| Selection | Before | After |\n| --- | --- | --- |\n"+"".join(f"| {n} | ![before]({base}before-{f}.png) | ![after]({base}after-{f}.png) |\n" for n,f in rows)
rep("Screenshots to come.\n",t)
rep("- [ ] Local gates: `just check` passed at `fa2f8c4`; `just preflight` to run before ready","- [x] Local gates: `just check` passed at `fa2f8c4`; `just preflight` passed at `41ddfae` (on Windows: static and security stages)")
open(p,'w',encoding='utf-8',newline='\n').write(s)
