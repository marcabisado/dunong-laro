/* Road to Zion computer player. Runs the real play page in headless Chrome on a virtual clock (no drawing),
   and plays every round at every level with players of different reaction speed.
   Use: node run_bot.js [trials]   (needs playwright-core and a local server: python3 -m http.server 8765 in the repo root) */
const {chromium} = require(process.env.PW || 'playwright-core');
const TRIALS = +process.argv[2] || 4, BASE = process.env.BASE || 'http://127.0.0.1:8765';
// reaction: seconds of random delay before a jump; miss: chance of not reacting at all to one danger
const PLAYERS = {expert:{delay:0, miss:0}, teen:{delay:.05, miss:.01}, junior:{delay:.09, miss:.03}, primary:{delay:.14, miss:.07}};
const INIT = `
(() => {
  let now = 0; const q = [];
  performance.now = () => now;
  window.requestAnimationFrame = f => { q.push(f); return q.length; };
  window.__frames = n => { for (let i = 0; i < n; i++){ now += 1000/60; const f = q.splice(0); for (const g of f) g(now); } };
  const stub = new Proxy(function(){}, {get:(t, k) => k === 'width' ? 0 : stub, set:() => true, apply:() => stub});
  const gc = HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext = function(k){ return this.id === 'c' ? stub : gc.apply(this, arguments); };
  window.AudioContext = window.webkitAudioContext = undefined;
})();`;
const BOT = `
window.__bot = (cfg) => {
  const G = window.__game, P = G.P; let plan = null, holdT = 0, wait = 0;
  const gY = x => G.groundY(x), W = 30, Hh = 50;
  const hit = (a, b) => a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
  // forward simulation of the player with the game's own numbers. o = {jump, hold, dbl}
  function sim(o, horizon){
    const L = G.level, v = G.speed; let x = P.x, y = P.y, vy = P.vy, ground = P.ground || P.coyote > 0, onPlat = P.onPlat, jumps = P.jumps, t = 0, ref = gY(x + 15) ?? (y + Hh), did = false, holdEnd = -1, landed = -1;
    const obs = L.obs.filter(q => q.x > x - 80 && q.x < x + v*horizon + 120);
    const ens = L.enemies.filter(e => e.alive && !(e.fleeing > 0) && e.x > x - 200 && e.x < x + 1400);
    if (o.jump){ if (ground){ vy = -820; ground = false; onPlat = null; jumps = 1; } else if (jumps < 2){ vy = -730; jumps = 2; } holdEnd = o.hold; }
    while (t < horizon){
      const dt = 1/60; t += dt;
      if (o.dbl != null && !did && t >= o.dbl && !ground && jumps < 2){ did = true; vy = -730; jumps = 2; holdEnd = t + .2; }
      const held = t < holdEnd; if (!held && holdEnd > 0 && t - dt < holdEnd && vy < -380) vy = -380;
      x += v*dt;
      const gF = gY(x + W - 6), gC = gY(x + 15); if (gF !== null && y + Hh > gF + 16 && (gC === null || gC > gF + 16)) x -= v*dt;
      if (ground && onPlat) y = onPlat.y - Hh;
      const pb0 = y + Hh; vy += (held && vy < 0 ? 1900 : 2300)*dt; y += vy*dt;
      const bot = y + Hh, cx = x + 15, gy = gY(cx), wasG = ground, wasP = onPlat; ground = false; onPlat = null;
      if (vy >= 0){
        if (gy !== null && ((wasG && !wasP && bot >= gy - 28) || (pb0 <= gy + 14 && bot >= gy))){ y = gy - Hh; vy = 0; ground = true; }
        for (const pl of L.plats) if (cx > pl.x - 6 && cx < pl.x + pl.w + 6 && pb0 <= pl.y + 10 && bot >= pl.y - (wasP === pl ? 30 : 0) && (!ground || pl.y < y + Hh)){ y = pl.y - Hh; vy = 0; ground = true; onPlat = pl; }
      }
      if (ground){ jumps = 0; if (landed < 0 && (o.jump || !P.ground)) landed = t; }
      else if (wasG && !o.jump && landed < 0 && vy >= 0 && gy === null) return {dead:t, why:'edge'};   // walked off an edge without jumping
      if (gy !== null) ref = gy;
      if (y + Hh > ref + 230) return {dead:t, why:'fall'};
      const pb = {x:x + 4, y:y + 4, w:W - 8, h:Hh - 6};
      for (const q of obs) if (hit(pb, {x:q.x + 4, y:q.by - q.h + 4, w:q.w - 8, h:q.h})) return {dead:t, why:'obs'};
      for (const e of ens){
        let ex = e.x, ey = e.y;
        if (e.type === 'fish'){ const cyc = ((G.t + t)*1.25*(e.spd || 1) + e.ph) % 3; if (cyc >= 1) continue; ey = e.baseY - Math.sin(cyc*Math.PI)*150 - e.h/2; }
        if (e.runner || e.type === 'wisp'){ if (e.active || e.x - P.x < 900) ex = e.x + e.vx*t; }
        else if (e.x0 !== undefined && e.type !== 'fish') ex = Math.max(e.x0, Math.min(e.x1, e.x + e.vx*t));
        if (e.gone && e.gone <= t) continue;
        if (hit(pb, {x:ex + 4, y:ey + 4, w:e.w - 8, h:e.h - 4})){
          if (e.type !== 'boulder' && e.type !== 'rollrock' && vy > 0 && pb0 <= ey + 14){ vy = -620; jumps = 1; e.gone = t; continue; }
          for (const q of ens) delete q.gone; return {dead:t, why:'enemy'};
        }
      }
      for (const c of G.chariots){ if (c.fall || c.fade) continue; const cb = {x:c.x + c.vx*t + 10, y:c.y - 48, w:100, h:46};
        if (hit(pb, cb)){ if (vy > 0 && pb0 <= cb.y + 14){ vy = -650; jumps = 1; } else { for (const q of ens) delete q.gone; return {dead:t, why:'chariot'}; } } }
      if (landed > 0 && t > landed + .12) break;
    }
    for (const q of ens) delete q.gone;
    return {dead:0, landed};
  }
  const JUMPS = []; for (const hold of [.3, .14, .04]) for (const dbl of [null, .22, .34, .46, .6]) JUMPS.push({jump:true, hold, dbl});
  function press(o){ G.press(); holdT = o.hold; if (o.dbl != null) plan = {t:o.dbl, o:{hold:.2}}; }
  window.__botTick = dt => {
    if (holdT > 0){ holdT -= dt; if (holdT <= 0) G.release(); }
    const br = G.level.ev.bridge; if (br && br.active && !br.done) return;
    if (plan){ plan.t -= dt; if (plan.t <= 0){ let o = plan.o; const late = plan.late; plan = null;
      if (late && (P.ground || P.coyote > 0)){ for (const c of JUMPS) if (!sim(c, 1.7).dead){ o = c; break; } }   // a person who jumps a little late still aims the jump
      press(o); } return; }
    if (wait > 0){ wait -= dt; return; }
    if (P.ground || P.coyote > 0){
      const run = sim({}, .3); if (!run.dead) return;                       // nothing in the way for the next 0.3 s
      if (Math.random() < cfg.miss){ wait = .35; return; }                   // did not notice it
      let best = null; for (const o of JUMPS){ const r = sim(o, 1.7); if (!r.dead){ best = o; break; } if (!best || r.dead > best.d){ best = Object.assign({d:r.dead}, o); } }
      if (best.d && run.dead > .12) return;                                  // no clean jump yet: a later one may be
      const d = Math.random()*cfg.delay; if (d < 1/60) press(best); else plan = {t:d, o:best, late:true};
    } else if (P.jumps < 2){
      const cur = sim({}, 1.4); if (!cur.dead) return;
      if (cur.dead > .25 && P.vy < -60) return;                              // still rising, wait for the top
      let best = null; for (const hold of [.2, .05]){ const r = sim({jump:true, hold}, 1.6); if (!r.dead){ best = {hold}; break; } }
      if (!best && cur.dead > .1) return;
      if (Math.random() < cfg.miss){ wait = .2; return; }
      const d = Math.random()*cfg.delay*.6; if (d < 1/60) press(best || {hold:.2}); else plan = {t:d, o:best || {hold:.2}};
    }
  };
};`;
(async () => {
  const b = await chromium.launch({executablePath:'/usr/bin/google-chrome', args:['--no-sandbox']});
  const out = {};
  for (const mode of ['easy', 'normal', 'hard']) for (let stage = 0; stage < 4; stage++) for (const [pn, cfg] of Object.entries(PLAYERS)){
    const key = mode + ' day' + (stage + 1) + ' ' + pn, r = {runs:0, cleared:0, clean:0, overs:0, lost:0, stars:0, score:0, time:0};
    for (let k = 0; k < TRIALS; k++){
      const ctx = await b.newContext({viewport:{width:960, height:540}});
      await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, x => x.abort());
      const p = await ctx.newPage(); await p.addInitScript(INIT); await p.addInitScript(BOT);
      const errs = []; p.on('pageerror', e => errs.push(e.message));
      await p.goto(BASE + '/shepherd-squad/play/'); await p.evaluate(() => window.__frames(5));
      const res = await p.evaluate(([mode, stage, cfg]) => {
        const G = window.__game; G.save.mode = mode; G.save.unlocked = 4; G.startStage(stage);
        window.__bot(cfg); let overs = 0, lost = 0, frames = 0, hearts = null, guard = 0;
        while (frames < 60*60*8){
          const st = G.state;
          if (st === 'cutscene'){ G.beginPlay(); if (G.state === 'cleared') break; }
          else if (st === 'cleared') break;
          else if (st === 'over'){ overs++; const hasCheck = G.P.checkIdx >= 0; window.__frames(40); document.getElementById(hasCheck ? 'ovCheck' : 'ovRetry').click(); hearts = null; if (overs > 12) break; continue; }
          if (hearts !== null && G.P.hearts < hearts) lost += hearts - G.P.hearts; hearts = G.P.hearts;
          window.__frames(1); frames++;
        }
        return {cleared:G.state === 'cleared', overs, lost, frames, stars:(document.getElementById('clStars').textContent.match(/★/g) || []).length - document.querySelectorAll('#clStars .off').length,
                score:+(document.querySelector('#clScore b.tot') || {textContent:0}).textContent, goal:G.level ? G.level.goal : 0, got:G.P.got};
      }, [mode, stage, cfg]);
      if (errs.length) console.log('ERR', key, errs);
      r.runs++; if (res.cleared){ r.cleared++; r.stars += res.stars; r.score += res.score; } if (res.cleared && !res.overs) r.clean++; r.overs += res.overs; r.lost += res.lost; r.time += res.frames/60;
      await ctx.close();
    }
    out[key] = r;
    console.log(key.padEnd(24), 'finished', r.cleared + '/' + r.runs, '| no game over', r.clean + '/' + r.runs, '| game overs/run', (r.overs/r.runs).toFixed(1), '| hearts lost/run', (r.lost/r.runs).toFixed(1), '| stars', (r.stars/Math.max(1, r.cleared)).toFixed(1), '| score', Math.round(r.score/Math.max(1, r.cleared)), '| sec', Math.round(r.time/r.runs));
  }
  await b.close();
})();
