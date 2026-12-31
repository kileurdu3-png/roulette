const VIEUX=()=>{ // retire ce que les Samsung 2017/2018 n'ont pas
for(const k of['replaceChildren','append','prepend'])delete Element.prototype[k];delete CanvasRenderingContext2D.prototype.roundRect;for(const k of['fromEntries','entries','values'])delete Object[k];for(const k of['flat','flatMap','at'])delete Array.prototype[k];for(const k of['padStart','replaceAll'])delete String.prototype[k];
for(const k of['AbortController','queueMicrotask','URLSearchParams','ResizeObserver','WebGL2RenderingContext','OffscreenCanvas','createImageBitmap'])delete window[k];const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,o){return t==='webgl2'?null:g.call(this,t,o)}};
// une table + 6 invités, avec un vrai relais local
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

const T=await open('http://localhost:8000/tv/?essai&chrono=60&attente=6&relais=ws://localhost:9001,ws://localhost:9002',1920,1080,'table');await T.waitForTimeout(3500);await T.screenshot({path:'t1.png'});
const link='http://'+await T.textContent('#tvu');console.log(link);
const noms=['Anthony','Marius','Zoé','Paul'],G=[];for(const n of noms){const p=await open(link,412,780,n);await p.fill('#nm',n);await p.click('#ok');await p.waitForFunction('__t.S.active>0',null,{timeout:15000}).catch(async e=>{const q=x=>x.evaluate(()=>JSON.stringify([__t.net.code,__t.net.conns.map(c=>c.connected),__t.net.v,__t.S.players]));console.log('T',await q(T),'P',await q(p),JSON.stringify(errs).slice(0,900));throw e});G.push(p)}
const wait=(p,f)=>p.waitForFunction(f,null,{timeout:60000});
const tap=(p,k)=>p.evaluate(k=>{const q=__t.cells[k],[x,y]=__t.xy(q.x+q.w/2,q.y+q.h/2);for(const e of['pointerdown','pointerup'])document.querySelector('#gl').dispatchEvent(new PointerEvent(e,{clientX:x,clientY:y,pointerId:1,pointerType:'touch'}))},k);
await T.waitForTimeout(1500);console.log('commandes de lancer sur les téléphones (attendu : aucune)',await G[0].isVisible('#spin'),await G[1].isVisible('#spin'),'réglages pour tous',await G[0].isVisible('#bank'),await G[2].isVisible('#bank'));
await tap(G[0],'n32');await tap(G[1],'s2');await tap(G[1],'s2');await tap(G[2],'dz2');await T.waitForTimeout(1500);const avant=await T.evaluate(()=>[__t.T.vite,Math.round(__t.T.left/1000)]);await tap(G[3],'n7');await wait(T,'__t.T.vite');console.log('trois misent sur quatre :',avant.join(' '),'s, puis tous :',await T.evaluate(()=>__t.T.vite+' '+Math.round(__t.T.left/1000)),'s');await T.screenshot({path:'t2.png'});await G[0].screenshot({path:'t4.png'});
await G[0].click('#bank');await G[0].screenshot({path:'t5.png'});await G[0].evaluate(()=>{const e=document.querySelector('#vm');e.value=10;e.dispatchEvent(new Event('change'))});await T.waitForTimeout(900);console.log('musique télé (volume, en pause)',await T.evaluate(()=>JSON.stringify([__t.S.vm,__t.mus()])));await G[0].click('#no');
await T.evaluate(()=>__t.force(33));await wait(T,"!document.querySelector('#side').hidden");await T.waitForTimeout(1500);await T.screenshot({path:'t3.png'});
for(const p of G)await wait(p,"!document.querySelector('#side').hidden");console.log('boutons',await G[0].textContent('#next'),'/',await G[1].textContent('#next'));
await G[1].click('#next');await T.waitForTimeout(700);console.log('après « Fermer » de Marius, récap télé affiché :',await T.isVisible('#side'));
await wait(T,"document.querySelector('#side').hidden");console.log('le robot repart tout seul, mises :',await T.evaluate(()=>__t.S.bets.length));
await G[0].close();await wait(T,"document.querySelectorAll('.tvp').length===3");for(const p of G.slice(1)){await wait(p,"__t.net.pending.ph==='bet'");await tap(p,'s2')}await wait(T,'__t.S.round===2');console.log('premier arrivé parti, la partie continue');
console.log('croupier Blender sur vieille télé :',await T.evaluate(()=>__t.modeles()));console.log('niveau',await T.evaluate(()=>__t.LV()),'erreurs',errs);process.exit()})().catch(e=>{console.log('ÉCHEC',e.message);process.exit(1)});