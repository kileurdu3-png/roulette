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
const U='http://localhost:8000/?essai&relais=ws://localhost:9001,ws://localhost:9002';
const T=await open(U,960,540,'table');await T.click('#inv');await T.waitForTimeout(2500);await T.screenshot({path:'g1.png'});
const link=await T.textContent('#u');console.log(link);await T.click('#no');
const noms=['Anthony','Marius','Zoé','Paul'],G=[];
for(const n of noms){const p=await open(link,412,780,n);await p.fill('#nm',n);await p.click('#ok');G.push(p)}
const wait=(p,f,a)=>p.waitForFunction(f,a,{timeout:60000});
await wait(T,'__t.S.players.length===4');for(const p of G)await wait(p,'__t.S.active>0&&__t.S.players.length===4');await T.evaluate(()=>{__t.S.max=5;__t.push(true)});for(const p of G)await wait(p,'__t.S.max===5');console.log('6 invités à table');
const tap=(p,k)=>p.evaluate(k=>{const q=__t.cells[k],[x,y]=__t.xy(q.x+q.w/2,q.y+q.h/2);for(const e of['pointerdown','pointerup'])document.querySelector('#gl').dispatchEvent(new PointerEvent(e,{clientX:x,clientY:y,pointerId:1,pointerType:'touch'}))},k);
const val=(p,v)=>p.evaluate(v=>document.querySelector('.val[data-v="'+v+'"]').click(),v);

const res=p=>p.evaluate(()=>[...document.querySelectorAll('.res')].map(d=>d.children[1].textContent+' '+[...d.querySelectorAll('.bilan b')].map(b=>b.getAttribute('aria-label')).join(' + ')).join(' | '));
const go=async n=>{await T.waitForTimeout(1500);await T.screenshot({path:'m1.png'});await G[0].screenshot({path:'m2.png'});await T.evaluate(n=>__t.force(n),n);await T.click('#spin');for(const p of [T,...G])await wait(p,"!document.querySelector('#side').hidden");await T.waitForTimeout(700)};
await val(G[0],1);await tap(G[0],'n32');await val(G[0],2);await tap(G[0],'s3');           // 1 sur le 32, 2 sur noir
await val(G[1],3);await tap(G[1],'s2');await tap(G[1],'s2');                                // 3 puis 3 : plafonné à 5
await val(G[2],2);await tap(G[2],'dz2');await val(G[2],'v');await tap(G[2],'s3');await tap(G[2],'s3');await val(G[1],'v');await tap(G[1],'n33'); // un seul verre par tour, même en insistant
await go(33);console.log('33 noir. Attendu : Marius donne 5 verres (plafond) + boit 5 gorgées, Zoé donne 4 gorgées + 1 verre, Anthony donne 2 + boit 2 (1 perdu sur un numéro, ×2)\n ->',await res(T));console.log('   téléphone Anthony :',await res(G[0]));
await T.screenshot({path:'m3.png'});await G[0].screenshot({path:'m4.png'});await T.click('#next');for(const p of G)await wait(p,"document.querySelector('#side').hidden&&!__t.net.busy&&!__t.S.bets.length");
console.log('mises remises à zéro partout');
await T.evaluate(()=>{__t.S.cote=0;__t.push(true)});await T.waitForTimeout(800);await val(G[0],1);await tap(G[0],'n32');await G[1].click('#rebet');
await go(32);console.log('sans multiplicateur, 32 rouge. Attendu : Anthony donne 1, Marius donne 5 + boit 1 verre\n ->',await res(T));
await T.click('#next');for(const p of G)await wait(p,"document.querySelector('#side').hidden&&!__t.net.busy&&!__t.S.bets.length");await T.evaluate(()=>{__t.S.cote=.5;__t.push(true)});await wait(G[1],'__t.S.cote===.5');await val(G[0],2);await tap(G[0],'n32');await val(G[1],3);await tap(G[1],'dz2');
await go(32);console.log('moitié, 32 rouge. Attendu : Anthony donne 5, Marius donne 3\n ->',await res(T));
console.log('erreurs',errs);process.exit()})().catch(e=>{console.log('ÉCHEC',e.message);process.exit(1)});