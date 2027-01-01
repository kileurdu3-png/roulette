// version télé : un seul paquet, traduit pour les vieux navigateurs Samsung (2017 et après)
const fs=require('fs'),es=require('esbuild'),babel=require('@babel/core');
const h=fs.readFileSync('roulette/index.html','utf8');fs.mkdirSync('roulette/tv',{recursive:true});fs.mkdirSync('tvsrc',{recursive:true});
const i=h.indexOf('<script type="module">'),js=h.slice(i+22,h.lastIndexOf('</script>')).replace(/import \* as THREE from '[^']+';/,'const THREE=window.TROIS;');
// les bibliothèques changent rarement : traduites une fois, puis gardées dans tvsrc
const noms=[...new Set([...js.matchAll(/THREE\.([A-Z]\w*)/g)].map(m=>m[1]))].sort();
fs.writeFileSync('tvsrc/poly.js',`import 'core-js/stable';window.ROULETTE_TV=1;
var E=Element.prototype;function n(x){return typeof x==='string'?document.createTextNode(x):x}
if(!E.append)E.append=function(){for(var i=0;i<arguments.length;i++)this.appendChild(n(arguments[i]))};
if(!E.prepend)E.prepend=function(){for(var i=arguments.length;i--;)this.insertBefore(n(arguments[i]),this.firstChild)};
if(!E.replaceChildren)E.replaceChildren=function(){while(this.firstChild)this.removeChild(this.firstChild);this.append.apply(this,arguments)};
if(!E.remove)E.remove=function(){this.parentNode&&this.parentNode.removeChild(this)};
if(!CanvasRenderingContext2D.prototype.roundRect)CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h,r){this.moveTo(x+r,y);this.arcTo(x+w,y,x+w,y+h,r);this.arcTo(x+w,y+h,x,y+h,r);this.arcTo(x,y+h,x,y,r);this.arcTo(x,y,x+w,y,r);this.closePath()};
if(!window.AbortController){window.AbortController=function(){this.signal={aborted:false,addEventListener:function(){},removeEventListener:function(){}}};window.AbortController.prototype.abort=function(){this.signal.aborted=true}}
if(!window.queueMicrotask)window.queueMicrotask=function(f){Promise.resolve().then(f)};`);
fs.writeFileSync('tvsrc/libs.js',`import * as m from 'mqtt/dist/mqtt.min';import qrcode from 'qrcode-generator';window.mqtt=[m,m.default,m.default&&m.default.default,window.mqtt].filter(function(x){return x&&x.connect})[0];window.qrcode=qrcode;`);
fs.writeFileSync('tvsrc/jeu.js',js);fs.writeFileSync('tvsrc/bib.js',`import './poly.js';import './libs.js';import {${noms}} from 'three';window.TROIS={${noms}};`);
const colle=(e,o)=>{es.buildSync({entryPoints:['tvsrc/'+e],bundle:true,format:'iife',outfile:'tvsrc/'+o,logLevel:'error',define:{global:'window'}});return fs.readFileSync('tvsrc/'+o,'utf8')};
const traduit=t=>babel.transformSync(t,{configFile:false,assumptions:{setClassMethods:true,iterableIsArray:false,noDocumentAll:true,setPublicClassFields:true,superIsCallableConstructor:true},babelrc:false,minified:true,comments:false,sourceType:'script',plugins:[({types:t})=>({visitor:{BigIntLiteral(p){p.replaceWith(t.callExpression(t.identifier('Number'),[t.stringLiteral(String(p.node.value))]))}}})],presets:[['@babel/preset-env',{targets:{chrome:'47'},modules:false}]]}).code;
const bib=colle('bib.js','bib-colle.js'),cle='tvsrc/bib-'+require('crypto').createHash('sha1').update(bib+'chrome47').digest('hex').slice(0,12)+'.js';
if(!fs.existsSync(cle))fs.writeFileSync(cle,traduit(bib));
fs.writeFileSync('roulette/tv/app.js',fs.readFileSync(cle,'utf8')+'\n'+traduit(colle('jeu.js','jeu-colle.js')));
// feuille de style sans variables ni raccourcis récents
let css=h.match(/<style>([\s\S]*?)<\/style>/)[1].replace(/var\(--laiton\)/g,'#d8b26a').replace(/var\(--ivoire\)/g,'#f6ecd4').replace(/var\(--nuit\)/g,'rgba(14,9,6,.88)').replace(/([;{])inset:0/g,'$1top:0;right:0;bottom:0;left:0').replace(/min\(11vw,13vh\)/,'8vw').replace(/min\(([^,()]+),[^)]*\)/g,'$1').replace(/\n[^\n]*:focus-visible[^\n]*/g,'');
const V=n=>'node_modules/@fontsource/'+n;let ff='';for(const[n,f,w]of[['yeseva-one','Yeseva One',400],['alegreya-sans','Alegreya Sans',500],['alegreya-sans','Alegreya Sans',800]]){const x=`${n}-latin-${w}-normal.woff`;fs.copyFileSync(`${V(n)}/files/${x}`,'roulette/tv/'+x);ff+=`@font-face{font-family:"${f}";font-weight:${w};src:url(${x}) format("woff")}\n`}
let body=h.slice(h.indexOf('<body>'),i);
fs.writeFileSync('roulette/tv/index.html',`<!DOCTYPE html>\n<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Roulette sur la télé</title><style>\n${ff}${css}</style></head>${body}<div id="attente" style="position:fixed;left:0;bottom:0;padding:20px;font-size:20px">Chargement de la table…</div>
<script>window.onerror=function(m,u,l){var a=document.getElementById('attente');if(a)a.textContent='Cette télé ne peut pas afficher le jeu ('+m+')'}</script>
<script src="app.js?${Date.now()}"></script><script>if(window.ROULETTE_PRET){var a=document.getElementById('attente');a.parentNode.removeChild(a)}</script></body></html>`);
console.log('app.js',(fs.statSync('roulette/tv/app.js').size/1e6).toFixed(2),'Mo');
