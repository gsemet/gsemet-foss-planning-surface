import json,sys,os,re,pathlib,subprocess,shutil
# Usage: py.py <docs> <out> <work folder> parsers|sphinx
docs=json.load(open(sys.argv[1],encoding='utf8'));R={}
if sys.argv[4]=='parsers':
  from markdown_it import MarkdownIt
  a=MarkdownIt('commonmark',{'html':True}).enable('table');R['markdown-it-py']=a.render
  import cmarkgfm
  from cmarkgfm.cmark import Options
  R['cmark-gfm']=lambda s:cmarkgfm.github_flavored_markdown_to_html(s,options=Options.CMARK_OPT_UNSAFE)
  import mistune;R['mistune']=mistune.create_markdown(escape=False,plugins=['table','task_lists','footnotes'])
  import markdown;R['Python-Markdown']=lambda s:markdown.markdown(s,extensions=['tables','footnotes'])
  from docutils.core import publish_parts
  from myst_parser.parsers.docutils_ import Parser
  EXT=['colon_fence','tasklist']
  R['MyST-Parser HTML']=lambda s:publish_parts(s,parser=Parser(),writer_name='html5',settings_overrides={'report_level':5,'myst_enable_extensions':EXT})['body']
  out={n:[{'base':f(d['base']),'v':{k:f(s) for k,s in d['v'].items()}} for d in docs] for n,f in R.items()}
  json.dump(out,open(sys.argv[2],'w'));sys.exit()
# Sphinx, one build, real sphinx-design
out={}
w=pathlib.Path(sys.argv[3]);shutil.rmtree(w,ignore_errors=True);(w/'s').mkdir(parents=True)
(w/'s'/'conf.py').write_text("extensions=['myst_parser','sphinx_design']\nmyst_enable_extensions=['colon_fence','tasklist']\nhtml_theme='basic'\n")
names=[]
for i,d in enumerate(docs):
  for k,s in {'base':d['base'],**d['v']}.items():
    n=f'd{i}-{k}';names.append((i,k,n));(w/'s'/(n+'.md')).write_text(s,encoding='utf8',newline='')
(w/'s'/'index.md').write_text('# I\n');(w/'s'/'x.md').write_text('# X\n')
p=subprocess.run([sys.executable,'-m','sphinx','-q','-b','html',str(w/'s'),str(w/'o')],capture_output=True,text=True)
(w/'warnings.txt').write_text(p.stderr);sx=[{'base':'','v':{}} for _ in docs]
for i,k,n in names:
  h=(w/'o'/(n+'.html')).read_text(encoding='utf8');h=h.split('<div class="body" role="main">')[1].split('<div class="clearer">')[0].replace(n,'DOC')
  h=re.sub(r'sd-tab-(set|item)-\d+','',h);h=re.sub(r'(id|for|name)="sd-[^"]*"','',h)
  if k=='base':sx[i]['base']=h
  else:sx[i]['v'][k]=h
out['Sphinx']=sx;json.dump(out,open(sys.argv[2],'w'));print('sphinx rc',p.returncode)
