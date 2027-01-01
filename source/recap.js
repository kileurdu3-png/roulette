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
const T=await open('http://localhost:8000/tv/?essai&chrono=9&attente=15&relais=ws://localhost:9001,ws://localhost:9002',1920,1080,'table');await T.waitForTimeout(1500);
const link='http://'+await T.textContent('#tvu'),wait=(p,f)=>p.waitForFunction(f,null,{timeout:25000}),G=[];
for(const n of['Ana','Bob','Cléo']){const p=await open(link,390,760,n);await p.fill('#nm',n);await p.click('#ok');await wait(p,'__t.S.active>0');G.push(p)}
const tap=(p,k)=>p.evaluate(k=>{const q=__t.cells[k],[x,y]=__t.xy(q.x+q.w/2,q.y+q.h/2);for(const e of['pointerdown','pointerup'])document.querySelector('#gl').dispatchEvent(new PointerEvent(e,{clientX:x,clientY:y,pointerId:1,pointerType:'touch'}))},k);
const vu=p=>p.isVisible('#side'),liste=(p,q)=>p.evaluate(q=>[...document.querySelectorAll(q+' .res')].map(d=>d.children[1].textContent+' '+[...d.querySelectorAll('.bilan b')].map(b=>b.getAttribute('aria-label')).join(' + ')).join(' | '),q);
await G[2].click('#gor');ok('avant le premier tour : '+await G[2].textContent('#gl1'),/Pas encore/.test(await G[2].textContent('#gl1')));await G[2].click('#no');
const miser=async n=>{await T.evaluate(n=>__t.force(n),n);await tap(G[0],'n33');await tap(G[1],'s2');await tap(G[1],'s2');await wait(T,'__t.S.bets.length===3')},fini=async()=>{for(const p of[T,...G])await wait(p,"!document.querySelector('#side').hidden")};
await miser(33);await fini();const t0=Date.now();
ok('télé : '+await T.textContent('#next'),/dans 1[345] s/.test(await T.textContent('#next'))&&await T.isDisabled('#next'));await T.screenshot({path:'r1.png'});await G[0].screenshot({path:'r2.png'});
await G[0].evaluate(()=>{__t.net.conns.forEach(c=>{for(const a of['next','spin','pause'])c.publish(__t.net.base+'/jeu',JSON.stringify({m:a+Math.random(),c:JSON.parse(localStorage.getItem('roulette-moi')).cid,t:'cmd',a}))})});await T.keyboard.press('Enter');await T.waitForTimeout(700);ok('aucun joueur ne peut couper les 15 secondes',await vu(T));
await G[1].click('#next');ok('un joueur ferme son résultat',!(await vu(G[1])));
await G[1].click('#gor');await G[1].waitForTimeout(400);ok('et revoit qui boit quoi : '+await liste(G[1],'#gl1'),/^Toi bois 2 gorgées \| Ana donne 35 gorgées$/.test(await liste(G[1],'#gl1')));await G[1].screenshot({path:'r3.png'});
await wait(T,"document.querySelector('#side').hidden");const d=(Date.now()-t0)/1000;ok('tour suivant parti tout seul après '+d.toFixed(1)+' s',d>=14&&d<16.5);for(const p of G)await wait(p,"document.querySelector('#side').hidden&&!__t.net.busy");
await miser(1);await wait(G[1],"document.body.classList.contains('roule')||!document.querySelector('#side').hidden");ok('la liste reste ouverte pendant le lancer',await G[1].isVisible('#gl1'));await G[1].click('#no');ok('bouton Gorgées présent pendant le lancer',await G[1].isVisible('#gor'));await G[1].screenshot({path:'r4.png'});await fini();
await wait(G[2],'!__t.net.busy');await G[2].click('#gor');ok('total de la soirée : '+await liste(G[2],'#gl2'),/Ana donne 35 gorgées \+ boit 1 gorgée/.test(await liste(G[2],'#gl2'))&&/Bob donne 2 gorgées \+ boit 2 gorgées/.test(await liste(G[2],'#gl2')));
const der=await G[2].textContent('#g1');await G[2].click('#av');ok('tour d’avant : '+der+' puis '+await G[2].textContent('#g1')+' : '+await liste(G[2],'#gl1'),/: 1 rouge/.test(der)&&/Tour 1 : 33 noir/.test(await G[2].textContent('#g1'))&&/Bob boit 2/.test(await liste(G[2],'#gl1'))&&await G[2].isDisabled('#av'));await G[2].screenshot({path:'r5.png'});await G[2].click('#ap');ok('retour au dernier tour',await G[2].textContent('#g1')===der);await G[2].click('#no');
await G[0].close();await wait(T,"document.querySelector('#side').hidden");ok('premier joueur parti pendant le résultat, la partie repart quand même',1);
const N=await open(link,390,760,'nouveau');await N.fill('#nm','Dan');await N.click('#ok');await wait(N,'__t.S.active>0');await N.click('#gor');ok('un nouveau joueur voit aussi les gorgées',/Ana/.test(await liste(N,'#gl2')));
ok('aucune erreur '+errs.join(' ; '),!errs.length);process.exit()})().catch(e=>{console.log('ÉCHEC',e.message);process.exit(1)});