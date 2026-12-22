// Test players for Shepherd Squad: Tactics. Usage: node sim.js <index.html> <bot> <games> [levels] [army]
const T=require('./load')(process.argv[2]);const E=T.ev;
const X=E(`({get G(){return G},set G(v){G=v},get units(){return units},set units(v){units=v},get LV(){return LV},get cnt(){return cnt},set cnt(v){cnt=v},
 LEVELS,prog,KINDS,startLevel,reach,autoTurn,aiAct,enemyPhase,calcDanger,carryOpts,doCarry,covered,cloudAt,cloudR,enterCost,isExit,unitAt,active,players,enemies,catchable,
 key,unkey,distField,hard,chaseWon,targetsOf,fight,afterMove,checkBattle,arrive,chaseMove,runEvents,usePillar,battle,moses,dist,adj,cloudOpen,doorsLeft,marked,seen,soldiers,civs,pending,checkHands,stat,
 get W(){return W},get H(){return H}})`);
function RNG(s){let a=s>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
const snap=()=>structuredClone({G:(X.G.sel=null,X.G.range=null,X.G.eRange=null,X.G.carry=null,X.G.atk=null,X.G),units:X.units,cnt:X.cnt,army:X.prog.army,army2:X.prog.army2,e:X.prog.e,h:X.prog.h});
const restore=s=>{const c=structuredClone(s);X.G=c.G;X.units=c.units;X.cnt=c.cnt;X.prog.army=c.army;X.prog.army2=c.army2;X.prog.e=c.e;X.prog.h=c.h;};
const over=()=>X.G.phase!=='player';
/* ---------- battle actions ---------- */
async function finishUnit(u){if(X.active(u)&&X.G.phase==='player'){await X.afterMove(u);if(X.G.phase!=='player'||await X.checkBattle())return true;}await X.runEvents('act');X.calcDanger();return over();}
async function actAI(u){X.players().forEach(p=>{if(p.rng&&!p.done)p.acts=p.kind==='joshua'?2:1;});if(await X.aiAct(u))return true;return finishUnit(u);}
async function place(u,k){const[x,y]=X.unkey(k);u.x=x;u.y=y;u.done=true;if(!u.rng&&await X.arrive(u))return true;return false;}
async function actRandom(u,rnd,attack){const r=X.reach(u),d=[...r.dest];if(await place(u,d[Math.floor(rnd()*d.length)]))return true;
 if(X.active(u)&&u.rng&&attack){await X.afterMove(u);if(await X.checkBattle())return true;const t=[...X.targetsOf(u).values()];if(t.length&&await X.fight(u,t[Math.floor(rnd()*t.length)].t))return true;}
 return finishUnit(u);}
/* retreat: safest reachable tile, near the healer or the spring, still hitting a foe if that is free */
async function actRetreat(u){const r=X.reach(u),el=X.units.find(z=>z.kind==='eleazar'&&X.active(z));let b=null,bv=1e9;
 for(const k of r.dest){const[x,y]=X.unkey(k);let v=(X.G.danger.has(k)?40:0)+(X.marked(x,y)?60:0)+(el&&el!==u?Math.abs(X.dist({x,y},el)-1)*2:x)+(X.LV.map[y][x]==='^'?-3:0)+(X.LV.map[y][x]==='F'?-2:0);if(v<bv){bv=v;b=k;}}
 if(await place(u,b))return true;
 if(X.active(u)&&u.rng){await X.afterMove(u);if(await X.checkBattle())return true;const t=[...X.targetsOf(u).values()].filter(v=>v.d&&v.c===0).sort((a,b)=>b.d-a.d)[0];if(t&&await X.fight(u,t.t))return true;}
 return finishUnit(u);}
/* defend: stay on the camp side of the barricade line, strike from there, otherwise stand in a gap */
async function actDef(u){const r=X.reach(u),lim=6,LV=X.LV;let b=null,bs=-1e9;const ox=u.x,oy=u.y;
 const gaps=[];for(let y=0;y<X.H;y++){const o=X.unitAt(5,y);if(X.enterCost(u,5,y)<1e9&&!(o&&o.gate))gaps.push([5,y]);}
 for(const k of r.dest){const[x,y]=X.unkey(k);if(x>lim)continue;u.x=x;u.y=y;let best=0;
  for(const v of X.targetsOf(u).values()){const sc=Math.min(v.d,v.t.hp)*2+(v.d>=v.t.hp?25:0)-v.c*1.5+(v.t.raid?6:0)-(v.c>=u.hp?80:0);if(sc>best)best=sc;}
  let g=99;for(const[gx,gy]of gaps){const o=X.unitAt(gx,gy);if(o&&o!==u&&o.team==='p')continue;g=Math.min(g,Math.abs(gx-x)+Math.abs(gy-y));}
  const sc=best-g*3-(X.G.danger.has(k)&&u.hp<u.max*.4?15:0);if(sc>bs){bs=sc;b=k;}}
 u.x=ox;u.y=oy;if(b===null)return actHold(u);if(await place(u,b))return true;
 await X.afterMove(u);if(await X.checkBattle())return true;
 for(let n=0;n<2&&X.active(u)&&u.acts>0;n++){const t=[...X.targetsOf(u).values()].filter(v=>v.d&&v.c<u.hp).sort((a,b)=>(b.d>=b.t.hp)-(a.d>=a.t.hp)||b.d-a.d)[0];if(!t)break;if(await X.fight(u,t.t))return true;}
 return finishUnit(u);}
async function actHold(u){u.done=true;if(u.rng){const t=[...X.targetsOf(u).values()].filter(v=>v.d&&v.c<u.hp).sort((a,b)=>(b.d>=b.t.hp)-(a.d>=a.t.hp)||b.d-a.d)[0];if(t&&await X.fight(u,t.t))return true;}return finishUnit(u);}
const order=()=>X.players().filter(p=>X.active(p)&&!p.done&&!p.still&&!p.gate).sort((a,b)=>(!a.rng)-(!b.rng)||b.x-a.x);
/* one battle turn. modes: per-unit choice function */
async function battleTurn(choose,rnd){X.G.busy=true;X.calcDanger();const t0=X.G.turn;
 for(const u0 of order()){const u=X.units[u0.id];if(over()||X.G.turn!==t0)return;if(!X.active(u)||u.done)continue;const m=choose(u);
  if(m==='ai'?await actAI(u):m==='rand'?await actRandom(u,rnd,true):m==='ret'?await actRetreat(u):m==='hold'?await actHold(u):m==='def'?(u.rng?await actDef(u):await actAI(u)):await finishUnit((u.done=true,u)))return;}
 if(!over()&&X.G.turn===t0)await X.enemyPhase();}
function score(){const G=X.G;if(G.phase==='win')return 5000-G.turn*5;if(G.phase==='lose')return -5000+G.turn*20;let s=0;
 for(const u of X.units){if(!u.alive||u.gate&&!u.tent&&u.kind!=='gate')continue;if(u.team==='p'){if(u.major)s+=60*u.hp/u.max+(u.hp<u.max*.35?-40:0);else if(u.rng)s+=14+10*u.hp/u.max;else s+=u.safe?45:25;}
  else s-=u.tent?20+u.hp*.6:u.kind==='gate'?u.hp*1.2:u.boss?10+u.hp*.8:8+u.hp*.7;}
 s+=G.banners.size*35+G.beacons.size*8+(G.hands?60:0)+(G.stone?25:0)+G.pillar*6;
 if(X.LV.goal==='seize'){const c=X.units.find(u=>u.kind==='caleb');s-=Math.abs(c.x-17)+Math.abs(c.y-1);}
 return s;}
const mkPol=(i,pr)=>{const H=X.LV.goal==='hold';if(H&&i===0)return()=> 'def';if(H&&i===1)return u=>u.major&&u.hp<u.max*.5?'ret':'def';if(i===0||(H&&i===2))return()=> 'ai';if(i===1)return u=>u.major&&u.hp<u.max*.5?'ret':'ai';return u=>{const q=pr();return q<(H?.2:.55)?'ai':q<(H?.3:.75)?'ret':q<(H?.4:.9)?'hold':H?'def':'rand';};};
const BOT={
 passive:async()=>{await X.enemyPhase();},
 random:async(rnd)=>battleTurn(()=> 'rand',rnd),
 builtin:async(rnd)=>battleTurn(()=> 'ai',rnd),
 defend:async(rnd)=>battleTurn(()=> 'def',rnd),
 turtle:async(rnd)=>battleTurn(u=>u.rng?'hold':'ai',rnd),
 careless:async(rnd)=>battleTurn(()=>rnd()<.2?'rand':'ai',rnd),
 sloppy:async(rnd)=>battleTurn(()=>rnd()<.4?'rand':'ai',rnd),
 /* expert: tries several plans for the turn, looks two turns ahead, keeps the best; uses the Trumpet when hurt */
 expert:async(rnd,opt)=>{const s0=snap(),N=(opt&&opt.n)||9,D=(opt&&opt.d)||2;let best=null,bs=-1e9;
  for(let i=0;i<N;i++){restore(s0);const seed=Math.floor(rnd()*1e9),pr=RNG(seed);const tr=i%3===2&&X.G.pillar>0&&X.LV.trumpet;
   const pol=mkPol(i,pr);
   if(tr){X.G.busy=false;await X.usePillar();}
   await battleTurn(pol,pr);for(let d=0;d<D&&!over();d++)await battleTurn(()=> 'ai',pr);
   const s=score();if(s>bs){bs=s;best={seed,i,tr};}}
  restore(s0);const pr=RNG(best.seed),i=best.i;const pol=mkPol(i,pr);
  if(best.tr){X.G.busy=false;await X.usePillar();}
  const slip=(opt&&opt.slip)||0;await battleTurn(slip?u=>rnd()<slip?'rand':pol(u):pol,pr);},
 steady:async rnd=>BOT.expert(rnd,{n:4,d:1}),
 kid:async rnd=>BOT.expert(rnd,{n:3,d:1,slip:.15})
};
/* ---------- Chapter 1 (chase) players ---------- */
function goalField(u){const LV=X.LV,G=X.G,W=X.W,H=X.H,src=[];const free=(x,y)=>X.enterCost(u,x,y)<1e9;
 const all=f=>{for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(f(x,y)&&free(x,y))src.push([x,y,0]);};
 if(LV.doors&&X.doorsLeft()){/* handled by caller */}
 if(LV.cloudPath){if(X.cloudOpen())all((x,y)=>X.isExit(x,y));else{const c=X.cloudAt(G.turn+1),c2=X.cloudAt(G.turn+2);all((x,y)=>Math.abs(c[0]-x)+Math.abs(c[1]-y)<=X.cloudR()&&X.covered(x,y)&&Math.abs(c2[0]-x)+Math.abs(c2[1]-y)<=X.cloudR()+1);if(!src.length)all((x,y)=>X.covered(x,y));}}
 else if(LV.wall){if(!G.wallOn){if(u.kind==='moses')src.push([16,5,0]);else all((x,y)=>x>=LV.wallX+1);}else if(!G.parted){if(u.kind==='moses')src.push([16,5,0]);else all((x,y)=>x>=15&&x<=16);}else all((x,y)=>X.isExit(x,y));}
 else if(LV.close){if(u.kind==='moses'){const others=X.players().filter(p=>p!==u&&!p.safe&&X.active(p));if(G.turn>=LV.morning-2&&others.every(p=>p.x>=13)&&!X.pending())src.push([17,5,0]);else all((x,y)=>x===16);}else all((x,y)=>X.isExit(x,y));}
 else all((x,y)=>X.isExit(x,y));
 return X.distField(u,src);}
/* 1-2 planner: alive[t] = tiles where this kind of unit can stand on turn t and still keep up with the cloud to the end */
const planCache=new Map();
function cloudPlan(u){const LV=X.LV,key=LV.n+u.kind+X.hard();if(planCache.has(key))return planCache.get(key);const W=X.W,H=X.H,Tn=LV.cloudPath.length,R=X.cloudR(),mv=u.mv;
 const cost=(x,y)=>{const c=LV.map[y][x];return 'rpPhwtWBDJS'.includes(c)?1e9:c==='s'?2:c==='E'?1e9:1;};
 const cov=(t,x,y)=>{const c=LV.cloudPath[t-1];return Math.abs(c[0]-x)+Math.abs(c[1]-y)<=R;};
 const moves=(x,y)=>{const d=new Map([[x+','+y,0]]),q=[[x,y,0]];while(q.length){q.sort((a,b)=>a[2]-b[2]);const[a,b,c]=q.shift();for(const[dx,dy]of[[1,0],[-1,0],[0,1],[0,-1]]){const nx=a+dx,ny=b+dy;if(nx<0||ny<0||nx>=W||ny>=H)continue;const nc=c+cost(nx,ny);if(nc>mv)continue;const k=nx+','+ny;if(!d.has(k)||nc<d.get(k)){d.set(k,nc);q.push([nx,ny,nc]);}}}return[...d.keys()];};
 const alive=[];alive[Tn]=new Map();for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(cost(x,y)<1e9&&cov(Tn,x,y))alive[Tn].set(x+','+y,1+(18-Math.abs(18-x))*0);
 for(let t=Tn-1;t>=1;t--){alive[t]=new Map();for(let y=0;y<H;y++)for(let x=0;x<W;x++){if(cost(x,y)>=1e9||!cov(t,x,y))continue;const n=moves(x,y).filter(k=>alive[t+1].has(k)).length;if(n)alive[t].set(x+','+y,n);}}
 planCache.set(key,alive);return alive;}
/* 1-1: who goes to which door */
function doorPlan(){const G=X.G,ds=G.doors.filter(d=>d.st<2),squad=X.players().filter(p=>X.active(p));const plan=new Map();
 for(const d of ds.sort((a,b)=>a.t-b.t)){let b=null,bv=1e9;for(const p of squad){if(plan.has(p.id)||p.kind==='sheep'||(d.who&&d.who!==p.kind))continue;if(!d.who&&p.kind==='moses'&&ds.some(z=>z.who==='moses'))continue;const v=Math.abs(p.x-d.x)+Math.abs(p.y-d.y);if(v<bv){bv=v;b=p;}}
  if(b)plan.set(b.id,d);}return plan;}
async function chaseTurn(rnd,o){const G=X.G,t0=G.turn;G.busy=true;X.calcDanger();
 const plan=X.LV.doors?doorPlan():new Map();
 const us=X.players().filter(p=>X.active(p)&&!p.done).sort((a,b)=>(a.kind==='joshua')-(b.kind==='joshua')||(a.kind==='moses')-(b.kind==='moses')||b.x-a.x);
 for(const u0 of us){const u=X.units[u0.id];if(over()||G.turn!==t0)return;if(!X.active(u)||u.done)continue;X.calcDanger();
  const r=X.reach(u),slip=rnd()<o.p;let f;const d=plan.get(u.id);if(slip&&X.LV.doors){u.done=true;continue;}
  const cp=X.LV.cloudPath&&!X.cloudOpen()&&o.plan&&!slip&&u.kind!=='joshua'?cloudPlan(u)[G.turn]:null;
  if(d){const s=[];for(const[dx,dy]of[[1,0],[-1,0],[0,1],[0,-1]]){const x=d.x+dx,y=d.y+dy;if(x>=0&&y>=0&&x<X.W&&y<X.H&&X.enterCost(u,x,y)<1e9)s.push([x,y,0]);}f=X.distField(u,s);}else f=goalField(u);
  let b=null,bv=1e9;
  for(const k of r.dest){const[x,y]=X.unkey(k);let v=f.has(k)?f.get(k):500;
   if(u.kind==='joshua'&&!X.LV.doors&&o.guard){/* Joshua stands between the enemy and the last of the flock */
    const back=X.players().filter(p=>p!==u&&X.active(p)&&p.kind!=='moses').sort((a,b)=>a.x-b.x)[0];const en=X.enemies().sort((a,b)=>b.x-a.x)[0];
    if(back&&en&&X.G.turn>X.G.delay-1){v=Math.abs(x-(back.x-1))+Math.abs(y-back.y)*1.5;if(X.LV.cloudPath&&X.covered(x,y))v+=3;}}
   if(!slip&&!o.blind&&u.kind!=='joshua'&&X.G.danger.has(k)&&!X.isExit(x,y))v+=100;
   if(X.LV.cloudPath&&!X.cloudOpen()&&u.kind!=='joshua'&&!X.covered(x,y)&&!o.blind&&!slip)v+=60;
   if(cp)v=(cp.has(k)?-Math.min(cp.get(k),6)*3:200)+v*.2+(X.G.danger.has(k)?100:0);
   if(u.kind==='joshua'&&o.jrand)v=rnd()*10+(f.has(k)?f.get(k)*.3:5);
   v+=rnd()*(o.noise||.3);if(v<bv){bv=v;b=k;}}
  const[bx,by]=X.unkey(b);u.x=bx;u.y=by;u.done=true;
  if(await X.arrive(u))return;if(over())return;
  if(u.kind==='moses'&&X.active(u)&&X.LV.part&&!X.LV.wind&&!G.parted){}
  if(await X.chaseMove(u))return;
  if(u.kind==='moses'&&X.active(u)&&!o.nocarry){const opts=[...X.carryOpts(u).values()];let c=null,cv=.5;
   for(const q of opts){if(q.a.kind==='joshua')continue;const ff=goalField(q.a),a=ff.get(X.key(q.a.x,q.a.y)),bb=ff.get(X.key(q.tx,q.ty));if(a===undefined||bb===undefined)continue;let gain=a-bb+(q.a.kind==='sheep'?.5:0);
    if(!o.blind&&X.G.danger.has(X.key(q.tx,q.ty))&&!X.isExit(q.tx,q.ty))gain-=50;if(X.LV.cloudPath&&!X.cloudOpen()&&!X.covered(q.tx,q.ty))gain-=50;if(X.LV.cloudPath&&!X.cloudOpen()&&o.plan){const A=cloudPlan(q.a)[G.turn];gain=(A.get(X.key(q.tx,q.ty))||-20)-(A.get(X.key(q.a.x,q.a.y))||-20);if(X.G.danger.has(X.key(q.tx,q.ty)))gain-=50;}if(gain>cv){cv=gain;c=q;}}
   if(c){await X.doCarry(c);if(over()||G.turn!==t0)return;}}
  await X.runEvents('act');if(over())return;}
 if(!over()&&G.turn===t0){
  if(o.cloud&&G.pillar>0&&!X.LV.cloudPath){/* use the Cloud button if someone would be caught */
   const s=snap();await X.enemyPhase();const lost=X.G.phase==='lose'&&/caught/.test(T.lastLose);restore(s);if(lost){X.G.busy=false;X.G.phase='player';await X.usePillar();}}
  X.G.busy=true;await X.enemyPhase();}}
const CH={
 passive:async()=>{await X.enemyPhase();},
 rush:async rnd=>chaseTurn(rnd,{p:0,blind:true,guard:false,nocarry:true}),   /* runs for the goal, never looks at the danger tiles */
 sloppy:async rnd=>chaseTurn(rnd,{p:.25,guard:true,cloud:true}),
 kid:async rnd=>chaseTurn(rnd,{p:.12,guard:true,cloud:true,plan:true}),
 steady:async rnd=>chaseTurn(rnd,{p:0,guard:true,cloud:true,plan:true}),
 careless:async rnd=>chaseTurn(rnd,{p:.1,guard:true,cloud:true}),
 builtin:async rnd=>chaseTurn(rnd,{p:0,guard:true,cloud:true}),
 careful:async rnd=>chaseTurn(rnd,{p:0,guard:true,cloud:true,plan:true}),
 careless2:async rnd=>chaseTurn(rnd,{p:.1,guard:true,cloud:true,plan:true}),
 /* expert: careful play, and takes a turn back in his head if someone would be caught */
 expert:async rnd=>{const s0=snap();let last=null;for(let i=0;i<8;i++){restore(s0);const seed=Math.floor(rnd()*1e9);const t=X.G.turn;await chaseTurn(RNG(seed),{p:0,guard:i%2===0,cloud:true,plan:true});let ok=X.G.phase!=='lose';
   if(ok&&X.G.phase==='player'){const s1=snap();await chaseTurn(RNG(seed+1),{p:0,guard:true,cloud:true,plan:true});ok=X.G.phase!=='lose';restore(s1);}
   last=seed+':'+i;if(ok)return;}}
};
async function play(i,d,bot,seed,army){X.prog.diff=d;{const a=army==='min'?[3,3,4]:army?[army,army,army]:[5,4,5];X.prog.army[d]=d==='e'?a[0]:a[1];X.prog.army2[d]=a[2];}T.lastLose='';await X.startLevel(i);const rnd=RNG(seed*7919+i*31+(d==='h'?7:0));
 const fn=(X.battle()?BOT:CH)[bot]||(X.battle()?BOT:CH).builtin;let n=0;while(X.G.phase==='player'&&n++<45)await fn(rnd);
 return{res:X.G.phase==='win'?'win':X.G.phase==='lose'?'lose':'stuck',turn:X.G.turn,stars:X.prog[d][i],msg:T.lastLose};}
/* searcher: plays like someone who retries a turn when it goes wrong. Returns how many turns had to be replayed before a win */
async function solve(i,d,budget,sd){X.prog.diff=d;T.lastLose='';await X.startLevel(i);const rnd=RNG(i*97+(d==='h'?5:1)+(sd||0)*1013);const st=[snap()],tr=[0];let sims=0,backs=0,deep=0;
 while(sims<budget&&st.length){restore(st[st.length-1]);const n=tr[tr.length-1]++;if(n>=10){st.pop();tr.pop();backs++;continue;}
  const o={p:0,cloud:true,plan:true,guard:n%3!==1,jrand:n%3===2,noise:[.3,.3,1,1.5,2,3,1,2,3,4][n],nocarry:n===7};sims++;
  await chaseTurn(RNG(Math.floor(rnd()*1e9)),o);
  if(X.G.phase==='win')return{win:true,sims,backs,turn:X.G.turn,deep};if(X.G.phase==='lose'){continue;}
  st.push(snap());tr.push(0);deep=Math.max(deep,X.G.turn);}
 return{win:false,sims,backs,deep};}
module.exports={X,T,play,snap,restore,RNG,solve};
if(require.main===module)(async()=>{if(process.argv[3]==='solve'){for(const i of process.argv[4].split(',').map(Number))for(const d of['e','h']){let w=0,ex=[],N=+process.argv[6]||8;for(let k=0;k<N;k++){const r=await solve(i,d,+process.argv[5]||300,k);if(r.win){w++;ex.push(r.sims-r.turn+1);}}console.log('search',X.LEVELS[i].ch+'-'+X.LEVELS[i].n,d==='e'?'Easy':'Hard','found a win',w+'/'+N,'| turns replayed: median',ex.sort((a,b)=>a-b)[ex.length>>1],'max',ex[ex.length-1]);}return;}
 const bot=process.argv[3],N=+process.argv[4]||10,lv=process.argv[5]&&process.argv[5]!=='all'?process.argv[5].split(',').map(Number):[...Array(16).keys()],army=process.argv[6]==='min'?'min':+process.argv[6]||0;
 for(const i of lv){const row=[];for(const d of['e','h']){let w=0,ts=[],why={},st=0;for(let s=1;s<=N;s++){X.prog.e[i]=0;X.prog.h[i]=0;const r=await play(i,d,bot,s,army);if(r.res==='win'){w++;ts.push(r.turn);st+=r.stars;}else{const m=r.res==='stuck'?'stuck':r.msg.replace(/ \d+/g,'').slice(0,34);why[m]=(why[m]||0)+1;}}
   row.push((d==='e'?'Easy ':'Hard ')+String(w).padStart(2)+'/'+N+(ts.length?' t'+Math.min(...ts)+'-'+Math.max(...ts)+' ★'+(st/w).toFixed(1):'')+' '+Object.entries(why).sort((a,b)=>b[1]-a[1]).slice(0,2).map(([k,v])=>v+'x '+k).join('; '));}
  const L=X.LEVELS[i];console.log(bot.padEnd(8),L.ch+'-'+L.n,'|',row.join(' | '));}})();
