/* Shepherd Squad series kit.
   One shell for the three games: Road to Zion (running), Training Camp (activities) and Tactics (strategy).
   It gives every game the same bar, game tabs, title card, level chips, series strip, language switch,
   sound setting and star count. The mission days (leader, lesson, Big Idea) live here once, so the games
   cannot drift apart. Wording follows the Shepherd Squad Field Manual v2026.11.27. */
(function(){
'use strict';
var D = document, H = D.documentElement;
function get(k){ try { return localStorage.getItem(k); } catch(e){ return null; } }
function put(k, v){ try { localStorage.setItem(k, v); } catch(e){} }
function json(k){ try { return JSON.parse(get(k) || 'null'); } catch(e){ return null; } }
function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
function T(en, tl){ return '<span class="l-en" lang="en">' + en + '</span><span class="l-tl" lang="tl">' + tl + '</span>'; }

var THEME = {ref:'John 10:27 (NKJV)', text:'Jesus said, “My sheep hear My voice, and I know them, and they follow Me.”'};

/* The four mission days. Lessons and Big Ideas are the Field Manual's own words. */
var DAYS = [
 {n:1, leader:'Moses', title:'The Rescue', icon:'🌊', color:'#2f7fc1', soft:'#dcecf9', from:'Egypt', to:'the Wilderness', place:'Egypt → Red Sea → Wilderness',
  lesson:{en:'God calls us and equips us. He rescues us from bondage and guides us through His laws.',
          tl:'Tinatawag at inihahanda tayo ng Diyos. Inililigtas Niya tayo mula sa pagkaalipin at ginagabayan sa pamamagitan ng Kanyang mga utos.'},
  big:{en:'Do not be afraid! God will rescue us!', tl:'Huwag matakot! Ililigtas tayo ng Diyos!'},
  verse:{ref:'Psalm 25:9 (ESV)', text:'God leads the humble in what is right, and teaches the humble His way.'}},
 {n:2, leader:'Joshua', title:'The Strategy', icon:'🎺', color:'#c0702c', soft:'#f8e6d4', from:'the Wilderness', to:'the Promised Land', place:'Jordan River → Gilgal → Jericho',
  lesson:{en:'God leads us to victory through courage and obedience.',
          tl:'Dinadala tayo ng Diyos sa victory kapag matapang tayo at sumusunod sa Kanya.'},
  big:{en:'Be strong and courageous. God leads us!', tl:'Magpakalakas at magpakatapang. Diyos ang nangunguna sa atin!'},
  verse:{ref:'Psalm 56:3 (NKJV)', text:'Whenever I am afraid, I will trust in You.'}},
 {n:3, leader:'David', title:'The Heart', icon:'🎵', color:'#7b52b9', soft:'#ece4f7', from:'the Promised Land', to:'Natural Zion', place:'Shepherd’s Fields → Procession → Mount Zion',
  lesson:{en:'God looks at the heart, not just the appearance. He invites us into His presence through praise and worship.',
          tl:'Tinitingnan ng Diyos ang puso, hindi lang ang panlabas. Iniimbitahan Niya tayo sa Kanyang presensya sa pamamagitan ng praise and worship.'},
  big:{en:'I will praise King Jesus!', tl:'Pupurihin ko si King Jesus!'},
  verse:{ref:'Psalm 23:1 (NLT)', text:'The LORD is my shepherd; I have all that I need.'}},
 {n:4, leader:'Jesus', title:'The Glory', icon:'✝️', color:'#c4462f', soft:'#f9e2dc', from:'Natural Zion', to:'Spiritual Zion', place:'Nazareth → Cross Bridge → Spiritual Zion',
  lesson:{en:'Jesus is the Good Shepherd who leads us to our Highest Home and our Highest Purpose: knowing Him more and more.',
          tl:'Si Jesus ang Good Shepherd na nagdadala sa atin sa ating Highest Home at Highest Purpose: ang makilala Siya nang higit pa.'},
  big:{en:'Knowing Jesus is my highest goal!', tl:'Ang makilala si Jesus ang highest goal ko!'},
  verse:{ref:'John 10:14 (NLT)', text:'Jesus said, “I am the good shepherd; I know my own sheep, and they know me.”'}}
];

var GAMES = [
 {id:'run', href:'/shepherd-squad/play/', icon:'🏃', name:'Road to Zion', dir:'shepherd-squad',
  genre:['Running game', 'Running game'],
  what:['Run the whole journey, from Egypt to Spiritual Zion.', 'Takbuhin ang buong journey, mula Egypt hanggang Spiritual Zion.'],
  pitch:['Run with the Squad from <b>Egypt</b> all the way to <b>Spiritual Zion</b>, our Highest Home! Four rounds, one for each mission day: Moses, Joshua, David and Jesus.',
         'Tumakbo kasama ang Squad mula <b>Egypt</b> hanggang <b>Spiritual Zion</b>, ang ating Highest Home! Apat na round, isa bawat mission day: Moses, Joshua, David at Jesus.']},
 {id:'camp', href:'/training-camp/play/', icon:'⛺', name:'Training Camp', dir:'training-camp',
  genre:['Puzzles and activities', 'Puzzles at activities'],
  what:['Learn each day’s lesson, words and memory verse.', 'Pag-aralan ang lesson, words at memory verse ng bawat araw.'],
  pitch:['Eight Bible activities for every mission day: puzzles, mazes, coloring and more, with a level for every age group from 4 to 16.',
         'Walong Bible activities para sa bawat mission day: puzzles, mazes, coloring at iba pa, may level para sa bawat age group mula 4 hanggang 16.']},
 {id:'tactics', href:'/tactics/play/', icon:'🛡️', name:'Tactics', dir:'tactics',
  genre:['Strategy game', 'Strategy game'],
  what:['Lead Israel through the battles between the Red Sea and the Promised Land.', 'Pangunahan ang Israel sa mga labanan mula Red Sea hanggang sa Promised Land.'],
  pitch:['Think before every step! Lead Moses, Joshua and Caleb through 16 long battles in 4 chapters, from Egypt to the edge of the Promised Land. <i>(The story is in English.)</i>',
         'Mag-isip bago humakbang! Pangunahan sina Moses, Joshua at Caleb sa 16 na mahahabang laban sa 4 na chapter, mula Egypt hanggang sa gilid ng Promised Land. <i>(English ang kuwento.)</i>']}
];
function game(id){ for (var i = 0; i < GAMES.length; i++) if (GAMES[i].id === id) return GAMES[i]; return GAMES[0]; }

/* ---------- language (shared with the whole Dunong Laro site) ---------- */
var subs = {lang:[], sound:[]};
function lang(){ return H.getAttribute('data-lang') === 'en' ? 'en' : 'tl'; }
(function(){ var l = get('dunongLaroLang'); if (l !== 'en' && l !== 'tl') l = lang(); H.setAttribute('data-lang', l); })();   // the saved choice wins on every page
function setLang(l, quiet){
 l = l === 'en' ? 'en' : 'tl'; H.setAttribute('data-lang', l); if (!quiet) put('dunongLaroLang', l);
 var b = D.querySelectorAll('[data-sq-lang]'); for (var i = 0; i < b.length; i++) b[i].setAttribute('aria-pressed', b[i].getAttribute('data-sq-lang') === l);
 subs.lang.forEach(function(f){ f(l); });
}
/* ---------- sound: one switch for the three games ---------- */
function sound(){ return get('shepherdSquadSound') !== '0'; }
function setSound(on, quiet){
 on = !!on; if (!quiet) put('shepherdSquadSound', on ? '1' : '0');
 var b = D.querySelectorAll('[data-sq-sound]'); for (var i = 0; i < b.length; i++){ b[i].textContent = on ? '🔊' : '🔈'; b[i].setAttribute('aria-pressed', on); }
 subs.sound.forEach(function(f){ f(on); });
}
(function(){ // first visit after the update: keep what each game had saved before
 if (get('shepherdSquadSound') !== null) return;
 var camp = json('dunongLaroCamp');
 if (get('ssq_mute') === '1' || (camp && camp.sound === false)) put('shepherdSquadSound', '0');
})();

/* ---------- progress in the three games (all kept on the device) ---------- */
function progress(){
 var r = json('shepherdSquadSave') || {}, c = json('dunongLaroCamp') || {}, t = json('ssq_prog3') || {};
 var rs = (r.stars || []).reduce(function(a, b){ return a + (b || 0); }, 0);
 var cs = 0, k; for (k in (c.stars || {})) cs += c.stars[k] || 0;
 var e = t.e || [], h = t.h || [], ts = 0, n = Math.max(e.length, h.length, 16);
 for (var i = 0; i < n; i++) ts += Math.max(e[i] || 0, h[i] || 0);
 return {run:{stars:rs, max:12, rounds:Math.min(4, r.unlocked || 0)}, camp:{stars:cs, max:384}, tactics:{stars:ts, max:48}, total:rs + cs + ts};
}
function refreshStars(){
 var p = progress(), i, el = D.querySelectorAll('[data-sq-stars]');
 for (i = 0; i < el.length; i++){ var g = el[i].getAttribute('data-sq-stars'); el[i].textContent = g === 'all' ? '⭐ ' + p.total : '★ ' + p[g].stars + ' / ' + p[g].max; }
}

/* ---------- pieces of the shared screen ---------- */
function bar(id, o){
 o = o || {}; var g = game(id);
 return '<header class="sqbar sq">'
  + '<a class="sq-home" href="/" target="_top" aria-label="Dunong Laro">← <span>Dunong Laro</span></a>'
  + '<button class="sq-brand" type="button" data-sq-go="home" title="Home"><span aria-hidden="true">🐑</span><span>Shepherd Squad<small>' + g.name + '</small></span></button>'
  + '<span class="sq-sp"></span>'
  + (o.extra || '')
  + '<span class="sq-pill" data-sq-stars="all" title="Squad stars">⭐ 0</span>'
  + '<button class="sq-pill" type="button" data-sq-sound aria-label="Sound">🔊</button>'
  + '<div class="sq-lang" role="group" aria-label="Language"><button type="button" data-sq-lang="tl">TL</button><button type="button" data-sq-lang="en">EN</button></div>'
  + '</header>';
}
function tabs(id){
 return '<nav class="sqtabs sq" aria-label="Shepherd Squad games">' + GAMES.map(function(g){
  return '<a href="' + g.href + '"' + (g.id === id ? ' aria-current="page"' : '') + '><span class="i" aria-hidden="true">' + g.icon + '</span><span><b>' + g.name + '</b><small>' + T(g.genre[0], g.genre[1]) + '</small></span></a>';
 }).join('') + '</nav>';
}
function verse(v, note){ return '<div class="sq-verse">' + esc(v.text) + '<b>' + esc(v.ref) + (note ? ' · ' + note : '') + '</b></div>'; }
function hero(id, o){
 o = o || {}; var g = game(id);
 return '<section class="sq-hero">'
  + '<img src="/' + g.dir + '/title-640.jpg" srcset="/' + g.dir + '/title-640.jpg 640w, /' + g.dir + '/title.jpg 1280w" sizes="(max-width:760px) 100vw, 420px" width="1280" height="720" alt="Shepherd Squad: ' + g.name + '">'
  + '<div><h1 class="sq-sr">Shepherd Squad: ' + g.name + '</h1><span class="sq-kick">' + T(g.genre[0], g.genre[1]) + '</span>'
  + '<p>' + T(g.pitch[0], g.pitch[1]) + '</p>' + (o.more || '') + verse(THEME, T('Squad theme verse', 'theme verse ng Squad')) + '</div></section>';
}
function step(n, en, tl){ return '<h2 class="sq-h"><span class="n">' + n + '</span><span>' + T(en, tl) + '</span></h2>'; }
/* chips: [{v, icon, name, sub:[en,tl]}] */
function chips(list, cur, attr){
 return '<div class="sq-chips" role="group">' + list.map(function(c){
  return '<button type="button" class="sq-chip" ' + attr + '="' + c.v + '" aria-pressed="' + (c.v === cur) + '"><span class="ic" aria-hidden="true">' + c.icon + '</span><span>' + c.name + '<small>' + T(c.sub[0], c.sub[1]) + '</small></span></button>';
 }).join('') + '</div>';
}
/* the four mission days as cards. o.cur = pressed index, o.locked(i), o.extra(i) = HTML under the place line */
function days(o){
 o = o || {};
 return '<div class="sq-days">' + DAYS.map(function(d, i){
  var lock = o.locked && o.locked(i);
  return '<button type="button" class="sq-day" style="--dc:' + d.color + ';--ds:' + d.soft + '" data-sq-day="' + i + '"' + (o.cur === i ? ' aria-pressed="true"' : ' aria-pressed="false"') + (lock ? ' disabled' : '') + '>'
   + '<span class="ic" aria-hidden="true">' + (lock ? '🔒' : d.icon) + '</span><small>Day ' + d.n + '</small><b>' + d.leader + ': ' + d.title + '</b><small>' + d.place + '</small>' + (o.extra ? o.extra(i) : '') + '</button>';
 }).join('') + '</div>';
}
/* the day's Big Idea and lesson, the same words in every game */
function lesson(i){
 var d = DAYS[i];
 return '<div class="sq-lesson" style="--dc:' + d.color + ';--ds:' + d.soft + '"><b>“' + T(d.big.en, d.big.tl) + '”</b><span>' + T(d.lesson.en, d.lesson.tl) + '</span></div>';
}
function foot(id){
 return '<section class="sq-foot">'
  + '<h2 class="sq-h"><span class="n">★</span><span>' + T('One story, three ways to play', 'Isang kuwento, tatlong paraan ng paglalaro') + '</span></h2>'
  + '<p>' + T('The Shepherd Squad follows four shepherds from Egypt to Spiritual Zion. Your stars from the three games are counted together at the top of the screen.',
            'Sinusundan ng Shepherd Squad ang apat na shepherd mula Egypt hanggang Spiritual Zion. Pinagsasama sa taas ng screen ang stars mo mula sa tatlong laro.') + '</p>'
  + '<div class="sq-series">' + GAMES.map(function(g){
   return '<a class="sq-scard" href="' + g.href + '"' + (g.id === id ? ' aria-current="page"' : '') + '><img src="/' + g.dir + '/card-640.jpg" alt="" width="112" height="63" loading="lazy"><span><b>' + g.icon + ' ' + g.name + '</b><small>' + T(g.what[0], g.what[1]) + '</small><span class="pg sq-stars" data-sq-stars="' + g.id + '"></span></span></a>';
  }).join('') + '</div>'
  + '<ol class="sq-path">' + DAYS.map(function(d){
   return '<li><b>' + d.icon + ' Day ' + d.n + ' · ' + d.leader + '</b>' + d.title + '<br><em>“' + T(d.big.en, d.big.tl) + '”</em></li>';
  }).join('') + '</ol>'
  + '<p class="sq-note">' + T('The Shepherd Squad games follow the <i>Shepherd Squad Field Manual</i>. Bible verses are quoted as in the manual (ESV, NKJV, NLT); Tactics quotes the KJV. Stars and progress stay on this device. No sign-up needed.',
      'Sumusunod ang Shepherd Squad games sa <i>Shepherd Squad Field Manual</i>. Ang Bible verses ay ayon sa manual (ESV, NKJV, NLT); KJV ang gamit ng Tactics. Naka-save sa device na ito ang stars at progress. Walang sign-up.')
  + ' <a href="/guides/shepherd-squad-isang-kuwento-tatlong-laro/" target="_top">' + T('How the three games fit together', 'Paano nagkakaugnay ang tatlong laro') + '</a> · <a href="/guides/" target="_top">' + T('Guides', 'Mga gabay') + '</a> · <a href="/privacy/" target="_top">Privacy</a></p></section>';
}

/* ---------- wiring (once per page) ---------- */
var homeFn = null;
D.addEventListener('click', function(e){
 var t = e.target.closest ? e.target.closest('[data-sq-lang],[data-sq-sound],[data-sq-go]') : null; if (!t) return;
 if (t.hasAttribute('data-sq-lang')) setLang(t.getAttribute('data-sq-lang'));
 else if (t.hasAttribute('data-sq-sound')) setSound(!sound());
 else if (homeFn) homeFn();
});
addEventListener('storage', function(e){
 if (e.key === 'dunongLaroLang' && (e.newValue === 'en' || e.newValue === 'tl')) setLang(e.newValue, true);
 if (e.key === 'shepherdSquadSound') setSound(e.newValue !== '0', true);
 if (e.key === 'shepherdSquadSave' || e.key === 'dunongLaroCamp' || e.key === 'ssq_prog3') refreshStars();
});
/* call after the kit's HTML is on the page, and again after stars change */
function sync(){ setLang(lang(), true); setSound(sound(), true); refreshStars(); }

window.Squad = {THEME:THEME, DAYS:DAYS, GAMES:GAMES, T:T, esc:esc, lang:lang, setLang:setLang, sound:sound, setSound:setSound,
 onLang:function(f){ subs.lang.push(f); }, onSound:function(f){ subs.sound.push(f); }, onHome:function(f){ homeFn = f; },
 progress:progress, refreshStars:refreshStars, bar:bar, tabs:tabs, hero:hero, verse:verse, step:step, chips:chips, days:days, lesson:lesson, foot:foot, sync:sync};
})();
