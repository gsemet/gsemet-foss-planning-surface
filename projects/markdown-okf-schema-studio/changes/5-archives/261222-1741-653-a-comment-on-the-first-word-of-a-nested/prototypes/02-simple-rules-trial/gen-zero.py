# Search for a place with no effect at all: second card, touching blocks, unpiped tables in containers. gen-zero.py <out>
import json,sys
S='<!-- COMMENT:t_x:start -->';E='<!-- COMMENT:t_x:end -->';T=[]
def c(n,b,**v): T.append(dict(id=n,base=b,v={k:x.replace('{S}',S).replace('{E}',E) for k,x in v.items()}))
g='::::{grid} 2\n:::{grid-item-card}%s\nOne.%s\n:::%s\n%s:::{grid-item-card}%s\n%sInner%s **bold**.\n:::\n::::\n'
c('second card',g%('','','','','','',''),end_only=g%('','','','','','','{E}'),opening_line=g%('','','','',' {S}','','{E}'),closing_line=g%('','',' {S}','','','','{E}'),inside=g%('','','','','','{S}\n','{E}'),glued=g%('','{S}','','','','','{E}'),above_grid='{S}\n'+g%('','','','','','','{E}'))
c('second card, blank line before',g%('','','','\n','','',''),end_only=g%('','','','\n','','','{E}'),above=g%('','','','\n{S}\n','','','{E}'),inside=g%('','','','\n','','{S}\n','{E}'))
c('second card titled',g%(' Un','','','',' Deux','',''),end_only=g%(' Un','','','',' Deux','','{E}'),title_end=g%(' Un','','','',' Deux{S}','','{E}'))
n='Intro.%s\n:::{note}%s\nInner%s **bold**.\n:::\n'
c('note touching paragraph',n%('','',''),opening_line=n%('',' {S}','{E}'),glued=n%('{S}','','{E}'))
c('titled touching paragraph',n.replace('note}','admonition} T')%('','',''),title_end=n.replace('note}','admonition} T')%('','{S}','{E}'))
c('first card','::::{grid} 2\n:::{grid-item-card}\nInner **bold**.\n:::\n::::\n',end_only='::::{grid} 2\n:::{grid-item-card}\nInner{E} **bold**.\n:::\n::::\n',above='{S}\n::::{grid} 2\n:::{grid-item-card}\nInner{E} **bold**.\n:::\n::::\n')
for k,p,e in (('note',':::{note}\n',':::\n'),('quote',None,''),('list',None,'')):
  i={'note':'','quote':'> ','list':'  '}[k];pre=p or ('- item\n\n' if k=='list' else '')
  f=lambda ls:pre+''.join(i+l+'\n' for l in ls)+e
  c('unpiped table in '+k,f(['A | B','--- | ---','Inner **b** | y','c | d']),whole_pipes=f(['| A | B |','| --- | --- |','| {S}Inner{E} **b** | y |','| c | d |']))
json.dump(T,open(sys.argv[1],'w',encoding='utf8'))
