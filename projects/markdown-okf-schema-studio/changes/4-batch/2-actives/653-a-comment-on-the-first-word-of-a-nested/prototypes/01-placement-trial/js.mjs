import fs from 'fs';import {createRequire} from 'module';
const r=createRequire(process.argv[4]);
const {pathToFileURL}=await import('url');const imp=async n=>import(pathToFileURL(r.resolve(n)));
const MI=(await imp('markdown-it')).default;const marked=(await imp('marked')).marked;
const R={'markdown-it':((m)=>s=>m.render(s))(new MI({html:true})),'marked':s=>marked.parse(s)};
try{const m=(await imp('markdown-it-myst')).default;const q=new MI({html:true}).use(m);R['markdown-it-myst']=s=>q.render(s)}catch(e){console.error('skip markdown-it-myst',e.message)}
const docs=JSON.parse(fs.readFileSync(process.argv[2]));const out={};
for(const [n,f] of Object.entries(R)){out[n]=docs.map(d=>({base:f(d.base),v:Object.fromEntries(Object.entries(d.v).map(([k,s])=>[k,f(s)]))}))}
fs.writeFileSync(process.argv[3],JSON.stringify(out));
