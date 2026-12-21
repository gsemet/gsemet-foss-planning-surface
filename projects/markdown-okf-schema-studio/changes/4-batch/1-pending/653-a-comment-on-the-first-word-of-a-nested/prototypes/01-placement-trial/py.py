import json,sys
docs=json.load(open(sys.argv[1]));R={}
from markdown_it import MarkdownIt
a=MarkdownIt('commonmark',{'html':True}).enable('table');R['markdown-it-py']=a.render
import cmarkgfm
from cmarkgfm.cmark import Options
R['cmark-gfm (GitHub engine)']=lambda s:cmarkgfm.github_flavored_markdown_to_html(s,options=Options.CMARK_OPT_UNSAFE)
import mistune;R['mistune']=mistune.create_markdown(escape=False,plugins=['table'])
import markdown;R['Python-Markdown']=lambda s:markdown.markdown(s,extensions=['tables'])
from myst_parser.config.main import MdParserConfig
from myst_parser.parsers.mdit import create_md_parser
from docutils.core import publish_string
from myst_parser.parsers.docutils_ import Parser
R['myst-parser (docutils)']=lambda s:publish_string(s,parser=Parser(),writer_name='pseudoxml',settings_overrides={'report_level':5,'myst_enable_extensions':['colon_fence']}).decode()
out={n:[{'base':f(d['base']),'v':{k:f(s) for k,s in d['v'].items()}} for d in docs] for n,f in R.items()}
json.dump(out,open(sys.argv[2],'w'))
