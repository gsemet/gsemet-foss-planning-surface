import fs from 'fs';import {createRequire} from 'module';import {pathToFileURL} from 'url';
const r=createRequire(process.argv[4]);const imp=async n=>import(pathToFileURL(r.resolve(n)));
const l=createRequire(process.argv[5]);const limp=async n=>import(pathToFileURL(l.resolve(n)));
const R={};const MI=(await imp('markdown-it')).default;R['markdown-it']=((m)=>s=>m.render(s))(new MI({html:true}));
const marked=(await imp('marked')).marked;R.marked=s=>marked.parse(s);
const q=new MI({html:true}).use((await imp('markdown-it-myst')).default);R['markdown-it-myst']=s=>q.render(s);
try{const {mystParse}=await limp('myst-parser');const {mystToHtml}=await limp('myst-to-html');R.mystmd=s=>mystToHtml(mystParse(s,{markdownit:{html:true}}))}catch(e){console.error('skip mystmd',e.message)}
try{const {unified}=await limp('unified');const p=(await limp('remark-parse')).default,g=(await limp('remark-gfm')).default,h=(await limp('remark-rehype')).default,raw=(await limp('rehype-raw')).default,st=(await limp('rehype-stringify')).default;
const u=unified().use(p).use(g).use(h,{allowDangerousHtml:true}).use(raw).use(st);R['remark-gfm']=s=>String(u.processSync(s))}catch(e){console.error('skip remark',e.message)}
const f=(k,s)=>{try{return R[k](s)}catch(e){return 'ERROR '+e.message}};
const docs=JSON.parse(fs.readFileSync(process.argv[2]));const out={};
for(const n of Object.keys(R))out[n]=docs.map(d=>({base:f(n,d.base),v:Object.fromEntries(Object.entries(d.v).map(([k,s])=>[k,f(n,s)]))}));
fs.writeFileSync(process.argv[3],JSON.stringify(out));console.log(Object.keys(R).join(', '));
