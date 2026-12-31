const VIEUX=()=>{ // retire ce que les Samsung 2017/2018 n'ont pas
for(const k of['replaceChildren','append','prepend'])delete Element.prototype[k];delete CanvasRenderingContext2D.prototype.roundRect;for(const k of['fromEntries','entries','values'])delete Object[k];for(const k of['flat','flatMap','at'])delete Array.prototype[k];for(const k of['padStart','replaceAll'])delete String.prototype[k];
for(const k of['AbortController','queueMicrotask','URLSearchParams','ResizeObserver','WebGL2RenderingContext','OffscreenCanvas','createImageBitmap'])delete window[k];const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,o){return t==='webgl2'?null:g.call(this,t,o)}};
// le croupier robot : 15 secondes de résultat, tour suivant tout seul, et chacun peut revoir qui boit quoi à tout moment
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');
const {Aedes}=require('aedes'),{WebSocketServer,createWebSocketStream}=require('ws');
(async()=>{
const br=Aedes.createBroker?await Aedes.createBroker():new Aedes();
const mk=port=>{const h=http.createServer(),w=new WebSocketServer({server:h,handleProtocols:()=>'mqtt'});w.on('connection',(s,r)=>{const st=createWebSocketStream(s);st.on('error',()=>{});br.handle(st,r)});h.listen(port);return h};
mk(9001);mk(9002); // deux relais = chaque message arrive en double
http.createServer((q,r)=>{let f='roulette'+new URL(q.url,'http://x').pathname;if(f.endsWith('/'))f+='index.html';if(!fs.existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',{'.html':'text/html','.js':'text/javascript','.mp3':'audio/mpeg'}[path.extname(f)]||'font/woff');r.end(fs.readFileSync(f))}).listen(8000);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),errs=[];
const open=async(url,w,h,nom)=>{const c=await b.newContext({viewport:{width:w,height:h}});const p=await c.newPage();if(nom==='table')await p.addInitScript(VIEUX);p.on('pageerror',e=>errs.push(nom+': '+e.message));p.on('console',m=>['error','warning'].includes(m.type())&&!/GL Driver|GPU stall|WebGL/.test(m.text())&&errs.push(nom+': '+m.text()));
 await p.route('https://cdn.jsdelivr.net/npm/**',r=>{const f='node_modules/'+new URL(r.request().url()).pathname.slice(5).replace(/(.)@[\d.]+\//,'$1/');if(!fs.existsSync(f)){errs.push('absent '+f);return r.abort()}
 r.fulfill({body:fs.readFileSync(f),contentType:{'.js':'text/javascript','.css':'text/css','.woff2':'font/woff2','.woff':'font/woff'}[path.extname(f)],headers:{'access-control-allow-origin':'*'}})});
 await p.goto(url);await p.waitForFunction('window.__t',null,{timeout:90000});return p};

const ok=(n,v)=>{console.log(v?'ok   ':'RATÉ ',n);if(!v)process.exitCode=1};
const T=await open('http://localhost:8000/tv/?essai&chrono=1&attente=1&relais=ws://localhost:9001,ws://localhost:9002',1920,1080,'table');await T.waitForTimeout(1500);
const link='http://'+await T.textContent('#tvu'),wait=(p,f)=>p.waitForFunction(f,null,{timeout:25000}),G=[];
for(const n of['Ana','Bob','Cléo']){const p=await open(link,390,760,n);await p.fill('#nm',n);await p.click('#ok');await wait(p,'__t.S.active>0');G.push(p)}
const tap=(p,k)=>p.evaluate(k=>{const q=__t.cells[k],[x,y]=__t.xy(q.x+q.w/2,q.y+q.h/2);for(const e of['pointerdown','pointerup'])document.querySelector('#gl').dispatchEvent(new PointerEvent(e,{clientX:x,clientY:y,pointerId:1,pointerType:'touch'}))},k);
T.on('crash',()=>console.log('TÉLÉ PLANTÉE'));G.forEach((p,i)=>p.on('crash',()=>console.log('TÉLÉPHONE PLANTÉ',i)));
const mem=()=>T.evaluate(()=>[__t.S.round,Math.round(performance.memory.usedJSHeapSize/1e6)+' Mo',__t.dessin(),__t.LV()].join(' '));
const fin=Date.now()+48000;let der=0;console.log(await mem());
while(Date.now()<fin){await T.waitForTimeout(400);const [k,ph,n]=await T.evaluate(()=>[__t.S.round,__t.net.phase,__t.S.bets.length]);if(ph==='bet'&&!n){await tap(G[0],'n33');await tap(G[1],'s2');await tap(G[2],'dz1')}if(k!==der&&ph==='result'){der=k;console.log(await mem())}}
console.log('tours joués',der,'tours gardés',await G[2].evaluate(()=>__t.S.tours.length),'erreurs',JSON.stringify(errs));process.exit()})().catch(e=>{console.log('ÉCHEC',e.message);process.exit(1)});