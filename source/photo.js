// photographie les modèles du jeu, sans réseau : node photo.js <préfixe> [tv]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');
const pre=process.argv[2]||'avant',TV=process.argv[3]==='tv',exe=process.env.CHROME;
(async()=>{
const srv=http.createServer((q,r)=>{let f='roulette'+decodeURIComponent(new URL(q.url,'http://x').pathname);if(f.endsWith('/'))f+='index.html';if(!fs.existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',{'.html':'text/html','.js':'text/javascript','.mp3':'audio/mpeg','.glb':'model/gltf-binary'}[path.extname(f)]||'font/woff');r.end(fs.readFileSync(f))}).listen(0);
const port=srv.address().port,b=await chromium.launch({executablePath:exe||undefined,args:['--use-angle=d3d11','--enable-gpu','--ignore-gpu-blocklist']}),errs=[];
const c=await b.newContext({viewport:{width:1600,height:900}}),p=await c.newPage();
p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
await p.route('https://cdn.jsdelivr.net/npm/**',r=>{const f='node_modules/'+new URL(r.request().url()).pathname.slice(5).replace(/(.)@[\d.]+\//,'$1/');if(!fs.existsSync(f)){errs.push('absent '+f);return r.abort()}
 r.fulfill({body:fs.readFileSync(f),contentType:{'.js':'text/javascript','.css':'text/css','.woff2':'font/woff2','.woff':'font/woff'}[path.extname(f)],headers:{'access-control-allow-origin':'*'}})});
await p.goto(`http://localhost:${port}/${TV?'tv/':''}?essai&relais=ws://localhost:9`);await p.waitForFunction('window.__t',null,{timeout:30000});
await p.waitForFunction('!window.__t.modeles||window.__t.modeles()',null,{timeout:20000}).catch(()=>errs.push('modèles non chargés'));await p.waitForTimeout(1200);
console.log(await p.evaluate(()=>{const g=document.querySelector('#gl').getContext('webgl2')||document.querySelector('#gl').getContext('webgl');const d=g&&g.getExtension('WEBGL_debug_renderer_info');return d?g.getParameter(d.UNMASKED_RENDERER_WEBGL):'?'}));
const photo=async n=>{await p.waitForTimeout(500);await p.screenshot({path:`photos/${pre}-${n}.jpg`,type:'jpeg',quality:88})};
fs.mkdirSync('photos',{recursive:true});
// des mises de plusieurs couleurs
await p.evaluate(()=>{const S=__t.S;S.players=['#2f7bd9','#e0483c','#e59a14','#19a974'].map((c,i)=>({id:i+1,name:['Ana','Bob','Cléo','Dan'][i],chips:0,bought:0,color:c}));S.active=1;S.bets=[];
 const m=(pid,k,amt)=>{const q=__t.cells[k],s=__t.spotAt(q.x+q.w/2,q.y+q.h/2);S.bets.push({pid,id:s.id,nums:s.nums,pay:s.pay,x:s.x,y:s.y,amt})};m(1,'n17',5);m(2,'n20',3);m(3,'s2',5);m(4,'dz1',4);m(1,'n32',2);m(2,'s3',5);m(3,'n8',1);dispatchEvent(new Event('resize'));document.querySelector('.val').click()});await photo('tapis');
await p.evaluate(()=>{__t.shot(17,.35,'wheel')});await photo('roue');
await p.evaluate(()=>{__t.shot(17,1,'close')});await photo('bille');
for(const[n,t,s]of[['dos',.3],['face',1.6],['penche',2.6],['lance',3.4],['dore',1.6,1]]){await p.evaluate(([t,s])=>__t.cine(t,s),[t,s]);await photo('croupier-'+n)}
console.log('triangles et dessins',await p.evaluate(()=>JSON.stringify(__t.dessin())),'croupier',await p.evaluate(()=>__t.modeles()));console.log('erreurs',errs);await b.close();srv.close();process.exit()})().catch(e=>{console.log('ÉCHEC',e.message);process.exit(1)});
