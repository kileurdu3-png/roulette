// une table + 6 invités, avec un vrai relais local
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');
const {Aedes}=require('aedes'),{WebSocketServer,createWebSocketStream}=require('ws');
(async()=>{
const br=Aedes.createBroker?await Aedes.createBroker():new Aedes();
const mk=port=>{const h=http.createServer(),w=new WebSocketServer({server:h,handleProtocols:()=>'mqtt'});w.on('connection',(s,r)=>{const st=createWebSocketStream(s);st.on('error',()=>{});br.handle(st,r)});h.listen(port);return h};
mk(9001);mk(9002); // deux relais = chaque message arrive en double
http.createServer((q,r)=>{if(q.url.includes('mp3')){r.end();return}r.setHeader('content-type','text/html');r.end(fs.readFileSync('roulette/index.html'))}).listen(8000);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),errs=[];
const open=async(url,w,h,nom)=>{const c=await b.newContext({viewport:{width:w,height:h}});const p=await c.newPage();p.on('pageerror',e=>errs.push(nom+': '+e.message));p.on('console',m=>['error','warning'].includes(m.type())&&!/GL Driver|GPU stall|WebGL/.test(m.text())&&errs.push(nom+': '+m.text()));
 await p.route('https://cdn.jsdelivr.net/npm/**',r=>{const f='node_modules/'+new URL(r.request().url()).pathname.slice(5).replace(/(.)@[\d.]+\//,'$1/');if(!fs.existsSync(f)){errs.push('absent '+f);return r.abort()}
 r.fulfill({body:fs.readFileSync(f),contentType:{'.js':'text/javascript','.css':'text/css','.woff2':'font/woff2','.woff':'font/woff'}[path.extname(f)],headers:{'access-control-allow-origin':'*'}})});
 await p.goto(url);await p.waitForFunction('window.__t',null,{timeout:90000});return p};
const U='http://localhost:8000/?essai&chrono=12&attente=15&relais=ws://localhost:9001,ws://localhost:9002';
const T=await open(U,960,540,'table');await T.click('#inv');await T.waitForTimeout(2500);await T.screenshot({path:'g1.png'});
const link=await T.textContent('#u');console.log(link);await T.click('#no');

const noms=['Diane','Léo'],G=[];for(const n of noms){const p=await open(link,412,780,n);await p.fill('#nm',n);await p.click('#ok');G.push(p)}
const wait=(p,f)=>p.waitForFunction(f,null,{timeout:40000});for(const p of G)await wait(p,'__t.S.active>0');
const tap=(p,k)=>p.evaluate(k=>{const q=__t.cells[k],[x,y]=__t.xy(q.x+q.w/2,q.y+q.h/2);for(const e of['pointerdown','pointerup'])document.querySelector('#gl').dispatchEvent(new PointerEvent(e,{clientX:x,clientY:y,pointerId:1,pointerType:'touch'}))},k);
const c=p=>p.evaluate(()=>{const e=document.querySelector('#chrono');return e.hidden?'-':e.textContent});
console.log('avant mise',await c(T));await tap(G[0],'n17');await T.waitForTimeout(2500);console.log('table / téléphones',await c(T),await c(G[0]),await c(G[1]));
await T.screenshot({path:'c1.png'});await G[0].screenshot({path:'c2.png'});
await T.click('#chrono');await T.waitForTimeout(1500);console.log('pause',await c(T),await c(G[0]));await T.click('#chrono');
await wait(T,'__t.S.round===1');console.log('lancé tout seul');for(const p of [T,...G])await wait(p,'__t.S.hist.length===1');
await T.waitForTimeout(9000);console.log('récap toujours affiché :',await T.isVisible('#side'),await T.evaluate(()=>__t.net.phase));for(const p of G)await wait(p,"!document.querySelector('#chrono').hidden");console.log('reparti sans toucher à rien');
await T.waitForTimeout(1000);console.log('minuteur reparti',await c(T),await c(G[0]));
await T.waitForTimeout(14000);console.log('sans mise : tour',await T.evaluate(()=>__t.S.round),'minuteur',await c(T));
await T.waitForTimeout(500);await tap(G[0],'n5');await tap(G[1],'s2');await wait(T,'__t.T.vite||__t.S.round===2');console.log('tous ont misé, reste',await c(T));await wait(T,'__t.S.round===2');console.log('2e lancer ok');
console.log('erreurs',errs);process.exit()})().catch(e=>{console.log('ÉCHEC',e.message);process.exit(1)});
