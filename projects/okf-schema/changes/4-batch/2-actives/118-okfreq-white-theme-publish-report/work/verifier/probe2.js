const { spawn } = require('child_process'); const fs = require('fs'); const path = require('path');
const out = path.join(__dirname, 'evidence', 'r2'); const prof = path.join(__dirname, 'chrome-profile');
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',
 ['--headless=new','--remote-debugging-port=9334','--user-data-dir='+prof,'--no-first-run','--hide-scrollbars','--force-device-scale-factor=1','about:blank'],{stdio:'ignore'});
const sleep = ms => new Promise(r=>setTimeout(r,ms));
(async()=>{
 let ver; for(let i=0;i<50;i++){try{ver=await(await fetch('http://127.0.0.1:9334/json/version')).json();break}catch{await sleep(200)}}
 const ws=new WebSocket(ver.webSocketDebuggerUrl); await new Promise(r=>ws.onopen=r);
 let id=0; const pend={}; const events=[];
 ws.onmessage=m=>{const d=JSON.parse(m.data); if(d.id&&pend[d.id]){pend[d.id](d);delete pend[d.id]}else events.push(d)};
 const send=(method,params={},sessionId)=>new Promise(res=>{const i=++id;pend[i]=res;ws.send(JSON.stringify({id:i,method,params,sessionId}))});
 const {result:{targetId}}=await send('Target.createTarget',{url:'about:blank'});
 const {result:{sessionId}}=await send('Target.attachToTarget',{targetId,flatten:true});
 const S=(m,p)=>send(m,p,sessionId);
 await S('Page.enable');await S('Runtime.enable');await S('Log.enable');
 const ev=async e=>{const r=await S('Runtime.evaluate',{expression:e,returnByValue:true,awaitPromise:true}); return r.result.exceptionDetails?{error:JSON.stringify(r.result.exceptionDetails).slice(0,300)}:r.result.result.value};

 const props=['marginTop','marginBottom','paddingTop','paddingBottom','paddingLeft','fontSize','lineHeight','fontWeight','listStyleType','borderCollapse','borderBottomWidth','fontFamily'];
 const collect=`(isSite)=>{ if(isSite) document.querySelectorAll('link[href$="site.css"]').forEach(l=>{l.disabled=true; l.remove()});
  const scope=isSite?document.body:document.querySelector('#furo-main-content');
  const out={}; const props=${JSON.stringify(props)};
  scope.querySelectorAll('h1,h2,h3,p,ul,ol,li,table,th,td,blockquote,pre').forEach(e=>{ if(e.closest('details:not([open])') && e.closest('summary')===null && e.closest('details')) {} 
   const k=e.tagName+'|'+e.textContent.trim().slice(0,30); if(out[k]) return; const c=getComputedStyle(e); out[k]=Object.fromEntries(props.map(p=>[p,c[p]])); });
  return out}`;
 const pairs=[['requirements-report/okfreq/StRS-OKFSCHEMA-OKFREQ-001/index.html','okfreq/StRS-OKFSCHEMA-OKFREQ-001/index.html'],['requirements-report/okfreq/SwRS-OKFSCHEMA-OKFREQ-016/index.html','okfreq/SwRS-OKFSCHEMA-OKFREQ-016/index.html'],['requirements-report/index.html','index.html'],['requirements-report/okfreq/index.html','okfreq/index.html']];
 const res=[];
 for(const w of [1280,390]) for(const [d,sx] of pairs){
  await S('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:false});
  await S('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:'light'}]});
  await S('Page.navigate',{url:'http://127.0.0.1:8104/'+d}); await sleep(2000);
  await ev(`localStorage.setItem('theme','light')`); await S('Page.navigate',{url:'http://127.0.0.1:8104/'+d}); await sleep(2000);
  const A=await ev(`(${collect})(false)`);
  await S('Page.navigate',{url:'http://127.0.0.1:8105/'+sx}); await sleep(2000);
  const B=await ev(`(${collect})(true)`);
  const keys=Object.keys(A).filter(k=>B[k]); const diffs=[];
  for(const k of keys) for(const p of props.filter(x=>x!=='fontFamily')) if(A[k][p]!==B[k][p]) diffs.push([k,p,A[k][p],B[k][p]]);
  const tags={}; keys.forEach(k=>{const t=k.split('|')[0]; tags[t]=(tags[t]||0)+1});
  res.push({w,page:d,docsOnly:Object.keys(A).length-keys.length,compared:keys.length,tags,ndiff:diffs.length,diffs:diffs.slice(0,40)});
 }
 console.log(JSON.stringify(res,null,1));
 await send('Browser.close'); ws.close(); chrome.kill(); process.exit(0);
})();
