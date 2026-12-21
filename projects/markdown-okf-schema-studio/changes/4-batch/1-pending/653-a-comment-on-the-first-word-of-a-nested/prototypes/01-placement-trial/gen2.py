import json
S='<!-- COMMENT:t_x:start -->';E='<!-- COMMENT:t_x:end -->'
T={
'list plain':('- one\n- Inner text\n- three\n',{'inline':f'- one\n- {S}Inner{E} text\n- three\n','marker after dash, text below':f'- one\n- {S}\n  Inner{E} text\n- three\n'}),
'list bold later':('- one\n- Inner **bold** text\n- three\n',{'inline':f'- one\n- {S}Inner{E} **bold** text\n- three\n','marker after dash, text below':f'- one\n- {S}\n  Inner{E} **bold** text\n- three\n'}),
'loose list':('- one\n\n- Inner text\n\n- three\n',{'inline':f'- one\n\n- {S}Inner{E} text\n\n- three\n','marker after dash, text below':f'- one\n\n- {S}\n  Inner{E} text\n\n- three\n'}),
'heading bold':('## Inner **bold**\n',{'inline':f'## {S}Inner{E} **bold**\n'}),
'piped cell bold':('| A | B |\n|---|---|\n| Inner **b** | y |\n',{'inline':f'| A | B |\n|---|---|\n| {S}Inner{E} **b** | y |\n'}),
'second card':('::::{grid}\n:::{grid-item-card}\nOne two.\n:::\n:::{grid-item-card}\nInner **word**.\n:::\n::::\n',{'own line inside card':f'::::{{grid}}\n:::{{grid-item-card}}\nOne two.\n:::\n:::{{grid-item-card}}\n{S}\nInner{E} **word**.\n:::\n::::\n'}),
'note after blank':('Intro.\n\n:::{note}\nInner **word**.\n:::\n',{'own line inside note':f'Intro.\n\n:::{{note}}\n{S}\nInner{E} **word**.\n:::\n','own line above note':f'Intro.\n\n{S}\n:::{{note}}\nInner{E} **word**.\n:::\n'}),
'note touching paragraph':('Intro.\n:::{note}\nInner **word**.\n:::\n',{'blank + own line above':f'Intro.\n\n{S}\n:::{{note}}\nInner{E} **word**.\n:::\n','own line inside note':f'Intro.\n:::{{note}}\n{S}\nInner{E} **word**.\n:::\n'}),
}
json.dump([dict(id=k,row=0,ctx='',base=b,v=v) for k,(b,v) in T.items()],open('d2.json','w'))
