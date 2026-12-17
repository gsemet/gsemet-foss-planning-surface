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


 const props=['marginTop','marginBottom','paddingTop','paddingBottom','paddingLeft','fontSize','lineHeight','fontWeight','color','backgroundColor','fontFamily','borderTopWidth','width'];
 const collect=`(strip)=>{ if(strip) document.querySelectorAll('link[href*="okfreq-report.css"],link[href*="viewer.css"]').forEach(l=>l.remove());
  const out={}; const props=${JSON.stringify(props)}; let n=0;
  document.querySelectorAll('body, #furo-main-content h1,#furo-main-content h2,#furo-main-content h3,#furo-main-content p,#furo-main-content ul,#furo-main-content li,#furo-main-content table,#furo-main-content th,#furo-main-content td,#furo-main-content pre,#furo-main-content code,#furo-main-content a,#furo-main-content blockquote,.sidebar-tree a,.sidebar-brand').forEach(e=>{const c=getComputedStyle(e); out[(n++)+e.tagName]=Object.fromEntries(props.map(p=>[p,c[p]]))}); return {n,out}}`;
 const pages=['index.html','installation.html','reference/okfreq-cli.html','reference/requirements-report.html','reference/okfreq-report-formats.html','changelog.html'];
 const res=[];
 for(const w of [1280,390]) for(const th of ['light','dark']) for(const p of pages){
  await S('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:false});
  await S('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:th}]});
  const u='http://127.0.0.1:8104/'+p;
  await S('Page.navigate',{url:u}); await sleep(1200); await ev(`localStorage.setItem('theme','${th}')`); await S('Page.navigate',{url:u}); await sleep(1800);
  const links=await ev(`document.querySelectorAll('link[href*="okfreq-report.css"],link[href*="viewer.css"]').length`);
  const A=await ev(`(${collect})(false)`); const B=await ev(`(${collect})(true)`);
  let nd=0; const ex=[]; for(const k of Object.keys(A.out)){ if(!B.out[k]) {nd++;continue}; for(const q of props) if(A.out[k][q]!==B.out[k][q]){nd++; if(ex.length<3) ex.push([k,q,A.out[k][q],B.out[k][q]])}}
  res.push({w,th,p,links,n:A.n,nB:B.n,ndiff:nd,ex});
 }
 console.log(res.map(r=>JSON.stringify(r)).join('\n'));
 await send('Browser.close'); ws.close(); chrome.kill(); process.exit(0);
})();
