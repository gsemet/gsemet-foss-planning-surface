import json,sys
S='<!-- COMMENT:t_x:start -->';E='<!-- COMMENT:t_x:end -->'
T=[]
def c(name,base,**v): T.append(dict(id=name,base=base,v={k:x.replace('{S}',S).replace('{E}',E) for k,x in v.items()}))
# lists
c('list tight, later item','- one\n- Inner **bold** text\n- three\n',end_only='- one\n- Inner{E} **bold** text\n- three\n',inline='- one\n- {S}Inner{E} **bold** text\n- three\n',after_mark='- one\n- {S}\n  Inner{E} **bold** text\n- three\n',glued='- one{S}\n- Inner{E} **bold** text\n- three\n')
c('list tight, first item','Intro.\n\n- Inner **bold** text\n- two\n',after_mark='Intro.\n\n- {S}\n  Inner{E} **bold** text\n- two\n',above='Intro.\n\n{S}\n- Inner{E} **bold** text\n- two\n')
c('list loose, later item','- one\n\n- Inner `code` text\n\n- three\n',inline='- one\n\n- {S}Inner{E} `code` text\n\n- three\n',after_mark='- one\n\n- {S}\n  Inner{E} `code` text\n\n- three\n',glued='- one{S}\n\n- Inner{E} `code` text\n\n- three\n')
c('list nested, first inner item','- one\n  - Inner [link](x.md) text\n  - two\n',after_mark='- one\n  - {S}\n    Inner{E} [link](x.md) text\n  - two\n',above='- one\n  {S}\n  - Inner{E} [link](x.md) text\n  - two\n',glued='- one{S}\n  - Inner{E} [link](x.md) text\n  - two\n')
c('list numbered, later item','1. one\n2. Inner **bold** text\n3. three\n',after_mark='1. one\n2. {S}\n   Inner{E} **bold** text\n3. three\n',glued='1. one{S}\n2. Inner{E} **bold** text\n3. three\n')
c('task, later item','- [ ] one\n- [x] Inner **bold** text\n',inline='- [ ] one\n- [x] {S}Inner{E} **bold** text\n',after_box='- [ ] one\n- [x] {S}\n  Inner{E} **bold** text\n',glued='- [ ] one{S}\n- [x] Inner{E} **bold** text\n')
c('item starts bold','- one\n- **Inner** text\n',inline='- one\n- {S}**Inner**{E} text\n',inside_bold='- one\n- **{S}Inner{E}** text\n',after_mark='- one\n- {S}\n  **Inner**{E} text\n')
# paragraphs, quotes
c('paragraph','Intro.\n\nInner **bold** text.\n',inline='Intro.\n\n{S}Inner{E} **bold** text.\n',own_line='Intro.\n\n{S}\nInner{E} **bold** text.\n')
c('paragraph under heading','# T\nInner **bold** text.\n',own_line='# T\n{S}\nInner{E} **bold** text.\n',blank_own_line='# T\n\n{S}\nInner{E} **bold** text.\n')
c('second line of a paragraph','First line\nInner **bold** text.\n',own_line='First line\n{S}\nInner{E} **bold** text.\n',glued='First line{S}\nInner{E} **bold** text.\n',end_prev_space='First line {S}\nInner{E} **bold** text.\n')
c('quote','> Inner **bold** text.\n',own_line='> {S}\n> Inner{E} **bold** text.\n')
c('alert','> [!NOTE]\n> Inner **bold** text.\n',own_line='> [!NOTE]\n> {S}\n> Inner{E} **bold** text.\n',above='{S}\n> [!NOTE]\n> Inner{E} **bold** text.\n')
c('heading','## Inner **bold**\n',inline='## {S}Inner{E} **bold**\n')
c('footnote','Text[^1].\n\n[^1]: Inner **bold** text.\n',inline='Text[^1].\n\n[^1]: {S}Inner{E} **bold** text.\n',above='Text[^1].\n\n{S}\n[^1]: Inner{E} **bold** text.\n',after_mark='Text[^1].\n\n[^1]:\n    {S}\n    Inner{E} **bold** text.\n')
# directives
c('note after blank','Intro.\n\n:::{note}\nInner **bold** text.\n:::\n',inside='Intro.\n\n:::{note}\n{S}\nInner{E} **bold** text.\n:::\n',above='Intro.\n\n{S}\n:::{note}\nInner{E} **bold** text.\n:::\n')
c('note with option','Intro.\n\n:::{note}\n:class: x\nInner **bold** text.\n:::\n',inside='Intro.\n\n:::{note}\n:class: x\n{S}\nInner{E} **bold** text.\n:::\n',above='Intro.\n\n{S}\n:::{note}\n:class: x\nInner{E} **bold** text.\n:::\n')
c('titled admonition','Intro.\n\n:::{admonition} Title two\nInner **bold** text.\n:::\n',inside='Intro.\n\n:::{admonition} Title two\n{S}\nInner{E} **bold** text.\n:::\n',above='Intro.\n\n{S}\n:::{admonition} Title two\nInner{E} **bold** text.\n:::\n')
c('note body after blank line','Intro.\n\n:::{note}\n\nInner **bold** text.\n:::\n',inside='Intro.\n\n:::{note}\n\n{S}\nInner{E} **bold** text.\n:::\n')
c('nested note','Intro.\n\n::::{note}\n:::{tip}\nInner **bold** text.\n:::\n::::\n',inside='Intro.\n\n::::{note}\n:::{tip}\n{S}\nInner{E} **bold** text.\n:::\n::::\n',above_outer='Intro.\n\n{S}\n::::{note}\n:::{tip}\nInner{E} **bold** text.\n:::\n::::\n')
c('list in note','Intro.\n\n:::{note}\n- Inner **bold** text\n- two\n:::\n',inside='Intro.\n\n:::{note}\n{S}\n- Inner{E} **bold** text\n- two\n:::\n',after_mark='Intro.\n\n:::{note}\n- {S}\n  Inner{E} **bold** text\n- two\n:::\n')
c('second card','::::{grid} 2\n:::{grid-item-card}\nOne.\n:::\n:::{grid-item-card}\nInner **bold** text.\n:::\n::::\n',inside='::::{grid} 2\n:::{grid-item-card}\nOne.\n:::\n:::{grid-item-card}\n{S}\nInner{E} **bold** text.\n:::\n::::\n',glued='::::{grid} 2\n:::{grid-item-card}\nOne.{S}\n:::\n:::{grid-item-card}\nInner{E} **bold** text.\n:::\n::::\n')
c('second card titled','::::{grid} 2\n:::{grid-item-card} Un\nOne.\n:::\n:::{grid-item-card} Deux\nInner **bold** text.\n:::\n::::\n',inside='::::{grid} 2\n:::{grid-item-card} Un\nOne.\n:::\n:::{grid-item-card} Deux\n{S}\nInner{E} **bold** text.\n:::\n::::\n')
c('tab body','::::{tab-set}\n:::{tab-item} Un\nInner **bold** text.\n:::\n::::\n',inside='::::{tab-set}\n:::{tab-item} Un\n{S}\nInner{E} **bold** text.\n:::\n::::\n')
c('dropdown','Intro.\n\n:::{dropdown} Title\nInner **bold** text.\n:::\n',inside='Intro.\n\n:::{dropdown} Title\n{S}\nInner{E} **bold** text.\n:::\n')
c('note touching paragraph','Intro.\n:::{note}\nInner **bold** text.\n:::\n',inside='Intro.\n:::{note}\n{S}\nInner{E} **bold** text.\n:::\n')
c('paragraph touching closed note',':::{note}\nOne.\n:::\nInner **bold** text.\n',own_line=':::{note}\nOne.\n:::\n{S}\nInner{E} **bold** text.\n',blank_own_line=':::{note}\nOne.\n:::\n\n{S}\nInner{E} **bold** text.\n')
c('fenced note','Intro.\n\n```{note}\nInner **bold** text.\n```\n',end_only='Intro.\n\n```{note}\nInner{E} **bold** text.\n```\n',inside='Intro.\n\n```{note}\n{S}\nInner{E} **bold** text.\n```\n')
# tables
c('table with pipes','| A | B |\n| --- | --- |\n| Inner **bold** | y |\n',inline='| A | B |\n| --- | --- |\n| {S}Inner{E} **bold** | y |\n')
c('table without pipes, body','A | B\n--- | ---\nInner **bold** | y\nc | d\n',inline='A | B\n--- | ---\n{S}Inner{E} **bold** | y\nc | d\n',row_pipe='A | B\n--- | ---\n| {S}Inner{E} **bold** | y\nc | d\n',whole_pipes='| A | B |\n| --- | --- |\n| {S}Inner{E} **bold** | y |\n| c | d |\n',glued='A | B\n--- | ---{S}\nInner{E} **bold** | y\nc | d\n')
c('table without pipes, header','Inner **bold** | B\n--- | ---\nx | y\n',inline='{S}Inner{E} **bold** | B\n--- | ---\nx | y\n',above='{S}\nInner{E} **bold** | B\n--- | ---\nx | y\n',whole_pipes='| {S}Inner{E} **bold** | B |\n| --- | --- |\n| x | y |\n')
json.dump(T,open(sys.argv[1],'w',encoding='utf8',newline=''));print(len(T),sum(len(t['v']) for t in T))
