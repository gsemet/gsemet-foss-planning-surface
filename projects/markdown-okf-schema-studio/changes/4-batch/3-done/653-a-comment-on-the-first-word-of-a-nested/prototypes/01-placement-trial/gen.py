import json,sys
S='<!-- COMMENT:t_x:start -->';E='<!-- COMMENT:t_x:end -->'
P={'plain':('',''),'after-paragraph':('Intro.\n\n',''),'in-list':('- item\n\n','  '),'in-quote':('','> '),'in-note':(':::{note}\n','',)}
W={'word':('Inner','Inner{E} word'),'bold':('**Inner** word','**Inner{E}** word'),'code':('`Inner` word','`Inner`{E} word'),'link':('[Inner](x.md) word','[Inner{E}](x.md) word'),'escaped-pipe':(r'Inner \| word',r'Inner{E} \| word')}
docs=[]
for ctx in P:
  pre=P[ctx][0];ind=P[ctx][1];end=':::\n' if ctx=='in-note' else ''
  for delim in ['--- | ---',':-- | --:','---|---']:
   for wn,(w,m) in W.items():
    w0=w if wn!='word' else 'Inner word'; m=m.replace('{E}',E)
    for row in (0,1,2):
     rows=[['A','B'],['c','d'],['e','f']]
     def build(fn,which=row):
        ls=[fn(i,r) for i,r in enumerate(rows)]
        ls=[l for x in ls for l in x]
        return pre+''.join(ind+l+'\n' for l in ls)+end
     def base(i,r):
        l=(w0 if i==row else r[0])+' | '+r[1]
        return [l]+([delim] if i==0 else [])
     def opt(o):
        def f(i,r):
          first=m if i==row else r[0]; tail=r[1]; out=[]
          if i==row:
            if o=='inline': l=S+first+' | '+tail
            elif o=='pipe-left': l='| '+S+first+' | '+tail
            elif o=='pipe-both': l='| '+S+first+' | '+tail+' |'
            elif o=='own-line': out.append(S); l=first+' | '+tail
            else: l=first+' | '+tail
          else:
            l=first+' | '+tail
          if o=='whole-table-piped':
            l='| '+(S if i==row else '')+first+' | '+tail+' |'
          if o=='glued' and i==row-1: l+=S
          out.append(l)
          if i==0: out.append('| '+delim+' |' if o=='whole-table-piped' else delim)
          return out
        return f
     def onlyend(i,r):
        l=(m if i==row else r[0])+' | '+r[1]
        return [l]+([delim] if i==0 else [])
     variants={'end-alone':build(onlyend)}
     for o in ['inline','pipe-left','pipe-both','whole-table-piped','own-line','glued']:
        if o=='glued' and row==0: continue
        variants[o]=build(opt(o))
     for nl in ('\n','\r\n'):
       docs.append(dict(id=f'{ctx}/{delim}/{wn}/row{row}/{"LF" if nl==chr(10) else "CRLF"}',row=row,ctx=ctx,base=build(base).replace('\n',nl),v={k:x.replace('\n',nl) for k,x in variants.items()}))
json.dump(docs,open(sys.argv[1],'w',newline=''))
print(len(docs),'cases')
