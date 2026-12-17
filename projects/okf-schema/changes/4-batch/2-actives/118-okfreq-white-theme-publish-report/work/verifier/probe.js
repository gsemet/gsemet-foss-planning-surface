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
 const URL='http://127.0.0.1:8104/requirements-report/okfreq/StRS-OKFSCHEMA-OKFREQ-001/index.html';
 const res=[];
 const desc = `(x,y)=>{const e=document.elementFromPoint(x,y); if(!e) return null; const s=document.getElementById('search'); return {tag:e.tagName+'.'+(e.className&&e.className.baseVal===undefined?e.className:''), inSearch:s.contains(e), inSidebar:!!e.closest('.sidebar-drawer,.sidebar-container,.sidebar-search-container')}}`;
 for(const w of [1280,1100,390]) for(const theme of ['light','dark']){
  const r={name:`${w}-${theme}`}; events.length=0;
  await S('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:false});
  await S('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:theme}]});
  await S('Page.navigate',{url:URL}); await sleep(2000);
  await ev(`localStorage.setItem('theme','${theme}')`); await S('Page.navigate',{url:URL}); await sleep(2500);
  r.theme=await ev(`document.body.dataset.theme`);
  r.openBtn=await ev(`(()=>{const b=document.getElementById('search-open'); if(!b) return 'missing'; b.click(); return 'ok'})()`);
  await sleep(500);
  r.hiddenAfter=await ev(`document.getElementById('search').hidden`);
  r.rect=await ev(`(()=>{const b=document.querySelector('#search .box').getBoundingClientRect(); const sb=document.querySelector('.sidebar-drawer'); const sr=sb&&sb.getBoundingClientRect(); return {x:b.x,y:b.y,w:b.width,h:b.height,z:getComputedStyle(document.getElementById('search')).zIndex, sb: sr&&{x:sr.x,w:sr.width,z:getComputedStyle(sb).zIndex}, vw:innerWidth}})()`);
  const R=r.rect; const cy=R.y+R.h/2; r.points={}; r.left=R.x;
  for(const [n,x,y] of [['edge+2',R.x+2,cy],['24in',R.x+24,cy],['centre',R.x+R.w/2,R.y+R.h/2],['topleft+24',R.x+24,R.y+24]]) r.points[n]=await ev(`(${desc})(${x},${y})`);
  // type a query so first letters visible
  await ev(`(()=>{const q=document.getElementById('q'); q.focus(); q.value='HTML reports'; q.dispatchEvent(new Event('input',{bubbles:true}))})()`); await sleep(500);
  r.results=await ev(`document.querySelectorAll('#search a, #search .result').length`);
  // real click at left edge +2: must land on search (focus stays inside search / sidebar search not focused)
  await S('Input.dispatchMouseEvent',{type:'mouseMoved',x:R.x+24,y:cy});
  await S('Input.dispatchMouseEvent',{type:'mousePressed',x:R.x+24,y:cy,button:'left',clickCount:1});
  await S('Input.dispatchMouseEvent',{type:'mouseReleased',x:R.x+24,y:cy,button:'left',clickCount:1});
  await sleep(300);
  r.afterClick={hidden:await ev(`document.getElementById('search').hidden`), active:await ev(`(()=>{const a=document.activeElement;return a.tagName+'#'+a.id+'.'+a.className})()`), url:await ev('location.pathname')};
  const sh=await S('Page.captureScreenshot',{format:'png'}); 
  fs.writeFileSync(path.join(out,`search-${w}-${theme}.png`),Buffer.from(sh.result.data,'base64'));
  r.errors=events.filter(e=>e.method==='Runtime.exceptionThrown'||(e.method==='Log.entryAdded'&&e.params.entry.level==='error')||(e.method==='Runtime.consoleAPICalled'&&e.params.type==='error')).map(e=>JSON.stringify(e.params).slice(0,200));
  res.push(r);
 }
 // slash key on the docs page (not the report)
 {const r={name:'slash-docs'}; events.length=0;
  await S('Emulation.setDeviceMetricsOverride',{width:1280,height:900,deviceScaleFactor:1,mobile:false});
  await S('Page.navigate',{url:'http://127.0.0.1:8104/index.html'}); await sleep(2000);
  await S('Input.dispatchKeyEvent',{type:'keyDown',key:'/',text:'/',code:'Slash'}); await S('Input.dispatchKeyEvent',{type:'keyUp',key:'/',code:'Slash'}); await sleep(400);
  r.active=await ev(`(()=>{const a=document.activeElement;return a.tagName+'#'+a.id+'.'+a.className})()`); r.errors=events.filter(e=>e.method==='Runtime.exceptionThrown').length; res.push(r);}
 {const r={name:'slash-report'}; 
  await S('Page.navigate',{url:URL}); await sleep(2000);
  await S('Input.dispatchKeyEvent',{type:'keyDown',key:'/',text:'/',code:'Slash'}); await S('Input.dispatchKeyEvent',{type:'keyUp',key:'/',code:'Slash'}); await sleep(400);
  r.active=await ev(`(()=>{const a=document.activeElement;return a.tagName+'#'+a.id+'.'+a.className})()`); r.reportSearchHidden=await ev(`document.getElementById('search').hidden`); res.push(r);}
 fs.writeFileSync(path.join(out,'results.json'),JSON.stringify(res,null,1)); console.log(res.map(r=>JSON.stringify({n:r.name,hid:r.hiddenAfter,box:r.rect&&[r.rect.x,r.rect.w,r.rect.h],sb:r.rect&&r.rect.sb,z:r.rect&&r.rect.z,pts:r.points&&Object.fromEntries(Object.entries(r.points).map(([k,v])=>[k,v.inSearch+'/'+v.inSidebar+' '+v.tag])),click:r.afterClick,err:r.errors,act:r.active,rh:r.reportSearchHidden})).join('\n'));
 await send('Browser.close'); ws.close(); chrome.kill(); process.exit(0);
})();
