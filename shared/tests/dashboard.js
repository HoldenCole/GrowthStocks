// Dashboard test: node shared/tests/dashboard.js. Opens every view of every stock, and checks live prices with made-up quotes.
const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),err=[],url='file://'+path.resolve(__dirname,'../../dashboard/index.html');
const ok=(c,m)=>{if(!c)err.push(m)};
const p=await b.newPage();p.on('pageerror',e=>err.push('script '+e.message));await p.goto(url);
const T=await p.evaluate(()=>STOCKS.map(s=>({t:s.t,off:s.off.length,score:s.score,signal:s.signal})));
await Promise.all([0,1,2,3].map(async k=>{const q=await b.newPage();q.on('pageerror',e=>err.push('script '+e.message));await q.goto(url);for(const {t} of T.filter((_,i)=>i%4===k))for(const v of['summary','valuation','financials','technicals','catalysts','memo','review']){await q.evaluate(h=>{location.hash=h},t+'-'+v);await q.waitForTimeout(30);const x=await q.evaluate(()=>{const s=document.getElementById('pane').innerText;return[s.length,(s.match(/.{0,30}(NaN|undefined|Infinity|\{\{).{0,20}/)||[''])[0]]});ok(x[0]>60&&!x[1],`${t} ${v} ${x}`)}}));
// page score and signal equal the Python ones at the closing price
const js=await p.evaluate(()=>[...document.querySelectorAll('#board li')].map(l=>[l.querySelector('a').hash.slice(1),+l.querySelector('.sc').innerText,l.querySelector('.chip').innerText.slice(2)]));
for(const [t,s,g] of js){const q=T.find(x=>x.t===t);ok(Math.abs(q.score-s)<=.55&&q.signal===g,`page and Python differ on ${t}: ${q.score} ${q.signal} / ${s} ${g}`)}ok(js.length===T.filter(q=>!q.off).length,'row count');
// live quotes in the shapes a connector can return
const m=await b.newPage();m.on('pageerror',e=>err.push('live '+e.message));await m.addInitScript(()=>{window.claude={use:async()=>({callTool:async(s,tool,a)=>{if(tool==='chart')return{payload:[]};const px={PL:6,LPTH:4,LASR:10,TWST:12},v={symbol:a.symbol,price:px[a.symbol]||20,changePercentage:1.5,volume:1e6,timestamp:Date.now()/1000};if(a.symbol==='LUNR')throw{code:'tool_error'};return a.symbol==='CAI'?{content:[{type:'text',text:JSON.stringify([v])}]}:a.symbol==='PL'?{payload:JSON.stringify([v])}:{payload:[v]}}})}});
await m.goto(url);await m.waitForTimeout(900);const L=await m.evaluate(()=>Object.fromEntries(STOCKS.map(s=>[s.t,[s.price,s.signal,!!s.odd]])));
ok(L.PL[1]==='Start buying','PL at 6: '+L.PL);ok(L.LPTH[1]==='Buy more','LPTH at 4: '+L.LPTH);ok(L.LASR[2]&&L.LASR[0]>20,'split guard: '+L.LASR);ok(L.CAI[0]===20,'text reply: '+L.CAI);ok(L.LUNR[0]>5,'failed quote keeps close');
const h=await m.evaluate(()=>[document.getElementById('headline').innerText,document.getElementById('live').innerText]);ok(/buying range/.test(h[0])&&/Live/.test(h[1]),h.join(' | '));
for(const w of[360,768,1280]){await p.setViewportSize({width:w,height:800});for(const x of['','#PL-valuation','#CRSP-technicals','#EOS-memo']){await p.goto(url+x);await p.reload();const o=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);ok(o<=0,`overflow ${o} at ${w} ${x}`)}}
console.log(err.length?'FAIL\n'+err.join('\n'):'ALL PASS',T.length,'stocks |',h.join(' | '));await b.close();process.exit(err.length?1:0)})();
