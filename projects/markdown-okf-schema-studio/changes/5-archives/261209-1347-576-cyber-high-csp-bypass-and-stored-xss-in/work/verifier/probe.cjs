const R = process.argv[2]; const fs=require('fs'), os=require('os'), path=require('path');
const { renderPreviewDocument } = require(R+'/out/src/core/render/renderPipeline');
const { buildPreviewWebviewHtml } = require(R+'/out/src/session/webview');
const { fakeAssetResolver } = require(R+'/out/test/shared/fakeAssets');
const { createNodeFileSystem } = require(R+'/out/src/node-services/nodeFileSystem');
const { parse } = require(R+'/node_modules/parse5');
const find=(n,name)=>[...(n.nodeName===name?[n]:[]),...(n.childNodes||[]).flatMap(c=>find(c,name))];
(async()=>{
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),'probe-'));
 const assets=fakeAssetResolver({cspSource:'vscode-webview://csp',url:p=>'webview:/'+p,extensionRoot:dir});
 const v1='<head title=">" class="><script>alert(1)</script>">';
 const v2='<meta name="author" content="http-equiv=content-security-policy" title="><script src=x></script>">';
 for (const [vn,v] of [['v1',v1],['v2',v2]]) {
  const md=v+'\n\nparagraph\n'; const f=path.join(dir,'p.md'); fs.writeFileSync(f,md);
  const r=await renderPreviewDocument({files:createNodeFileSystem(),document:{uri:{scheme:'file',fsPath:f},languageId:'markdown',version:1,getText:()=>md},workspaceRoot:dir,requestId:1,isWorkspaceTrusted:()=>true,plantUmlEngine:'builtin'});
  const page='<html>'+(vn==='v1'?v:'<head>'+v)+'</head><body><p>paragraph</p></body></html>';
  for (const [src,html0] of [['renderer-output',r.html],['raw-page',page]]) {
   const html=(await buildPreviewWebviewHtml(createNodeFileSystem(),html0,dir,assets,undefined,undefined,undefined,undefined,true,[],'builtin')).html;
   const doc=parse(html); const head=find(doc,'head')[0];
   const els=head.childNodes.filter(n=>!n.nodeName.startsWith('#'));
   const pol=els.filter(n=>n.nodeName==='meta'&&(n.attrs||[]).some(a=>a.name==='http-equiv'&&a.value.toLowerCase()==='content-security-policy'));
   const nonce=/'nonce-([^']+)'/.exec(html)[1];
   const scripts=find(doc,'script').map(s=>({type:(s.attrs.find(a=>a.name==='type')||{}).value,nonced:(s.attrs.find(a=>a.name==='nonce')||{}).value===nonce}));
   const bad=scripts.filter(s=>!s.nonced&&s.type!=='application/json');
   console.log(vn,src,'| policy metas:',pol.length,'| first element is policy:',els[0]===pol[0],'| scripts:',scripts.length,'| un-nonced non-json scripts:',bad.length,'| alert(1) present:',html.includes('alert(1)'),'| script src=x present:',html.includes('src=x'));
   console.log('  first head element content:',(pol[0].attrs.find(a=>a.name==='content')||{}).value.slice(0,40));
  }
 }
})().catch(e=>{console.error(e);process.exit(1)});
