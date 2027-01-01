HEAD = r'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>Roulette des gorgées</title>
<meta name="claude:search" content="Roulette de casino européenne en 3D, à un zéro, pour une soirée entre amis sur la télé. Chacun rejoint la table en scannant le QR code et pose ses jetons sur le tapis vert, puis on lance la roue en bois et laiton. On mise des gorgées : qui gagne les donne, qui perd les boit. Récapitulatif à chaque tour.">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/yeseva-one@YV/latin-400.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/alegreya-sans@AV/latin-500.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/alegreya-sans@AV/latin-800.css">
<style>
:root{--laiton:#d8b26a;--ivoire:#f6ecd4;--nuit:rgba(14,9,6,.82)}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
html,body{touch-action:pan-x pan-y;overscroll-behavior:none;-webkit-text-size-adjust:100%}button{touch-action:manipulation}
[hidden]{display:none!important}
html,body{height:100%;overflow:hidden;background:#0b0705;color:var(--ivoire);font:500 16px "Alegreya Sans",sans-serif}
#gl{position:fixed;inset:0;width:100%;height:100%;display:block;touch-action:none}
#shade{position:fixed;inset:0;pointer-events:none;background:linear-gradient(rgba(8,5,3,.72),transparent 24%,transparent 76%,rgba(8,5,3,.8)),radial-gradient(ellipse at 50% 50%,transparent 58%,rgba(5,3,2,.6))}
#ui{position:fixed;left:0;top:0;transform-origin:0 0;pointer-events:none}
#ui button,#ui .pl{pointer-events:auto}
button{font:inherit;color:inherit;cursor:pointer;background:var(--nuit);border:1px solid rgba(216,178,106,.55);border-radius:3px}
button:active{background:var(--laiton);color:#1a1006}
button:focus-visible,.pl:focus-visible{outline:2px solid #fff;outline-offset:2px}
.y{font-family:"Yeseva One",Georgia,serif}
#players{position:absolute;left:12px;right:12px;top:8px;height:58px;display:flex;gap:6px;overflow-x:auto;scrollbar-width:none}
.pl{flex:0 0 150px;display:grid;grid-template-columns:20px 1fr auto;column-gap:8px;align-content:center;padding:0 9px;background:var(--nuit);border:1px solid rgba(216,178,106,.28);border-radius:3px;cursor:pointer}
.pl u{width:20px;height:20px;border-radius:50%;background:var(--c);border:3px dashed #fff;align-self:center;grid-row:span 2}
.pl b{font-weight:800;font-size:15px;grid-column:2/4;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;line-height:18px}
.pl span{font-size:20px;line-height:24px}
.pl i{white-space:nowrap;font-style:normal;font-size:15px;font-weight:800;align-self:center;color:#ecd9a8}
.pl.on{border-color:var(--laiton);background:linear-gradient(#6b4a1c,#3a260d)}
.pl.on i{color:#fff}
#add{flex:0 0 92px;background:var(--laiton);color:#1a1006;font-weight:800}
#info{position:absolute;left:12px;right:12px;top:70px;height:28px;display:flex;gap:10px;align-items:center}
#label{flex:1;font-size:17px;text-shadow:0 1px 4px #000,0 0 10px #000;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hist{display:flex;gap:3px}
.hist em{font-style:normal;width:26px;height:26px;border-radius:2px;display:grid;place-items:center;font-size:14px}
.hist em:first-child{outline:2px solid var(--laiton)}
.r{background:#a3182a}.n{background:#15110f}.g{background:#0b7a48}
#info button{height:28px;padding:0 10px;font-size:14px}
#bar{position:absolute;left:12px;right:12px;bottom:8px;height:66px;display:flex;align-items:center;gap:7px}
.val{width:54px;height:54px;border-radius:50%!important;border:0!important;padding:0;background:none!important;transition:transform .12s}
.val canvas{width:54px;height:54px;display:block;filter:drop-shadow(0 4px 4px rgba(0,0,0,.6))}
.val.on{transform:translateY(-7px) scale(1.08)}
.val.on canvas{filter:drop-shadow(0 0 7px #ffd98a) drop-shadow(0 6px 5px rgba(0,0,0,.7))}
.act{height:44px;padding:0 13px;font-size:16px}
#spin{margin-left:auto;height:58px;padding:0 24px;font-size:22px;color:#241505;border-color:#fff0c4;background:linear-gradient(#f3d692,#c4964a 55%,#a87a31);box-shadow:0 5px 16px rgba(0,0,0,.55),inset 0 1px 0 #fff6da}
#side{position:absolute;right:22px;top:18px;bottom:16px;width:345px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:14px 18px;background:#150d08;border:1px solid rgba(216,178,106,.55);border-radius:3px;pointer-events:auto;animation:entre .4s ease-out}
@keyframes entre{from{transform:translateX(60px);opacity:0}}
#num.r{background:#b3142a}#num.g{background:#0b8a50}#num.n{background:#000}#num{width:128px;height:128px;border-radius:50%;display:grid;place-items:center;font-size:76px;line-height:1;border:4px solid var(--laiton);box-shadow:0 0 0 5px #1a1009,0 0 0 6px var(--laiton);margin:6px 0 12px;flex:none}
#desc{font-size:19px;font-weight:800}
#results{width:100%;flex:1;overflow-y:auto;margin:8px 0}
.res{display:flex;align-items:center;gap:10px;padding:5px 4px;border-bottom:1px solid rgba(216,178,106,.2);font-size:21px;text-align:left}
.res u{width:16px;height:16px;border-radius:50%;background:var(--c);border:2px dashed #fff;flex:none}
.res span:nth-child(2){flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.res small{display:block;font-size:14px;line-height:15px;color:#cdbf9f}
.ds{display:inline-block;vertical-align:middle;background:center/contain no-repeat;position:relative;top:-.06em}.bilan .ds{margin:0 .1em 0 .2em}
s{text-decoration:none;background:none!important;display:inline-block;box-sizing:border-box;min-width:2em;padding:0 .12em;border:.36em solid transparent;color:#fff8e6;text-align:center;font-weight:800;line-height:1.2;vertical-align:middle;text-shadow:0 1px 2px rgba(0,0,0,.6);font-feature-settings:'lnum'}
s.r{border-image:url(@SYM:caser@) 32 fill}s.n{border-image:url(@SYM:casen@) 32 fill}s.g{border-image:url(@SYM:caseg@) 32 fill}
.y-losr{background-image:url(@SYM:losr@)}.y-losn{background-image:url(@SYM:losn@)}.y-m1{background-image:url(@SYM:m1@)}.y-m2{background-image:url(@SYM:m2@)}.y-m3{background-image:url(@SYM:m3@)}.y-m4{background-image:url(@SYM:m4@)}.y-m6{background-image:url(@SYM:m6@)}.y-goutte{background-image:url(@SYM:goutte@)}.y-chope{background-image:url(@SYM:chope@)}
.expl{flex-wrap:wrap}.expl .bilan{flex:0 0 100%;box-sizing:border-box;padding-left:26px}.res .expl .bilan b,.expl .bilan b{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;white-space:normal}.pq,.ef,.mot{font-style:normal}.pq{text-align:left;font-weight:500;color:#eadfc6;font-size:.88em}.pq em{font-style:normal;white-space:nowrap}.pq q{quotes:none;color:#a79a7e}.pq strong{font-weight:800;margin-right:.25em}.plus strong{color:#8fe0a8}.moins strong{color:#ffab9f}.pq small{display:inline;color:#cdbf9f;font-size:.8em}.ef{margin-left:auto;padding-left:.5em;white-space:nowrap}.ef .y-goutte{display:none}
.bilan b{display:block;text-align:right;font-weight:800;font-size:20px;line-height:25px;white-space:nowrap}
#eau{color:#9fd8ff;font-weight:800;font-size:17px;margin-bottom:8px}
.plus{color:#8df0a8}.moins{color:#ffa79c}
#next{height:50px;width:100%;font-size:20px;flex:none}
#fx{position:fixed;inset:0;width:100%;height:100%;pointer-events:none}
#shiny{position:fixed;left:0;right:0;bottom:5vh;text-align:center;font-size:min(11vw,13vh);line-height:1;color:#ffe08a;text-shadow:0 0 24px #ffb700,0 3px 0 #7a4a00;pointer-events:none;animation:pop .5s cubic-bezier(.2,1.8,.4,1)}
#shiny small{display:block;font-size:.3em;color:#fff;margin-top:.4em}
@keyframes pop{from{transform:scale(0)}}
#modal{position:fixed;inset:0;background:rgba(5,3,2,.72);z-index:20;display:flex;justify-content:center;align-items:flex-start;padding:10px;overflow:auto}
#box{background:#1c120b;border:1px solid var(--laiton);border-radius:4px;padding:16px;width:min(440px,100%);display:flex;flex-direction:column;gap:9px;font-size:17px}
#box h2{font:400 23px "Yeseva One",Georgia,serif}
#box input{font:800 18px "Alegreya Sans",sans-serif;padding:9px;background:#0c0704;color:#fff;border:1px solid rgba(216,178,106,.6);border-radius:3px;width:100%;user-select:text;-webkit-user-select:text}
#box button{min-height:42px;padding:6px 12px}
#box button.on{background:var(--laiton);color:#1a1006;font-weight:800}
.row{display:flex;gap:8px}.row>*{flex:1}
#qr canvas{display:block;width:min(300px,60vh);margin:auto;border-radius:4px}
#u{word-break:break-all;font-size:14px;text-align:center}
#info #chrono{font-size:24px;line-height:1;height:34px;min-width:74px;padding:0 10px;background:#150d08;border-color:var(--laiton)}
#info #chrono.vite{background:#b3142a;border-color:#fff;color:#fff}
.client #chrono{pointer-events:none!important}
.portrait .hist em:nth-child(n+7){display:none}
#info #inv{background:var(--laiton);color:#1a1006;font-weight:800}
#next:disabled{opacity:.6}
.client #info #gor{background:var(--laiton);color:#1a1006;font-weight:800}.client.portrait .hist em:nth-child(n+6){display:none}
#box .liste{max-height:52vh;overflow-y:auto}#box .liste .res{font-size:18px}#box .liste .bilan b{font-size:17px;line-height:21px}#box h3{font:400 18px "Yeseva One",Georgia,serif;color:var(--laiton);margin-top:4px}
.client #spin{display:none}
.client.roule #players,.client.roule #bar,.client.roule #info>*:not(#gor){display:none!important}.client.roule:not(.portrait) #info{right:auto}
.tours{display:flex;align-items:center;gap:8px}.tours h3{flex:1;text-align:center;margin:0!important}.tours button{width:46px;font-size:24px;line-height:1;padding:0!important}.tours button:disabled{opacity:.25}
.tv #next:disabled{opacity:1;background:none;border:0;color:#ffe08a}
.vol{display:flex;align-items:center;gap:12px}.vol input{flex:1;padding:0!important;accent-color:#d8b26a;height:34px}
#cotes{display:none;position:absolute;left:6px;right:6px;justify-content:space-between;font-size:14px;line-height:16px;text-align:center;color:#f1e4c4;text-shadow:0 1px 3px #000;white-space:nowrap}#cotes b{color:#ffd98a;font-weight:800}
#cotes small{display:block;font-size:.62em;line-height:1.1;font-weight:500;color:#f1e4c4}
.ver{font-size:13px;color:#a79a7e;text-align:center}
/*TV*/
.tv #cotes{display:block;top:74px;left:38%;right:14px;padding:5px 2px 7px;font-size:25px;line-height:1;white-space:normal;text-align:center;background:rgba(22,7,6,.76);border:1px solid rgba(216,178,106,.45);border-radius:14px}.tv #cotes>span{display:inline-block;margin:4px 11px;white-space:nowrap}.tv #cotes b{display:inline-block;vertical-align:middle;margin-left:8px;text-align:left;font-size:27px}.tv #cotes .ds+.ds{margin-left:3px}.tv #cotes s{font-size:22px}.hors{margin:8px 4px 2px;text-align:left;font-size:17px;line-height:21px;color:#cdbf9f}.tv .hors{margin:.9vh 0 0;font-size:1.25vw;line-height:2.5vh}.tv .foule .hors{margin-top:.4vh;font-size:1vw;line-height:2vh}.tv #cotes em{display:block;font-style:normal;font-weight:700;font-size:23px;margin:4px 0 3px}#cotes .oui{color:#8fe0a8}#cotes .non{color:#ffab9f}
#ver{position:fixed;left:14px;bottom:8px;font-size:24px;color:#ecd9a8;text-shadow:0 1px 3px #000}
.tv #gl,.tv #shade,.tv #fx{right:auto;width:74%}
.tv #players,.tv #bar,.tv #full,.tv #snd,.tv #inv,.tv #gor{display:none!important}
.tv #info{top:14px;left:38%;height:56px}.tv #label{font-size:25px}.tv #shade{background:linear-gradient(rgba(8,5,3,.5),transparent 26%)}.tv .hist em{width:36px;height:36px;font-size:20px;line-height:36px;text-align:center;margin-left:4px}.tv .hist em:nth-child(n+8){display:none}
.tv #info #chrono{font-size:42px;height:54px;min-width:124px;margin-right:10px}
.tv #shiny{right:26%}
#tv{position:fixed;top:0;right:0;bottom:0;width:26%;background:#150d08;border-left:2px solid #d8b26a;text-align:center;overflow:hidden}
#tvt{font-size:2vw;margin:1.6vh 0 1vh}#tvq canvas{height:32vh;width:32vh;display:block;margin:0 auto;border-radius:6px}
#tvu{font-size:.8vw;margin-top:.8vh;color:#cdbf9f}
#tvb{position:absolute;left:0;right:0;top:46vh;bottom:0;border-top:1px solid rgba(216,178,106,.4)}
#tvl{padding:1.4vh 1.1vw;font-size:1.5vw}
.tvp{text-align:left;position:relative;padding:.8vh 0 .5vh 2.3vw;border-bottom:1px solid rgba(216,178,106,.18);font-size:1.3vw;line-height:1.22;color:#b9ab8c;overflow:hidden}
.tvp u{position:absolute;left:.1vw;top:1.15vh;width:2.4vh;height:2.4vh;border-radius:50%}
.tvp b{font-weight:800;color:#f1e4c4;font-size:1.4vw}.tvp i,.tvp em{font-style:normal}.tvp i{color:#a79a7e;margin-left:.6vw}.tvp em{display:inline-block;white-space:nowrap;margin:0 .45vw .3vh 0;font-size:1.25vw}.tvp s+s{margin-left:-.1em}.tvp s+.ds{margin-left:.15em}
#tvl.serre .tvp{padding-top:.45vh;padding-bottom:.2vh;line-height:1.1}#tvl.serre .tvp em{font-size:1.02vw}#tvl.serre .tvp b{font-size:1.2vw}#tvl.serre .tvp u{top:.6vh}
#tvl.deux .tvp{float:left;width:48%;margin-right:2%;padding:.3vh 0 0 1.5vw;line-height:2.1vh;box-sizing:border-box}#tvl.deux .tvp b{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:1.1vw}#tvl.deux .tvp i{display:block;margin:0 -1vw 0 0}#tvl.deux .tvp em{font-size:.84vw;margin:0 .25vw .3vh 0}#tvl.deux .tvp s{line-height:1.05;min-width:1.9em}#tvl.deux .tvp u{width:1.9vh;height:1.9vh;top:.45vh}
.tv.tvres #tvb{top:0;border-top:0}
.tv .foule .res{padding:.35vh 0}.tv .foule .expl .res,.tv .foule .res span:nth-child(2){font-size:1.35vw;line-height:2.7vh}.tv .foule .bilan b{font-size:1.15vw;line-height:2.5vh}.tv .foule .mot{display:none}.tv .foule .ef .y-goutte{display:inline-block}.tv .foule .pq small{display:none}.tv .foule.deux .bilan{padding-left:.5vw}
.tv .foule.deux{-webkit-columns:2;columns:2;-webkit-column-gap:1vw;column-gap:1vw}.tv .foule.deux .res{display:block;width:auto;-webkit-column-break-inside:avoid;break-inside:avoid;padding:.25vh 0}.tv .foule.deux .res u{display:none}.tv .foule.deux .res span:nth-child(2){display:block;font-size:1.05vw;line-height:2.2vh}.tv .foule.deux .bilan{display:block}.tv .foule.deux .bilan b{font-size:.9vw;line-height:2.1vh}.tv .foule.deux strong{display:none}
.tv .foule.mini .pq{white-space:nowrap;overflow:hidden;flex:1 1 0%}.tv .foule.mini .bilan b{flex-wrap:nowrap}.tv .foule.petit .bilan b{font-size:.82vw;line-height:1.75vh}.tv .foule.petit .res span:nth-child(2){font-size:.95vw;line-height:1.9vh}.tv .foule.petit .res{padding:.1vh 0}.tv .foule.petit s{line-height:1}.tv .foule.sec .pq{display:none}
.tv #side{position:absolute;left:0;right:0;top:0;bottom:0;width:auto;border:0;background:#150d08;padding:1vh 1vw;display:block;animation:none}
.tv #num{position:absolute;left:1.2vw;top:1.6vh;width:9vh;height:9vh;font-size:5.4vh;line-height:8.2vh;margin:0;display:block;border-width:3px;box-shadow:none}
.tv #desc{margin:4vh 0 3.6vh 7vw;font-size:1.35vw;text-align:left}
.tv #results{margin:0;position:absolute;left:1vw;right:1vw;top:12.4vh;bottom:9vh;width:auto;overflow:hidden}
.tv .res{padding:.7vh 0;font-size:1.65vw}.tv .res u{margin-right:.6vw}.tv .bilan b{font-size:1.5vw;line-height:3.2vh}
.tv #eau{position:absolute;left:0;right:0;bottom:7.6vh;font-size:1.1vw;margin:0}
.tv #next{position:absolute;left:1vw;width:24vw;bottom:1.2vh;height:6vh;font-size:1.5vw;pointer-events:auto}

#rot{position:fixed;inset:0;z-index:15;background:#1c120b;display:none;place-items:center;text-align:center;padding:30px;font-size:23px;line-height:1.5}
.portrait #players{left:6px;right:6px;top:6px;height:52px}
.portrait .pl{flex-basis:140px}
.portrait #info{top:62px;left:6px;right:6px;height:58px;flex-wrap:wrap;justify-content:flex-end;gap:6px}
.portrait #label{order:3;flex:1 0 100%;text-align:center;font-size:16px}
.portrait .hist{margin-right:auto}
.portrait #full{display:none}
.portrait #bar{left:6px;right:6px;bottom:6px;height:auto;flex-wrap:wrap;justify-content:center;gap:6px}
.portrait .val{margin:0 9px}
.portrait .act{flex:1;padding:0 4px}
.portrait #spin{flex:1 0 100%;height:54px;margin:0}
.portrait #side{left:8px;right:8px;top:46%;bottom:8px;width:auto}
.portrait #num{width:96px;height:96px;font-size:58px}
@media (prefers-reduced-motion:reduce){#side{animation:none}}
</style></head><body>
<canvas id="gl"></canvas><div id="shade"></div><canvas id="fx"></canvas>
<div id="ui">
  <div id="hud">
    <div id="players"></div>
    <div id="info"><span id="label"></span><button id="chrono" class="y" hidden></button><div class="hist y" id="hist"></div><button id="gor">Gorgées</button><button id="inv" hidden>Inviter</button><button id="snd">Son</button><button id="full">Plein écran</button></div>
    <div id="cotes"></div><div id="bar"></div>
  </div>
  <div id="side" hidden><div id="num" class="y"></div><div id="desc"></div><div id="results"></div><p id="eau" hidden>Pause : un verre d'eau pour tout le monde</p><button id="next" class="y">Nouveau tour</button></div>
</div>
<div id="shiny" class="y" hidden>Croupier shiny<small>1 chance sur 50</small></div>
<div id="modal" hidden><div id="box"></div></div>
<div id="rot">Tourne ton téléphone à l'horizontale<br>pour ouvrir la table.</div>
<script type="module">
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.min.js';
'''
JS = r'''
const $=s=>document.querySelector(s), Q=new URLSearchParams(location.search), TEST=location.hash==='#essai'||Q.has('essai');
// #t-CODE : on est un invité sur son téléphone. Sinon : on est la table (celle qu'on montre à la télé).
const TV=!!window.ROULETTE_TV||Q.has('tv'), VW=()=>TV?Math.round(innerWidth*.74):innerWidth, BASE=location.pathname.replace(/tv\/(index\.html)?$/,'');
const CLIENT=TV?null:(location.hash.match(/^#t-([A-Z0-9]{6})$/)||[])[1]||null, WEB=!/claude/.test(location.hostname)&&(location.protocol!=='file:');
addEventListener('hashchange',()=>location.reload());
if(CLIENT)document.body.classList.add('client');if(TV)document.body.classList.add('tv');
const ORDER=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26];
const RED=new Set([1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]);
const COLORS=['#2f7bd9','#e0483c','#e59a14','#8b4fd1','#19a974','#e2569c','#14a7b8','#8a6b4a','#6c7a89','#9aa81a','#f26b1d','#3d4bc4'];
const VERSION='@VERSION@',VALUES=[1,2,3,5],VERRE='v',JETONS=[...VALUES,VERRE], gg=n=>n+(n>1?' gorgées':' gorgée'), vv=n=>n+(n>1?' verres':' verre')+' cul sec', qte=(g,v)=>[g?gg(g):'',v?vv(v):''].filter(x=>x).join(' et ');
const col=n=>n===0?'g':RED.has(n)?'r':'n', HEX={r:'#8e0f20',n:'#0d0a09',g:'#06603a'};
const F='"Yeseva One",Georgia,serif', FS='"Alegreya Sans",sans-serif', STEP=Math.PI*2/37;

/* ---------- partie et jetons ---------- */
let S={players:[],active:0,value:1,bets:[],last:[],hist:[],nextId:1,sound:!CLIENT,max:2,cote:1,verre:true,vm:35,ve:80,round:0,tours:[],tot:{}};
if(!CLIENT)try{const s=JSON.parse(localStorage.getItem((TV?'roulette-tv':'roulette2')));if(s&&Array.isArray(s.players))S=Object.assign(S,s)}catch(e){}
const save=()=>{if(CLIENT)return;push();try{localStorage.setItem((TV?'roulette-tv':'roulette2'),JSON.stringify(S))}catch(e){}};
// on entre dans la partie seulement avec le QR code : sans téléphone, pas de place à table (et le joueur "k", ajouté par erreur, est retiré une fois)
if(!CLIENT&&!TEST){S.players=S.players.filter(p=>p.cid&&(S.qr||p.name.trim().toLowerCase()!=='k'));S.qr=1;if(!S.vrais){S.cote=1;S.vrais=1}if(!S.equil){S.max=2;S.equil=1} /* les soirées déjà commencées passent une fois aux vrais multiplicateurs */const reste=b=>S.players.some(p=>p.id===b.pid);S.bets=(S.bets||[]).filter(reste);S.last=(S.last||[]).filter(reste);if(!reste({pid:S.active}))S.active=S.players.length?S.players[0].id:0}
const player=id=>S.players.find(p=>p.id===id);
const staked=id=>S.bets.filter(b=>b.pid===id&&!b.v).reduce((a,b)=>a+b.amt,0), verres=id=>S.bets.filter(b=>b.pid===id&&b.v).length, joue=id=>S.bets.some(b=>b.pid===id);
S.players.forEach(p=>{p.chips=p.bought=0});
// seule porte d'entrée d'une mise : jamais plus que le maximum de gorgées par tour
const room=p=>Math.max(0,S.max-staked(p.id));
// un seul verre par joueur et par tour
function bet(p,b,amt,v){if(v){if(!S.verre||verres(p.id))return false;S.bets.push({pid:p.id,id:b.id,nums:b.nums,pay:b.pay,x:b.x,y:b.y,amt:1,v:1});return true}
  amt=Math.floor(amt);if(!(amt>0)||amt>room(p))return false;S.bets.push({pid:p.id,id:b.id,nums:b.nums,pay:b.pay,x:b.x,y:b.y,amt});return true}
const net={conns:[],seen:new Set(),vu:{},t0:Date.now(),v:0,last:0,phase:'bet',n:0,D:60,timer:0};
// ce que rapporte une mise gagnée : les vrais rapports de la roulette (35 pour un numéro, 17, 11, 8, 5, 2, puis 1), entiers ou de moitié ; 0 = sans multiplicateur
const RAPPORT={1:5,2:4,3:3.5,4:3,6:2.5,12:2,18:1} /* numéros couverts : multiplicateur, du plus risqué au plus sûr */, mult=b=>S.cote?RAPPORT[b.nums.length]*S.cote:1, perte=b=>S.cote?(b.nums.length>6?1:2)*S.cote:1, prix=(b,g)=>b.amt*(g?mult(b):b.v?1:perte(b)) /* perdu : on boit sa mise, doublée de 1 à 6 numéros ; un verre reste un verre */, fois=n=>'×'+(''+n).replace('.',','), VMAX=5, donne=l=>[Math.ceil(l[0]),Math.ceil(l[1]),Math.min(VMAX,Math.ceil(l[2])),l[3]];
let spinning=false, forced=null, marker=null;

/* ---------- son ---------- */
let ac=null,roll=null;
function audio(){try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();if(ac.state==='suspended')ac.resume()}catch(e){}return ac}
let gfx=null;function sortie(){if(!gfx){gfx=ac.createGain();gfx.connect(ac.destination)}gfx.gain.value=S.ve/80;return gfx}
let mus=null;function musique(){if(CLIENT)return;if(!mus){mus=new Audio(BASE+'musique.mp3');mus.loop=true;mus.preload='auto'}
  mus.volume=Math.min(1,Math.pow(S.vm/100,1.5));if(S.sound&&S.vm>0){if(mus.paused){const p=mus.play();if(p&&p.catch)p.catch(()=>{})}}else mus.pause()}
for(const e of['pointerdown','mousedown','touchend','keydown'])addEventListener(e,()=>{if(!CLIENT&&(!mus||mus.paused))musique()});
function tone(f,d,type='sine',v=.15,delay=0){
  if(!S.sound||!audio())return;const t=ac.currentTime+delay,o=ac.createOscillator(),g=ac.createGain();
  o.type=type;o.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+d);o.connect(g).connect(sortie());o.start(t);o.stop(t+d)}
const sChip=()=>{tone(2300,.05,'triangle',.16);tone(3700,.05,'triangle',.1,.03);tone(2900,.04,'triangle',.07,.07)};
const sTick=v=>{tone(1700+Math.random()*700,.03,'triangle',v);tone(420,.03,'sine',v*.6)};
const sWin=()=>[523,659,784,1047,1319].forEach((f,i)=>{tone(f,.6,'triangle',.13,i*.09);tone(f*2,.4,'sine',.05,i*.09)});
const sLose=()=>[330,262,196].forEach((f,i)=>tone(f,.4,'sine',.14,i*.14));
function rollStart(){if(!S.sound||!audio())return;const b=ac.createBuffer(1,ac.sampleRate*2,ac.sampleRate),d=b.getChannelData(0);let l=0;for(let i=0;i<d.length;i++){l=l*.92+(Math.random()*2-1)*.08;d[i]=l*6}
  const s=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain();s.buffer=b;s.loop=true;f.type='bandpass';f.frequency.value=900;f.Q.value=1.2;g.gain.value=.16;s.connect(f).connect(g).connect(sortie());s.start();roll={s,f,g}}
const rollSet=v=>{if(roll){roll.g.gain.value=.16*v;roll.f.frequency.value=350+700*v}};
const rollStop=()=>{if(roll){try{roll.s.stop()}catch(e){}roll=null}};

/* ---------- géométrie du tapis (en unités de dessin, 100 = 1 dans le décor) ---------- */
let portrait=false,Z,CW,RH,GH,OH,MW,MH,geo='';
const cells={},OUT=[];
const range=(a,b,f=()=>true)=>Array.from({length:b-a+1},(_,i)=>a+i).filter(f);
const outside=(key,x,y,w,h,t,k,nums,pay,name)=>{cells[key]={x,y,w,h,t,k,out:1};OUT.push({key,x,y,w,h,nums,pay,name})};
function layout(z,cw,rh,oh){
  Z=z;CW=cw;RH=rh;OH=oh;GH=rh*3;MW=z*2+12*cw;MH=GH+oh*2;OUT.length=0;
  cells.n0={x:0,y:0,w:Z,h:GH,t:'0',k:'g'};
  for(let c=0;c<12;c++)for(let r=0;r<3;r++){const n=c*3+3-r;cells['n'+n]={x:Z+c*CW,y:r*RH,w:CW,h:RH,t:''+n,k:col(n)}}
  [0,1,2].forEach(r=>outside('col'+r,Z+12*CW,r*RH,Z,RH,'2 à 1','',range(1,36,n=>n%3===(3-r)%3),2,'Colonne '+(3-r)));
  ['1 à 12','13 à 24','25 à 36'].forEach((t,i)=>outside('dz'+i,Z+i*4*CW,GH,4*CW,OH,t,'',range(i*12+1,i*12+12),2,(i+1)+(i?'e':'re')+' douzaine'));
  [['1 à 18','',range(1,18)],['Pair','',range(1,36,n=>n%2===0)],['Rouge','r',range(1,36,n=>RED.has(n))],['Noir','n',range(1,36,n=>!RED.has(n))],['Impair','',range(1,36,n=>n%2===1)],['19 à 36','',range(19,36)]]
   .forEach((o,i)=>outside('s'+i,Z+i*2*CW,GH+OH,2*CW,OH,o[0],o[1],o[2],1,o[0]));
}
layout(60,68,80,54);
// où poser les jetons d'une mise, quelle que soit la forme du tapis
function anchor(b){
  const o=OUT.find(o=>o.key===b.id);
  if(o){if(!portrait)return[o.x+(o.w>70?20:o.w/2),o.y+o.h/2+(o.w>70?0:TV?30:15)];
    return o.key[0]==='c'?[o.x+o.w/2,o.y+o.h/2-RH*.28]:[o.x+24,o.y+o.h/2]}
  const zero=b.nums[0]===0,ns=zero?b.nums.slice(1):b.nums;
  if(!ns.length)return portrait?[Z/2,GH/2-GH*.2]:[Z/2,GH/2+(TV?50:34)];
  const C=n=>Math.floor((n-1)/3),cs=[...new Set(ns.map(C))],rs=[...new Set(ns.map(n=>3-(n-C(n)*3)))],avg=a=>a.reduce((x,y)=>x+y,0)/a.length;
  const x=zero?Z:Z+(avg(cs)+.5)*CW;let y=rs.length===3?GH-1:(avg(rs)+.5)*RH;
  if(b.nums.length===1)y+=portrait?-RH*.25:TV?32:15;
  return[x,y]}
const KIND={1:'Numéro',2:'2 numéros',3:'3 numéros',4:'4 numéros',6:'6 numéros'};
function spotAt(x,y){
  const o=OUT.find(o=>x>=o.x&&x<o.x+o.w&&y>=o.y&&y<o.y+o.h);
  if(o)return{id:o.key,nums:o.nums,pay:o.pay,name:o.name,x:o.x+(o.w>70?20:o.w/2),y:o.y+o.h/2+(o.w>70?0:15),keys:[o.key,...o.nums.map(n=>'n'+n)]};
  if(x<0||y<0||y>=GH||x>=Z+12*CW)return null;
  let nums,px,py;
  if(x<Z-14){nums=[0];px=Z/2;py=GH/2+34}
  else{
    const gx=Math.max(0,(x-Z)/CW),c=Math.min(11,Math.floor(gx)),fx=x<Z?0:gx-c,gy=y/RH,r=Math.min(2,Math.floor(gy)),fy=gy-r;
    let cs=[c],rs=[r],zero=false;px=Z+(c+.5)*CW;py=(r+.5)*RH;
    const ex=portrait?.28:.22,ey=portrait?.16:.2;
    if(fx<ex){if(c>0){cs=[c-1,c];px=Z+c*CW}else{zero=true;px=Z}}else if(fx>1-ex&&c<11){cs=[c,c+1];px=Z+(c+1)*CW}
    if(r===2&&fy>1-ey){rs=[0,1,2];py=GH-1}else if(fy<ey&&r>0){rs=[r-1,r];py=r*RH}else if(fy>1-ey&&r<2){rs=[r,r+1];py=(r+1)*RH}
    if(cs.length===1&&rs.length===1&&!zero)py+=15;nums=[];cs.forEach(c=>rs.forEach(r=>nums.push(c*3+3-r)));if(zero)nums.unshift(0);
  }
  nums.sort((a,b)=>a-b);
  return{id:'p'+nums.join('-'),nums,pay:36/nums.length-1,name:KIND[nums.length]+' '+nums.join('-'),x:px,y:py,keys:nums.map(n=>'n'+n)};
}

/* ---------- décor 3D ---------- */
let renderer;
try{renderer=new THREE.WebGLRenderer({canvas:$('#gl'),antialias:true,powerPreference:'high-performance',preserveDrawingBuffer:TEST})}
catch(e){if(TEST)renderer={faux:1,capabilities:{getMaxAnisotropy:()=>1,maxTextureSize:1024},shadowMap:{},setPixelRatio(){},setSize(){},render(){}};else{$('#rot').style.display='grid';$('#rot').textContent='La 3D est bloquée sur cet appareil. Essaie avec Chrome.';throw e}}
renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.12;
renderer.shadowMap.enabled=!TV;renderer.shadowMap.type=TV?THREE.PCFShadowMap:THREE.PCFSoftShadowMap;
const scene=new THREE.Scene();scene.background=new THREE.Color('#0b0705');
const cam=new THREE.PerspectiveCamera(32,2,.1,100);
if(!renderer.faux&&!TV){ // salle à refléter : lustre chaud, appliques, une fenêtre froide
  const e=new THREE.Scene();e.background=new THREE.Color(.13,.095,.07);
  const p=(x,y,z,w,h,c,i)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(i),side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);e.add(m)};
  p(0,9,-1,7,3,'#ffdfae',4);p(-9,4,-4,1.2,6,'#ffc98a',9);p(9,4,-3,1.2,6,'#ffc98a',8);p(0,4,-10,8,1.2,'#ffd9a6',3);p(5,5,9,5,2,'#a9c4ff',3);p(-6,6,8,3,2,'#ffe8c8',4);
  for(let i=0;i<10;i++){const a=i/10*6.283;p(Math.cos(a)*4,7.5,Math.sin(a)*4,.45,.45,'#fff0d0',30)}
  const g=new THREE.PMREMGenerator(renderer);scene.environment=g.fromScene(e,.015).texture;
}
const sun=new THREE.DirectionalLight('#ffe6c0',2.5);sun.castShadow=true;sun.shadow.mapSize.set(TV?1024:2048,TV?1024:2048);sun.shadow.bias=-.0004;sun.shadow.normalBias=.015;sun.shadow.radius=5;scene.add(sun,sun.target);
function light(x,half){sun.target.position.set(x,0,0);sun.position.set(x-3.2,9,-3.6);const c=sun.shadow.camera;c.left=c.bottom=-half;c.right=c.top=half;c.near=1;c.far=20;c.updateProjectionMatrix()}
light(0,5.4);
const canvas=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);return c};
const ANI=renderer.capabilities.getMaxAnisotropy();
const tex=(c,o={})=>{const t=new THREE.CanvasTexture(c);t.colorSpace=o.data?THREE.NoColorSpace:THREE.SRGBColorSpace;t.anisotropy=ANI;if(o.rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...o.rep)}return t};
// la télé dessine lentement : hors métaux, des matières simples, avec la lumière d'ambiance de la salle relevée une fois pour toutes
const GARDE='color,map,emissive,bumpMap,side,transparent,opacity,vertexColors,depthWrite,polygonOffset,polygonOffsetFactor,polygonOffsetUnits'.split(',');
function simple(o){
  const q={},net=(o.clearcoat||0)>.2||o.roughness<.5;GARDE.forEach(k=>{if(o[k]!==undefined)q[k]=o[k]});if(o.bumpMap)q.bumpScale=o.bumpScale||1;
  if(net){const g=Math.max(.2,Math.min(.55,o.roughness||.3));q.specular=new THREE.Color('#3a3a3a');q.shininess=Math.min(160,2/Math.pow(g,4))}
  const m=net?new THREE.MeshPhongMaterial(q):new THREE.MeshLambertMaterial(q);m.envMapIntensity=o.envMapIntensity===undefined?1:o.envMapIntensity;
  m.onBeforeCompile=s=>{s.uniforms.ambiance={value:m.envMapIntensity};s.fragmentShader='uniform float ambiance;\n'+s.fragmentShader.replace('#include <aomap_fragment>','float hy=dot(normal,(viewMatrix*vec4(0.,1.,0.,0.)).xyz);reflectedLight.indirectDiffuse+=ambiance*diffuseColor.rgb*(vec3(.33,.24,.16)+hy*vec3(.435,.335,.22)+hy*hy*vec3(.255,.205,.13));')};
  return m}
// images cuites dans Blender (source/modeles/roue.py) ; les lignes sont dans l'ordre des uv
const image=(n,o={})=>{const t=renderer.faux?new THREE.Texture():new THREE.TextureLoader().load(BASE+'modeles/'+n+'.webp',()=>{wake(500);if(o.pret)o.pret(t)},undefined,()=>{if(o.rate)o.rate()});t.colorSpace=o.data?THREE.NoColorSpace:THREE.SRGBColorSpace;t.flipY=!!o.haut;t.anisotropy=o.haut?1:ANI;if(o.tour)t.wrapS=THREE.RepeatWrapping;return t};
const orT=image('or',{haut:1}),dore=()=>new THREE.MeshMatcapMaterial({matcap:orT,toneMapped:false});
const std=o=>!TV?new THREE.MeshStandardMaterial(o):!(o.metalness>.5)?simple(o):o.vertexColors?Object.assign(simple({...o,roughness:.3}),{specular:new THREE.Color('#d9a850')}):dore(), phy=o=>TV?std(o):new THREE.MeshPhysicalMaterial(o);
// matière déjà éclairée : une image, multipliée par une lumière peinte (racine carrée de la lumière, divisée par deux), avec des reflets dans sa moitié haute
const GRIS=(()=>{const t=new THREE.DataTexture(new Uint8Array([180,180,180,255]),1,1);t.needsUpdate=true;return t})();
const peint=(carte,lum,o={})=>{const d={};if(lum)d.LUM=1;if(o.eclat)d.ECLAT=1;const m=new THREE.ShaderMaterial({defines:d,uniforms:{carte:{value:carte},rep:{value:new THREE.Vector4(...(o.rep||[1,1,0,0]))},lum:{value:lum||null},rl:{value:new THREE.Vector4(...(o.rl||[1,1,0,0]))},tour:{value:0}},
  vertexShader:`uniform vec4 rep,rl;uniform float tour;varying vec2 vA,vL,vG;void main(){vA=uv*rep.xy+rep.zw;vL=uv*rl.xy+rl.zw+vec2(tour,0.);vG=vL+vec2(0.,.5);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,
  fragmentShader:`uniform sampler2D carte,lum;varying vec2 vA,vL,vG;void main(){vec4 c=texture2D(carte,vA);
#ifdef LUM
c.rgb*=texture2D(lum,vL).rgb*1.4142;
#ifdef ECLAT
vec3 g=texture2D(lum,vG).rgb;c.rgb=sqrt(c.rgb*c.rgb+g*g*2.);
#endif
#endif
gl_FragColor=c;}`});Object.assign(m,o.mat||{});return m};
const tache=()=>once('tache',()=>tex(canvas(64,64,(g,w)=>{const d=g.createRadialGradient(32,32,2,32,32,32);d.addColorStop(0,'rgba(0,0,0,.8)');d.addColorStop(.55,'rgba(0,0,0,.5)');d.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=d;g.fillRect(0,0,w,w)})));
const memo={},once=(k,f)=>memo[k]||(memo[k]=f());
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const add=(g,m,p,x=0,y=0,z=0,cast=true)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=cast;o.receiveShadow=true;p.add(o);return o};

const woodC=(a,b,d)=>canvas(1024,512,(g,w,h)=>{g.fillStyle=a;g.fillRect(0,0,w,h);for(let i=0;i<900;i++){const y=rnd()*h,k=rnd();g.strokeStyle=k<.5?b:d;g.globalAlpha=.03+rnd()*.11;g.lineWidth=.5+rnd()*5;g.beginPath();const ph=rnd()*6,am=2+rnd()*7;for(let x=0;x<=w;x+=32)g.lineTo(x,y+Math.sin(x/w*6.283*2+ph)*am);g.stroke()}});
const wood=phy({map:tex(woodC('#6a2a12','#2c0d05','#a4522a'),{rep:[4,1]}),roughness:.45,clearcoat:.3,clearcoatRoughness:.3,envMapIntensity:.45,specularIntensity:.45});
const woodD=phy({map:tex(woodC('#3c170b','#170603','#6d3016'),{rep:[3,1]}),roughness:.45,clearcoat:.5,clearcoatRoughness:.2,envMapIntensity:.65});
const brass=std({color:'#d9a441',metalness:1,roughness:.24,envMapIntensity:1.7}), brassD=std({color:'#b98632',metalness:1,roughness:.34});
const leather=std({color:'#4a0f16',roughness:.5,bumpScale:1.5,bumpMap:tex(canvas(256,256,(g,w,h)=>{g.fillStyle='#888';g.fillRect(0,0,w,h);for(let i=0;i<1500;i++){g.fillStyle=rnd()<.5?'#666':'#aaa';g.beginPath();g.arc(rnd()*w,rnd()*h,1+rnd()*3,0,7);g.fill()}}),{data:1,rep:[60,3]})});

// table : drap vert, bourrelet de cuir, liseré de bois
const X0=-12.7,X1=6.3,ZT=4.1;
const feltC=canvas(512,512,(g,w,h)=>{g.fillStyle='#0c5237';g.fillRect(0,0,w,h);for(let i=0;i<26000;i++){g.strokeStyle=rnd()<.5?'rgba(0,20,10,.16)':'rgba(130,210,165,.10)';const x=rnd()*w,y=rnd()*h,a=rnd()*6.3;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(a)*4,y+Math.sin(a)*4);g.stroke()}});
const tableM=[];
{const d=tex(feltC,{rep:[9.5,4.1],data:TV});if(TV)tableM.push(peint(d,GRIS,{rep:[9.5,4.1,0,0]}));const f=add(new THREE.PlaneGeometry(X1-X0,ZT*2),TV?tableM[0]:std({map:d,roughness:.95,envMapIntensity:.45}),scene,(X0+X1)/2,0,0,false);f.rotation.x=-Math.PI/2}
{const P=[],R=1.4,arc=(cx,cz,a)=>{for(let i=0;i<=8;i++){const t=a+i/8*Math.PI/2;P.push(new THREE.Vector3(cx+Math.cos(t)*R,0,cz+Math.sin(t)*R))}};
 arc(X1-R,ZT-R,0);arc(X0+R,ZT-R,Math.PI/2);arc(X0+R,-ZT+R,Math.PI);arc(X1-R,-ZT+R,Math.PI*1.5);
 const ring=(r,y,m,k)=>{const cx=(X0+X1)/2,pts=P.map(p=>new THREE.Vector3(cx+(p.x-cx)*k,y,p.z*(1+(k-1)*2)));add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts,true,'centripetal'),260,r,20,true),m,scene)};
 ring(.07,.03,brass,.968);ring(.36,.06,leather,1);ring(.3,-.12,woodD,1.045)}
const carpet=add(new THREE.PlaneGeometry(70,50),std({color:'#2a0a0d',roughness:1,envMapIntensity:.3}),scene,-3,-4,0,false);carpet.rotation.x=-Math.PI/2;

// tapis imprimé
const matT=tex(canvas(8,8,()=>{}),{data:TV}),SOUS={polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2};if(TV){tableM.push(peint(matT,GRIS,{mat:{...SOUS,transparent:true}}));image('table',{data:1,pret:t=>tableM.forEach(m=>{m.uniforms.lum.value=t})})}
const matM=add(new THREE.PlaneGeometry(1,1),TV?tableM[1]:std({map:matT,transparent:true,roughness:.85,envMapIntensity:.45,...SOUS}),scene,0,.003,0,false);matM.rotation.x=-Math.PI/2;
function drawMat(){
  const k=Math.min(4,renderer.capabilities.maxTextureSize/(Math.max(MW,MH)+40));
  matT.image=canvas(Math.floor((MW+40)*k),Math.floor((MH+40)*k),g=>{
    g.scale(k,k);g.translate(20,20);g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';
    Object.values(cells).forEach(c=>{const lo=c.out&&c.k,lw=portrait?c.h:c.w,lh=portrait?c.w:c.h;
      if(c.k&&!lo){g.fillStyle=HEX[c.k];g.fillRect(c.x,c.y,c.w,c.h)}
      if(!c.out){g.strokeStyle='rgba(231,207,149,.38)';g.lineWidth=1;g.strokeRect(c.x+5,c.y+5,c.w-10,c.h-10)}
      g.strokeStyle='#efe0b8';g.lineWidth=2.4;g.strokeRect(c.x,c.y,c.w,c.h);
      g.save();g.translate(c.x+c.w/2,c.y+c.h/2);if(portrait)g.rotate(-Math.PI/2);
      // chaque case porte son multiplicateur, en or : ×5 sur un numéro, ×2 sur une douzaine ou une ligne, ×1 sur rouge, noir, pair...
      const col2=c.t==='2 à 1',douz=c.out&&c.w>200,zero=c.t==='0',M=S.cote?fois(RAPPORT[!c.out?1:douz||col2?12:18]*S.cote):'';
      let dx=0,dy=2,f=!c.out?zero?48:TV?44:38:douz?34:M?25:27,mx=0,my=0,mf=24;
      if(portrait){f=c.out?27:46;if(!c.out){dx=zero?0:-lw*.15;mx=zero?lw*.16:lw*.29;my=3;mf=27}else{dy=M?-15:2;my=20;mf=27}}
      else if(zero){dy=M?-22:-14;my=22;mf=28}else if(!c.out){dy=TV?M?-38:-30:M?-19:-16;my=TV?-3:9;mf=TV?27:20;if(!TV)f=M?32:36}
      else if(douz){mx=lw*.38;my=2;mf=31}else if(M){dx=-lw*.12;mx=lw*.36;my=2;mf=26}
      if(col2&&M){dx=portrait?lw*.12:0;dy=portrait?2:-12;f=portrait?36:32}
      if(lo){const a=Math.min(M&&!portrait?46:54,lw*.46),b=Math.min(24,lh*.4);g.save();g.translate(dx,portrait?dy:0);g.fillStyle=HEX[c.k];g.beginPath();g.moveTo(-a,0);g.lineTo(0,-b);g.lineTo(a,0);g.lineTo(0,b);g.closePath();g.fill();g.strokeStyle='#e7cf95';g.lineWidth=1.5;g.stroke();g.restore();f=portrait?25:M?20:22}
      g.fillStyle=col2&&M?'#ffd98a':'#fbf3df';g.font=`${f}px ${F}`;g.fillText(col2&&M?M:c.t,dx,dy);if(M&&!col2){g.fillStyle='#ffd98a';g.font=`${mf}px ${F}`;g.fillText(M,mx,my)}g.restore()});
    g.strokeStyle='#d8b26a';g.lineWidth=1.2;g.strokeRect(-9,-9,MW+18,MH+18);
  });matT.dispose();matT.needsUpdate=true;const w=(MW+40)/100,h=(MH+40)/100,L=X1-X0;matM.scale.set(w,h,1);if(TV)tableM[1].uniforms.rl.value.set(w/L,h/ZT/2,(-w/2-X0)/L,.5-h/ZT/4)}
const wx=x=>(x-MW/2)/100, wz=y=>(y-MH/2)/100;
const glowM=new THREE.MeshBasicMaterial({color:'#ffd98a',transparent:true,opacity:.42,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4});
const winM=glowM.clone(), glows={}, pg=new THREE.PlaneGeometry(1,1);
Object.keys(cells).forEach(k=>{const m=new THREE.Mesh(pg,glowM);m.rotation.x=-Math.PI/2;m.visible=false;scene.add(m);glows[k]=m});
const placeGlows=()=>Object.entries(cells).forEach(([k,c])=>{glows[k].scale.set(c.w/100,c.h/100,1);glows[k].position.set(wx(c.x+c.w/2),.006,wz(c.y+c.h/2))});
const VALID=new Map();for(let x=1;x<MW;x+=3)for(let y=1;y<MH;y+=3){const q=spotAt(x,y);if(q)VALID.set(q.id,q)}
function highlight(sp){Object.values(glows).forEach(m=>{if(m.material===glowM)m.visible=false});if(sp)sp.keys.forEach(k=>glows[k].visible=true);wake()}

// jetons
const IMG={};for(const[n,u]of Object.entries({blanc:'@SYM:jeton-blanc@',noir:'@SYM:jeton-noir@',chope:'@SYM:chope@'})){IMG[n]=new Image();IMG[n].src=u}
const imagesPretes=Promise.all(Object.values(IMG).map(i=>new Promise(f=>{if(i.complete&&i.width)f();else i.onload=i.onerror=f})));
// le jeton sculpté dans Blender : le corps blanc moins le corps noir donne l'ombre de la couleur, le corps noir donne l'or, l'ivoire et les reflets
const ombreJ=()=>once('ombreJ',()=>canvas(256,256,g=>{g.drawImage(IMG.blanc,0,0,256,256);g.globalCompositeOperation='difference';g.drawImage(IMG.noir,0,0,256,256)}));
function chipTop(c,txt){return canvas(256,256,(g,w)=>{const m=w/2;if(IMG.noir.width){g.fillStyle=c;g.fillRect(0,0,w,w);g.globalCompositeOperation='multiply';g.drawImage(ombreJ(),0,0);g.globalCompositeOperation='lighter';g.drawImage(IMG.noir,0,0,w,w);g.globalCompositeOperation='destination-in';g.beginPath();g.arc(m,m,m-1,0,7);g.fill();g.globalCompositeOperation='source-over';g.translate(m,m)}
  else{g.translate(m,m);g.fillStyle=c;g.beginPath();g.arc(0,0,m,0,7);g.fill()}
  if(txt===VERRE){if(IMG.chope.width){g.shadowColor='rgba(0,0,0,.55)';g.shadowBlur=12;g.shadowOffsetY=6;const h=158,l=h*IMG.chope.width/IMG.chope.height;g.drawImage(IMG.chope,-l/2+6,-h/2-4,l,h)}return}
  txt=''+txt;g.fillStyle='#fff8e6';g.strokeStyle='rgba(24,8,4,.82)';g.lineWidth=15;g.lineJoin='round';g.textAlign='center';g.textBaseline='middle';g.font=`800 158px ${FS}`;g.strokeText(txt,0,8);g.fillText(txt,0,6)})}
// une pile entière en un seul objet, un seul dessin : dessus et tranche dans la même image
const TRANCHE=.25,pile=h=>once('pile'+h,()=>{const N=40,P=[],U=[],I=[],R=.165,prof=[[.152,.025,.985],[.161,.021,.9],[R,.012,.72],[R,-.012,.28],[.161,-.021,.1],[.156,-.025,0]];
  for(let j=0;j<h;j++){const x=Math.sin(j*2.3+h)*.008,z=Math.cos(j*1.7+h)*.008,y=.027+j*.051,t=j<h-1?j*.7:0;const b=P.length/3;P.push(x,y+.025,z);U.push(.5,.75);
    for(let i=0;i<N;i++){const a=i/N*Math.PI*2;P.push(x+Math.cos(a+t)*R*.97,y+.025,z-Math.sin(a+t)*R*.97);U.push(.5+Math.cos(a)*.485,.75+Math.sin(a)*.2425)}
    for(let i=0;i<N;i++)I.push(b,b+1+i,b+1+(i+1)%N);const c=P.length/3,k=prof.length;
    for(let i=0;i<=N;i++){const a=i/N*Math.PI*2;prof.forEach(q=>{P.push(x+Math.cos(a+t)*q[0],y+q[1],z-Math.sin(a+t)*q[0]);U.push(i/N,.25+q[2]*.24)})}
    for(let i=0;i<N;i++)for(let q=0;q<k-1;q++){const e=c+i*k+q;I.push(e,e+1,e+k,e+1,e+k+1,e+k)}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(U,2));g.setIndex(I);return g});
const jeton=(c,t)=>once('j'+c+t,()=>new THREE.MeshBasicMaterial({toneMapped:false,map:tex(canvas(256,512,g=>{g.drawImage(chipTop(c,t),0,0);g.fillStyle=c;g.fillRect(0,256,256,128);g.fillStyle='#f3e6c8';for(let i=-1;i<9;i++)g.fillRect((i/8-.027)*256,256,.054*256,128);
  const d=g.createLinearGradient(0,258,0,384);[[0,'rgba(255,240,210,.45)'],[.12,'rgba(255,240,210,.12)'],[.3,'rgba(0,0,0,.18)'],[.72,'rgba(0,0,0,.42)'],[.92,'rgba(0,0,0,.75)'],[1,'rgba(0,0,0,.9)']].forEach(q=>d.addColorStop(...q));g.fillStyle=d;g.fillRect(0,256,256,128)}))}));
const ombreM=new THREE.MeshBasicMaterial({map:tache(),transparent:true,depthWrite:false,toneMapped:false});
const chips=new THREE.Group();scene.add(chips);let fall=null;
function renderChips(){
  chips.clear();const stacks=new Map(),per={};
  S.bets.forEach(b=>{const k=b.id+'|'+b.pid+(b.v?'|v':''),v=stacks.get(k);if(v)v.amt+=b.amt;else stacks.set(k,{...b})});
  const total={};stacks.forEach(b=>total[b.id]=(total[b.id]||0)+1);
  stacks.forEach((b,key)=>{const p=player(b.pid);if(!p)return;const i=per[b.id]=(per[b.id]??-1)+1,n=total[b.id];
    const[px,py]=anchor(b),big=portrait?1.5:TV?1.45:1;const g=new THREE.Group(),h=Math.min(5,b.amt);
    add(pile(h),jeton(p.color,b.v?VERRE:b.amt),g).rotation.y=portrait?Math.PI/2:0;if(TV){const o=new THREE.Mesh(pg,ombreM);o.rotation.x=-Math.PI/2;o.scale.setScalar(.47+h*.03);o.position.set(.02+h*.008,.009,.025+h*.01);g.add(o)}
    const s=n>1?Math.min(.3,.62/n+.05):0, row=n>4?2:1,per1=Math.ceil(n/row);
    const dx=((i%per1)-(!portrait&&/^(s|dz)/.test(b.id)?0:(per1-1)/2))*s*big,dz=row>1?(Math.floor(i/per1)-.5)*.3*big:0;
    g.position.set(wx(px)+(portrait?dz:dx),0,wz(py)+(portrait?-dx:dz));g.scale.setScalar(big);if(n>2)g.scale.set(.88*big,big,.88*big);
    chips.add(g);if(fall&&fall.key===key)fall.g=g});
  wake()}
// le dolly : le pion que le croupier pose sur le numéro sorti
const lathe=(pts,m,p,seg=96)=>add(new THREE.LatheGeometry(pts.map(a=>new THREE.Vector2(...a)),TV?Math.min(seg,96):seg),m,p);
[wood,woodD,brass,brassD].forEach(m=>m.side=THREE.DoubleSide);
const dolly=new THREE.Group();dolly.visible=false;scene.add(dolly);
lathe([[0,0],[.13,0],[.14,.03],[.12,.06],[.06,.1],[.045,.2],[.05,.27],[.09,.3],[.1,.36],[.07,.42],[0,.45]],phy({color:'#fffdf5',emissive:'#6b5a35',roughness:.15,clearcoat:1,side:2}),dolly,40);

/* ---------- la roue ---------- */
const WX=-8.6,W=new THREE.Group();W.position.set(WX,0,0);scene.add(W);
const rotor=new THREE.Group();W.add(rotor);
// la roue d'avant, dessinée ici même, ne sert plus que si les fichiers de Blender n'arrivent pas
function roueSimple(){
lathe([[2.9,0],[3.04,.02],[3.12,.12],[3.13,.42],[3.08,.55],[2.98,.62],[2.86,.63],[2.76,.6],[2.71,.54]],wood,W,160);
lathe([[2.71,.54],[2.67,.45],[2.61,.4],[2.52,.375],[2.42,.36],[2.0,.245],[1.94,.225]],woodD,W,160);
const torus=(r,t,y,m,p)=>{const o=add(new THREE.TorusGeometry(r,t,TV?8:12,TV?96:160),m,p,0,y,0);o.rotation.x=Math.PI/2;return o};
torus(2.715,.03,.545,brass,W);torus(3.1,.022,.2,brassD,W);torus(1.945,.026,.232,brass,W);
for(let i=0;i<8;i++){const a=(i+.5)*Math.PI/4,g=new THREE.Group();g.rotation.y=a;W.add(g);const d=add(new THREE.SphereGeometry(.085,28,18),brass,g,0,.33,2.2);d.rotation.x=.27;i%2?d.scale.set(.42,.4,1.45):d.scale.set(1.45,.4,.42)}

const RT=1.93, ringT=tex(canvas(8,8,()=>{}));
const drawRing=()=>{ringT.image=canvas(2048,2048,g=>{g.translate(1024,1024);const u=1024/RT;
  ORDER.forEach((n,i)=>{const a=-Math.PI/2+(i-.5)*STEP;const sec=(r1,r2,f)=>{g.beginPath();g.arc(0,0,r1*u,a,a+STEP);g.arc(0,0,r2*u,a+STEP,a,true);g.closePath();g.fillStyle=f;g.fill()};
    sec(1.95,1.59,HEX[col(n)]);sec(1.6,1.0,{r:'#7c1220',n:'#0c0908',g:'#075c36'}[col(n)]);
    g.strokeStyle='#e0bd78';g.lineWidth=5;g.beginPath();g.moveTo(Math.cos(a)*1.6*u,Math.sin(a)*1.6*u);g.lineTo(Math.cos(a)*1.95*u,Math.sin(a)*1.95*u);g.stroke();
    g.save();g.rotate(i*STEP);g.fillStyle='#fff8e6';g.font=`118px ${F}`;g.textAlign='center';g.textBaseline='middle';g.fillText(n,0,-1.765*u+4);g.restore()})});ringT.dispose();ringT.needsUpdate=true}
{const g=new THREE.LatheGeometry([[1.93,.23],[1.62,.2],[1.6,.19],[1.58,.09],[1.3,.075],[1.25,.17]].map(a=>new THREE.Vector2(...a)),148),p=g.attributes.position,uv=g.attributes.uv;
 for(let i=0;i<p.count;i++)uv.setXY(i,.5+p.getX(i)/RT/2,.5-p.getZ(i)/RT/2);
 add(g,phy({map:ringT,roughness:.78,envMapIntensity:.3,side:THREE.DoubleSide}),rotor)}
torus(1.6,.014,.203,brass,rotor);torus(1.25,.022,.178,brass,rotor);
{const g=new THREE.BoxGeometry(.016,.12,.33),m=new THREE.InstancedMesh(g,std({color:'#e2b45a',metalness:1,roughness:.26,envMapIntensity:3}),37),o=new THREE.Object3D();for(let i=0;i<37;i++){const a=(i+.5)*STEP;o.position.set(Math.sin(a)*1.43,.135,-Math.cos(a)*1.43);o.rotation.y=-a;o.updateMatrix();m.setMatrixAt(i,o.matrix)}m.castShadow=true;m.receiveShadow=true;rotor.add(m)}
lathe([[1.24,.175],[1.05,.235],[.8,.33],[.55,.43],[.4,.5],[.33,.52]],wood,rotor,128);
torus(.8,.012,.333,brass,rotor);
lathe([[.37,.49],[.37,.54],[.33,.58],[.2,.62],[.13,.7],[.12,.8],[.19,.86],[.21,.93],[.19,1],[.1,1.05],[.07,1.12],[.1,1.17],[.105,1.23],[.07,1.29],[0,1.31]],brass,rotor,64);
for(let i=0;i<4;i++){const g=new THREE.Group();g.rotation.y=i*Math.PI/2+.3;rotor.add(g);const c=add(new THREE.CylinderGeometry(.03,.042,.5,20),brass,g,0,.93,.42);c.rotation.x=Math.PI/2;add(new THREE.SphereGeometry(.078,28,20),brass,g,0,.93,.7);const k=add(new THREE.TorusGeometry(.043,.014,10,28),brassD,g,0,.93,.56)}
drawRing();wake(500)}
let lumR=null,ombreB=null;
function roueBlender(buf,T){
  const E=JSON.parse(String.fromCharCode.apply(null,new Uint8Array(buf,4,new DataView(buf).getUint32(0,true)))),B=4+new DataView(buf).getUint32(0,true);
  lumR=peint(T.rotor,T.lumiere,{eclat:1,rl:[1,.496,0,.002]});const mats={bol:peint(T.bol),rotor:lumR,fixe:dore(),tourne:dore()};mats.fixe.vertexColors=mats.tourne.vertexColors=true;
  E.pieces.forEach(p=>{const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(new Float32Array(buf.slice(B+p.p,B+p.p+p.n*12)),3));g.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(buf.slice(B+p.no,B+p.no+p.n*12)),3));
    if(p.uv!==undefined)g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(buf.slice(B+p.uv,B+p.uv+p.n*8)),2));else{const c=new Uint8Array(buf,B+p.c,p.n),C=new Float32Array(p.n*3);for(let i=0;i<p.n;i++){const k=.3+.7*Math.pow(c[i]/255,1.5);C[i*3]=k;C[i*3+1]=k*k;C[i*3+2]=k*k}g.setAttribute('color',new THREE.BufferAttribute(C,3))}
    g.setIndex(new THREE.BufferAttribute(new Uint16Array(buf.slice(B+p.i,B+p.i+p.t*6)),1));const m=new THREE.Mesh(g,mats[p.m]);m.castShadow=true;(p.m==='rotor'||p.m==='tourne'?rotor:W).add(m)});
  ball.material=new THREE.MeshMatcapMaterial({matcap:T.bille,toneMapped:false,map:tex(canvas(256,128,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);for(let i=0;i<60;i++){g.strokeStyle=rnd()<.5?'rgba(150,110,60,.16)':'rgba(120,90,70,.1)';g.lineWidth=.6+rnd()*2.4;g.beginPath();let x=rnd()*w,y=rnd()*h;g.moveTo(x,y);for(let k=0;k<5;k++){x+=rnd()*44-10;y+=rnd()*20-10;g.lineTo(x,y)}g.stroke()}g.fillStyle='#d79a32';g.fillRect(0,h/2-5,w,10);g.fillStyle='#8a5514';g.fillRect(0,h/2-7,w,2);g.fillRect(0,h/2+5,w,2)}))});ball.castShadow=false;
  ombreB=new THREE.Mesh(pg,new THREE.MeshBasicMaterial({map:tache(),transparent:true,depthWrite:false,toneMapped:false,...SOUS}));ombreB.rotation.order='YXZ';W.add(ombreB);setRot();setBall(...balleA);roue=1;wake(800);if(TV)chauffe()}
let roue=0;
function chargeRoue(){if(renderer.faux||!window.fetch){roueSimple();roue=-1;return}
  const T={},im=(k,n,o)=>new Promise((ok,ko)=>{T[k]=image(n,{...o,pret:ok,rate:ko})});
  Promise.all([fetch(BASE+'modeles/roue.bin').then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}),im('bol','roue-bol',{data:1,tour:1}),im('rotor','roue-rotor',{data:1,tour:1}),im('lumiere','roue-lumiere',{data:1,tour:1}),im('bille','bille',{haut:1})]).then(([b])=>roueBlender(b,T)).catch(()=>{roueSimple();roue=-1})}
const ball=add(new THREE.SphereGeometry(.092,TV?24:40,TV?16:28),phy({color:'#ffffff',emissive:'#8a857a',roughness:.12,clearcoat:1,clearcoatRoughness:.04}),W);
const winPocket=new THREE.Mesh(new THREE.RingGeometry(1.28,1.92,12,1,Math.PI/2-STEP/2,STEP),new THREE.MeshBasicMaterial({color:'#ffd070',transparent:true,opacity:0,depthWrite:false,side:2,blending:THREE.AdditiveBlending}));
winPocket.rotation.order='YXZ';winPocket.rotation.x=-Math.PI/2;winPocket.position.y=.24;rotor.add(winPocket);
const H=[[2.6,.4],[2.42,.36],[2,.245],[1.93,.23],[1.62,.2],[1.56,.085],[1,.085]];
const height=r=>{for(let i=0;i<H.length-1;i++)if(r>=H[i+1][0]){const[a,b]=H[i],[c,d]=H[i+1];return b+(d-b)*Math.min(1,(a-r)/(a-c))}return .085};
let rot=.6;
// la bille roule vraiment, et son ombre la pose sur le bois
const balleA=[1.1,2.56,0],axeB=new THREE.Vector3(),setBall=(a,r,up=0)=>{balleA[0]=a;balleA[1]=r;balleA[2]=up;const h=height(r);ball.position.set(Math.sin(a)*r,h+.092+up,-Math.cos(a)*r);ball.quaternion.setFromAxisAngle(axeB.set(Math.sin(a)*.94,.34,-Math.cos(a)*.94),a*r/.092*.5);
  if(ombreB){ombreB.position.set(Math.sin(a)*r+.03+up*.36,h+.012,-Math.cos(a)*r+.034+up*.4);ombreB.rotation.set(-Math.PI/2-Math.atan2(height(r+.05)-height(r-.05),.1),-a,0);ombreB.scale.setScalar(.27+up*.5);ombreB.material.opacity=Math.max(.15,1-up*1.6)}};
const setRot=()=>{rotor.rotation.y=-rot;if(lumR)lumR.uniforms.tour.value=(rot/Math.PI/2)%1};setRot();setBall(1.1,2.56);

/* ---------- le croupier : dos à la table, il se retourne, écarte les bras puis lance la roue ---------- */
const mix=(a,b,k)=>a+(b-a)*k,CR=new THREE.Group();CR.position.set(WX,-.6,-4.95);CR.visible=false;scene.add(CR);
const decor=new THREE.Group();decor.visible=false;scene.add(decor);
const front=new THREE.SpotLight('#fff1dc',0,40,.6,.7,0);front.position.set(WX-3.5,7.5,8);front.target.position.set(WX,2.6,-4.6);scene.add(front,front.target);
const rim=new THREE.PointLight('#ff5a4a',0,16,0);rim.position.set(WX+5,5,-7.5);scene.add(rim);
const CIN={duree:4.1,contact:2.75};
let crou=(()=>{
  const skin=phy({color:'#e8b292',roughness:.55,sheen:.4,sheenColor:new THREE.Color('#ff9a7a'),envMapIntensity:.5}),hairM=std({color:'#1f130d',roughness:.6,envMapIntensity:.6}),beardM=std({color:'#5a3219',roughness:.75,envMapIntensity:.5}),
    clothM=tex(canvas(512,512,(g,w,h)=>{g.fillStyle='#808080';g.fillRect(0,0,w,h);for(let i=0;i<46;i++){const x=rnd()*w,y=rnd()*h,l=60+rnd()*150,a=.6+rnd()*1.1,q=g.createLinearGradient(-14,0,14,0),d=rnd()<.5?'40,40,40':'215,215,215';q.addColorStop(0,`rgba(${d},0)`);q.addColorStop(.5,`rgba(${d},.45)`);q.addColorStop(1,`rgba(${d},0)`);g.save();g.translate(x,y);g.rotate(a);g.fillStyle=q;g.fillRect(-14,-l/2,28,l);g.restore()}}),{data:1,rep:[1,1]}),
    shirt=std({color:'#f1ede4',roughness:.78,envMapIntensity:.55,bumpMap:clothM,bumpScale:3}),gold=std({color:'#e2b04a',metalness:.9,roughness:.38,envMapIntensity:1.8}),gem=phy({color:'#f4fbff',roughness:.05,metalness:.2,clearcoat:1,envMapIntensity:2.2}),black=std({color:'#15120f',roughness:.8});
  const shape=(g,f)=>{const p=g.attributes.position,v=new THREE.Vector3();for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);f(v);p.setXYZ(i,v.x,v.y,v.z)}g.computeVertexNormals();return g};
  const body=new THREE.Group();CR.add(body);
  // buste : le motif de la chemise est dessiné à plat puis enroulé
  const U=366,suit=(g,k,x,y,s,c)=>{g.fillStyle=c||(k==='♥'||k==='♦'?'#c01526':'#111');g.font=`${s}px Georgia,"DejaVu Sans",serif`;g.textAlign='center';g.textBaseline='middle';g.fillText(k+'\uFE0E',x,y)};
  const card=(g,x,y,r,v)=>{g.save();g.translate(x,y);g.rotate(r);g.shadowColor='rgba(0,0,0,.35)';g.shadowBlur=12;g.fillStyle='#fffdf8';g.beginPath();g.roundRect(-105,-148,210,296,14);g.fill();g.shadowBlur=0;g.strokeStyle='#cfc6b4';g.lineWidth=2;g.stroke();
    for(const s of[0,Math.PI]){g.save();g.rotate(s);g.fillStyle='#c01526';g.textAlign='center';g.textBaseline='middle';g.font=`46px ${F}`;g.fillText(v,-78,-114);suit(g,'♥',-78,-74,36);g.restore()}
    if(v==='A')suit(g,'♥',0,0,120);else{g.fillStyle='#d9a72e';g.beginPath();g.moveTo(-48,10);g.lineTo(-58,-62);g.lineTo(-26,-24);g.lineTo(0,-76);g.lineTo(26,-24);g.lineTo(58,-62);g.lineTo(48,10);g.closePath();g.fill();g.strokeStyle='#1d3f8c';g.lineWidth=5;g.stroke();suit(g,'♥',0,56,70)}g.restore()};
  const dessin=fond=>canvas(2048,1757,(g,w,h)=>{if(fond){g.fillStyle='#f1ede4';g.fillRect(0,0,w,h)}
    const fx=w*.75;g.fillStyle='rgba(0,0,0,.05)';g.fillRect(fx-34,0,68,h);g.strokeStyle='rgba(90,75,60,.4)';g.lineWidth=3;for(const d of[-34,34]){g.beginPath();g.moveTo(fx+d,0);g.lineTo(fx+d,h);g.stroke()}
    ['♠','♥','♣','♦','♠'].forEach((k,i)=>{suit(g,k,fx,400+i*230,74);g.fillStyle='#fff';g.strokeStyle='#b9ae9c';g.lineWidth=3;g.beginPath();g.arc(fx,515+i*230,13,0,7);g.fill();g.stroke()});
    const bx=w*.25;g.textAlign='center';g.textBaseline='middle';g.font=`800 112px ${FS}`;g.lineJoin='round';g.lineWidth=16;g.strokeStyle='#fff';g.strokeText('BLACKJACK',bx,450);g.lineWidth=5;g.strokeStyle='#777';g.strokeText('BLACKJACK',bx,450);g.fillStyle='#0d0d0d';g.fillText('BLACKJACK',bx,450);
    card(g,bx+105,790,.26,'K');card(g,bx-90,760,-.04,'A')}),map=dessin(true);
  const prof=[[1.08,-.8],[1.1,0],[1.14,1],[1.22,2],[1.34,2.7],[1.38,3.1],[1.26,3.42],[.9,3.68],[.56,3.82],[.42,3.95],[.38,4]].map(a=>new THREE.Vector2(...a));
  const tg=new THREE.LatheGeometry(new THREE.SplineCurve(prof).getPoints(60),96);tg.rotateY(Math.PI/2);{const p=tg.attributes.position,uv=tg.attributes.uv;for(let i=0;i<p.count;i++)uv.setY(i,(p.getY(i)+.8)/4.8)}tg.scale(1.1,1,.7);tg.computeVertexNormals();
  const torsoM=std({map:tex(map),roughness:.78,envMapIntensity:.55,bumpMap:clothM,bumpScale:3});add(tg,torsoM,body);
  add(new THREE.CylinderGeometry(1,1,1.6,48),black,body,0,-1.4,0).scale.z=.7;
  // col, épingles, nœud papillon
  for(const s of[-1,1]){const sh=new THREE.Shape();sh.moveTo(0,0);sh.lineTo(.52*s,.2);sh.lineTo(.62*s,-.2);sh.lineTo(.3*s,-.5);sh.closePath();const c=add(new THREE.ExtrudeGeometry(sh,{depth:.035,bevelEnabled:true,bevelSize:.02,bevelThickness:.02,bevelSegments:3}),shirt,body,.03*s,3.92,.42);c.rotation.set(-.42,s*.38,0);
    ['♠','♥'].forEach((k,i)=>{const p=new THREE.Mesh(new THREE.PlaneGeometry(.13,.17),std({roughness:.4,map:tex(canvas(96,128,(g,w,h)=>{g.fillStyle='#fffdf8';g.fillRect(0,0,w,h);g.strokeStyle='#b88a34';g.lineWidth=8;g.strokeRect(0,0,w,h);suit(g,s>0?['♣','♦'][i]:k,w/2,h/2+4,76)}))}));p.position.set((.27+i*.16)*s,-.17+i*.03,.07);p.rotation.z=s*.25;c.add(p)});
    const b=add(shape(new THREE.SphereGeometry(.24,32,24),v=>{const k=Math.max(0,Math.min(1,(v.x*s+.24)/.48));v.y*=.35+1.05*k;v.x*=1+.12*k}),gold,body,.24*s,3.5,.98);b.scale.set(1.15,.95,.38);b.rotation.z=s*.12}
  add(new THREE.SphereGeometry(.085,20,16),gold,body,0,3.5,1.04);
  {const c=add(new THREE.TorusGeometry(.43,.09,14,48),shirt,body,0,3.98,0);c.rotation.x=Math.PI/2;c.scale.y=.95}
  add(new THREE.CylinderGeometry(.34,.37,.7,32),skin,body,0,4.15,.02);
  // tête
  const head=new THREE.Group();head.position.set(0,5.02,.1);head.scale.setScalar(1.1);body.add(head);
  const skull=v=>{const t=Math.max(0,-v.y);v.x*=.82-.05*t*t+.03*t;v.z*=.86-.02*t;v.y*=1.02;if(v.z>0)v.z+=.05*t};
  add(shape(new THREE.SphereGeometry(1,72,56),skull),skin,head);
  for(const s of[-1,1]){const e=add(new THREE.SphereGeometry(.2,24,18),skin,head,.8*s,-.04,-.04);e.scale.set(.42,1.15,.8);e.rotation.y=s*.35}
  {const n=add(shape(new THREE.SphereGeometry(.17,28,22),v=>{if(v.y>0){v.y*=1.9;v.x*=1-v.y*.75;v.z*=1-v.y*1.5}}),skin,head,0,-.16,.9);n.scale.set(.9,.8,.8);for(const s of[-1,1])add(new THREE.SphereGeometry(.085,18,14),skin,head,.11*s,-.2,.87)}
  const lids=[],brows=[];
  for(const s of[-1,1]){const e=new THREE.Group();e.position.set(.3*s,.09,.7);e.rotation.y=s*.2;head.add(e);
    add(new THREE.SphereGeometry(.155,28,22),phy({color:'#fbf7f0',roughness:.2,clearcoat:1}),e).scale.set(1.12,.86,.8);
    add(new THREE.SphereGeometry(.094,24,18),phy({color:'#3a1f10',roughness:.12,clearcoat:1}),e,-.01*s,-.012,.1).scale.z=.5;add(new THREE.SphereGeometry(.05,18,14),black,e,-.01*s,-.012,.131).scale.z=.4;
    new THREE.MeshBasicMaterial();const hl=new THREE.Mesh(new THREE.SphereGeometry(.019,10,8),new THREE.MeshBasicMaterial({color:'#fff'}));hl.position.set(.025,.022,.152);e.add(hl);
    const l=add(new THREE.SphereGeometry(.168,28,18,0,6.283,0,Math.PI/2),skin,e);l.scale.set(1.16,.95,1.1);lids.push(l);
    const curve=new THREE.CatmullRomCurve3([[-.2,-.03,.02],[-.06,.012,.09],[.1,.03,.07],[.24,-.025,-.05]].map(a=>new THREE.Vector3(a[0]*s,a[1],a[2])));const b=add(new THREE.TubeGeometry(curve,20,.047,10),hairM,head,.31*s,.3,.76);b.scale.y=1.05;brows.push(b)}
  // bouche, moustache, barbichette
  add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[-.24,.05,-.07],[-.1,-.02,.02],[.08,-.025,.03],[.27,.08,-.08]].map(a=>new THREE.Vector3(...a))),24,.036,10),std({color:'#a8594e',roughness:.5}),head,0,-.5,.83);
  for(const s of[-1,1])add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[.03,.02,.03],[.14,0,.01],[.27,-.07,-.08],[.31,-.16,-.13]].map(a=>new THREE.Vector3(a[0]*s,a[1],a[2]))),18,.026,10),beardM,head,0,-.37,.86);
  add(shape(new THREE.SphereGeometry(.3,40,30),v=>{const n=Math.sin(v.x*38)*.012+Math.sin(v.y*31+v.x*20)*.01;v.multiplyScalar(1+n*2);v.y*=1.05;v.x*=v.y<0?1-.9*Math.abs(v.y):1}),beardM,head,0,-.82,.56).scale.set(1.05,.88,.85);
  // cheveux : calotte dégradée sur les côtés et mèches vers l'avant
  {const ligne=(z,x)=>z>.25?mix(.2,.56,Math.min(1,(z-.25)/.4)):z<-.1?mix(.2,-.5,Math.min(1,(-.1-z)/.35)):.2;
   const cap=shape(new THREE.SphereGeometry(1,110,90),v=>{const z=v.z,y=v.y,e=y-ligne(z);skull(v);v.multiplyScalar(e>0?1.012+.05*Math.min(1,e/.45)+.006*Math.sin(v.x*60)*Math.sin(v.z*50):.93)});
   {const p=cap.attributes.position,c=new Float32Array(p.count*3),a=new THREE.Color('#c08f74'),b=new THREE.Color('#1f130d'),q=new THREE.Color();for(let i=0;i<p.count;i++){const y=p.getY(i),z=p.getZ(i)/.88,h=z>.25?1:Math.min(1,Math.max(0,(y-ligne(z))/.55));q.copy(a).lerp(b,Math.pow(h,.6));c.set([q.r,q.g,q.b],i*3)}cap.setAttribute('color',new THREE.BufferAttribute(c,3))}
   const capM=hairM.clone();capM.color.set('#fff');capM.vertexColors=true;add(cap,capM,head,0,.01,-.01);
   const N=420,nn=new THREE.Vector3(),g=new THREE.CapsuleGeometry(.032,.34,4,8);g.translate(0,.13,0);const m=new THREE.InstancedMesh(g,hairM,N),o=new THREE.Object3D(),u=new THREE.Vector3(0,1,0),d=new THREE.Vector3();
   for(let i=0;i<N;i++){const a=i*2.399,q=Math.sqrt(i/N)*.98,x=Math.sin(q)*Math.cos(a),z=Math.sin(q)*Math.sin(a),y=Math.cos(q);o.position.set(x*.8,Math.min(y,.93+.03*x)*1.03+.005,z*.88-.02);nn.set(x,y,z);d.set(.38+(rnd()-.5)*.5,0,1+(rnd()-.5)*.4).addScaledVector(nn,-(.38*x+z)).normalize().addScaledVector(nn,z>.5?.85:.16+rnd()*.1).normalize();o.quaternion.setFromUnitVectors(u,d);o.scale.setScalar(.75+rnd()*.4);o.updateMatrix();m.setMatrixAt(i,o.matrix)}m.castShadow=true;head.add(m)}
  // bras : épaule, coude, poignet recalculés à chaque image
  const L1=1.75,L2=1.75,UP=new THREE.Vector3(0,1,0);
  const arm=s=>{const G=new THREE.Group();CR.add(G);const seg=(r1,r2,m)=>{const g=new THREE.CylinderGeometry(r2,r1,1,32,8);shape(g,v=>{const k=1+.035*Math.sin(v.y*26+v.x*5)+.03*Math.sin(v.y*47);v.x*=k;v.z*=k});return add(g,m,G)};
    const a={s,G,sh:add(new THREE.SphereGeometry(.435,32,24),shirt,G),up:seg(.44,.33,shirt),el:add(new THREE.SphereGeometry(.34,28,20),shirt,G),fo:seg(.34,.25,shirt),cuff:new THREE.Group(),hand:new THREE.Group()};
    add(new THREE.CylinderGeometry(.285,.29,.34,32),shirt,a.cuff);for(let i=0;i<34;i++){const t=i*2.4,m=add(new THREE.OctahedronGeometry(.028+rnd()*.022),gem,a.cuff,Math.cos(t)*.29,-.13+(i/33)*.26,Math.sin(t)*.29,false);m.rotation.y=-t}
    const h=a.hand,pm=add(new THREE.SphereGeometry(.23,28,20),skin,h,0,.2,0);pm.scale.set(.92,1.1,.5);
    for(let i=0;i<4;i++){const f=add(new THREE.CapsuleGeometry(.056,.26-(i===3?.06:0)-(i===0?.03:0),6,14),skin,h,(-.145+i*.097),.5-(i===3?.05:0),.02);f.rotation.z=(1.5-i)*.09;f.rotation.x=.16}
    const t=add(new THREE.CapsuleGeometry(.064,.2,6,14),skin,h,-.24*-s,.24,.03);t.rotation.z=s*-.75;
    G.add(a.cuff,h);return a};
  const arms=[arm(-1),arm(1)],A=new THREE.Vector3(),B=new THREE.Vector3(),C=new THREE.Vector3(),D=new THREE.Vector3(),P=new THREE.Vector3();
  const put=(m,a,b)=>{D.copy(b).sub(a);const l=D.length();m.position.copy(a).addScaledVector(D,.5);m.scale.y=l;m.quaternion.setFromUnitVectors(UP,D.normalize())};
  function solve(a,target,pole){body.updateMatrix();A.set(1.26*a.s,3.17,0).applyMatrix4(body.matrix);C.copy(target);D.copy(C).sub(A);let l=D.length();const M=L1+L2-.03;if(l>M){D.multiplyScalar(M/l);C.copy(A).add(D);l=M}D.normalize();
    const x=(L1*L1-L2*L2+l*l)/(2*l),h=Math.sqrt(Math.max(0,L1*L1-x*x));P.copy(pole).addScaledVector(D,-pole.dot(D)).normalize();B.copy(A).addScaledVector(D,x).addScaledVector(P,h);
    a.sh.position.copy(A);a.el.position.copy(B);put(a.up,A,B);put(a.fo,B,C);D.copy(C).sub(B).normalize();a.cuff.position.copy(C).addScaledVector(D,-.14);a.cuff.quaternion.setFromUnitVectors(UP,D);a.hand.position.copy(C);a.hand.quaternion.copy(a.cuff.quaternion);return C}
  // rideau rouge et ballons, comme à la soirée
  {const g=new THREE.PlaneGeometry(60,26,460,1),p=g.attributes.position;for(let i=0;i<p.count;i++)p.setZ(i,Math.sin(p.getX(i)*4.2)*.22+Math.sin(p.getX(i)*9.7)*.07);g.computeVertexNormals();add(g,std({color:'#8d0f1c',roughness:.38,metalness:.35,envMapIntensity:.9}),decor,WX+8,4.5,-10,false);
   [[-6.2,1.2,-8,1],[-5,2.6,-8.4,0],[-6.9,3.1,-8.6,0],[5.9,1.3,-8,0],[6.9,2.7,-8.5,1],[5.2,3,-8.7,0],[-5.6,-.2,-7.6,0],[6.4,0,-7.6,1]].forEach(([x,y,z,k])=>{const b=add(new THREE.SphereGeometry(.85,40,30),k?gold:phy({color:'#0c0b0c',roughness:.18,clearcoat:1}),decor,WX+x,y,z);b.scale.y=1.14})}
  const N=70,sg=new THREE.BufferGeometry(),sp0=new Float32Array(N*3);sg.setAttribute('position',new THREE.BufferAttribute(sp0,3));
  const star=canvas(64,64,g=>{g.translate(32,32);const q=g.createRadialGradient(0,0,0,0,0,32);q.addColorStop(0,'#fff');q.addColorStop(.25,'rgba(255,232,160,.9)');q.addColorStop(1,'rgba(255,200,80,0)');g.fillStyle=q;g.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,l=i%2?5:31;g.lineTo(Math.cos(a)*l,Math.sin(a)*l)}g.fill()});
  const stars=new THREE.Points(sg,new THREE.PointsMaterial({map:tex(star),size:.75,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}));stars.frustumCulled=false;stars.visible=false;CR.add(stars);
  function shiny(on){for(const m of[shirt,torsoM]){m.color.set(on?'#f2b93c':m===shirt?'#f1ede4':'#ffffff');m.metalness=on?.92:0;m.roughness=on?.27:.78;m.envMapIntensity=on?2:.55}stars.visible=on}
  function brille(t){for(let i=0;i<N;i++){const a=i*2.4+t*1.3,q=1.6+(i%7)*.45,y=((i*.37+t*1.1)%1)*7.5-.5;sp0.set([Math.cos(a)*q,y,Math.sin(a)*q*.7+.4],i*3)}sg.attributes.position.needsUpdate=true;stars.material.size=.6+.35*Math.sin(t*9)}
  const expr=(wink,bl,haut)=>{lids.forEach((l,i)=>l.rotation.x=-.4+1.1*Math.max(i?wink:0,bl));brows.forEach((b,i)=>b.position.y=.3+.06*haut-(i?wink*.09:0))};
  return{shiny,brille,body,head,arms,solve,expr,dessin,suit,ancien:[body,arms[0].G,arms[1].G]}})();
/* le croupier sculpté dans Blender (source/modeles) prend la place de l'ancien dès qu'il est chargé ; sinon l'ancien reste */
let sp=null,modele=0;const acteurs=[];
// croupier ou croupière au hasard à chaque tour : deux et deux, mélangés, par groupe de quatre tours ; la télé et les téléphones tirent pareil (code de la table et numéro du tour)
function tire(i){const g=Math.floor(i/4),L=[0,0,1,1];let h=2166136261;const t=(CLIENT||S.code||'')+'/'+g;for(let k=0;k<t.length;k++)h=Math.imul(h^t.charCodeAt(k),16777619)>>>0;
  for(let k=3;k>0;k--){h=(Math.imul(h^(h>>>15),2246822519)+k)>>>0;const j=(h>>>8)%(k+1),x=L[k];L[k]=L[j];L[j]=x}return L[((i%4)+4)%4]}
function prend(i){const c=acteurs[i%2]||acteurs[0]||acteurs[1];if(!c)return;acteurs.forEach(a=>{if(a){a.G.visible=a===c;if(a!==c)a.shiny(false)}});if(c!==crou){c.shiny(false);crou=c}}
function croupierBlender(buf,rang){
  const u8=new Uint8Array(buf),lon=new DataView(buf).getUint32(0,true),E=JSON.parse(String.fromCharCode.apply(null,u8.subarray(4,4+lon))),B=4+lon,X=THREE.Vector3,O=ancien;
  const ROBE='#d0142e',PAIL='#ff2440',vif=[];for(let i=0;i<256;i++){const c=i/255;vif.push(c<=.04045?c/12.92:Math.pow((c+.055)/1.055,2.4))}
  const carte=k=>tex(canvas(96,128,(g,w,h)=>{g.fillStyle='#fffdf8';g.fillRect(0,0,w,h);g.strokeStyle='#b88a34';g.lineWidth=8;g.strokeRect(0,0,w,h);O.suit(g,k,w/2,h/2+4,76)})),V1={vertexColors:true},decal={polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2};
  const M={peau:phy({...V1,roughness:.58,sheen:.35,sheenColor:new THREE.Color('#ff9a7a'),envMapIntensity:.5}),chemise:std({...V1,roughness:.8,envMapIntensity:.5}),gant:phy({...V1,roughness:.42,sheen:.5,sheenColor:new THREE.Color('#8d7fb0'),envMapIntensity:.8}),robe:phy({...V1,color:ROBE,roughness:.5,envMapIntensity:.7}),paillette:std({...V1,color:PAIL,metalness:.7,roughness:.3,envMapIntensity:2.2}),poil:std({...V1,roughness:.55,envMapIntensity:.7}),or:std({...V1,metalness:.85,roughness:.36,envMapIntensity:1.8}),oeil:phy({...V1,roughness:.18,clearcoat:1,envMapIntensity:.6}),reflet:new THREE.MeshBasicMaterial({color:'#ffffff'}),
    strass:phy({color:'#f4fbff',roughness:.05,metalness:.2,clearcoat:1,envMapIntensity:2.4}),dessin:std({...V1,...decal,map:tex(O.dessin(false)),transparent:true,depthWrite:false,roughness:.8,envMapIntensity:.5}),carte0:std({...V1,...decal,map:carte('♠'),roughness:.4}),carte1:std({...V1,...decal,map:carte('♥'),roughness:.4}),carte2:std({...V1,...decal,map:carte('♣'),roughness:.4}),carte3:std({...V1,...decal,map:carte('♦'),roughness:.4})};
  const os={},R={},bones=E.os.map(([n,x,y,z])=>{const b=new THREE.Bone();b.name=n;b.position.set(x,y,z);os[n]=b;R[n]=new X(x,y,z);return b}),sk=new THREE.Skeleton(bones,E.os.map(o=>new THREE.Matrix4().makeTranslation(-o[1],-o[2],-o[3]))),G=new THREE.Group();G.add(...bones);
  E.pieces.forEach(p=>{const n=p.n,g=new THREE.BufferGeometry(),q=new Uint16Array(buf.slice(B+p.p,B+p.p+n*6)),o=new Int8Array(buf,B+p.no,n*3),c=new Uint8Array(buf,B+p.c,n*3),j=new Uint8Array(buf,B+p.j,n*2),w=new Uint8Array(buf,B+p.w,n);
    const P=new Float32Array(n*3),N=new Float32Array(n*3),C=new Float32Array(n*3),J=new Uint16Array(n*4),W=new Float32Array(n*4);
    for(let i=0;i<n*3;i++){P[i]=p.lo[i%3]+q[i]/65535*p.et[i%3];N[i]=o[i]/127;C[i]=vif[c[i]]}
    for(let i=0;i<n;i++){J[i*4]=j[i*2];J[i*4+1]=j[i*2+1];W[i*4]=w[i]/255;W[i*4+1]=1-w[i]/255}
    const set=(k,a,s)=>g.setAttribute(k,new THREE.BufferAttribute(a,s));set('position',P,3);set('normal',N,3);set('color',C,3);set('skinIndex',J,4);set('skinWeight',W,4);if(p.uv!==undefined)set('uv',new Float32Array(buf.slice(B+p.uv,B+p.uv+n*8)),2);
    g.setIndex(new THREE.BufferAttribute(new Uint16Array(buf.slice(B+p.i,B+p.i+p.t*6)),1));
    const m=new THREE.SkinnedMesh(g,M[p.m]);m.castShadow=!/dessin|carte|reflet/.test(p.m);m.receiveShadow=true;m.frustumCulled=false;m.bind(sk,new THREE.Matrix4());G.add(m)});
  const body=new THREE.Object3D(),head=new THREE.Object3D(),L=1.75,A=new X(),K=new X(),C=new X(),D=new X(),P=new X(),d1=new X(),d2=new X(),qa=new THREE.Quaternion(),qb=new THREE.Quaternion(),m4=new THREE.Matrix4(),x_=new X(),z_=new X();
  // repère : y le long du membre, z du côté demandé
  const base=(y,z,q)=>{z_.copy(z).addScaledVector(y,-z.dot(y)).normalize();x_.crossVectors(y,z_);return q.setFromRotationMatrix(m4.makeBasis(x_,y,z_))};
  const arm=i=>{const s=i?1:-1,v=a=>new X(a[0]*s,a[1],a[2]).normalize(),r1=v(E.d1),r2=v(E.d2),ac=r1.clone().add(r2).normalize(),p0=r1.clone().addScaledVector(ac,-r1.dot(ac)).normalize(),inv=q=>q.invert();
    return{s,i,paume:new X(0,-1,0),creux:new X(),i1:inv(base(r1,p0,new THREE.Quaternion())),i2:inv(base(r2,p0,new THREE.Quaternion())),i3:inv(base(r2,v(E.paume),new THREE.Quaternion()))}},arms=[arm(0),arm(1)];
  function solve(a,target,pole){body.updateMatrix();A.copy(R['bras_'+a.i]).applyMatrix4(body.matrix);C.copy(target);D.copy(C).sub(A);let l=D.length();const max=L*2-.03;if(l>max){D.multiplyScalar(max/l);C.copy(A).add(D);l=max}D.normalize();
    const h=Math.sqrt(Math.max(0,L*L-l*l/4));P.copy(pole).addScaledVector(D,-pole.dot(D)).normalize();K.copy(A).addScaledVector(D,l/2).addScaledVector(P,h);d1.copy(K).sub(A).normalize();d2.copy(C).sub(K).normalize();
    const b=os['bras_'+a.i],f=os['avant_'+a.i],m=os['main_'+a.i];b.position.copy(A);base(d1,P,b.quaternion).multiply(a.i1);f.position.copy(K);base(d2,P,f.quaternion).multiply(a.i2);m.position.copy(C);base(d2,a.paume,m.quaternion).multiply(a.i3);
    // la torsion du poignet se répartit sur l'avant-bras
    qa.copy(f.quaternion).invert().premultiply(m.quaternion);let t=2*Math.atan2(qa.x*d2.x+qa.y*d2.y+qa.z*d2.z,qa.w);if(t>Math.PI)t-=2*Math.PI;if(t<-Math.PI)t+=2*Math.PI;f.quaternion.premultiply(qb.setFromAxisAngle(d2,t*.5));
    a.creux.copy(C).addScaledVector(d2,.5).addScaledVector(z_.copy(a.paume).addScaledVector(d2,-a.paume.dot(d2)).normalize(),.2);return C}
  const suivre=(n,mat,q,rx)=>{const b=os[n];b.position.copy(R[n]).sub(R.tete).applyMatrix4(mat);b.quaternion.copy(q);if(rx)b.quaternion.multiply(qb.setFromAxisAngle(x_.set(1,0,0),rx))};
  function expr(wink,bl,haut){body.updateMatrix();os.buste.position.copy(body.position);os.buste.quaternion.copy(body.quaternion);head.position.copy(R.tete);head.updateMatrix();const H=body.matrix.clone().multiply(head.matrix);qa.setFromRotationMatrix(H);const q=qa.clone();suivre('tete',H,q);
    for(let i=0;i<2;i++){const c=Math.max(i?wink:0,bl);suivre('paup_'+i,H,q,-.72*(1-c));suivre('sourcil_'+i,H,q);vT.set(0,.055*haut-(i?wink*.075:0),0).applyQuaternion(q);os['sourcil_'+i].position.add(vT)}}
  function shiny(on){if(rang){M.robe.color.set(on?'#ffb52e':ROBE);M.paillette.color.set(on?'#ffd25a':PAIL)}else{const m=M.chemise;m.color.set(on?'#ffc84a':'#ffffff');m.metalness=on?.9:0;m.roughness=on?.3:.8;m.envMapIntensity=on?2:.5}O.shiny(on)}
  ancien.ancien.forEach(o=>CR.remove(o));CR.add(G);if(!TV){CR.visible=true;try{renderer.compile(scene,cam)}catch(e){}CR.visible=false}
  acteurs[rang]={shiny,brille:O.brille,body,head,arms,solve,expr,neuf:true,G};prend(releve());modele=1;if(TV)chauffe()}
const ancien=crou,releve=()=>tire(S.round-(sp?1:0));
if(!renderer.faux&&renderer.capabilities.floatVertexTextures&&window.fetch)['croupier','croupiere'].forEach((n,i)=>fetch(BASE+'modeles/'+n+(TV?'-tv':'')+'.bin?'+VERSION).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(b=>{(function pose(){if(spinning)setTimeout(pose,1000);else try{croupierBlender(b,i)}catch(e){if(!modele)modele=-1}})()}).catch(()=>{if(!modele)modele=-1}));else modele=-1;
const ease=(t,a,b)=>{const k=Math.min(1,Math.max(0,(t-a)/(b-a)));return k*k*(3-2*k)};
const hR=new THREE.Vector3(),hL=new THREE.Vector3(),hG=new THREE.Vector3(),poleR=new THREE.Vector3(),poleL=new THREE.Vector3(),vT=new THREE.Vector3();
// la poignée la plus proche de sa main droite au moment du contact
function grip(o){if(o.poi===undefined){let best=0,bd=9;for(let i=0;i<4;i++){const y=i*Math.PI/2+.3-o.rot0,a=Math.atan2(Math.sin(y),-Math.cos(y)),d=Math.abs(a+.55);if(d<bd){bd=d;best=i}}o.poi=best}
  const y=o.poi*Math.PI/2+.3-rot;return vT.set(Math.sin(y)*.72,.98,Math.cos(y)*.72).add(W.position).sub(CR.position)}
// au repos sur la télé : il respire, regarde le tapis, cligne des yeux, et invite de temps en temps à miser
const rR=new THREE.Vector3(),rL=new THREE.Vector3(),pR=new THREE.Vector3(),pL=new THREE.Vector3(),regard=[0,0,0,0];
function repos(t){const g=(t%11)/11,inv=ease(g,.5,.58)*(1-ease(g,.72,.82)),n=Math.floor(t/2.7),h=k=>{const q=Math.sin(k*91.7)*437.5;return q-Math.floor(q)};
  rR.set(-1.42+.02*Math.sin(t*.8),1.26,.72);rL.set(1.42,1.26+.02*Math.sin(t*.9),.72);rL.lerp(vT.set(3.1,2.15+.08*Math.sin(t*3),1.5),inv);pR.set(.1,-1,.15);pL.set(-.1,-1,.15).lerp(vT.set(.35,.9,.5),inv);
  const k=ease(t/2.7-n,0,.16);regard[0]=mix(h(n-1),h(n),k);regard[1]=mix(h(n+40),h(n+41),k);regard[2]=inv;regard[3]=Math.max(0,1-Math.abs(t%3.4-.1)/.09)}
function veille(t){const c=crou;if(!c.neuf)return croupier(SEUL,1.38);repos(t);const b=c.body,i=regard[2];b.rotation.order='YXZ';b.rotation.set(.13+.02*Math.sin(t*1.5)+.05*i,.1*Math.sin(t*.43)+.22*i,.04*Math.sin(t*.61)+.03);b.position.set(.07*Math.sin(t*.61),.025*Math.sin(t*1.5)-.05,0);
  c.arms[0].paume.copy(pR);c.arms[1].paume.copy(pL);c.solve(c.arms[0],rR,poleR.set(-1,-.25,-.45));c.solve(c.arms[1],rL,poleL.set(1,mix(-.25,-.6,i),-.45));c.head.rotation.set(-.08+.14*regard[1]-.06*i,.05+.55*regard[0]*(1-i)+.35*i,-.05*Math.sin(t*.5)+.05*i);c.expr(0,regard[3],.25+.6*i)}
const SEUL={shiny:false,rot0:0,D:1};
function croupier(o,t){
  if(o.shiny===undefined){o.shiny=Math.floor(o.D*1e6)%50===0;crou.shiny(o.shiny);$('#shiny').hidden=!o.shiny;if(o.shiny)[784,988,1175,1568,1976,2349].forEach((f,i)=>{tone(f,.5,'triangle',.13,i*.08);tone(f*2,.35,'sine',.05,i*.08+.04)})}if(o.shiny)crou.brille(t);
  const c=crou,I=CIN.contact,tour=o.dec?1:ease(t,.75,1.35),lean=ease(t,1.75,I-.1)*(1-ease(t,I+.45,I+1.1)),fin=ease(t,I+.45,I+1);
  c.body.rotation.set(0,0,0);c.body.rotation.order='YXZ';c.body.rotation.y=Math.PI*(1-tour)+.3*lean-.35*ease(t,I,I+.4)*(1-fin);c.body.rotation.x=.6*lean;c.body.position.y=.05*Math.sin(t*3.2);if(c.neuf)c.body.rotation.z=(.045*Math.sin(t*1.9+.6)+.05*ease(t,1.3,1.6)*(1-ease(t,1.7,2.1)))*(1-lean);
  // bras écartés (dos, puis face)
  const w=.12*Math.sin(t*5),cs=Math.cos(c.body.rotation.y),sn=Math.sin(c.body.rotation.y),T=(s,v)=>v.set(s*4.55*cs,3.35+w*s,-s*4.55*sn+.25*cs);
  T(-1,hR);T(1,hL);const dep=o.dec?ease(t,o.dec,o.dec+.45):1;if(dep<1){repos(o.quand);hR.copy(rR);hL.copy(rL)}
  const g1=ease(t,1.7,I-.05);if(c.neuf){hG.set(sn,.35,cs);c.arms[0].paume.copy(hG).lerp(vT.set(.1,-1,.1),g1*(1-fin)).lerp(vT.set(.25,.9,.45),fin);c.arms[1].paume.copy(hG).lerp(vT.set(-.1,1,.15),ease(t,1.5,2.1))}
  if(t<I+.42){const g=grip(o);hG.copy(g);if(c.neuf){hG.z-=.62;hG.y+=.2;hG.x-=.12}if(t<I)hG.x-=.35*(1-g1);hR.lerp(hG,g1);hR.y+=Math.sin(g1*Math.PI)*.8}
  else{hG.copy(o.lache||(o.lache=c.neuf?grip(o).clone().add(vT.set(-.12,.2,-.62)):grip(o).clone()));hG.lerp(hR.set(-3.4,3.1,2.4),fin);hR.copy(hG)}
  hL.lerp(vT.set(2.3,2.1,2.5),ease(t,1.7,2.4));hL.lerp(vT.set(3.4,3.1,2.4),fin);
  poleR.set(-.8,mix(-.6,.5,g1*(1-fin)),mix(-.6*cs,-.5,g1));poleL.set(.8,-.6,-.5*cs);
  c.solve(c.arms[0],hR,poleR);const L=c.solve(c.arms[1],hL,poleL);
  // regard, clin d'œil, sourcils
  c.head.rotation.set(-.42*lean+.06*Math.sin(t*2.3),.14*Math.sin(t*1.9)*(1-lean),.05*Math.sin(t*2.7));
  const wink=ease(t,1.42,1.5)*(1-ease(t,1.68,1.78)),bl=Math.max(0,1-Math.abs(t-(I+.8))/.08);
  c.expr(wink,bl,ease(t,1.35,1.5));
  // la bille part de sa main gauche
  if(t<I+.02){const thr=ease(t,I-.5,I);if(c.neuf)vT.copy(c.arms[1].creux).add(CR.position).sub(W.position);else{vT.copy(L).add(CR.position).sub(W.position);vT.y+=.32;vT.z+=.12}if(t>I-.5){pose(o,0);const q=ball.position.clone();ball.position.lerpVectors(vT,q,thr);ball.position.y+=Math.sin(thr*Math.PI)*1.1}else ball.position.copy(vT)}
}
function cinema(on){CR.visible=decor.visible=on;if(TV){front.intensity=on?1.9:0;rim.intensity=on?1.3:0}if(!on){front.intensity=rim.intensity=0;$('#shiny').hidden=true}}
function vueCroupier(){const T=Math.tan(cam.fov*Math.PI/360),p=cam.aspect<1,d=Math.max((p?3.5:5.5)/(T*cam.aspect),(p?3.9:3.75)/T),t=new THREE.Vector3(WX,p?2.1:2.45,-3.4);return{p:t.clone().add(new THREE.Vector3(Math.sin(.12)*.95*d,.33*d,.94*d)),t}}

/* ---------- caméra : cadrer des points dans une zone de l'écran ---------- */
const circle=(x,z,r,y)=>Array.from({length:12},(_,i)=>new THREE.Vector3(x+Math.cos(i*Math.PI/6)*r,y,z+Math.sin(i*Math.PI/6)*r));
const matP=()=>[[-1,-1],[1,-1],[1,1],[-1,1]].map(a=>new THREE.Vector3(a[0]*(MW/200+.1),0,a[1]*(MH/200+.1))),wheelP=circle(WX,0,3.26,.4);
const tmp=new THREE.PerspectiveCamera(),v3=new THREE.Vector3();
function frame(pts,el,[l,t,r,b],az=0){
  const off=new THREE.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)),right=new THREE.Vector3(Math.cos(az),0,-Math.sin(az)),up=new THREE.Vector3(-Math.sin(az),0,-Math.cos(az)); // zone en fractions de l'écran
  tmp.fov=cam.fov;tmp.aspect=cam.aspect;tmp.updateProjectionMatrix();
  const c=new THREE.Vector3();pts.forEach(p=>c.add(p));c.divideScalar(pts.length);let d=12;const T=Math.tan(cam.fov*Math.PI/360);
  for(let i=0;i<24;i++){tmp.position.copy(c).addScaledVector(off,d);tmp.lookAt(c);tmp.updateMatrixWorld();
    let x0=9,x1=-9,y0=9,y1=-9;pts.forEach(p=>{v3.copy(p).project(tmp);x0=Math.min(x0,v3.x);x1=Math.max(x1,v3.x);y0=Math.min(y0,v3.y);y1=Math.max(y1,v3.y)});
    const k=Math.max((x1-x0)/(2*(r-l)),(y1-y0)/(2*(b-t)));d*=1+(k-1)*.8;
    c.addScaledVector(right,((x0+x1)/2-(l+r-1))*d*T*cam.aspect*.8);c.addScaledVector(up,((y0+y1)/2-(1-t-b))*d*T/Math.sin(el)*.8)}
  return{p:tmp.position.clone(),t:c.clone()}}
const views={};let mode='bet',shot=null;
const goal=()=>{if(mode==='close'){const q=ball.position;return frame(circle(WX+q.x*.8,q.z*.8,.95,.2),.86,[.04,.04,.96,.96])}return views[mode]};
const TOP=122,BOT=176;
function setViews(){views.crou=vueCroupier();views.wheel=frame(wheelP,.92,[.03,.05,.97,.95]);
  if(TV)views.bet=views.result=frame([...matP(),...circle(WX,0,3.3,.3),...[-1,1].map(k=>new THREE.Vector3(WX+k*1.5,5.55,-4.9))],.74,[.015,.02,.985,.975],.04);
  else if(portrait){const u=VW()/420/innerHeight;views.bet=frame(matP(),1.45,[.015,TOP*u,.985,1-BOT*u],Math.PI/2);views.result=frame(wheelP,1.05,[.02,.02,.98,.45])}
  else{views.bet=frame(matP(),cam.aspect<1.95?1.32:1.08,[.015,.215,.985,.835]);views.result=frame(wheelP,1.0,[.02,.05,Math.max(.5,1-385/uiW),.96])}}
function moveCam(dt){const g=goal();if(!shot)shot={p:g.p.clone(),t:g.t.clone()};const k=TEST?1:1-Math.exp(-dt*(mode==='close'?2.6:3.4));shot.p.lerp(g.p,k);shot.t.lerp(g.t,k);cam.position.copy(shot.p);cam.lookAt(shot.t);return shot.p.distanceToSquared(g.p)>1e-5}

/* ---------- boucle d'affichage : ne dessine que si quelque chose bouge ---------- */
// télé peu puissante : image un peu moins fine quand ça bouge, de plus en plus légère tant que ce n'est pas fluide ; nette à l'arrêt
const FIN=[.75,.6,.5,.4];let LV=0,lent=0,PR=0; if(TV){try{LV=Math.min(3,+localStorage.getItem('roulette-tv-fluide2')||0)}catch(e){}}
function finesse(){const d=TV?Math.min(1,FIN[LV]+(spinning?0:.25)):Math.min(devicePixelRatio||1,2);if(d!==PR){PR=d;renderer.setPixelRatio(d);wake(400)}}
function mesure(ms){if(LV>2||TEST&&!Q.has('lent'))return;lent=lent*.9+ms*.1;if(lent>38){lent=0;LV++;try{localStorage.setItem('roulette-tv-fluide2',LV)}catch(e){}finesse()}}
// tout préparer d'avance (croupier, rideau, lumières), sinon la télé se fige à sa première apparition
function chauffe(){if(renderer.faux||spinning||!views.bet)return;const d=dolly.visible,g=glows.n0.visible,vue=v=>{cam.position.copy(v.p);cam.lookAt(v.t);renderer.render(scene,cam)};
  dolly.visible=glows.n0.visible=true;cinema(true);acteurs.forEach((a,i)=>{if(a){prend(i);vue(views.bet)}});prend(releve());cinema(false);vue(views.wheel);dolly.visible=d;glows.n0.visible=g;cinema(true);vue(views.bet);shot=null;wake(500)}
const CAD=[38,60,90,140];let dessin=0,cout=16,vient=false,awake=0,last=0,idle=0,fps=0;
function wake(ms=250){awake=Math.max(awake,performance.now()+ms)}
function loop(t){requestAnimationFrame(loop);const dt=Math.min(TV?.2:.05,(t-last)/1000);if(TV&&sp)mesure(Math.min(150,t-last));if(vient&&!sp)cout=cout*.85+.15*Math.min(300,t-last);vient=false;last=t;
  if(sp)spinStep(t);else if(idle){rot+=idle*dt;setRot();setBall(rot+ORDER.indexOf(S.hist[0])*STEP,1.43);wake()}
  if(fall&&fall.g){const k=(t-fall.t)/210;if(k<1){fall.g.position.y=.9*(1-k*k);wake()}else{fall.g.position.y=0;fall=null}}
  if(winM.live){winM.opacity=.3+.3*Math.sin(t/170);wake()}
  if(winPocket.live){winPocket.material.opacity=.38+.3*Math.sin(t/150)}
  const large=TV&&CR.visible&&!sp;if(performance.now()<awake||large){const bouge=moveCam(dt);if(bouge)wake();if(TV&&!sp&&!bouge&&!fall&&t-dessin<Math.max(CAD[LV],cout*2))return;dessin=t;vient=true;if(large)veille(t/1000);renderer.render(scene,cam);fps=fps*.95+.05/Math.max(dt,.001)}}
let uiW=960;
function fit(){
  if(document.activeElement&&document.activeElement.tagName==='INPUT')return; // clavier ouvert
  const w=VW(),h=innerHeight;portrait=!TV&&h>w*1.05;document.body.classList.toggle('portrait',portrait);
  const s=portrait?w/420:Math.min(w/960,h/500),u=$('#ui');uiW=w/s;u.style.width=uiW+'px';u.style.height=h/s+'px';u.style.transform=`scale(${s})`;
  PR=0;finesse();renderer.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();
  if(portrait){const rh=Math.max(100,Math.min(185,854*w*.97/Math.max(200,h-(TOP+BOT)*s)/4.2));layout(55,62,Math.round(rh),Math.round(rh*.6))}else if(TV)layout(60,68,128,86);else layout(60,68,80,54);
  const k=[portrait,RH].join();if(k!==geo){geo=k;drawMat();placeGlows();renderChips();placeDolly()}
  setViews();shot=null;wake(400)}
addEventListener('resize',fit);

/* ---------- ni zoom, ni sélection, ni menu d'appui long au doigt ---------- */
// Safari ignore user-scalable : il faut refuser le geste lui-même
['gesturestart','gesturechange','gestureend'].forEach(t=>document.addEventListener(t,e=>e.preventDefault(),{passive:false}));
document.addEventListener('touchmove',e=>{if(e.touches.length>1)e.preventDefault()},{passive:false});
let doigt=false;document.addEventListener('pointerdown',e=>{doigt=e.pointerType!=='mouse'},true);
document.addEventListener('contextmenu',e=>{if(doigt&&e.target.tagName!=='INPUT')e.preventDefault()},true);
/* ---------- toucher le tapis ---------- */
const ray=new THREE.Raycaster(),floor=new THREE.Plane(new THREE.Vector3(0,1,0),0),gl=$('#gl');
function at(e){ray.setFromCamera(new THREE.Vector2(e.clientX/VW()*2-1,1-e.clientY/innerHeight*2),cam);const h=ray.ray.intersectPlane(floor,v3);return h?spotAt(h.x*100+MW/2,h.z*100+MH/2):null}
let down=false,hlT;const describe=s=>{const v=S.value===VERRE,n=Math.min(v?VMAX:999,Math.ceil((v?1:S.value)*mult(s)));return s.name+(S.cote?' '+fois(mult(s)):'')+' : '+(CLIENT?'tu donnes ':'donne ')+qte(v?0:n,v?n:0)+(CLIENT?' ou tu en bois ':' ou en boit ')+(v?1:Math.ceil(S.value*perte(s)))}, say=t=>$('#label').textContent=t;
gl.addEventListener('pointerdown',e=>{if(spinning)return;down=true;clearTimeout(hlT);try{gl.setPointerCapture(e.pointerId)}catch(_){}const s=at(e);highlight(s);if(s)say(describe(s))});
gl.addEventListener('pointermove',e=>{if(spinning||(!down&&e.pointerType!=='mouse'))return;const s=at(e);highlight(s);if(s)say(describe(s))});
gl.addEventListener('pointerup',e=>{if(!down)return;down=false;if(spinning)return;const s=at(e);if(s)place(s);hlT=setTimeout(()=>highlight(null),450)});
gl.addEventListener('pointercancel',()=>{down=false;highlight(null)});
function place(s){
  const p=player(S.active);if(!p){CLIENT?askName():openInvite();return}
  if(CLIENT&&!canPlay())return;
  const free=room(p);
  const v=S.value===VERRE;if(v&&verres(p.id)){say('Un seul verre par tour');tone(180,.15,'sine',.15);return}
  if(!v&&free<=0){say(`Maximum atteint : ${gg(S.max)} par tour`);tone(180,.15,'sine',.15);return}
  const amt=v?1:Math.min(S.value,free),dit=v?vv(1):gg(amt);
  if(CLIENT){if(act2('bet',{id:s.id,amt,v:v?1:0})){sChip();say(`${dit} sur ${s.name}${S.cote?' '+fois(mult(s)):''}`)}return}
  if(!bet(p,s,amt,v))return;
  clearMarker();fall={key:s.id+'|'+p.id+(v?'|v':''),t:performance.now()};sChip();save();render();say(`${p.name} mise ${dit} : ${s.name}`)}
const hint=()=>TV?S.players.some(p=>!p.away)?'Faites vos jeux':'Scanne le QR code pour rejoindre la table':CLIENT?clientHint():!S.players.length?'Scanne le QR code pour rejoindre la table':S.bets.length?'Faites vos jeux':'Choisis un joueur, ses gorgées, puis touche le tapis';
function placeDolly(){if(marker===null)return;const c=cells['n'+marker];dolly.position.set(wx(c.x+c.w/2),0,wz(c.y+(portrait?c.h*.25:marker?66:c.h*.7)));dolly.scale.setScalar(portrait?1.2:.95)}
function clearMarker(){if(marker===null)return;marker=null;dolly.visible=false;winM.live=false;Object.values(glows).forEach(m=>{m.material=glowM;m.visible=false})}

/* ---------- interface ---------- */
function render(){
  const P=$('#players'),sc=P.scrollLeft;P.innerHTML='';
  if(!CLIENT&&player(S.active)?.away){const q=S.players.find(p=>!p.away);if(q)S.active=q.id}
  S.players.filter(p=>!p.away||joue(p.id)||(CLIENT&&p.id===S.active)).forEach(p=>{const d=document.createElement('div');d.className='pl'+(p.id===S.active?' on':'');d.style.setProperty('--c',p.color);d.innerHTML='<u></u><b></b><span class="y"></span><i></i>';
    const st=staked(p.id);d.children[1].textContent=p.name;const ve=verres(p.id);d.children[2].textContent=ve&&!st?ve:st;d.children[3].innerHTML=(st||!ve?GOUTTE:'')+(ve?(st?' 1':'')+CHOPE:'');
    d.onclick=()=>{if(CLIENT)return;S.active=p.id;save();render()};P.appendChild(d)});
  const a=document.createElement('button');a.id='add';a.textContent='QR code';a.onclick=openInvite;if(!CLIENT)P.appendChild(a);P.scrollLeft=sc;if(CLIENT){const m=P.querySelector('.on');if(m)P.prepend(m)}
  listeTV();suite();if(!$('#modal').hidden)listeGorgees();
  renderChips();
  $('#hist').innerHTML=S.hist.slice(0,10).map(n=>`<em class="${col(n)}">${n}</em>`).join('');
  if(!S.verre&&S.value===VERRE||S.value!==VERRE&&S.value>S.max)S.value=1;document.querySelectorAll('.val').forEach(b=>{b.classList.toggle('on',b.dataset.v===''+S.value);b.hidden=b.dataset.v===VERRE?!S.verre:+b.dataset.v>S.max});if(cotes.m!==S.cote)cotes();if(drawVals.c!==S.active){drawVals.c=S.active;drawVals()}say(hint())}
if(TV){const d=document.createElement('div');d.id='tv';d.innerHTML='<div id="tvt" class="y">Scanne pour jouer</div><div id="tvq"></div><div id="tvu"></div><div id="tvb"><div id="tvl"></div></div>';document.body.appendChild(d);$('#tvb').appendChild($('#side'));const v=document.createElement('div');v.id='ver';v.textContent=VERSION;document.body.appendChild(v)}
// des dessins plutôt que des mots : losanges, cases du tapis, goutte pour une gorgée, chope pour un verre
const dessine=(n,h,l)=>`<var class="ds y-${n}" style="height:${h}em;width:${l}em"></var>`,
  losange=c=>dessine(c?'losr':'losn',1.3,1.88),PL={1:[1.5,1.5],2:[1.5,2.85],3:[2.3,.76],4:[1.9,1.9],6:[2.3,1.44]},plan=n=>dessine('m'+n,...PL[n]),GOUTTE=dessine('goutte',1.2,.86),CHOPE=dessine('chope',1.35,1.29);
function tuiles(b){const n=b.nums,k=b.id[0],i=+b.id[b.id.length-1],t=(x,c)=>`<s class="${c||'g'}">${x}</s>`;
  const x=k==='d'?t(`${i*12+1}-${i*12+12}`):k==='c'?t([...n].sort((a,b)=>a-b).slice(0,3).join(', ')+'…'):k==='s'?i===2?losange(1):i===3?losange(0):t(['1-18','Pair','','','Impair','19-36'][i]):n.length===6?t(n[0]+'-'+n[5]):n.map(v=>t(v,col(v))).join('');
  return`<em>${x}${b.v?CHOPE:''}</em>`}
function listeTV(){if(!TV)return;const L=S.players.filter(p=>!p.away),l=$('#tvl');l.textContent='';l.className='';
  if(!L.length){l.textContent='En attente des joueurs';return}
  L.forEach(p=>{const d=document.createElement('div'),u=document.createElement('u'),b=document.createElement('b'),i=document.createElement('i'),m=S.bets.filter(b=>b.pid===p.id);
    d.className='tvp';u.style.backgroundColor=p.color;b.textContent=p.name;i.innerHTML=m.length?m.map(tuiles).join(''):spinning?'ne joue pas':'…';d.appendChild(u);d.appendChild(b);d.appendChild(i);l.appendChild(d)});
  // grand tant que ça tient, puis plus petit, puis deux colonnes
  const trop=()=>l.scrollHeight>innerHeight*.535;
  if(L.length<9){if(!trop())return;l.className='serre';if(!trop())return}
  l.className='deux';const h=Math.min(8,49.5/Math.ceil(L.length/2));for(const d of l.children)d.style.height=h+'vh'}
const bar=$('#bar');
JETONS.forEach(v=>{const b=document.createElement('button');b.className='val';b.dataset.v=v;b.setAttribute('aria-label','Miser '+(v===VERRE?vv(1):gg(v)));b.onclick=()=>{S.value=v;sChip();save();render()};bar.appendChild(b)});
const drawVals=()=>document.querySelectorAll('.val').forEach((b,i)=>b.replaceChildren(chipTop(player(S.active)?.color||'#7a6a4a',JETONS[i])));
// rappel des multiplicateurs, sous le tapis du téléphone et en haut de la télé
function cotes(){cotes.m=S.cote;const c=$('#cotes');c.hidden=!S.cote;c.innerHTML=[[losange(1)+losange(0),18],['<s class="g">1-12</s>',12],...[6,4,3,2,1].map(n=>[plan(n),n])].map(([d,n])=>`<span>${d}<b>${fois(RAPPORT[n]*S.cote)}<small>${n} chance${n>1?'s':''}<br>sur 37</small></b></span>`).join('')+`<em class="oui">Gagné : tu donnes ${fois(S.cote)} à ${fois(5*S.cote)}</em><em class="non">Perdu : tu bois ${fois(S.cote)}, ou ${fois(2*S.cote)} de 1 à 6 numéros</em>`;drawMat()}
function act(t,fn,id){const b=document.createElement('button');b.className='act';b.textContent=t;b.onclick=fn;b.id=id;bar.appendChild(b);return b}
act('Annuler',()=>{if(CLIENT){if(canPlay())act2('undo');return}undo(S.active);save();render()},'undo');
if(CLIENT)act('Remettre',()=>{if(canPlay()&&act2('rebet'))sChip()},'rebet');
act('Réglages',openBank,'bank');
const sb=act('Rien ne va plus',()=>spin(),'spin');sb.className='y';
$('#snd').onclick=function(){S.sound=!S.sound;this.textContent=S.sound?'Son':'Son coupé';musique();save()};$('#snd').textContent=S.sound?'Son':'Son coupé';
$('#gor').onclick=openGorgees;$('#full').onclick=fullscreen;$('#inv').onclick=openInvite;$('#inv').hidden=!!CLIENT||!WEB||TV;
function fullscreen(){try{if(document.fullscreenElement)document.exitFullscreen();else document.documentElement.requestFullscreen().catch(()=>say('Plein écran refusé par cette appli'))}catch(e){say('Plein écran refusé par cette appli')}}
addEventListener('keydown',e=>{if((e.key==='f'||e.key==='F')&&$('#modal').hidden)fullscreen()});
function modal(h){$('#box').innerHTML=h;$('#modal').hidden=false}
const close=()=>{$('#modal').hidden=true;if(document.activeElement)document.activeElement.blur();fit()};
function undo(pid){for(let i=S.bets.length-1;i>=0;i--)if(S.bets[i].pid===pid){S.bets.splice(i,1);return}}
function sure(b,fn){let ok=false;b.onclick=()=>{if(!ok){ok=true;b.textContent='Toucher encore pour confirmer';b.classList.add('on');return}fn()}}
function openBank(){
  if(spinning)return;const p=CLIENT?null:player(S.active),regle=(k,v)=>{S[k]=v;if(CLIENT)act2('cmd',{a:'set',cle:k,v});else{if(k==='vm')musique();save()}};
  modal(`<h2>Réglages</h2><label class="vol">Musique<input id="vm" type="range" min="0" max="100" step="5"></label><label class="vol">Effets<input id="ve" type="range" min="0" max="100" step="5"></label><p>Maximum de gorgées par joueur et par tour</p><div class="row" id="mx"></div><p>Multiplicateurs (gagné ×1 à ×5, perdu ×1 ou ×2)</p><div class="row" id="bo"></div><p>Jeton verre cul sec (1 par tour)</p><div class="row" id="vr"></div>${p?'<p id="st"></p><div class="row"><button id="clr">Reprendre ses mises</button><button id="del">Retirer ce joueur</button></div>':''}${CLIENT?'':'<button id="reset">Nouvelle soirée (tout effacer)</button>'}<button id="no">Fermer</button><p class="ver">Version ${VERSION}</p>`);
  for(const k of['vm','ve']){const e=$('#'+k);e.value=S[k];e.oninput=()=>{S[k]=+e.value;if(!CLIENT)regle(k,S[k])};e.onchange=()=>{regle(k,+e.value);if(k==='ve'&&!CLIENT)sChip()}}
  const opt=(id,k,l)=>l.forEach(([v,t])=>{const b=document.createElement('button');b.textContent=t;b.className=S[k]===v?'on':'';b.onclick=()=>{regle(k,v);render();openBank()};$(id).appendChild(b)});
  opt('#mx','max',[[1,'1'],[2,'2'],[3,'3'],[5,'5']]);opt('#bo','cote',[[0,'Sans'],[.5,'Moitié'],[1,'Entiers']]);opt('#vr','verre',[[true,'Avec'],[false,'Sans']]);
  if(p){$('#st').textContent='Joueur choisi : '+p.name;const vide=()=>{S.bets=S.bets.filter(b=>b.pid!==p.id)};
    $('#clr').onclick=()=>{vide();save();render();close()};
    sure($('#del'),()=>{vide();S.players=S.players.filter(q=>q!==p);S.last=S.last.filter(b=>b.pid!==p.id);S.active=S.players[0]?.id||0;save();render();close()})}
  if(!CLIENT)sure($('#reset'),()=>{S.players=[];S.bets=[];S.last=[];S.hist=[];S.active=0;S.tours=[];S.tot={};clearMarker();save();render();close()});$('#no').onclick=close}
const line=(p,t,c='')=>{const d=document.createElement('div');d.className='res';d.style.setProperty('--c',p.color);d.innerHTML='<u></u><span></span><span class="y"></span>';d.children[1].textContent=p.name;d.children[2].textContent=t;if(c)d.children[2].classList.add(c);return d};
// l = [gorgées données, gorgées bues, verres donnés, verres bus] ; court : 1 = télé nombreuse, 2 = télé pleine
// pourquoi : les mises sorties avec leur calcul (on donne), les mises perdues (on boit) ; gardé quelques tours pour le bouton Gorgées
const motifs={};
function pourquoi(B,gagne){if(!B.length)return'';const som=v=>B.reduce((a,b)=>a+(!b.v===!v?prix(b,gagne):0),0),a=som(0),v=som(1);
  return`<i class="pq"><strong>${gagne?'Gagné':'Perdu'}</strong> ${B.map(b=>'<em>'+tuiles(b)+(b.v?'':' '+b.amt)+((gagne||!b.v)&&S.cote?' '+fois(gagne?mult(b):perte(b)):'')+'</em>').join(' <q>+</q> ')}${gagne&&v>VMAX?` <small>${VMAX} verres au plus</small>`:a%1||v%1?' <small>arrondi au-dessus</small>':''}</i>`}
function bilan(x,l,moi,pq){for(const[m,g,v,c,i]of[[moi?'donnes ':'donne ',l[0],l[2],'plus',0],[moi?'bois ':'boit ',l[1],l[3],'moins',1]])if(g||v){const e=document.createElement('b');e.className=c;e.setAttribute('aria-label',m+qte(g,v));
  e.innerHTML=(pq?pq[i]:'')+'<i class="ef">'+m+(g?g+`<i class="mot">\u00a0gorgée${g>1?'s':''}</i>`+GOUTTE:'')+(v?(g?' + ':'')+v+CHOPE:'')+'</i>';x.appendChild(e)}if(pq)x.parentNode.classList.add('expl')}
const poids=([d,b,v=0,w=0])=>(d+10*v)*100-b-10*w;
// qui boit quoi, consultable à tout moment : les derniers tours un par un, puis le total de la soirée
let vuTour=0; // numéro du tour affiché, 0 = toujours le dernier
function openGorgees(){
  vuTour=0;modal('<h2>Qui boit quoi</h2><div class="tours"><button id="av" aria-label="Tour d’avant">‹</button><h3 id="g1"></h3><button id="ap" aria-label="Tour d’après">›</button></div><div class="liste" id="gl1"></div><h3>Depuis le début</h3><div class="liste" id="gl2"></div><button id="no" class="on">Fermer</button>');
  const va=d=>()=>{const i=rangTour()+d;vuTour=i>0&&S.tours[i]?S.tours[i].k:0;listeGorgees()};$('#av').onclick=va(1);$('#ap').onclick=va(-1);$('#no').onclick=close;listeGorgees()}
const rangTour=()=>Math.max(0,vuTour?S.tours.findIndex(t=>t.k===vuTour):0);
function listeGorgees(){
  if(!$('#gl1'))return;const i=rangTour(),R=S.tours[i],moi=id=>CLIENT&&id===S.active;
  const faire=(ou,l,vide)=>{const a=l.filter(x=>player(x[0])).sort((x,y)=>moi(y[0])-moi(x[0])||poids(y.slice(1))-poids(x.slice(1)));
    $(ou).replaceChildren(...a.map(([id,...q])=>{const e=line(player(id),''),x=e.children[2];x.className='bilan';if(moi(id))e.children[1].textContent='Toi';bilan(x,q,moi(id),ou==='#gl1'&&motifs[R.k]?motifs[R.k][id]:null);return e}));if(!a.length)$(ou).textContent=vide};
  $('#g1').textContent=R?(i?'Tour '+R.k:'Dernier tour')+' : '+R.n+(R.n?RED.has(R.n)?' rouge':' noir':''):'Dernier tour';$('#av').disabled=!S.tours[i+1];$('#ap').disabled=!i;
  faire('#gl1',R?R.l:[],'Pas encore de tour joué.');faire('#gl2',Object.keys(S.tot).map(k=>[+k,...S.tot[k]]),'Rien pour le moment.')}
/* ---------- lancer ---------- */
function random37(){const u=new Uint32Array(1),lim=Math.floor(4294967296/37)*37;do crypto.getRandomValues(u);while(u[0]>=lim);return u[0]%37}
let lock=null;
const W0=2.1,W1=.22,TAU=3.2,rotAt=s=>W1*s+(W0-W1)*TAU*(1-Math.exp(-s/TAU));
function spin(){
  if(spinning)return;if(!S.bets.length){say('Il faut au moins une mise sur le tapis');return}
  spinning=true;down=false;highlight(null);clearMarker();save();
  try{navigator.wakeLock?.request('screen').then(l=>lock=l).catch(()=>{})}catch(e){}
  const n=forced??random37();forced=null;const D=Math.PI*2*(9+Math.random()*2);S.round++;net.phase='spin';net.n=n;net.D=D;save();push(true);startSpin(n,D)}
function startSpin(n,D){
  spinning=true;down=false;highlight(null);clearMarker();$('#hud').hidden=!CLIENT;document.body.classList.toggle('roule',!!CLIENT);mode='wheel';idle=0;winPocket.live=false;winPocket.material.opacity=0;const dec=TV?1.3:0,intro=INTRO?(CIN.contact-dec)*1000:0;prend(tire(S.round-1));if(intro){mode=TV?'bet':'crou';if(!TV)shot=null;cinema(true);light(WX,5.2);setTimeout(rollStart,intro)}else rollStart();
  if(TV){finesse();listeTV()}
  sp={n,intro,dec,quand:performance.now()/1000,t0:performance.now()+intro,dur:TEST?+Q.get('duree')||.4:11,rot0:rot,D,pk:null}}
// position exacte de la bille à l'instant k (0 à 1) : elle finit toujours dans la case tirée
function pose(o,k){const s=k*o.dur;rot=o.rot0+rotAt(s);setRot();const q=Math.max(0,1-k/.93),a=rot+ORDER.indexOf(o.n)*STEP+o.D*Math.pow(q,2.3);
  let r=2.56,up=0;
  if(k>.6){const f=Math.min(1,(k-.6)/.17);r=2.56-(2.56-1.74)*f*f;if(k>.7&&k<.77)up=.16*Math.sin((k-.7)/.07*Math.PI)}
  if(k>=.77){const f=Math.min(1,(k-.77)/.14);r=1.74-.31*Math.min(1,f*1.6)+.07*Math.sin(f*Math.PI*3)*(1-f);up=Math.abs(Math.sin(f*Math.PI*3.5))*.24*Math.pow(1-f,1.4)}
  setBall(a,r,up);return a}
const INTRO=!TEST||Q.has('intro');
function spinStep(t){const o=sp;wake();
  if(o.intro){const ti=(t-o.t0+o.intro)/1000+o.dec,I=CIN.contact;if(!TV)front.intensity=2.6*(1-ease(ti,I+.5,I+1.3));if(!TV)rim.intensity=1.6*(1-ease(ti,I+.5,I+1.3));
    if(t<o.t0){rot=o.rot0;setRot();croupier(o,Math.max(0,ti));mode=TV?'bet':'crou';return}
    if(ti<(TV?I+1.1:CIN.duree)){pose(o,(t-o.t0)/1000/o.dur);croupier(o,ti)}else if(CR.visible){cinema(false);prend(tire(S.round))}}
  const k=Math.min(1,(t-o.t0)/1000/o.dur),a=pose(o,k);
  if(k>.08&&!o.lit){o.lit=1;light(WX,3.7)}
  mode=k>.63?'close':o.intro&&(t-o.t0)<(TV?250:700)?TV?'bet':'crou':'wheel';rollSet(k<.6?1-k*.8:Math.max(0,(.78-k)*2.4));
  const pk=Math.floor((a-rot)/STEP);if(k>.7&&k<.93&&pk!==o.pk){sTick(.22)}o.pk=pk;
  if(k>=1){cinema(false);crou.shiny(false);prend(tire(S.round));sp=null;idle=W1;rollStop();settle(o.n)}}
function settle(n){
  const tot={};S.bets.forEach(b=>{const p=player(b.pid);if(!p)return;const t=tot[p.id]=tot[p.id]||{p,l:[0,0,0,0],m:[[],[]]},g=b.nums.includes(n);t.m[g?0:1].push(b);t.l[(b.v?2:0)+(g?0:1)]+=prix(b,g)});motifs[S.round]={};delete motifs[S.round-9];Object.values(tot).forEach(t=>{t.l=donne(t.l);motifs[S.round][t.p.id]=t.m=[pourquoi(t.m[0],true),pourquoi(t.m[1],false)]});
  S.last=[...S.last.filter(b=>!S.bets.some(q=>q.pid===b.pid)),...S.bets.map(b=>({...b}))];S.bets=[];S.hist.unshift(n);S.hist.length=Math.min(S.hist.length,20);net.phase='result';net.fin=performance.now()+ATTENTE+(TEST?0:1300);
  if(!CLIENT){const l=Object.values(tot).map(t=>[t.p.id,...t.l]);S.tours=[{k:S.round,n,l},...S.tours].slice(0,8);l.forEach(([id,...q])=>{const c=S.tot[id]||[];S.tot[id]=q.map((v,i)=>v+(c[i]||0))})}save();
  winPocket.rotation.y=-ORDER.indexOf(n)*STEP;winPocket.live=true;
  const list=Object.values(tot).sort((a,b)=>(CLIENT?(b.p.id===S.active)-(a.p.id===S.active):0)||poids(b.l)-poids(a.l)),gagne=t=>t.l[0]||t.l[2],win=list.some(gagne);
  setTimeout(()=>{mode='result';if(TV)cinema(true);$('#side').hidden=false;const d=$('#num');d.className='y '+col(n);d.textContent=n;
    $('#desc').textContent=n===0?'Zéro':`${RED.has(n)?'Rouge':'Noir'}, ${n%2?'impair':'pair'}, ${n<19?'1 à 18':'19 à 36'}`;
    $('#results').replaceChildren(...list.map(t=>{const d=line(t.p,''),x=d.children[2],moi=CLIENT&&t.p.id===S.active;x.className='bilan';if(moi)d.children[1].textContent='Toi';
      bilan(x,t.l,moi,t.m);return d}));
    // sans mise, on ne joue pas le tour : rien à donner, rien à boire, et c'est écrit
    const hors=S.players.filter(p=>!p.away&&!tot[p.id]),h=document.createElement('p'),moiHors=CLIENT&&hors.some(p=>p.id===S.active);h.className='hors';
    if(moiHors){h.textContent='Tu n’as pas misé : tu ne joues pas ce tour.';$('#results').insertBefore(h,$('#results').firstChild)}
    else if(hors.length){h.textContent=(hors.length>1?'Sans mise, ne jouent pas : ':'Sans mise, ne joue pas : ')+(hors.length>5?hors.length+' joueurs':hors.map(p=>p.name).join(', '));$('#results').appendChild(h)}
    // télé : tout le détail tant que ça tient, puis plus serré, puis deux colonnes
    if(TV){const R=$('#results');for(const[c,plein]of[['',0],['',1],['foule',1],['foule deux',1],['foule deux petit',1],['foule deux petit mini',1],['foule deux petit mini sec',1]]){R.className=c;document.body.classList.toggle('tvres',!!plein);if(R.scrollHeight<=R.clientHeight+2&&R.scrollWidth<=R.clientWidth+2)break}}
    $('#eau').hidden=S.round%8!==0;
    render();marker=n;placeDolly();dolly.visible=true;glows['n'+n].material=winM;glows['n'+n].visible=true;winM.live=true;
    if(CLIENT?tot[S.active]&&gagne(tot[S.active]):win){sWin();rain()}else sLose();if(CLIENT)setTimeout(()=>{net.busy=false;apply()},TEST?300:3500)},TEST?0:1300)}
// le croupier est un robot : il montre qui boit quoi pendant 15 secondes, puis ouvre le tour suivant tout seul
const ATTENTE=(TEST?+Q.get('attente')||0:15)*1000,reste=()=>Math.max(0,Math.ceil(((net.fin||0)-performance.now())/1000));
function suite(){const b=$('#next'),r=CLIENT?0:reste(),t=CLIENT?'Fermer':r?'Nouveau tour dans '+r+' s':'Nouveau tour';if(b.textContent!==t)b.textContent=t;if(b.disabled!==!!r)b.disabled=!!r}
function tourSuivant(){if(net.cote!==undefined){S.cote=net.cote;net.cote=undefined}net.phase='bet';T.left=DUREE;T.on=DUREE>0;T.vite=false;save();closeSide()}
$('#next').onclick=()=>{if(CLIENT)closeSide();else if(!reste())tourSuivant()};
function closeSide(){document.body.classList.remove('tvres','roule');$('#side').hidden=true;$('#hud').hidden=false;spinning=false;mode='bet';idle=0;winPocket.live=false;winPocket.material.opacity=0;light(0,5.4);if(TV){cinema(true);finesse()}try{lock?.release()}catch(e){}render();say(hint());wake(1500)}

/* paillettes d'or au-dessus de la roue */
const fxc=$('#fx');let fxOn=0;
function rain(){const g=fxc.getContext('2d'),w=fxc.width=VW()/(TV?2:1),h=fxc.height=innerHeight/(TV?2:1),u=h/500,id=++fxOn;
  const ps=Array.from({length:TV?60:110},()=>({x:w*.3+(Math.random()-.5)*60*u,y:h*.5,vx:(Math.random()-.5)*11*u,vy:-(3+Math.random()*9)*u,a:Math.random()*6,s:(2+Math.random()*3.5)*u,c:['#ffe7a8','#d8b26a','#f7c95c','#fff6dc'][Math.random()*4|0]})),t0=performance.now();let pt=t0;
  (function step(t){const d=Math.min(3,Math.max(0,(t-pt)/16.7));pt=t;g.clearRect(0,0,w,h);if(id!==fxOn||t-t0>2600||$('#side').hidden)return g.clearRect(0,0,w,h);g.globalAlpha=Math.min(1,(2600-(t-t0))/700);
    ps.forEach(p=>{p.x+=p.vx*d;p.y+=p.vy*d;p.vy+=.22*u*d;p.a+=.16*d;g.fillStyle=p.c;g.beginPath();g.ellipse(p.x,p.y,p.s,p.s*Math.abs(Math.cos(p.a))+.6,p.a*.3,0,7);g.fill()});requestAnimationFrame(step)})(t0)}

/* ---------- jeu à plusieurs téléphones ---------- */
// La table décide de tout (tirage, jetons, limites) ; les invités envoient des demandes. Plusieurs relais en parallèle : un seul suffit.
const RELAIS=TEST&&Q.get('relais')?Q.get('relais').split(','):['wss://mqtt.eclipseprojects.io:443/mqtt','wss://public:public@public.cloud.shiftr.io:443','wss://broker.emqx.io:8084/mqtt','wss://broker.hivemq.com:8884/mqtt','wss://test.mosquitto.org:8081/mqtt'];
const rid=(n=10)=>[...crypto.getRandomValues(new Uint8Array(n))].map(x=>'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[x%32]).join('');
let me={cid:rid(16),name:''};
if(CLIENT)try{me=JSON.parse(localStorage.getItem('roulette-moi'))||me}catch(e){}
const saveMe=()=>{try{localStorage.setItem('roulette-moi',JSON.stringify(me))}catch(e){}};if(CLIENT)saveMe();
const script=src=>new Promise((ok,ko)=>{const x=document.createElement('script');x.src=src;x.onload=ok;x.onerror=ko;document.head.appendChild(x)});
const alive=()=>net.conns.some(c=>c.connected);
async function connect(code){
  if(net.code)return;net.code=code;net.base='roulette-gorgees-v1/'+code;
  try{if(!window.mqtt)await script('https://cdn.jsdelivr.net/npm/mqtt@5.10.1/dist/mqtt.min.js')}catch(e){net.code=null;setTimeout(()=>connect(code),4000);return}
  RELAIS.forEach(u=>{const c=window.mqtt.connect(u,{clientId:'rl'+rid(14),keepalive:15,reconnectPeriod:2000,connectTimeout:9000,queueQoSZero:false});
    c.on('connect',()=>{c.subscribe(net.base+(CLIENT?'/etat':'/jeu'),{qos:1});if(CLIENT)join();else push(true);status()});
    c.on('close',status);c.on('error',()=>{});c.on('message',(t,m)=>{let o;try{o=JSON.parse(m.toString())}catch(e){return}try{CLIENT?fromTable(o):fromGuest(o)}catch(e){console.warn(e)}});net.conns.push(c)});
  stayAwake();setInterval(()=>{if(CLIENT){if(!net.joined)join();else if(!document.hidden)act2('ping');render2()}else{sweep();push(true)}},4000)}
const send=(t,o,retain)=>{const m=JSON.stringify(o);let ok=false;net.conns.forEach(c=>{if(c.connected){c.publish(net.base+t,m,{qos:1,retain:!!retain});ok=true}});return ok};
function stayAwake(){try{navigator.wakeLock?.request('screen').then(l=>lock=l).catch(()=>{})}catch(e){}}
addEventListener('visibilitychange',()=>{if(!document.hidden&&net.code){stayAwake();if(!CLIENT)push(true)}});
function status(){const b=$('#inv');if(b&&!CLIENT)b.textContent=!net.code?'Inviter':alive()?`Inviter (${S.players.filter(p=>p.cid&&!p.away).length})`:'Connexion…'}

const ABSENT=TEST?9000:40000;
function sweep(){if(!alive()){net.t0=Date.now();return}let c=0;S.players.forEach(p=>{if(p.cid&&!p.away&&Date.now()-Math.max(net.vu[p.cid]||0,net.t0)>ABSENT){p.away=true;c=1}});if(c){save();if(!spinning)render()}}
if(CLIENT)addEventListener('pagehide',()=>{if(net.joined)act2('bye')});
// côté table
function push(now){if(CLIENT||!net.code)return;if(!now){if(!net.timer)net.timer=setTimeout(()=>push(true),110);return}
  clearTimeout(net.timer);net.timer=0;net.v=Math.max(Date.now(),net.v+1);const m=new Map();S.bets.forEach(b=>{const k=b.pid+'|'+(b.v?1:0)+'|'+b.id;m.set(k,(m.get(k)||0)+b.amt)});
  send('/etat',{v:net.v,at:Date.now(),tl:T.on?Math.round(T.left):-1,tp:T.pause,ph:net.phase,k:S.round,n:net.n,D:net.D,max:S.max,ct:S.cote,vr:S.verre?1:0,vm:S.vm,ve:S.ve,r:S.round,h:S.hist.slice(0,12),g:S.tours.map(t=>[t.k,t.n,t.l]),tt:S.players.filter(p=>S.tot[p.id]).map(p=>[p.id,...S.tot[p.id]]),p:S.players.map(p=>[p.id,p.name,p.chips,p.bought,p.color,p.cid||'',p.away?1:0]),b:[...m].map(([k,a])=>{const q=k.split('|');return[+q[0],q[2],a,+q[1]]})},true);status()}
function fromGuest(o){
  if(!o||typeof o.m!=='string'||typeof o.c!=='string'||o.c.length>24||net.seen.has(o.m))return;net.seen.add(o.m);if(net.seen.size>4000)net.seen=new Set([...net.seen].slice(-1000));
  let p=S.players.find(p=>p.cid===o.c);if(p){net.vu[p.cid]=Date.now();if(p.away){p.away=false;save();render();say(p.name+' est de retour')}}
  if(o.t==='ping'){if(!p)push();return}
  if(o.t==='bye'){if(p){p.away=true;save();if(!spinning)render()}return}
  if(o.t==='join'){const name=String(o.name||'').trim().slice(0,14);if(!name||p||S.players.length>=40){push();return}
    p=S.players.find(q=>q.away&&q.name.toLowerCase()===name.toLowerCase());
    if(p){p.cid=o.c;p.away=false}else{const used=S.players.map(p=>p.color),st=0;p={id:S.nextId++,name,cid:o.c,chips:st,bought:st,color:COLORS.find(c=>!used.includes(c))||COLORS[S.players.length%COLORS.length]};S.players.push(p);if(!player(S.active))S.active=p.id}
    net.vu[o.c]=Date.now();save();render();if(!spinning)say(name+' rejoint la table');status();return}
  if(o.t==='cmd'){const v=o.v;if(!p||!TV||o.a!=='set')return; // les réglages sont ouverts à tous les joueurs, le reste appartient au robot
    if(o.cle==='max'?[1,2,3,5].includes(v):o.cle==='cote'?[0,.5,1].includes(v):o.cle==='verre'?typeof v==='boolean':(o.cle==='vm'||o.cle==='ve')&&v>=0&&v<=100){if(o.cle==='cote'&&spinning)net.cote=v;else S[o.cle]=v;musique();save();render()}
    push(true);return}
  if(!p||spinning||o.k!==S.round){push();return}
  if(o.t==='bet'){const q=VALID.get(o.id),v=!!o.v;if(!q||!(o.amt>0&&o.amt<=5))return;if(bet(p,q,Math.min(o.amt,room(p)),v)){clearMarker();fall={key:q.id+'|'+p.id+(v?'|v':''),t:performance.now()};sChip()}}
  else if(o.t==='undo')undo(p.id);
  else if(o.t==='rebet')S.last.filter(b=>b.pid===p.id).forEach(b=>bet(p,b,b.amt,b.v));
  save();render()}
const lien=()=>location.origin+BASE+(TEST?location.search.replace(/[?&]tv\b/,'?_'):'')+'#t-'+S.code;
async function dessineQR(ou,url){if(!window.qrcode)await script('https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js');const q=window.qrcode(0,'M');q.addData(url);q.make();const n=q.getModuleCount();
  ou.replaceChildren(canvas((n+8)*10,(n+8)*10,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#000';for(let y=0;y<n;y++)for(let x=0;x<n;x++)if(q.isDark(y,x))g.fillRect((x+4)*10,(y+4)*10,10,10)}))}
async function openInvite(){
  if(!S.code){S.code=rid(6);save()}
  connect(S.code);const url=lien();
  modal(`<h2>Scanne pour jouer</h2><div id="qr"></div><p id="u"></p><div class="row"><button id="cp" class="on">Envoyer le lien</button><button id="no">Fermer</button></div>`);$('#u').textContent=url;
  $('#no').onclick=close;$('#cp').onclick=async()=>{try{if(navigator.share)await navigator.share({title:'Roulette des gorgées',text:'Rejoins la table de roulette',url});else{await navigator.clipboard.writeText(url);$('#cp').textContent='Lien copié'}}catch(e){}};
  try{await dessineQR($('#qr'),url)}catch(e){}}

// minuteur des mises : la table compte, les téléphones affichent
// dès que tous les présents ont misé, il ne reste que 10 secondes
const DUREE=(TEST?+Q.get('chrono')||0:20)*1000, PRESSE=10000, T={left:DUREE,on:false,vite:false,pause:false,main:false,t:performance.now(),sec:-1};
$('#chrono').onclick=()=>{if(CLIENT||TV)return;T.main=!T.main;tick();push(true)};
const tousMises=()=>{const L=S.players.filter(p=>!p.away);return L.length>0&&L.every(p=>joue(p.id))};
function tick(){
  const now=performance.now(),dt=now-T.t;T.t=now;if(!$('#side').hidden){suite();if(!CLIENT&&ATTENTE&&!reste())tourSuivant()}
  if(CLIENT){if(T.on&&!T.pause)T.left=Math.max(0,T.left-dt)}
  else if(DUREE){
    if(spinning){T.on=false;T.left=DUREE;T.vite=false}
    else{if(!T.on&&S.bets.length){T.on=true;push()}
      if(T.on&&!T.vite&&T.left>PRESSE&&tousMises()){T.vite=true;T.left=PRESSE;say('Tout le monde a misé, la roue part dans 10 secondes');push(true)}
      const p=T.main||!$('#modal').hidden;if(p!==T.pause){T.pause=p;push(true)}
      if(T.on&&!p){T.left-=dt;if(T.left<=0){T.left=DUREE;T.vite=false;if(S.bets.length)spin();else push(true)}}}}
  const c=$('#chrono'),s=Math.ceil(T.left/1000);c.hidden=!T.on||(CLIENT?spinning||phase()!=='bet':spinning);
  c.textContent=T.pause?'Pause':Math.floor(s/60)+':'+String(s%60).padStart(2,'0');c.classList.toggle('vite',s<=10&&!T.pause);
  if(!c.hidden&&!T.pause&&s!==T.sec&&s<=5&&s>0)tone(880,.09,'triangle',.16);T.sec=s}
setInterval(tick,200);

// côté invité
const phase=()=>net.pending?.ph, lost=()=>!alive()||Date.now()-net.last>15000;
const clientHint=()=>!net.pending?'Connexion à la table…':lost()?'Table injoignable, je réessaie…':!player(S.active)?'Touche le tapis pour rejoindre':phase()==='result'?'Le prochain tour arrive tout seul':phase()!=='bet'?S.bets.some(b=>b.pid===S.active)?'La roue tourne':'Pas de mise : tu ne joues pas ce tour':S.bets.some(b=>b.pid===S.active)?'Mise posée, la roue part à la fin du temps':'Mise pour jouer : touche le tapis';
function canPlay(){if(phase()==='bet'&&T.on&&T.left<=0){say('Trop tard, rien ne va plus');return false}if(phase()==='bet'&&!lost()&&player(S.active))return true;say(clientHint());return false}
const act2=(t,o={})=>{const quiet=t==='ping'||t==='bye',ok=send('/jeu',{m:rid(12),c:me.cid,t,k:net.round,...o});if(!ok&&!quiet)say('Pas de connexion, réessaie');return ok};
function join(){if(me.name&&!net.joined)send('/jeu',{m:rid(12),c:me.cid,t:'join',name:me.name})}
const render2=()=>{if(net.pending&&(lost()||net.wasLost)){net.wasLost=lost();say(clientHint())}};
function askName(){
  if(!$('#modal').hidden)return;modal('<h2>Rejoindre la table</h2><input id="nm" maxlength="14" placeholder="Ton prénom" autocomplete="off"><button id="ok" class="on">Jouer</button>');$('#nm').value=me.name;
  const go=()=>{const v=$('#nm').value.trim();if(!v)return $('#nm').focus();audio();me.name=v;saveMe();net.joined=false;join();close();say('Je rejoins la table…')};
  $('#ok').onclick=go;$('#nm').onkeydown=e=>{if(e.key==='Enter')go()}}
function fromTable(o){if(!o||!Array.isArray(o.p)||!Array.isArray(o.b)||!(o.v>net.v))return;net.v=o.v;net.last=Date.now();net.pending=o;T.on=o.tl>=0;T.left=+o.tl||0;T.pause=!!o.tp;apply()}
function apply(){
  const o=net.pending;if(!o||net.busy)return;
  S.players=o.p.map(a=>({id:+a[0],name:String(a[1]).slice(0,14),chips:+a[2],bought:+a[3],color:/^#[0-9a-f]{6}$/i.test(a[4])?a[4]:'#888888',cid:a[5],away:!!a[6]}));
  S.bets=o.b.filter(b=>VALID.has(b[1])).map(b=>{const q=VALID.get(b[1]);return{pid:+b[0],id:q.id,nums:q.nums,pay:q.pay,amt:+b[2],v:b[3]?1:0}});
  S.hist=o.h.filter(n=>Number.isInteger(n)&&n>=0&&n<37);S.max=+o.max||2;S.cote=[0,.5,1].includes(o.ct)?o.ct:1;S.verre=o.vr!==0;if($('#modal').hidden){S.vm=+o.vm||0;S.ve=o.ve>=0?+o.ve:80}S.round=+o.r||0;
  const nb=l=>(Array.isArray(l)?l:[]).filter(Array.isArray).map(a=>[0,1,2,3,4].map(i=>+a[i]||0));S.tours=(Array.isArray(o.g)?o.g:[]).filter(t=>Array.isArray(t)&&t[1]>=0&&t[1]<37).slice(0,8).map(t=>({k:+t[0]||0,n:Math.floor(t[1]),l:nb(t[2])}));S.tot={};nb(o.tt).forEach(a=>S.tot[a[0]]=a.slice(1));
  const m=S.players.find(p=>p.cid===me.cid);S.active=m?m.id:0;
  if(m)net.joined=true;else if(net.joined){net.joined=false;me.name='';askName()}
  const fresh=net.round!==undefined&&o.k!==net.round;net.round=o.k;
  if(o.ph==='spin'&&fresh&&Number.isInteger(o.n)&&o.n>=0&&o.n<37&&!spinning){if(!$('#modal').hidden&&!$('#gl1')&&!$('#nm'))close();render();net.busy=true;startSpin(o.n,Math.min(80,Math.max(50,+o.D||60)));return}
  if(spinning&&o.ph==='bet')closeSide();
  const key=JSON.stringify([o.p,o.b,o.h,o.ph,o.k,o.tt,o.ct,o.vr]);if(key!==net.key){net.key=key;if(o.b.length&&o.ph==='bet')clearMarker();render()}}

/* ---------- démarrage ---------- */
function dress(){Object.keys(memo).forEach(k=>delete memo[k]);drawMat();drawVals();render();wake(500)}
chargeRoue();fit();dress();if(TV){chauffe();cinema(true)}requestAnimationFrame(loop);
if(CLIENT){connect(CLIENT);if(!me.name)askName()}else if(TV){if(!S.code){S.code=rid(6);save()}connect(S.code);$('#tvu').textContent=lien().replace(/^https?:\/\//,'');dessineQR($('#tvq'),lien()).catch(()=>{});musique()}else if(WEB&&!TEST&&!S.players.length)openInvite();else if(WEB&&S.code)connect(S.code);
Promise.all([document.fonts.load('40px "Yeseva One"','0à'),document.fonts.load('800 40px "Alegreya Sans"','0'),document.fonts.load('500 16px "Alegreya Sans"','a'),imagesPretes]).then(dress).catch(()=>{});
window.ROULETTE_PRET=1;
if(TEST)window.__t={prend,tire,acteur:()=>acteurs.indexOf(crou),lance:()=>spin(),modeles:()=>modele&&roue,labo:()=>({renderer,scene,cam,sun,front,rim,CR,decor,crou,THREE}),dessin:()=>[renderer.info?.render.triangles,renderer.info?.render.calls],mus:()=>mus&&[mus.volume,mus.paused],LV:()=>LV,cine:(ti,sh)=>{$('#hud').hidden=true;cinema(true);light(WX,5.2);const o={n:17,dur:11,rot0:.6,D:sh?62:62.000001};rot=o.rot0;setRot();if(ti>CIN.contact)pose(o,(ti-CIN.contact)/11);croupier(o,ti);front.intensity=2.6;rim.intensity=1.6;mode='crou';moveCam(1);wake(1500)},push,render,net,T,VALID,get S(){return S},force:n=>forced=n,spotAt,room,fps:()=>fps,ready:()=>document.fonts.check('40px "Yeseva One"'),
  cells,xy:(x,y)=>{v3.set(wx(x),0,wz(y)).project(cam);return[(v3.x+1)/2*VW(),(1-v3.y)/2*innerHeight]},
  shot:(n,k,m)=>{$('#hud').hidden=true;light(WX,3.7);pose({n,dur:11,rot0:.6,D:62},k);mode=m;moveCam(1);wake(800)},
  ballOk:n=>{const o={n,dur:11,rot0:Math.random()*6,D:60+Math.random()*9};pose(o,1);const b=ball.position,a=Math.atan2(b.x,-b.z)-rot;return ORDER[((Math.round(a/STEP)%37)+37)%37]===n}};
</script></body></html>
'''
import json,io,base64,re,glob
from PIL import Image
def sym(m):
    im=Image.open(f'symboles/{m[1]}.png').convert('RGBA');b=io.BytesIO();im.save(b,'WEBP',quality=88,method=6);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
v=lambda n:json.load(open(f'node_modules/@fontsource/{n}/package.json'))['version']
(__import__('os').makedirs('roulette',exist_ok=True),open('roulette/index.html','w'))[1].write(re.sub('@SYM:([a-z0-9-]+)@',sym,HEAD.replace('YV',v('yeseva-one')).replace('AV',v('alegreya-sans'))+JS.replace('@VERSION@',__import__('time').strftime('%Y%m%d.%H%M'))))

open('roulette/musique.mp3','wb').write(open('../musique.mp3','rb').read())
__import__('os').makedirs('roulette/modeles',exist_ok=True)
for f in glob.glob('../modeles/*.*'):open('roulette/modeles/'+__import__('os').path.basename(f),'wb').write(open(f,'rb').read())
