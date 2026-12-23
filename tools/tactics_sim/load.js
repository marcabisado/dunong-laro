// Loads the real game script from the page into Node with a stub DOM and instant timing.
const fs=require('fs');
module.exports=function load(file){
  const html=fs.readFileSync(file,'utf8');
  const a=html.indexOf("<script>\n'use strict';"),b=html.indexOf('</script>',a);
  let src=html.slice(a+8,b);
  const hook=`
  muted=true;beep=()=>{};for(const k in SFX)SFX[k]=()=>{};
  say=()=>Promise.resolve();banner=async()=>{};mission=async()=>{};cine=async()=>{};updateUI=()=>{};setInfo=()=>{};showEnd=()=>{};render=()=>{};pop=()=>{};
  showTitle=()=>{G.phase='title';};
  walk=async(u,path)=>{const[x,y]=unkey(path[path.length-1]);u.x=x;u.y=y;};
  const _l=loseLevel;loseLevel=async(m,w,c)=>{globalThis.T.lastLose=m;return _l(m,w,c);};
  globalThis.T={ev:s=>eval(s),lastLose:''};
  `;
  const i=src.lastIndexOf('setup(0);');
  src=src.slice(0,i)+hook+src.slice(i);
  src=src.replace("const sleep=ms=>new Promise(r=>setTimeout(r,ms));","const sleep=ms=>Promise.resolve();");
  const mk=()=>{const f=function(){};return new Proxy(f,{get(t,p){if(p===Symbol.toPrimitive)return()=>0;if(p==='then')return undefined;if(p===Symbol.iterator)return function*(){};if(p==='length')return 0;return mk();},set(){return true;},apply(){return mk();},construct(){return mk();}});};
  const g=globalThis;g.document=mk();g.window=mk();g.Image=mk();g.requestAnimationFrame=()=>0;g.localStorage={getItem:()=>null,setItem(){}};
  g.screen=mk();g.Squad=mk();g.scrollTo=()=>{};   // the series kit (shepherd-squad/kit/squad.js) is page chrome only; the battles do not need it
  (0,eval)(src);
  return g.T;
};
