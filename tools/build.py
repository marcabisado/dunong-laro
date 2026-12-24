#!/usr/bin/env python3
"""Builds the Dunong Laro pages (everything except the games themselves).

Run from the repo folder:  python3 tools/build.py
Every page has English and Tagalog text side by side (T() inline, B() blocks);
the English | Tagalog switch shows one, remembered as localStorage "dunongLaroLang" (shared with the games).
It rewrites index.html, shepherd-squad/index.html, training-camp/index.html, bakbakan/index.html, quizbee/index.html, climb/index.html, henyo/index.html, sinoako/index.html, sabayan/index.html, pa-quiz/index.html, guides/, privacy/, 404.html and sitemap.xml.
The games live in their own folders (e.g. shepherd-squad/play/index.html) and are edited by hand.
"""
import html, json, os, datetime

SITE = 'https://laro.dunong.org'
TODAY = datetime.date.today().isoformat()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#10150c);--ink:light-dark(#1f2a14,#eef6e4);--soft:light-dark(#5a6b4a,#b5c7a2);--line:light-dark(#dcecc9,#2c3a20);--card:light-dark(#ffffff,#18200f);--mat:#8fcf6a;--acd:light-dark(#2f6b12,#b6e690);--gold:#f2b632}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Outfit,system-ui,sans-serif;overflow-x:clip}
a{color:var(--acd)}
.top{display:flex;gap:14px;align-items:center;padding:12px max(5vw,16px);border-bottom:1px solid var(--line);font-weight:600}
.top a{text-decoration:none;color:inherit;display:flex;align-items:center;gap:8px}
.top img{width:30px;height:30px;border-radius:8px}
.top nav{margin-left:auto;display:flex;gap:16px;font-size:15px}
.top nav a{color:var(--acd)}.top nav a{white-space:nowrap;flex:none}@media(max-width:820px){.top nav{order:3;width:100%;margin-left:0;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}.top nav::-webkit-scrollbar{display:none}.top .lang{margin-left:auto}}
.hero{background:var(--mat);padding:clamp(34px,6vw,76px) max(5vw,16px) clamp(54px,7vw,92px);color:#1f2a14}
.hero small{font-weight:600;font-size:15px;opacity:.8}
h1{font-size:clamp(34px,6vw,54px);line-height:1.06;margin:6px 0 12px;font-weight:700;text-wrap:balance}
.hero p{margin:0;max-width:36em;font-size:18px}
main{padding:0 max(5vw,16px) 64px;margin-top:-40px}
.wrap{max-width:1100px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,320px),1fr));gap:18px}
.card{display:block;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:22px;text-decoration:none;color:inherit;box-shadow:0 14px 30px -18px rgba(31,42,20,.5);transition:transform .15s}
a.card:hover{transform:translateY(-3px)}
a.card:focus-visible{outline:3px solid var(--acd);outline-offset:3px}
.card h2,.card h3{margin:12px 0 6px;font-size:22px;line-height:1.25}
.card p{margin:0;color:var(--soft);font-size:16px}
.card .go{display:inline-block;margin-top:14px;font-weight:600;color:var(--acd)}
.card.soon{box-shadow:none;border-style:dashed;background:transparent}
.card img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:10px;display:block;background:#1d1408}
.cluster{background:linear-gradient(180deg,#fff6d6,#fffdf4);border:2px solid var(--gold);border-radius:22px;padding:clamp(16px,3vw,28px);box-shadow:0 18px 40px -24px rgba(120,80,0,.55)}
.cl-head{margin:0 0 18px}
.cl-tag{display:inline-block;background:var(--gold);color:#2b1d0e;font-weight:700;font-size:14px;border-radius:999px;padding:4px 12px}
.cl-head h2{font-size:clamp(26px,4vw,34px);margin:10px 0 6px;line-height:1.15}
.cl-head p{margin:0;color:var(--soft);font-size:17px;max-width:44em}
.cluster .grid{grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr));gap:16px}
.cluster .card{padding:16px}
.cluster .card h3{font-size:20px}
.cluster .card p{font-size:15px}
.sec{margin-top:44px}
.sec>h2{font-size:26px;margin:0 0 14px}
.btn{display:inline-block;background:var(--gold);color:#2b1d0e;font-weight:700;font-size:18px;padding:12px 22px;border-radius:12px;text-decoration:none;box-shadow:0 5px 0 #a8770f;margin:6px 8px 6px 0}
.btn.alt{background:var(--card);color:var(--ink);border:2px solid var(--line);box-shadow:none}
.sqsg{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
@media(max-width:760px){.sqsg{grid-template-columns:1fr}}
.sqs{display:flex;gap:10px;align-items:center;background:var(--card);border:2px solid var(--line);border-radius:14px;padding:8px;color:var(--ink);text-decoration:none;font-size:14px;line-height:1.3}
.sqs img{flex:none;width:112px;height:63px;object-fit:cover;border-radius:10px}
.sqs b{display:block;font-size:17px}.sqs small{display:block;color:var(--soft);font-weight:700}
.sqs.on{border-color:var(--gold);box-shadow:0 4px 0 var(--gold)}
.game{background:#1d1408;border-radius:16px;overflow:hidden;aspect-ratio:16/9;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)}
.game iframe{width:100%;height:100%;border:0;display:block}
article{max-width:46em}
article h2{font-size:25px;margin:36px 0 8px;line-height:1.25}
article h3{font-size:20px;margin:24px 0 6px}
article li{margin:4px 0}
.box{background:light-dark(#f2faea,#1a2511);border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin:18px 0}
.verse{border-left:5px solid var(--gold);padding:6px 14px;margin:12px 0;font-style:italic}
table{border-collapse:collapse;width:100%;font-size:16px}
td,th{border-bottom:1px solid var(--line);padding:8px 6px;text-align:left;vertical-align:top}
.crumb{font-size:15px;margin:0 0 6px}
.crumb a{color:#1f2a14}
footer{padding:24px max(5vw,16px);border-top:1px solid var(--line);color:var(--soft);font-size:14px}
.pts{float:right;font-weight:700;color:var(--soft)}.box ol{margin:8px 0 0}
.ql li{margin:14px 0}.ans{color:var(--soft)}
details{margin-top:8px}summary{cursor:pointer;font-weight:700;color:var(--acd)}details p{margin:6px 0 0}
.gsec{margin-top:40px}.gsec>h2{font-size:26px;margin:0 0 4px}.gsec>p{margin:0 0 14px;color:var(--soft);max-width:44em}
.pq{display:inline-block;margin-top:6px;font-size:15px;font-weight:600;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:3px 12px;background:var(--card)}
.tools{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}.tools .btn{font:inherit;font-weight:700;font-size:16px;padding:10px 16px;margin:0;cursor:pointer}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0;padding:0;list-style:none}.chips li{margin:0;font-size:14px;font-weight:600;background:light-dark(#f2faea,#1a2511);border:1px solid var(--line);border-radius:999px;padding:2px 10px}
.gm{border:1px solid var(--line);border-radius:16px;padding:16px 18px;margin:16px 0;background:var(--card);scroll-margin-top:12px}.gm h3{margin:0 0 4px;font-size:21px;line-height:1.25}.gm p{margin:8px 0}.gm .rk{display:inline-block;min-width:1.9em;text-align:center;background:var(--gold);color:#2b1d0e;border-radius:999px;padding:0 8px;margin-right:6px;font-weight:700}
.gm .why{border-left:4px solid var(--gold);padding-left:10px;color:var(--soft)}.gm .app{font-weight:600}
.toc{columns:2 16em;column-gap:28px;padding-left:1.4em}.toc li{break-inside:avoid;margin:3px 0}
@media(prefers-reduced-motion:reduce){a.card{transition:none}}
.menu-btn{display:none;font:inherit;font-weight:700;font-size:15px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;padding:6px 14px;min-height:38px;cursor:pointer}
.top{flex-wrap:wrap}
@media(max-width:1499px){.top nav{order:3;width:100%;margin-left:0;flex-wrap:wrap;gap:4px 18px;overflow:visible;padding-bottom:0}.top .lang{margin-left:auto}}
@media(max-width:820px){.top{gap:8px;padding:10px 12px}html.js .menu-btn{display:inline-flex;align-items:center;gap:6px;order:2}html.js .top .lang{margin-left:auto;order:1}html.js .top nav{display:none}html.js .top.open nav{display:grid;grid-template-columns:1fr 1fr;gap:0 14px;border-top:1px solid var(--line);margin-top:4px}html.js .top.open nav a{padding:12px 4px;border-bottom:1px solid var(--line);white-space:normal;font-size:16px}}
@media(max-width:480px){.menu-btn span{display:none}.menu-btn{padding:6px 11px}.top .lang button{padding:6px 8px;font-size:13px}.top>a{font-size:15px;gap:6px}.hero .cta{display:flex;gap:8px}.hero .cta .btn{font-size:15px;padding:11px 8px;margin:0;flex:1 1 auto;text-align:center;white-space:nowrap}}
@media(max-width:345px){.top>a{font-size:0;gap:0}}
.hero.slim{padding:18px max(5vw,16px) 56px}.hero.slim h1{font-size:clamp(27px,4.4vw,42px);margin:4px 0 8px}.hero.slim p{font-size:17px}.hero .crumb{margin:0 0 4px}.hero .upd{display:block;margin-top:8px}
@media(max-width:640px){.hero.slim p{display:none}.hero{padding-top:22px}}
.hero .cta{margin-top:14px}.hero .cta .btn{font-size:17px;padding:11px 18px}
.quick{display:grid;grid-template-columns:repeat(auto-fill,minmax(98px,1fr));gap:8px;margin:14px 0 0;padding:0;list-style:none;max-width:1100px}
.quick a{display:block;text-decoration:none;color:#1f2a14;font-size:13px;font-weight:700;line-height:1.2;text-align:center}.quick img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:8px;display:block;margin-bottom:3px;background:#1d1408;box-shadow:0 4px 10px -6px rgba(0,0,0,.6)}
.more{margin-top:16px}
.grid.games,.cluster .grid.games{grid-template-columns:repeat(auto-fill,minmax(min(100%,200px),1fr));gap:14px}
.grid.games .card{padding:12px}.grid.games .card h2,.grid.games .card h3{font-size:18px;margin:10px 0 4px}
.grid.games .card p{font-size:14.5px;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}.grid.games .card .go{margin-top:8px;font-size:15px}
@media(max-width:640px){.grid.games,.cluster .grid.games{gap:10px}.grid.games a.card{display:grid;grid-template-columns:118px 1fr;column-gap:12px;align-items:center;padding:10px}.grid.games a.card img{grid-column:1;grid-row:1/span 3}.grid.games a.card>:not(img){grid-column:2}.grid.games .card h2,.grid.games .card h3{margin:0 0 2px;font-size:17px}.grid.games .card p{-webkit-line-clamp:2;font-size:14px;line-height:1.35}.grid.games .card .go{margin-top:3px;font-size:14px}.grid.games .card.soon{padding:10px 14px}}
@media print{.top,.dfol,.dfam,.dbar,footer,.crumb,.noprint,.lang,article~.sec,.hero small{display:none!important}.hero{background:none;padding:0 0 8px}h1{font-size:26px}.hero p{font-size:14px}main{margin:0;padding:0}body{font-size:12.5pt;line-height:1.4}article{max-width:none}.box,.gm,.ql li,tr{break-inside:avoid}.box,.gm{box-shadow:none;border-color:#999;background:none}a{color:inherit;text-decoration:none}.btn{display:none}html.noans .ans,html.noans details,html.noans ol.fa{display:none!important}details>summary{display:none}}
html[data-lang=en] .l-tl,html[data-lang=tl] .l-en{display:none!important}
.lang{display:flex;border:1px solid var(--line);border-radius:999px;overflow:hidden;margin-left:4px}
.lang button{font:inherit;font-size:14px;font-weight:600;border:0;background:transparent;color:var(--ink);padding:6px 12px;min-height:36px;cursor:pointer}
.lang button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
@media(max-width:560px){.top{flex-wrap:wrap}.top nav{gap:12px}}
"""

FAMILY = '<!-- dunong-family --><nav class="dfam" aria-label="Dunong sites"><style>.dfam{border-top:1px solid rgba(127,140,150,.28);padding:22px max(5vw,16px) 26px;font:14px/1.45 system-ui,sans-serif;color:inherit}.dfam-in{max-width:980px;margin:0 auto}.dfam-h{margin:0 0 10px;font-size:13px;letter-spacing:.04em;text-transform:uppercase;opacity:.72}.dfam-h a{color:inherit;font-weight:700}.dfam ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}.dfam li>*{display:block;height:100%;box-sizing:border-box;padding:10px 12px;border:1px solid rgba(127,140,150,.28);border-left:4px solid var(--dfc);border-radius:10px;color:inherit;text-decoration:none}.dfam a.dfam-c:hover,.dfam a.dfam-c:focus-visible{background:rgba(127,140,150,.10)}.dfam b{display:block;font-size:15px}.dfam span{display:block;opacity:.75}.dfam em{font-style:normal;font-size:12px;opacity:.7}@media print{.dfam{display:none!important}}</style><div class="dfam-in"><p class="dfam-h">Bahagi ng <a href="https://dunong.org/">Dunong</a></p><ul><li style="--dfc:#ffb733"><a class="dfam-c" href="https://balita.dunong.org/"><b>☀️ Balitang Panalo</b><span>Good news para sa bawat Pilipino, araw-araw</span></a></li><li style="--dfc:#63cccb"><a class="dfam-c" href="https://basa.dunong.org/"><b>📖 Dunong Basa</b><span>Bible-based reading practice para sa mga bata</span></a></li><li style="--dfc:#e3c786"><a class="dfam-c" href="https://agapay.dunong.org/"><b>⭐ Dunong Agapay</b><span>Libreng tools para sa church, school at iba pang organization</span></a></li><li style="--dfc:#d9842f"><a class="dfam-c" href="https://damayan.dunong.org/"><b><img src="https://dunong.org/assets/strands/damayan-128.png" alt="" width="20" height="20">Dunong Damayan</b><span>Tulong-tulong sa oras ng pangangailangan: Akay burol at abuloy page, at mga gabay</span></a></li><li style="--dfc:#2f7fd0"><a class="dfam-c" href="https://presyo.dunong.org/"><b><img src="https://dunong.org/assets/strands/presyo-128.png" alt="" width="20" height="20">Dunong Presyo</b><span>Libreng tools sa presyo: gas, ₱20 na bigas, padala at papeles</span></a></li><li style="--dfc:#8fcf6a"><a class="dfam-c" href="https://laro.dunong.org/"><b>🎮 Dunong Laro</b><span>Libreng Bible games para sa mga bata at kabataan</span><em>Nandito ka · Home ›</em></a></li><li style="--dfc:#d9684f"><a class="dfam-c" href="https://bantay.dunong.org/"><b>🛡️ Dunong Bantay</b><span>Libreng gabay laban sa scam para sa bawat Pilipino</span></a></li><li style="--dfc:#1b6b3a"><a class="dfam-c" href="https://asenso.dunong.org/"><b>🌱 Dunong Asenso</b><span>Libreng tools para sa negosyo, ipon at pera</span></a></li></ul></div></nav><!-- /dunong-family -->'



def T(en, tl):
    """Inline text in both languages."""
    return f'<span class="l-en" lang="en">{en}</span><span class="l-tl" lang="tl">{tl}</span>'


def B(en, tl, tag='div'):
    """A block in both languages."""
    return f'<{tag} class="l-en" lang="en">{en}</{tag}><{tag} class="l-tl" lang="tl">{tl}</{tag}>'


LANG_HEAD = ("<script>(function(){var l;try{l=localStorage.getItem('dunongLaroLang')}catch(e){}"
             "if(l!=='en'&&l!=='tl')l='tl';document.documentElement.setAttribute('data-lang',l);document.documentElement.classList.add('js')})()</script>")
PRINT_JS = """<script>(function(){var r=document.documentElement,open=[];
document.querySelectorAll('[data-print]').forEach(function(b){b.onclick=function(){r.classList.toggle('noans',b.dataset.print==='0');window.print()}});
window.addEventListener('beforeprint',function(){open=[];document.querySelectorAll('details').forEach(function(d){if(!d.open&&d.offsetParent!==null){d.open=true;open.push(d)}})});
window.addEventListener('afterprint',function(){open.forEach(function(d){d.open=false});r.classList.remove('noans')})})()</script>"""
LANG_JS = """<script>(function(){var r=document.documentElement;function set(l){r.setAttribute('data-lang',l);
try{localStorage.setItem('dunongLaroLang',l)}catch(e){}document.querySelectorAll('.lang button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.lang===l)})}
document.querySelectorAll('.lang button').forEach(function(b){b.onclick=function(){set(b.dataset.lang)}});set(r.getAttribute('data-lang')||'tl');
window.addEventListener('storage',function(e){if(e.key==='dunongLaroLang'&&(e.newValue==='en'||e.newValue==='tl'))set(e.newValue)});
var mb=document.querySelector('.menu-btn'),tp=document.querySelector('.top');if(mb&&tp){mb.onclick=function(){var o=tp.classList.toggle('open');mb.setAttribute('aria-expanded',o)}}})()</script>"""

import re
import search_guides  # the guides written for Google searches; their question lists come from the games' banks

# (slug, English title, Tagalog title, English blurb, Tagalog blurb)
GUIDES_OLD = [
    ('paano-laruin-ang-shepherd-squad',
     'How to Play Shepherd Squad: Road to Zion', 'Paano Laruin ang Shepherd Squad: Road to Zion',
     'Controls, tips and how to get a high score in the free Bible running game Shepherd Squad.',
     'Controls, tips at paano kumuha ng mataas na score sa libreng Bible running game na Shepherd Squad.'),
    ('paano-laruin-ang-shepherd-squad-tactics',
     'How to Play Shepherd Squad: Tactics', 'Paano Laruin ang Shepherd Squad: Tactics',
     'Controls, unit stats and battle tips for the free turn-based Bible strategy game: the Red Sea crossing, Amalek, King Sihon and Og the giant king.',
     'Controls, stats ng bawat unit at battle tips para sa libreng turn-based Bible strategy game: ang pagtawid sa Red Sea, si Amalek, si King Sihon at si Og na higanteng hari.'),
    ('paano-gamitin-ang-shepherd-squad-training-camp',
     'How to Use Shepherd Squad: Training Camp', 'Paano Gamitin ang Shepherd Squad: Training Camp',
     'The eight Bible activities, the four age levels, how the stars work and how to print the worksheets for class.',
     'Ang walong Bible activities, ang apat na age level, paano gumagana ang stars at paano i-print ang worksheets para sa klase.'),
    ('shepherd-squad-isang-kuwento-tatlong-laro',
     'Shepherd Squad: One Story, Three Games', 'Shepherd Squad: Isang Kuwento, Tatlong Laro',
     'How Road to Zion, Training Camp and Tactics fit together, which one suits which age, and a simple four-day plan for VBS or Sunday School.',
     'Paano nagkakaugnay ang Road to Zion, Training Camp at Tactics, alin ang bagay sa bawat edad, at isang simpleng four-day plan para sa VBS o Sunday School.'),
    ('bible-game-sa-vbs-at-sunday-school',
     'How to Use a Bible Game in VBS and Sunday School', 'Paano Gamitin ang Bible Game sa VBS at Sunday School',
     'A simple plan for using Shepherd Squad in VBS or Sunday School, with daily, weekly and monthly prizes.',
     'Isang simpleng plano para gamitin ang Shepherd Squad sa VBS o Sunday School, kasama ang daily, weekly at monthly prizes.'),
    ('paano-maglaro-ng-bible-family-feud',
     'How to Play Bible Family Feud in Church (Bible Bakbakan)', 'Paano Maglaro ng Bible Family Feud sa Church (Bible Bakbakan)',
     'Rules, setup, scoring and question ideas for a Family Feud-style Bible game for youth, kids and adults, with a free board and survey.',
     'Rules, setup, scoring at question ideas para sa Family Feud-style Bible game ng youth, kids at adults, may libreng board at survey.'),
    ('paano-gumawa-ng-bible-quiz-bee',
     'How to Run a Bible Quiz Bee in Church', 'Paano Magpatakbo ng Bible Quiz Bee sa Church',
     'Teams, rounds, scoring, timing, question ideas and a sample program for a Bible quiz bee for kids, youth and adults.',
     'Teams, rounds, scoring, oras, question ideas at sample program para sa Bible quiz bee ng kids, youth at adults.'),
    ('sword-drill-sa-church',
     'Sword Drill: Rules, Commands and Tips for Church', 'Sword Drill sa Church: Rules, Commands at Tips',
     'How the Bible Sword Drill works: Attention, Draw swords, Charge!, fair judging, scoring and practice tips for kids and youth.',
     'Paano ginagawa ang Bible Sword Drill: Attention, Draw swords, Charge!, patas na paghuhusga, scoring at practice tips para sa kids at youth.'),
    ('paano-laruin-ang-bible-climb',
     'How to Play Bible Climb, a Millionaire-Style Bible Quiz', 'Paano Laruin ang Bible Climb, Millionaire-Style na Bible Quiz',
     'Rules, the 15-step ladder, safe steps, lifelines and hosting tips for a Millionaire-style Bible game for youth night or family day.',
     'Rules, ang 15-hakbang na hagdan, safe steps, lifelines at tips sa pag-host ng Millionaire-style na Bible game para sa youth night o family day.'),
    ('paano-laruin-ang-bible-henyo',
     'How to Play Bible Henyo, a Pinoy Henyo-Style Bible Game', 'Paano Laruin ang Bible Henyo, Pinoy Henyo-Style na Bible Game',
     'Rules, Classic and Rapid modes, scoring and hosting tips for a Bible guessing game where the partner may only answer Oo, Hindi or Pwede.',
     'Rules, Classic at Rapid mode, scoring at tips sa pag-host ng Bible guessing game kung saan Oo, Hindi o Pwede lang ang sagot ng partner.'),
    ('paano-laruin-ang-bible-sino-ako',
     'How to Play Bible Sino Ako?, a Clue-by-Clue Bible Guessing Game', 'Paano Laruin ang Bible Sino Ako?, Clue-by-Clue na Bible Guessing Game',
     'Simple rules, scoring, the Ano Ako? variant and hosting tips for a Bible guessing game where teams guess a hidden person from up to 5 clues.',
     'Simpleng rules, scoring, ang Ano Ako? variant at tips sa pag-host ng Bible guessing game kung saan huhulaan ng teams ang nakatagong tao mula sa hanggang 5 clue.'),
    ('paano-gamitin-ang-bible-pa-quiz',
     'How to Use Bible Pa-Quiz: Bible Quiz Posts for Your FB Group', 'Paano Gamitin ang Bible Pa-Quiz: Bible Quiz Post para sa FB Group',
     'Step by step: pick a format, roll a random question, choose a template, share the question to Facebook and the answer later. 11 formats explained.',
     'Step by step: pumili ng format, mag-random ng tanong, pumili ng template, i-share sa Facebook at i-post ang sagot. Paliwanag sa 11 format.'),
    ('paano-dumami-ang-comments-sa-church-fb-group',
     '10 Tips for More Comments in Your Church FB Group', '10 Tips para Dumami ang Comments sa Church FB Group',
     'Simple ways to get members talking with a daily Bible question: clear answer instructions, timing, the answer post, replies and avoiding engagement bait.',
     'Simpleng paraan para mag-usap ang members gamit ang Bible question araw-araw: malinaw na instructions, oras, ang answer post, pag-reply at pag-iwas sa engagement bait.'),
    ('bible-tanong-ng-araw-posting-plan',
     'Bible Tanong ng Araw: A 4-Week Posting Plan for Church FB Groups', 'Bible Tanong ng Araw: 4-Week na Posting Plan para sa Church FB Group',
     'A ready schedule for a daily Bible question: a format for each day, a part of the Bible for each week, levels and an end-of-month recap.',
     'Ready na schedule para sa araw-araw na Bible question: format sa bawat araw, bahagi ng Biblia sa bawat linggo, levels at recap sa dulo ng buwan.'),
    ('paano-maglaro-ng-bible-games-solo-mode',
     'How to Play the Bible Games Alone: A Solo Mode Guide', 'Paano Maglaro ng Bible Games nang Mag-isa: Gabay sa Solo Mode',
     'Step-by-step Solo Mode guide for Bible Bakbakan, Quiz Bee, Bible Climb, Bible Henyo and Sino Ako?: settings, scoring and tips for typing answers on a phone, tablet or laptop.',
     'Step-by-step na gabay sa Solo Mode ng Bible Bakbakan, Quiz Bee, Bible Climb, Bible Henyo at Sino Ako?: settings, scoring at tips sa pag-type ng sagot sa phone, tablet o laptop.'),
    ('paano-laruin-ang-bible-sabayan',
     'How to Play Bible Sabayan, a Live Bible Quiz on Phones', 'Paano Laruin ang Bible Sabayan, Live Bible Quiz sa Phone',
     'Rules, scoring, teams and what players do on their phones in a live Bible quiz where everyone answers at the same time. Free, no app, no sign-up.',
     'Rules, scoring, teams at kung ano ang gagawin ng players sa phone sa live Bible quiz kung saan sabay-sabay sumasagot ang lahat. Libre, walang app, walang sign-up.'),
    ('paano-mag-host-ng-live-bible-quiz-sa-phone',
     'How to Host a Live Bible Quiz on Phones for Church, Youth Night or Online', 'Paano Mag-host ng Live Bible Quiz sa Phone para sa Church, Youth Night o Online',
     'A hosting guide for Bible Sabayan: what to prepare, internet and Wi-Fi tips, a 30-minute program, making your own questions, and what to do when a phone drops.',
     'Gabay sa pag-host ng Bible Sabayan: ano ang ihahanda, tips sa internet at Wi-Fi, 30-minutong program, paggawa ng sariling tanong, at ano ang gagawin kapag may na-disconnect na phone.'),
    ('paano-gamitin-ang-phone-remote-sa-bible-games',
     'How to Use the Phone Remote in the Bible Games: Host from Your Phone', 'Paano Gamitin ang Phone Remote sa Bible Games: Ang Phone Mo ang Host',
     'Run Group Mode from your phone: scan the QR code on the laptop, see the answers and host buttons on your phone, and keep the TV for the players.',
     'Patakbuhin ang Group Mode gamit ang phone mo: i-scan ang QR code sa laptop, makita ang sagot at host buttons sa phone, at para sa players lang ang TV.'),
    ('bible-quiz-sa-phone-para-sa-sarili',
     'Free Bible Quiz on Your Phone: A 5-Minute Daily Bible Review', 'Libreng Bible Quiz sa Phone: 5-Minutong Bible Review Araw-araw',
     'A simple weekly plan for a short Bible review with Solo Mode, plus ideas for Sunday School teachers, youth leaders and families. Free, no app, no sign-up.',
     'Simpleng weekly plan para sa maikling Bible review gamit ang Solo Mode, at ideas para sa Sunday School teachers, youth leaders at pamilya. Libre, walang app, walang sign-up.'),
    ('ligtas-na-online-games-para-sa-bata',
     'Safe Online Games for Kids: A Guide for Parents and Teachers', 'Ligtas na Online Games para sa Bata: Gabay para sa Magulang at Teacher',
     'Practical reminders about screen time, names on the leaderboard and playing safely.',
     'Praktikal na paalala tungkol sa screen time, pangalan sa leaderboard at paglalaro nang ligtas.'),
    ('love-of-god-youth-night-bible-games',
     'Love of God Youth Night: A Ready Bible Games Program', 'Love of God Youth Night: Ready na Program ng Bible Games',
     'A ready 90-minute youth night program: Sword Drill with love verses, Sino Ako? about friends in the Bible, and Bible Bakbakan with a church survey. Safe for all ages.',
     'Ready na 90-minutong program para sa youth night: Sword Drill gamit ang love verses, Sino Ako? tungkol sa magkaibigan sa Biblia, at Bible Bakbakan gamit ang church survey. Ligtas para sa lahat ng edad.'),
]
search_guides.add_game_lists(GUIDES_OLD)  # audience pages and Top 15 lists (tools/game_lists.py)
GUIDES = search_guides.GUIDES + GUIDES_OLD


# A guide whose hero and page description differ from its card blurb: slug -> (English, Tagalog)
GUIDE_HERO = {
    'paano-gamitin-ang-phone-remote-sa-bible-games': (
        'A guide to the Group Mode phone remote: scan the QR code on the laptop, and the answers and host buttons show on your phone while the TV shows only what players see. Free, no app.',
        'Gabay sa phone remote ng Group Mode: i-scan ang QR code sa laptop, at sa phone mo lalabas ang sagot at host buttons habang ang TV ay para sa players lang. Libre, walang app.'),
}

# Under "More guides", this guide's card comes first: slug -> related slug
GUIDE_FIRST = {
    'love-of-god-youth-night-bible-games': 'paano-maglaro-ng-bible-family-feud',
    'paano-maglaro-ng-bible-games-solo-mode': 'paano-gamitin-ang-phone-remote-sa-bible-games',
    'paano-laruin-ang-bible-sabayan': ['paano-mag-host-ng-live-bible-quiz-sa-phone', 'bible-quiz-bee-questions-na-may-sagot', 'bible-games-para-sa-youth-fellowship'],
    'paano-mag-host-ng-live-bible-quiz-sa-phone': ['paano-laruin-ang-bible-sabayan', 'bible-trivia-questions-tagalog', 'bible-games-para-sa-youth-fellowship'],
    'paano-gamitin-ang-phone-remote-sa-bible-games': 'paano-maglaro-ng-bible-games-solo-mode',
    'paano-gamitin-ang-bible-pa-quiz': 'paano-dumami-ang-comments-sa-church-fb-group',
    'paano-dumami-ang-comments-sa-church-fb-group': 'bible-tanong-ng-araw-posting-plan',
    'bible-tanong-ng-araw-posting-plan': 'paano-gamitin-ang-bible-pa-quiz',
}
GUIDE_FIRST.update(search_guides.RELATED)  # a slug or a list of slugs

# The web app manifest (manifest.webmanifest, so the site can be installed) is linked from the home page and the game pages.
# The games' own play pages (e.g. bakbakan/play/index.html) are hand-edited and carry the same link.
MANIFEST = '<link rel="manifest" href="/manifest.webmanifest">'
GAME_PATHS = {'/', '/shepherd-squad/', '/training-camp/', '/tactics/', '/bakbakan/', '/quizbee/', '/climb/', '/henyo/', '/sinoako/', '/sabayan/', '/pa-quiz/'}

def page(path, title, desc, body, *, hero=None, ld=None, og_image=SITE + '/shepherd-squad/og.jpg', slim=False):
    url = SITE + path
    head = f'''<!DOCTYPE html>
<html lang="fil" data-lang="tl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{LANG_HEAD}
<link rel="icon" href="/favicon.ico?v=dl" sizes="48x48"><link rel="icon" href="/favicon.svg?v=dl" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png?v=dl">{MANIFEST if path in GAME_PATHS else ''}<meta name="theme-color" content="#8fcf6a">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Dunong Laro">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
{'<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' if ld else ''}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="top"><a href="/"><img src="/favicon.svg?v=dl" alt="" width="30" height="30">Dunong Laro</a><button type="button" class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="Menu">☰ <span>Menu</span></button><nav id="nav"><a href="/shepherd-squad/">Shepherd Squad</a><a href="/training-camp/">Training Camp</a><a href="/tactics/">Tactics</a><a href="/bakbakan/">Bible Bakbakan</a><a href="/quizbee/">Quiz Bee</a><a href="/climb/">Bible Climb</a><a href="/henyo/">Bible Henyo</a><a href="/sinoako/">Bible Sino Ako?</a><a href="/sabayan/">Bible Sabayan</a><a href="/pa-quiz/">Bible Pa-Quiz</a><a href="/guides/top-15-church-games/">Top 15 Games</a><a href="/guides/">Guides</a></nav><div class="lang" role="group" aria-label="Language"><button type="button" data-lang="tl" aria-pressed="true">Tagalog</button><button type="button" data-lang="en" aria-pressed="false">English</button></div></header>
'''
    hero_html = f'<section class="hero{" slim" if slim else ""}">{hero}</section>\n' if hero else ''
    foot = f'''<footer>{T('Dunong Laro • Free Bible games, no sign-up.', 'Dunong Laro • Libreng Bible games, walang sign-up.')} <a href="/privacy/">Privacy</a> • <a href="/guides/">Guides</a> • {T('Part of', 'Bahagi ng')} <a href="https://dunong.org/">Dunong</a>.</footer>
{FAMILY}
{LANG_JS}
{PRINT_JS if 'data-print' in body else ''}
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "1165dacf41e048e7ae121510588b7a25"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/404.html' else os.path.join(ROOT, '404.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(head + hero_html + '<main><div class="wrap">\n' + body + '\n</div></main>\n' + foot)


def guide_cards(skip=None, first=None, only=None, limit=None):
    """Guide cards. first: slugs to show first (default: GUIDE_FIRST of the page). only: a section of the Guides page.
    limit: show only this many: the related ones first, then guides of the same section."""
    first = first or GUIDE_FIRST.get(skip) or []
    first = [first] if isinstance(first, str) else list(first)
    cat = lambda g: search_guides.CATEGORY.get(g[0], 'play')
    mine = search_guides.CATEGORY.get(skip, 'play') if skip else None
    order = sorted(GUIDES, key=lambda g: (first.index(g[0]) if g[0] in first else len(first), cat(g) != mine))
    if only:
        order = [g for g in order if cat(g) == only]
    if limit:
        order = [g for g in order if g[0] != skip][:limit]
    return '<div class="grid">' + ''.join(
        f'<a class="card" href="/guides/{s}/"><h3>{T(html.escape(te), html.escape(tt))}</h3><p>{T(html.escape(de), html.escape(dt))}</p><span class="go">{T("Read →", "Basahin →")}</span></a>'
        for s, te, tt, de, dt in order if s != skip) + '</div>'


def all_guides(href='/guides/', en='All guides →', tl='Lahat ng guides →'):
    return f'<p class="more"><a class="btn alt" href="{href}">{T(en, tl)}</a></p>'


def crumb(*parts):
    return '<p class="crumb">' + ' › '.join(f'<a href="{h}">{n}</a>' for n, h in parts) + '</p>'


def hero(en_h, tl_h, en_p, tl_p, tag_en='🎮 Dunong Laro', tag_tl='🎮 Dunong Laro'):
    return f'<small>{T(tag_en, tag_tl)}</small>{B(en_h, tl_h, "h1")}{B(en_p, tl_p, "p")}'


# ---------- home ----------
# Game shortcuts on the first screen of the home page: (link, picture, short name). thumb.jpg is the game's title art at 256x144.
HOME_QUICK = [('/bakbakan/', '/bakbakan/thumb.jpg', 'Bakbakan'), ('/quizbee/', '/quizbee/thumb.jpg', 'Quiz Bee'), ('/climb/', '/climb/thumb.jpg', 'Climb'),
              ('/henyo/', '/henyo/thumb.jpg', 'Henyo'), ('/sinoako/', '/sinoako/thumb.jpg', 'Sino Ako?'), ('/sabayan/', '/sabayan/thumb.jpg', 'Sabayan'), ('/pa-quiz/', '/pa-quiz/thumb.jpg', 'Pa-Quiz'),
              ('/shepherd-squad/', '/shepherd-squad/thumb.jpg', 'Road to Zion'), ('/training-camp/', '/training-camp/thumb.jpg', 'Training Camp'), ('/tactics/', '/tactics/thumb.jpg', 'Tactics')]
page('/', 'Libreng Bible Games at Group Games para sa Church, Youth at Kids | Dunong Laro',
     'Libreng Bible games at group games para sa church, youth fellowship, Sunday School at pamilya. Free Bible group games for the projector with ready-made questions (Bible Bakbakan, Quiz Bee, Bible Climb, Bible Henyo, Sino Ako?), Bible Sabayan live quiz on phones, Solo Mode for one player, and Shepherd Squad games for kids. No sign-up.',
     f'''<section class="cluster" id="bible-games">
<div class="cl-head"><span class="cl-tag">{T('👥 Group Mode · 🙋 Solo Mode', '👥 Group Mode · 🙋 Solo Mode')}</span>{B('Bible Games for groups and solo play', 'Bible Games: pang-grupo at pang-solo', 'h2')}{B('Play together on a projector or TV in Group Mode, for church groups, youth fellowship, kids and families. Or play by yourself in Solo Mode and type your answers on a phone, tablet or laptop. Free, with ready-made questions and new ones every month.', 'Sabay-sabay na laro sa projector o TV sa Group Mode para sa church groups, youth fellowship, bata at pamilya. O maglaro nang mag-isa sa Solo Mode at i-type ang sagot sa phone, tablet o laptop. Libre, may ready-made na tanong at may bago bawat buwan.', 'p')}</div>
<div class="grid games">
<!-- Bible Games: add new games here -->
<a class="card" href="/bakbakan/"><img src="/bakbakan/title-640.jpg" width="640" height="360" alt="Bible Bakbakan game show title" loading="lazy"><h3>Bible Bakbakan</h3>{B('A Family Feud-style survey game for church groups, youth and families. Survey your church on their phones, then play the top answers on a projector.', 'Family Feud-style na survey game para sa church groups, kabataan at pamilya. I-survey ang church sa phone nila, tapos laruin ang top answers sa projector.', 'p')}<span class="go">{T('Play →', 'Maglaro →')}</span></a>
<a class="card" href="/quizbee/"><img src="/quizbee/title-640.jpg" width="640" height="360" alt="Bible Quiz Bee title art" loading="lazy"><h3>Bible Quiz Bee</h3>{B('A projector quiz bee for church groups: Easy, Average and Difficult rounds, a Sword Drill round, timer, scoreboard and tie-breaker. New questions every month.', 'Quiz bee sa projector para sa church groups: Easy, Average at Difficult rounds, Sword Drill round, timer, scoreboard at tie-breaker. May bagong tanong bawat buwan.', 'p')}<span class="go">{T('Play →', 'Maglaro →')}</span></a>
<a class="card" href="/climb/"><img src="/climb/title-640.jpg" width="640" height="360" alt="Bible Climb title art" loading="lazy"><h3>Bible Climb</h3>{B('A Millionaire-style Bible quiz: one contestant at a time climbs 15 steps of harder questions, with lifelines, safe steps and a leaderboard. New questions every month.', 'Millionaire-style na Bible quiz: isa-isang contestant ang aakyat sa 15 hakbang ng palalim na tanong, may lifelines, safe steps at leaderboard. May bagong tanong bawat buwan.', 'p')}<span class="go">{T('Play →', 'Maglaro →')}</span></a>
<a class="card" href="/henyo/"><img src="/henyo/title-640.jpg" width="640" height="360" alt="Bible Henyo title art" loading="lazy"><h3>Bible Henyo</h3>{B('A Pinoy Henyo-style guessing game: one player guesses a hidden Bible word while the partner may only answer Oo, Hindi or Pwede. Teams, timer and scores. New words every month.', 'Pinoy Henyo-style na hulaan: huhulaan ng isang player ang nakatagong salita mula sa Biblia habang Oo, Hindi o Pwede lang ang sagot ng partner. May teams, timer at scores. May bagong salita bawat buwan.', 'p')}<span class="go">{T('Play →', 'Maglaro →')}</span></a>
<a class="card" href="/sinoako/"><img src="/sinoako/title-640.jpg" width="640" height="360" alt="Bible Sino Ako? title art" loading="lazy"><h3>Bible Sino Ako?</h3>{B('A clue-by-clue guessing game: guess the hidden Bible person (Sino Ako?) or thing, place or event (Ano Ako?) from up to 5 clues. Guess early for more points. New questions every month.', 'Clue-by-clue na hulaan: hulaan ang nakatagong tao sa Biblia (Sino Ako?) o bagay, lugar o pangyayari (Ano Ako?) mula sa hanggang 5 clue. Mas maagang hula, mas malaking points. May bagong tanong bawat buwan.', 'p')}<span class="go">{T('Play →', 'Maglaro →')}</span></a>
<a class="card" href="/sabayan/"><img src="/sabayan/title-640.jpg" width="640" height="360" alt="Bible Sabayan title art" loading="lazy"><h3>Bible Sabayan</h3>{B('A live Bible quiz on phones: the question shows on the TV, everyone answers on their own phone at the same time, and the fastest right answers score the most. Individuals or teams, up to 250 players.', 'Live Bible quiz sa phone: lalabas ang tanong sa TV, sabay-sabay sasagot ang lahat sa sariling phone, at pinakamataas ang score ng pinakamabilis na tamang sagot. Isa-isa o teams, hanggang 250 players.', 'p')}<span class="go">{T('Play →', 'Maglaro →')}</span></a>
<a class="card" href="/pa-quiz/"><img src="/pa-quiz/title-640.jpg" width="640" height="360" alt="Bible Pa-Quiz: Tanong ng Araw" loading="lazy"><h3>Bible Pa-Quiz</h3>{B('Tanong ng Araw for your FB group: make a Bible quiz post in seconds with 11 formats, a randomizer, 12 modern templates, and a question photo and answer photo for every question.', 'Tanong ng Araw para sa FB group mo: gumawa ng Bible quiz post sa ilang segundo, may 11 format, randomizer, 12 modern templates, at may Tanong photo at Sagot photo ang bawat tanong.', 'p')}<span class="go">{T('Make a post →', 'Gumawa ng post →')}</span></a>
</div>
</section>
<section class="sec">{B('Shepherd Squad: one story, three games', 'Shepherd Squad: isang kuwento, tatlong laro', 'h2')}{B('Follow Moses, Joshua, David and Jesus from Egypt to Spiritual Zion: run the journey, learn each day at camp, and lead the battles. Same mission days, same levels, one star count.', 'Sundan sina Moses, Joshua, David at Jesus mula Egypt hanggang Spiritual Zion: takbuhin ang journey, pag-aralan ang bawat araw sa camp, at pangunahan ang mga laban. Parehong mission days, parehong levels, iisang bilang ng stars.', 'p')}
<div class="grid games">
<a class="card" href="/shepherd-squad/"><img src="/shepherd-squad/card-640.jpg" alt="Shepherd Squad: Road to Zion title art" width="640" height="360" loading="lazy"><h2>Shepherd Squad: Road to Zion</h2>{B('Run with Moses, Joshua, David and Jesus from Egypt to Spiritual Zion. A shared leaderboard makes daily, weekly and monthly prizes easy.', 'Tumakbo kasama sina Moses, Joshua, David at Jesus mula Egypt hanggang Spiritual Zion. May shared leaderboard para sa daily, weekly at monthly prizes.', 'p')}<span class="go">{T('Play →', 'Maglaro →')}</span></a>
<a class="card" href="/training-camp/"><img src="/training-camp/card-640.jpg" alt="Shepherd Squad: Training Camp title art" width="640" height="360" loading="lazy"><h2>Shepherd Squad: Training Camp</h2>{B('Crossword, word search, maze, spot the difference, coloring pages and more, with a level for Primary, Middlers, Juniors and Teens.', 'Crossword, word search, maze, spot the difference, coloring pages at iba pa, may level para sa Primary, Middlers, Juniors at Teens.', 'p')}<span class="go">{T('Play →', 'Maglaro →')}</span></a>
<a class="card" href="/tactics/"><img src="/tactics/card-640.jpg" alt="Shepherd Squad: Tactics title art" width="640" height="360" loading="lazy"><h2>Shepherd Squad: Tactics</h2>{B('A turn-based Bible strategy game in four chapters. Cross the Red Sea, then stand with Joshua and Caleb against Amalek, King Sihon and Og the giant king.', 'Turn-based Bible strategy game na may apat na chapter. Tumawid sa Red Sea, tapos tumayo kasama sina Joshua at Caleb laban kay Amalek, King Sihon at sa higanteng si Og.', 'p')}<span class="go">{T('Play →', 'Maglaro →')}</span></a>
<div class="card soon">{B('More games soon', 'Mas maraming laro, soon', 'h2')}{B('We are making more Bible games for children and youth. Come back soon!', 'Gumagawa pa kami ng iba pang Bible games para sa mga bata at kabataan. Balikan mo kami!', 'p')}</div>
</div>
</section>
<section class="sec">{B('Games for each group', 'Laro para sa bawat grupo', 'h2')}{guide_cards(only='who', limit=6)}{all_guides('/guides/#who', 'All lists by group →', 'Lahat ng listahan ayon sa grupo →')}</section>
<section class="sec">{B('Top 15 games by occasion', 'Top 15 games ayon sa okasyon', 'h2')}{guide_cards(only='top15', limit=6)}{all_guides('/guides/top-15-church-games/', 'All Top 15 lists →', 'Lahat ng Top 15 list →')}</section>
<section class="sec">{B('Ready-made questions with answers', 'Ready-made na tanong na may sagot', 'h2')}{guide_cards(only='ideas', limit=6)}</section>
<section class="sec">{B('How to play, and more guides', 'Paano laruin, at iba pang guides', 'h2')}{guide_cards(only='play', limit=6)}{all_guides()}</section>''',
     hero=hero('Free Bible games and group games for church, youth and kids', 'Libreng Bible games at group games para sa church, youth at kids',
               'Group games for the projector and games for one player on a phone. Free, no sign-up.',
               'Group games sa projector at laro para sa isang player sa phone. Libre, walang sign-up.')
     + f'<p class="cta"><a class="btn" href="#bible-games">{T("▶ Play now", "▶ Maglaro ngayon")}</a><a class="btn alt" href="/guides/top-15-church-games/">{T("Top 15 games", "Top 15 games")}</a></p>'
     + '<ul class="quick">' + ''.join(f'<li><a href="{u}"><img src="{i}" width="256" height="144" alt="">{n}</a></li>' for u, i, n in HOME_QUICK) + '</ul>',
     ld={"@context": "https://schema.org", "@type": "WebSite", "name": "Dunong Laro", "url": SITE + "/", "inLanguage": ["en", "fil"],
         "description": "Free Bible games and group games for church, youth and kids. Libreng Bible games at group games para sa church, youth at kids.",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}})

# ---------- Shepherd Squad ----------
# The three games are one series: same strip on every landing page, same order everywhere.
SQUAD = [
    ('/shepherd-squad/', 'shepherd-squad', '🏃', 'Road to Zion', 'Running game', 'Running game',
     'Run the whole journey, from Egypt to Spiritual Zion.', 'Takbuhin ang buong journey, mula Egypt hanggang Spiritual Zion.'),
    ('/training-camp/', 'training-camp', '⛺', 'Training Camp', 'Puzzles and activities', 'Puzzles at activities',
     "Learn each day's lesson, words and memory verse.", 'Pag-aralan ang lesson, words at memory verse ng bawat araw.'),
    ('/tactics/', 'tactics', '🛡️', 'Tactics', 'Strategy game', 'Strategy game',
     'Lead Israel through the battles between the Red Sea and the Promised Land.', 'Pangunahan ang Israel sa mga labanan mula Red Sea hanggang sa Promised Land.'),
]
def squad_strip(cur):
    cards = ''.join(
        f'<a class="sqs{" on" if href == cur else ""}" href="{href}"><img src="/{d}/card-640.jpg" alt="" width="640" height="360" loading="lazy">'
        f'<span><b>{ic} {name}</b><small>{T(gen, gtl)}</small>{T(en, tl)}</span></a>' for href, d, ic, name, gen, gtl, en, tl in SQUAD)
    return (f'<section class="sec sqsec">{B("Shepherd Squad: one story, three ways to play", "Shepherd Squad: isang kuwento, tatlong paraan ng paglalaro", "h2")}'
            f'{B("The three games share the same four mission days (Moses, Joshua, David and Jesus), the same level names and one star count. Play them in any order.", "Pareho ang apat na mission day (Moses, Joshua, David at Jesus), ang pangalan ng levels at ang bilang ng stars ng tatlong laro. Laruin sa kahit anong pagkakasunod.", "p")}'
            f'<div class="sqsg">{cards}</div><p><a href="/guides/shepherd-squad-isang-kuwento-tatlong-laro/">{T("How the three games fit together, and a four-day plan →", "Paano nagkakaugnay ang tatlong laro, at isang four-day plan →")}</a></p></section>')
def squad_art(d, name, play_en, play_tl, guide):
    return (f'<a href="/{d}/play/"><picture><source media="(max-width:700px)" srcset="/{d}/card-640.jpg"><img src="/{d}/card.jpg" alt="Shepherd Squad: {name} title art" width="880" height="495" style="width:100%;height:auto;border-radius:16px;display:block;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)"></picture></a>'
            f'<p><a class="btn" href="/{d}/play/">▶ {T(play_en, play_tl)}</a><a class="btn alt" href="{guide}">{T("How to play", "Paano laruin")}</a></p>')
ROUNDS = [
    ('Day 1', 'Moses: The Rescue', 'Leaving Egypt → Red Sea → Manna in the Wilderness', 'Psalm 25:9'),
    ('Day 2', 'Joshua: The Strategy', 'Wild Hills → Jordan River → Jericho', 'Psalm 56:3'),
    ('Day 3', 'David: The Heart', "Shepherd's Wilderness → Procession to Zion", 'Psalm 23:1'),
    ('Day 4', 'Jesus: The Glory', 'Night Pasture → Cross Bridge → Spiritual Mount Zion', 'John 10:14'),
]
rows = ''.join(f'<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in ROUNDS)
SS_EN = f'''<h2>About the game</h2>
<p><b>Shepherd Squad: Road to Zion</b> is a free Bible running game for children and youth. With the Squad and their sheep, you run from Egypt, through the wilderness and the Promised Land, up Mount Zion, all the way to Spiritual Zion, our Highest Home. Every round ends with a lesson and a Bible verse.</p>
<table><thead><tr><th>Round</th><th>Leader</th><th>Route</th><th>Verse</th></tr></thead><tbody>{rows}</tbody></table>
<h2>How to play</h2>
<ul><li>Tap the screen, or press <b>Space</b> or <b>↑</b>, to jump. Tap again in the air to <b>double jump</b>.</li>
<li>Hold longer to jump higher.</li>
<li>Collect the goal items (manna, Stones of Remembrance, praise notes, lost sheep) and the golden treasures above the <b>⇈ signs</b>.</li>
<li>Every round gives up to three stars: finish the round, reach the day's goal, and finish with 2 or more hearts.</li>
<li>Land on wild animals to chase them away. Glowing, fast ones are worth double points.</li></ul>
<p>Three levels: <b>Little Lambs</b> (easy, 5 hearts), <b>Sheep</b> (normal, score ×1.5) and <b>Shepherds</b> (hard, score ×2).</p>
<h2>Shared leaderboard and prizes</h2>
<p>After each round you can save your score to the shared leaderboard. It has Today, This Week, This Month and All-Time lists, so a church or teacher can give daily, weekly and monthly prizes. Each player appears once (with their best score), so different children can win.</p>
<div class="box">Reminder: everyone can see the leaderboard. Use only a first name or nickname. Read the <a href="/privacy/">privacy notice</a>.</div>
<h2>For VBS and Sunday School</h2>
<p>This game was made for the VBS <b>Shepherd Squad</b>, but any church or Sunday School class can use it. Read the <a href="/guides/bible-game-sa-vbs-at-sunday-school/">guide for teachers</a>.</p>'''
SS_TL = f'''<h2>Tungkol sa laro</h2>
<p>Ang <b>Shepherd Squad: Road to Zion</b> ay libreng Bible running game para sa mga bata at kabataan. Kasama ang Squad at ang kanilang mga tupa, tatakbo ka mula Egypt, dadaan sa wilderness at Promised Land, aakyat sa Mount Zion, hanggang makarating sa Spiritual Zion, ang ating Highest Home. Bawat round ay may aral at Bible verse sa dulo.</p>
<table><thead><tr><th>Round</th><th>Leader</th><th>Daan</th><th>Verse</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Paano maglaro</h2>
<ul><li>I-tap ang screen, o pindutin ang <b>Space</b> o <b>↑</b>, para tumalon. Tap ulit habang nasa ere para sa <b>double jump</b>.</li>
<li>Hawakan nang matagal para mas mataas ang talon.</li>
<li>Kunin ang goal items (manna, Stones of Remembrance, praise notes, lost sheep) at ang golden treasures sa itaas ng <b>⇈ signs</b>.</li>
<li>Hanggang tatlong stars bawat round: tapusin ang round, abutin ang goal ng araw, at matapos na may 2 o higit pang hearts.</li>
<li>Tapakan ang wild animals para paalisin sila. Ang kumikinang at mabibilis ay doble ang points.</li></ul>
<p>Tatlong level: <b>Little Lambs</b> (easy, 5 hearts), <b>Sheep</b> (normal, score ×1.5) at <b>Shepherds</b> (hard, score ×2).</p>
<h2>Shared leaderboard at prizes</h2>
<p>Pagkatapos ng bawat round, puwedeng i-save ang score sa shared leaderboard. May Today, This Week, This Month at All-Time na listahan, kaya puwedeng magbigay ang church o teacher ng daily, weekly at monthly prizes. Isang linya lang bawat player (ang pinakamataas niyang score), para iba-iba ang mananalo.</p>
<div class="box">Paalala: nakikita ng lahat ang leaderboard. Gamitin lang ang first name o nickname. Basahin ang <a href="/privacy/">privacy notice</a>.</div>
<h2>Para sa VBS at Sunday School</h2>
<p>Ginawa ang larong ito para sa VBS na <b>Shepherd Squad</b>, pero puwede itong gamitin ng kahit anong church o Sunday School class. Basahin ang <a href="/guides/bible-game-sa-vbs-at-sunday-school/">gabay para sa teachers</a>.</p>'''
page('/shepherd-squad/', 'Shepherd Squad: Road to Zion | Free Bible Running Game',
     'Play Shepherd Squad: Road to Zion, a free Bible running game. Laruin nang libre: tumakbo mula Egypt hanggang Spiritual Zion kasama sina Moses, Joshua, David at Jesus.',
     f'''{crumb(('Dunong Laro', '/'), ('Shepherd Squad', '/shepherd-squad/'))}
{squad_art('shepherd-squad', 'Road to Zion', 'Play Road to Zion', 'Laruin ang Road to Zion', '/guides/paano-laruin-ang-shepherd-squad/')}
{squad_strip('/shepherd-squad/')}
{B(SS_EN, SS_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['squad'], limit=6)}{all_guides()}</section>''',
     hero=hero('Shepherd Squad: Road to Zion', 'Shepherd Squad: Road to Zion',
               'A free Bible running game. Run, jump and follow the Good Shepherd all the way to Spiritual Zion.',
               'Libreng Bible running game. Tumakbo, tumalon at sundan ang Good Shepherd hanggang Spiritual Zion.'),
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Shepherd Squad: Road to Zion", "url": SITE + "/shepherd-squad/",
         "image": SITE + "/shepherd-squad/og.jpg", "genre": ["Running game", "Bible game", "Educational"], "gamePlatform": ["Web browser", "Mobile", "Tablet"],
         "applicationCategory": "Game", "operatingSystem": "Any", "isAccessibleForFree": True, "inLanguage": ["en", "fil"],
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free Bible running game: run with Moses, Joshua, David and Jesus from Egypt to Spiritual Zion.",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}})

# ---------- Training Camp ----------
CAMP = [  # (icon, name, best for, en: what changes, tl)
    ('📜', 'Verse Builder', 'All ages', 'Primary: big phrase pieces read aloud. Teens: every word, with decoy words.', 'Primary: malalaking piraso na may read aloud. Teens: bawat word, may decoy words pa.'),
    ('❓', 'Squad Quiz', 'All ages', 'Each group gets its own follow-up questions from the Field Manual.', 'May sariling follow-up questions mula sa Field Manual ang bawat group.'),
    ('🌀', 'Wilderness Maze', 'All ages', 'From a small maze for Primary to a huge dark maze with a lantern for Teens.', 'Mula maliit na maze para sa Primary hanggang napakalaking madilim na maze na may lantern para sa Teens.'),
    ('🖍️', 'Coloring Pages', 'Primary–Middlers', 'Big simple shapes for little ones, fine details and a verse banner for Teens.', 'Malalaking hugis para sa maliliit, pinong detalye at verse banner para sa Teens.'),
    ('🃏', 'Memory Match', 'Primary–Juniors', 'Picture pairs for younger kids, word ↔ meaning pairs for older ones.', 'Picture pairs para sa mas bata, word ↔ kahulugan para sa mas nakatatanda.'),
    ('🔍', 'Spot the Difference', 'Primary–Juniors', '3 easy differences up to 9 tricky ones.', 'Mula 3 madaling pagkakaiba hanggang 9 na mahirap.'),
    ('🔤', 'Word Search', 'Middlers–Teens', 'Left to right only for Primary, every direction (even backward) for Teens.', 'Kaliwa pakanan lang para sa Primary, lahat ng direksyon (pati pabaligtad) para sa Teens.'),
    ('✏️', 'Crossword', 'Middlers–Teens', 'Picture clues with first letters for Primary, the deeper vocabulary for Teens.', 'Picture clues na may unang letra para sa Primary, mas malalim na vocabulary para sa Teens.'),
]
crow_en = ''.join(f'<tr><td>{a} <b>{b}</b></td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d, e in CAMP)
crow_tl = ''.join(f'<tr><td>{a} <b>{b}</b></td><td>{c.replace("All ages", "Lahat ng edad")}</td><td>{e}</td></tr>' for a, b, c, d, e in CAMP)
CAMP_EN = f"""<h2>Eight activities, four levels each</h2>
<p><b>Shepherd Squad: Training Camp</b> turns the Field Manual lessons into Bible activities. Pick an age group and a mission day (Moses, Joshua, David or Jesus), and every activity uses that day's vocabulary, follow-up questions and memory verse for that age group.</p>
<table><thead><tr><th>Activity</th><th>Best for</th><th>What changes by level</th></tr></thead><tbody>{crow_en}</tbody></table>
<h2>Age groups</h2>
<ul><li><b>Primary</b> (4–6): pictures, big buttons and read-aloud help.</li><li><b>Middlers</b> (7–9): short words and a word bank.</li><li><b>Juniors</b> (10–12): fuller vocabulary and deeper questions.</li><li><b>Teens</b> (13–16): leadership vocabulary, harder puzzles and timers.</li></ul>
<p>Every activity shows which ages it fits best, but anyone can try any level.</p>
<h2>For VBS and Sunday School</h2>
<ul><li>Use the same mission day as the day's lesson, so the activities review the story.</li><li>The crossword, word search and coloring pages can be printed for class (there is a Print button in each).</li><li>Stars stay on the device, so nobody needs an account.</li></ul>
<div class="verse">“My sheep hear My voice, and I know them, and they follow Me.” (John 10:27, NKJV)</div>"""
CAMP_TL = f"""<h2>Walong activity, apat na level bawat isa</h2>
<p>Ginagawang Bible activities ng <b>Shepherd Squad: Training Camp</b> ang lessons ng Field Manual. Pumili ng age group at mission day (Moses, Joshua, David o Jesus), at gagamitin ng bawat activity ang vocabulary, follow-up questions at memory verse ng araw na iyon para sa age group na iyon.</p>
<table><thead><tr><th>Activity</th><th>Para sa</th><th>Ano ang nagbabago bawat level</th></tr></thead><tbody>{crow_tl}</tbody></table>
<h2>Age groups</h2>
<ul><li><b>Primary</b> (4–6): may larawan, malalaking button at read aloud.</li><li><b>Middlers</b> (7–9): maiikling words at word bank.</li><li><b>Juniors</b> (10–12): mas buong vocabulary at mas malalim na tanong.</li><li><b>Teens</b> (13–16): leadership vocabulary, mas mahirap na puzzles at timers.</li></ul>
<p>Makikita sa bawat activity kung anong edad ang pinakaswak, pero puwedeng subukan ng kahit sino ang kahit anong level.</p>
<h2>Para sa VBS at Sunday School</h2>
<ul><li>Gamitin ang parehong mission day ng lesson sa araw na iyon, para ma-review ang kuwento.</li><li>Puwedeng i-print ang crossword, word search at coloring pages para sa klase (may Print button sa bawat isa).</li><li>Naka-save sa device ang stars, kaya walang kailangang account.</li></ul>
<div class="verse">“My sheep hear My voice, and I know them, and they follow Me.” (John 10:27, NKJV)</div>"""
page('/training-camp/', 'Shepherd Squad: Training Camp | Free Bible Activities for Kids',
     'Free Bible activities from the Shepherd Squad VBS: crossword, word search, maze, spot the difference, coloring pages, memory match, verse builder and quiz, with levels for Primary, Middlers, Juniors and Teens.',
     f"""{crumb(('Dunong Laro', '/'), ('Training Camp', '/training-camp/'))}
{squad_art('training-camp', 'Training Camp', 'Open Training Camp', 'Buksan ang Training Camp', '/guides/paano-gamitin-ang-shepherd-squad-training-camp/')}
{squad_strip('/training-camp/')}
{B(CAMP_EN, CAMP_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['squad'], limit=6)}{all_guides()}</section>""",
     hero=hero('Shepherd Squad: Training Camp', 'Shepherd Squad: Training Camp',
               'Bible puzzles, mazes and coloring pages from the Shepherd Squad VBS, with a level for every age from 4 to 16.',
               'Bible puzzles, mazes at coloring pages mula sa Shepherd Squad VBS, may level para sa bawat edad mula 4 hanggang 16.'),
     og_image=SITE + '/training-camp/og.jpg',
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Shepherd Squad: Training Camp", "url": SITE + "/training-camp/",
         "image": SITE + "/training-camp/og.jpg",
         "genre": ["Puzzle", "Bible game", "Educational"], "gamePlatform": ["Web browser", "Mobile", "Tablet"], "applicationCategory": "Game",
         "operatingSystem": "Any", "isAccessibleForFree": True, "inLanguage": ["en", "fil"], "typicalAgeRange": "4-16",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "Free Bible activities with levels for ages 4 to 16: crossword, word search, maze, spot the difference, coloring pages, memory match, verse builder and quiz.",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}})

# ---------- Tactics ----------
TAC_EN = """<h2>About the game</h2>
<p><b>Shepherd Squad: Tactics</b> is a free turn-based Bible strategy game for children and youth. You move your people one at a time on a map, then the enemy moves. Think before every step: one careless move and someone gets caught.</p>
<table><thead><tr><th>Chapter</th><th>Story</th><th>Parts</th></tr></thead><tbody>
<tr><td><b>Chapter 1</b></td><td>Crossing the Red Sea (Exodus 12–14)</td><td>Leaving Egypt · Into the Wilderness · By the Sea · Through the Sea</td></tr>
<tr><td><b>Chapter 2</b></td><td>The Battle with Amalek (Exodus 17)</td><td>Ambush at Rephidim · The Valley of Rephidim · The Narrow Pass · The Hands of Moses</td></tr>
<tr><td><b>Chapter 3</b></td><td>Sihon and the Amorites (Numbers 21, Deuteronomy 2)</td><td>Words of Peace · Defend the Camp · The Battle of Jahaz · The Gates of Heshbon</td></tr>
<tr><td><b>Chapter 4</b></td><td>Og, the Giant King of Bashan (Numbers 21, Deuteronomy 3)</td><td>The Road to Bashan · The Captains of Bashan · Fear Him Not · Og, the Giant King</td></tr></tbody></table>
<h2>Easy and Hard</h2>
<p>Choose <b>Little Lambs</b> (Easy) or <b>Shepherds</b> (Hard) on the first screen, the same level names as in Road to Zion. Easy gives more time before the chase, two Pillars of Cloud and weaker enemies. Hard gives less time, stronger enemies and extra surprise attacks. Every level has three stars: win, finish within the turn limit, and complete a bonus objective.</p>
<h2>How to play</h2>
<ul><li>Tap one of your people, then tap a blue tile to move there. No diagonal moves. You can also use the arrow buttons and <b>Select</b> for exact placement.</li>
<li>When everyone has moved, the enemy takes its turn. Red striped tiles show where the enemy can reach next.</li>
<li><b>Every chapter</b> has 4 long parts or battles of at least 12 turns. Each one adds something new to the map, and the last one uses them all.</li>
<li><b>Chapter 1</b> (no fighting): marked doors, the cloud that covers you from the chariots, the rock and the east wind, and rocky ground that stops chariots. Bring everyone across the Red Sea without being caught.</li>
<li><b>Chapter 2:</b> fighters have HP, Attack and Defense. Sword beats axe, axe beats archer, archer beats sword. Use the spring, the hills and the guard posts, and bring the stone to Moses so his hands stay up until sunset.</li>
<li><b>Chapters 3 and 4:</b> river fords, barricades, war tents, city gates, night beacons, oak woods, banners and Og's boulders. Eleazar the priest heals and blows the Trumpet.</li>
<li><b>Epilogue:</b> finish Chapter 4 to open the ending of the story.</li></ul>
<p>Rotate your phone sideways, or press ⛶, for a bigger map. The game is in English.</p>
<h2>For VBS and Sunday School</h2>
<p>Each part opens with the Bible story and shows its Bible passage, so children can play after the lesson about the Red Sea, about Joshua, Aaron and Hur, or about trusting God when the enemy looks like a giant. Read the <a href="/guides/bible-game-sa-vbs-at-sunday-school/">guide for teachers</a>.</p>
<div class="verse">“The LORD shall fight for you, and ye shall hold your peace.” (Exodus 14:14)</div>"""
TAC_TL = """<h2>Tungkol sa laro</h2>
<p>Ang <b>Shepherd Squad: Tactics</b> ay libreng turn-based Bible strategy game para sa mga bata at kabataan. Isa-isa mong ginagalaw ang iyong mga tao sa mapa, tapos kalaban naman ang gagalaw. Mag-isip bago humakbang: isang maling galaw at may mahuhuli.</p>
<table><thead><tr><th>Chapter</th><th>Kuwento</th><th>Bahagi</th></tr></thead><tbody>
<tr><td><b>Chapter 1</b></td><td>Pagtawid sa Red Sea (Exodus 12–14)</td><td>Leaving Egypt · Into the Wilderness · By the Sea · Through the Sea</td></tr>
<tr><td><b>Chapter 2</b></td><td>Ang Labanan sa Amalek (Exodus 17)</td><td>Ambush at Rephidim · The Valley of Rephidim · The Narrow Pass · The Hands of Moses</td></tr>
<tr><td><b>Chapter 3</b></td><td>Si Sihon at ang mga Amoreo (Numbers 21, Deuteronomy 2)</td><td>Words of Peace · Defend the Camp · The Battle of Jahaz · The Gates of Heshbon</td></tr>
<tr><td><b>Chapter 4</b></td><td>Si Og, ang higanteng hari ng Bashan (Numbers 21, Deuteronomy 3)</td><td>The Road to Bashan · The Captains of Bashan · Fear Him Not · Og, the Giant King</td></tr></tbody></table>
<h2>Easy at Hard</h2>
<p>Pumili ng <b>Little Lambs</b> (Easy) o <b>Shepherds</b> (Hard) sa unang screen, parehong pangalan ng level sa Road to Zion. Sa Easy, mas mahaba ang oras bago humabol ang kalaban, dalawa ang Haligi ng Ulap at mas mahina ang kalaban. Sa Hard, mas maikli ang oras, mas malakas ang kalaban at may dagdag na surprise attacks. May tatlong stars ang bawat level: manalo, matapos sa loob ng turn limit, at magawa ang bonus objective.</p>
<h2>Paano maglaro</h2>
<ul><li>I-tap ang isa sa iyong mga tao, tapos i-tap ang asul na tile para pumunta roon. Bawal ang pahilis. Puwede ring gamitin ang arrow buttons at <b>Select</b> para eksakto ang puwesto.</li>
<li>Kapag nakagalaw na ang lahat, kalaban naman ang gagalaw. Ipinapakita ng pulang guhit na tiles kung saan makakaabot ang kalaban.</li>
<li><b>Bawat chapter</b> ay may 4 na mahabang part o battle na hindi bababa sa 12 turns. May bago sa mapa ang bawat isa, at pinagsasama ang lahat sa huli.</li>
<li><b>Chapter 1</b> (walang labanan): marked doors, ang ulap na panakip laban sa chariots, ang bato at ang hanging silangan, at mabatong lupa na hindi madaanan ng chariots. Itawid ang lahat sa Red Sea nang walang nahuhuli.</li>
<li><b>Chapter 2:</b> may HP, Attack at Defense ang mga mandirigma. Panalo ang sword sa axe, ang axe sa archer, at ang archer sa sword. Gamitin ang bukal, ang hills at ang guard posts, at dalhin ang bato kay Moses para manatiling nakataas ang mga kamay niya hanggang paglubog ng araw.</li>
<li><b>Chapters 3 at 4:</b> fords sa ilog, barricades, war tents, city gates, beacons sa gabi, oak woods, banners at ang boulders ni Og. Nagpapagaling at humihihip ng Trumpet si Eleazar na pari.</li>
<li><b>Epilogue:</b> tapusin ang Chapter 4 para mabuksan ang wakas ng kuwento.</li></ul>
<p>I-rotate ang phone, o pindutin ang ⛶, para mas malaki ang mapa. English ang laro.</p>
<h2>Para sa VBS at Sunday School</h2>
<p>Nagsisimula ang bawat bahagi sa kuwento mula sa Biblia at ipinapakita ang Bible passage nito, kaya puwedeng laruin ito pagkatapos ng lesson tungkol sa Red Sea, kina Joshua, Aaron at Hur, o sa pagtitiwala sa Diyos kapag parang higante ang kalaban. Basahin ang <a href="/guides/bible-game-sa-vbs-at-sunday-school/">gabay para sa teachers</a>.</p>
<div class="verse">“The LORD shall fight for you, and ye shall hold your peace.” (Exodus 14:14)</div>"""
page('/tactics/', 'Shepherd Squad: Tactics | Free Bible Strategy Game',
     'Play Shepherd Squad: Tactics, a free turn-based Bible strategy game. Cross the Red Sea, then stand with Joshua and Caleb against Amalek, King Sihon and Og the giant king.',
     f"""{crumb(('Dunong Laro', '/'), ('Tactics', '/tactics/'))}
{squad_art('tactics', 'Tactics', 'Play Tactics', 'Laruin ang Tactics', '/guides/paano-laruin-ang-shepherd-squad-tactics/')}
{squad_strip('/tactics/')}
{B(TAC_EN, TAC_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['squad'], limit=6)}{all_guides()}</section>""",
     hero=hero('Shepherd Squad: Tactics', 'Shepherd Squad: Tactics',
               'A turn-based Bible strategy game. Cross the Red Sea, then stand with Joshua against Amalek, King Sihon and Og the giant king.',
               'Turn-based Bible strategy game. Tumawid sa Red Sea, tapos tumayo kasama si Joshua laban kay Amalek, King Sihon at sa higanteng si Og.'),
     og_image=SITE + '/tactics/og.jpg',
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Shepherd Squad: Tactics", "url": SITE + "/tactics/",
         "image": SITE + "/tactics/og.jpg", "genre": ["Strategy", "Turn-based tactics", "Bible game", "Educational"], "gamePlatform": ["Web browser", "Mobile", "Tablet"],
         "applicationCategory": "Game", "operatingSystem": "Any", "isAccessibleForFree": True, "inLanguage": ["en"],
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free turn-based Bible strategy game: cross the Red Sea with Moses, then stand with Joshua and Caleb against Amalek, King Sihon and Og, the giant king of Bashan.",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}})

# ---------- Bible Bakbakan (Family Feud-style survey game) ----------
FEUD_EN = """<h2>How it works</h2>
<ol><li><b>Name the teams, then choose your questions.</b> The game page has 3 steps. The fastest way: press <b>🎲 Pick 5 questions for me</b>. Or use over 90 ready-made questions (Bible stories, Jesus, youth, kids, Pinoy family, church life, Christmas and Easter) in English or Tagalog, type your own, or make a survey.</li>
<li><b>Survey your church (optional).</b> Show the QR code on the screen or send the link to your group chat. People answer on their phones with a 5-letter code. No app and no sign-up.</li>
<li><b>Pick the top answers.</b> Similar answers (like “Lion” and “lions”) are grouped for you. Merge, rename or leave out answers, then add the top 8 to your game.</li>
<li><b>Play!</b> Two teams take turns guessing. Reveal answers with the number keys, give strikes with X, and give the round's points to a team with A or B.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>One player:</b> On the game page, choose <b>🙋 Solo Mode</b> to play by yourself (or <b>👥 Group Mode</b> for the projector game). Type your answer and press Enter on a phone, tablet or laptop. No sign-up, and your best score is saved on your device. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Read the Solo Mode guide</a>.</li><li><b>Host from your phone:</b> In Group Mode, press <b>📱 Phone remote</b> and scan the QR code. The answers and host buttons show on your phone, and the TV shows only what the players see. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Read the phone remote guide</a>.</li>
<li><b>Set up:</b> pick who it’s for (Everyone, Kids, Youth or Adults), a question pack, 3, 5 or 10 rounds and the language.</li>
<li><b>Guess the hidden survey answers</b> by typing them. You get 3 strikes per round, and <b>Give up</b> shows the rest.</li></ul>
<h2>Your church's own questions</h2>
<ul><li><b>Saved online:</b> make a church or personal account with just a name and a PIN (no email). You get a code. With the code and PIN, you or any leader you trust can open your question sets on any laptop or phone. The account also remembers which questions you already played, so random picks give you fresh ones.</li>
<li><b>Library:</b> share a set so other churches can use it, or add a set another church shared to your game. Dunong's ready-made sets are there too, in English-only and Tagalog-only versions.</li>
<li><b>Question ideas:</b> over 80 ready questions by topic (Old Testament, Jesus, church life, family, youth, Christmas, Pinoy icebreakers) to use in a survey.</li></ul>
<h2>Made for a church projector</h2>
<ul><li><b>Two screens:</b> open the board in a second window on the TV or projector, while your laptop shows the answers only to you.</li>
<li><b>One screen:</b> print the host answer sheet.</li>
<li><b>🆕 New questions every month:</b> on the 1st of each month we add new ready-made questions (with seasonal themes like Christmas, Easter and Mother's Day) and refresh some answers. New ones are tagged “New”.</li>
<li><b>⚡ Fast Money:</b> a bonus round for the winning team. Two players answer 5 quick questions against the clock (20 and 25 seconds) and try to reach 200 points together.</li>
<li>Double and triple rounds, a buzzer for face-offs (Z and M keys), sounds, undo and full screen.</li>
<li>English and Tagalog. Works on a laptop, tablet or phone.</li></ul>
<h2>Keyboard shortcuts</h2>
<table><tbody><tr><td><b>1–8</b></td><td>Reveal an answer (Shift + number: reveal without points)</td></tr><tr><td><b>X</b></td><td>Strike</td></tr><tr><td><b>A</b> / <b>B</b></td><td>Give the round's points to Team 1 / Team 2</td></tr><tr><td><b>R</b></td><td>Show the remaining answers</td></tr><tr><td><b>→</b> / <b>←</b></td><td>Next / previous round</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr><tr><td><b>H</b></td><td>Hide the buttons</td></tr></tbody></table>
<h2>Privacy</h2>
<p>Survey answers are anonymous and only the host can see them. Surveys are erased after 90 days. Read the <a href="/privacy/">privacy notice</a>.</p>
<div class="verse">“Let all things be done decently and in order.” (1 Corinthians 14:40)</div>"""
FEUD_TL = """<h2>Paano ito gumagana</h2>
<ol><li><b>Pangalanan ang teams, tapos pumili ng mga tanong.</b> May 3 hakbang ang game page. Pinakamabilis: pindutin ang <b>🎲 Pumili ng 5 tanong para sa akin</b>. O gamitin ang mahigit 90 ready-made questions (Bible stories, si Jesus, kabataan, mga bata, pamilyang Pinoy, buhay simbahan, Pasko at Easter) sa English o Tagalog, mag-type ng sarili, o gumawa ng survey.</li>
<li><b>I-survey ang church (optional).</b> Ipakita ang QR code sa screen o ipadala ang link sa group chat. Sasagot ang mga tao sa phone nila gamit ang 5-letter code. Walang app at walang sign-up.</li>
<li><b>Piliin ang top answers.</b> Kusang pinagsasama ang magkakamukhang sagot (gaya ng “Lion” at “lions”). Puwedeng i-merge, palitan ang pangalan o tanggalin ang sagot, tapos idagdag ang top 8 sa laro.</li>
<li><b>Maglaro!</b> Magsasalitan ang dalawang team sa paghula. Ipakita ang sagot gamit ang number keys, magbigay ng strike gamit ang X, at ibigay ang points ng round sa team gamit ang A o B.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>Para sa isang player:</b> Sa game page, piliin ang <b>🙋 Solo Mode</b> para maglaro nang mag-isa (o <b>👥 Group Mode</b> para sa projector). I-type ang sagot at pindutin ang Enter sa phone, tablet o laptop. Walang sign-up, at naka-save sa device ang best score mo. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Basahin ang gabay sa Solo Mode</a>.</li><li><b>Phone mo ang host:</b> Sa Group Mode, pindutin ang <b>📱 Phone remote</b> at i-scan ang QR code. Sa phone mo lalabas ang sagot at host buttons, at sa TV, ang para sa players lang. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Basahin ang gabay sa phone remote</a>.</li>
<li><b>I-set up:</b> piliin kung para kanino (Everyone, Kids, Youth o Adults), ang question pack, 3, 5 o 10 rounds at ang wika.</li>
<li><b>Hulaan ang nakatagong sagot sa survey</b> sa pag-type. May 3 strike bawat round, at ipapakita ng <b>Sumuko</b> ang natitirang sagot.</li></ul>
<h2>Sariling questions ng church ninyo</h2>
<ul><li><b>Naka-save online:</b> gumawa ng church o personal na account gamit lang ang pangalan at PIN (walang email). Bibigyan kayo ng code. Naaalala rin ng account kung aling tanong ang nalaro na, kaya bago ang mga tanong na random na mapipili. Gamit ang code at PIN, mabubuksan ng kahit sinong leader ang question sets ninyo sa kahit anong laptop o phone.</li>
<li><b>Library:</b> ibahagi ang set para magamit ng ibang churches, o idagdag sa laro ninyo ang set na ibinahagi ng ibang church. Nandoon din ang ready-made sets ng Dunong, may English-only at Tagalog-only na bersyon.</li>
<li><b>Question ideas:</b> mahigit 80 handang tanong ayon sa topic (Lumang Tipan, si Jesus, buhay simbahan, pamilya, kabataan, Pasko, Pinoy icebreakers) na puwedeng gamitin sa survey.</li></ul>
<h2>Ginawa para sa projector ng church</h2>
<ul><li><b>Two screens:</b> buksan ang board sa pangalawang window sa TV o projector, habang sa laptop mo lang makikita ang mga sagot.</li>
<li><b>Isang screen:</b> i-print ang answer sheet ng host.</li>
<li><b>🆕 May bagong tanong buwan-buwan:</b> tuwing ika-1 ng buwan, nagdadagdag kami ng bagong ready-made questions (may seasonal themes gaya ng Pasko, Easter at Mother's Day) at nire-refresh ang ilang sagot. May tag na “Bago” ang mga bagong tanong.</li>
<li><b>⚡ Fast Money:</b> bonus round para sa nanalong team. Dalawang player ang sasagot sa 5 mabibilis na tanong habang tumatakbo ang oras (20 at 25 segundo), at susubukang umabot sa 200 points nang magkasama.</li>
<li>May doble at triple rounds, buzzer para sa face-off (Z at M keys), sounds, undo at full screen.</li>
<li>English at Tagalog. Gumagana sa laptop, tablet o phone.</li></ul>
<h2>Keyboard shortcuts</h2>
<table><tbody><tr><td><b>1–8</b></td><td>Ipakita ang sagot (Shift + number: ipakita nang walang points)</td></tr><tr><td><b>X</b></td><td>Strike</td></tr><tr><td><b>A</b> / <b>B</b></td><td>Ibigay ang points ng round sa Team 1 / Team 2</td></tr><tr><td><b>R</b></td><td>Ipakita ang natitirang sagot</td></tr><tr><td><b>→</b> / <b>←</b></td><td>Susunod / nakaraang round</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr><tr><td><b>H</b></td><td>Itago ang buttons</td></tr></tbody></table>
<h2>Privacy</h2>
<p>Anonymous ang mga sagot sa survey at ang host lang ang makakakita. Binubura ang survey pagkalipas ng 90 araw. Basahin ang <a href="/privacy/">privacy notice</a>.</p>
<div class="verse">“Let all things be done decently and in order.” (1 Corinthians 14:40)</div>"""
page('/bakbakan/', 'Bible Bakbakan: Free Family Feud-Style Bible Survey Game for Church',
     'Free Family Feud-style Bible survey game: Group Mode for the projector (survey your church on their phones) and Solo Mode for one player. Libre, walang sign-up.',
     f"""{crumb(('Dunong Laro', '/'), ('Bible Bakbakan', '/bakbakan/'))}
<a href="/bakbakan/play/"><picture><source media="(max-width:700px)" srcset="/bakbakan/title-640.jpg"><img src="/bakbakan/title.jpg" alt="Bible Bakbakan: Family Feud-style Bible game" width="1280" height="720" style="width:100%;height:auto;border-radius:16px;display:block;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)"></picture></a>
<p><a class="btn" href="/bakbakan/play/">▶ {T('Open Bible Bakbakan', 'Buksan ang Bible Bakbakan')}</a><a class="btn alt" href="/guides/paano-maglaro-ng-bible-family-feud/">{T('How to play', 'Paano laruin')}</a><a class="btn alt" href="/bakbakan/s/">📱 {T('Answer a survey', 'Sumagot sa survey')}</a></p>
{B(FEUD_EN, FEUD_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['bakbakan'], limit=6)}{all_guides()}</section>""",
     hero=hero('Bible Bakbakan', 'Bible Bakbakan',
               'Guess the top answers! A Family Feud-style game for church groups, youth and families. The answers come from the Bible or from a survey of your own church.',
               'Hulaan ang top sagot! Family Feud-style na laro para sa church groups, kabataan at pamilya. Galing ang mga sagot sa Biblia o sa survey ng sarili ninyong church.'),
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Bible Bakbakan", "url": SITE + "/bakbakan/",
         "genre": ["Party game", "Quiz", "Bible game"], "gamePlatform": ["Web browser"], "applicationCategory": "Game", "operatingSystem": "Any",
         "isAccessibleForFree": True, "inLanguage": ["en", "fil"], "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 2},
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free Family Feud-style survey game for church groups: survey people on their phones, then play the top answers on a projector.",
         "image": SITE + "/bakbakan/og.jpg",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}},
     og_image=SITE + '/bakbakan/og.jpg')

# ---------- Bible Quiz Bee ----------
QB_EN = """<h2>How it works</h2>
<ol><li><b>Make teams.</b> 2 to 10 teams or contestants, each with its own color and number key.</li>
<li><b>Choose questions.</b> Press <b>🎲 Make a quiz for me</b> (Short, Regular or Long), pick from the question bank (300 Bible questions with answers and Bible references, in English and Tagalog; <b>new questions are added every month</b>), type your own, or use a set another church shared.</li>
<li><b>Play on a projector.</b> Read the question, start the timer, “Time’s up! Raise your boards!”, show the answer, then tap the teams that got it right.</li>
<li><b>Sword Drill.</b> “Attention!”, “Draw swords!”, show the reference, “Charge!” Players race to find the verse in their own Bibles; tap the teams in the order they stand and read: 1st, 2nd, 3rd.</li>
<li><b>Tie?</b> The Clincher round breaks it: only the tied teams answer.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>One player:</b> On the game page, choose <b>🙋 Solo Mode</b> to play by yourself (or <b>👥 Group Mode</b> for the projector game). Type your answer and press Enter on a phone, tablet or laptop. No sign-up, and your best score is saved on your device. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Read the Solo Mode guide</a>.</li><li><b>Host from your phone:</b> In Group Mode, press <b>📱 Phone remote</b> and scan the QR code. The answers and host buttons show on your phone, and the TV shows only what the players see. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Read the phone remote guide</a>.</li>
<li><b>Set up:</b> pick the level (Easy, Average, Difficult or Mix), 10, 15 or 20 questions, and a timer: quiz-bee timing, 15, 30 or 60 seconds, or off.</li>
<li><b>Answer:</b> tap your choice for multiple choice and true or false; type the answer for identification. Easy is worth 1 point, Average 3 and Difficult 5.</li>
<li>The Sword Drill is for Group Mode only.</li></ul>
<h2>Rounds</h2>
<table><tbody><tr><td><b>Easy</b></td><td>1 point, 15 seconds (multiple choice and true or false)</td></tr><tr><td><b>Average</b></td><td>3 points, 30 seconds</td></tr><tr><td><b>Difficult</b></td><td>5 points, 60 seconds</td></tr><tr><td><b>Sword Drill</b></td><td>3, 2 and 1 points for 1st, 2nd and 3rd. “Find the verse”, or “Find the book” for kids</td></tr><tr><td><b>Clincher</b></td><td>Tie-breaker for the top teams</td></tr></tbody></table>
<p>You can change every number. Save your quiz with your church code and PIN (the same account as Bible Bakbakan) and open it on any device.</p>
<h2>Keyboard shortcuts</h2>
<table><tbody><tr><td><b>Space</b></td><td>Next step: start timer, show answer, next question</td></tr><tr><td><b>1–9, 0</b></td><td>Mark a team correct (Sword Drill: 1st, 2nd, 3rd)</td></tr><tr><td><b>R</b></td><td>Show the answer</td></tr><tr><td><b>P</b></td><td>Pause or resume the timer</td></tr><tr><td><b>S</b></td><td>Scoreboard</td></tr><tr><td><b>← / →</b></td><td>Previous / skip</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr></tbody></table>
<div class="verse">“For the word of God is quick, and powerful, and sharper than any twoedged sword.” (Hebrews 4:12)</div>"""
QB_TL = """<h2>Paano ito gumagana</h2>
<ol><li><b>Gumawa ng teams.</b> 2 hanggang 10 teams o contestants, bawat isa may sariling kulay at number key.</li>
<li><b>Pumili ng tanong.</b> Pindutin ang <b>🎲 Gawan ako ng quiz</b> (Maikli, Karaniwan o Mahaba), pumili mula sa question bank (300 Bible questions na may sagot at Bible reference, sa English at Tagalog; <b>may bagong tanong na idinadagdag bawat buwan</b>), mag-type ng sarili, o gamitin ang set na ibinahagi ng ibang church.</li>
<li><b>Maglaro sa projector.</b> Basahin ang tanong, simulan ang timer, “Tapos na ang oras! Itaas ang boards!”, ipakita ang sagot, tapos i-tap ang teams na tama.</li>
<li><b>Sword Drill.</b> “Attention!”, “Draw swords!”, ipakita ang reference, “Charge!” Mag-uunahan ang players sa paghanap ng talata sa sarili nilang Biblia; i-tap ang teams ayon sa pagkakasunod ng pagtayo at pagbasa: 1st, 2nd, 3rd.</li>
<li><b>Tabla?</b> Ang Clincher round ang magpapasya: ang tablang teams lang ang sasagot.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>Para sa isang player:</b> Sa game page, piliin ang <b>🙋 Solo Mode</b> para maglaro nang mag-isa (o <b>👥 Group Mode</b> para sa projector). I-type ang sagot at pindutin ang Enter sa phone, tablet o laptop. Walang sign-up, at naka-save sa device ang best score mo. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Basahin ang gabay sa Solo Mode</a>.</li><li><b>Phone mo ang host:</b> Sa Group Mode, pindutin ang <b>📱 Phone remote</b> at i-scan ang QR code. Sa phone mo lalabas ang sagot at host buttons, at sa TV, ang para sa players lang. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Basahin ang gabay sa phone remote</a>.</li>
<li><b>I-set up:</b> piliin ang level (Easy, Average, Difficult o Mix), 10, 15 o 20 tanong, at ang timer: quiz-bee timing, 15, 30 o 60 segundo, o off.</li>
<li><b>Sumagot:</b> i-tap ang sagot sa multiple choice at tama o mali; i-type ang sagot sa identification. 1 point ang Easy, 3 ang Average at 5 ang Difficult.</li>
<li>Sa Group Mode lang ang Sword Drill.</li></ul>
<h2>Rounds</h2>
<table><tbody><tr><td><b>Easy</b></td><td>1 point, 15 segundo (multiple choice at tama o mali)</td></tr><tr><td><b>Average</b></td><td>3 points, 30 segundo</td></tr><tr><td><b>Difficult</b></td><td>5 points, 60 segundo</td></tr><tr><td><b>Sword Drill</b></td><td>3, 2 at 1 point para sa 1st, 2nd at 3rd. “Hanapin ang talata”, o “Hanapin ang aklat” para sa bata</td></tr><tr><td><b>Clincher</b></td><td>Tie-breaker para sa nangungunang teams</td></tr></tbody></table>
<p>Puwedeng baguhin ang lahat ng numero. I-save ang quiz gamit ang church code at PIN (parehong account sa Bible Bakbakan) at buksan sa kahit anong device.</p>
<h2>Keyboard shortcuts</h2>
<table><tbody><tr><td><b>Space</b></td><td>Susunod na hakbang: simulan ang timer, ipakita ang sagot, susunod na tanong</td></tr><tr><td><b>1–9, 0</b></td><td>Markahan ang team na tama (Sword Drill: 1st, 2nd, 3rd)</td></tr><tr><td><b>R</b></td><td>Ipakita ang sagot</td></tr><tr><td><b>P</b></td><td>I-pause o ituloy ang timer</td></tr><tr><td><b>S</b></td><td>Scoreboard</td></tr><tr><td><b>← / →</b></td><td>Nakaraan / laktawan</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr></tbody></table>
<div class="verse">“For the word of God is quick, and powerful, and sharper than any twoedged sword.” (Hebrews 4:12)</div>"""
page('/quizbee/', 'Bible Quiz Bee with Sword Drill: Free Projector Quiz for Church',
     'Free Bible Quiz Bee: Group Mode for the projector with Sword Drill, timer and scoreboard, and Solo Mode for one player. Easy to Difficult. Libre, walang sign-up.',
     f"""{crumb(('Dunong Laro', '/'), ('Bible Quiz Bee', '/quizbee/'))}
<a href="/quizbee/play/"><picture><source media="(max-width:700px)" srcset="/quizbee/title-640.jpg"><img src="/quizbee/title.jpg" alt="Bible Quiz Bee" width="1280" height="720" style="width:100%;height:auto;border-radius:16px;display:block;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)"></picture></a>
<p><a class="btn" href="/quizbee/play/">▶ {T('Open Bible Quiz Bee', 'Buksan ang Bible Quiz Bee')}</a><a class="btn alt" href="/guides/paano-gumawa-ng-bible-quiz-bee/">{T('How to run a quiz bee', 'Paano magpatakbo ng quiz bee')}</a><a class="btn alt" href="/guides/sword-drill-sa-church/">{T('Sword Drill guide', 'Gabay sa Sword Drill')}</a></p>
{B(QB_EN, QB_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['quizbee'], limit=6)}{all_guides()}</section>""",
     hero=hero('Bible Quiz Bee', 'Bible Quiz Bee',
               'Easy, Average and Difficult rounds, a Sword Drill round and a tie-breaker, ready for your church projector. New questions every month.',
               'Easy, Average at Difficult rounds, Sword Drill round at tie-breaker, handa para sa projector ng church ninyo. May bagong tanong bawat buwan.'),
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Bible Quiz Bee", "url": SITE + "/quizbee/",
         "genre": ["Quiz", "Bible game", "Party game"], "gamePlatform": ["Web browser"], "applicationCategory": "Game", "operatingSystem": "Any",
         "isAccessibleForFree": True, "inLanguage": ["en", "fil"], "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 2},
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free projector Bible quiz bee for church groups with Easy, Average and Difficult rounds, a Sword Drill round and a tie-breaker.",
         "image": SITE + "/quizbee/og.jpg",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}},
     og_image=SITE + '/quizbee/og.jpg')

# ---------- Bible Climb ----------
AK_EN = """<h2>How it works</h2>
<ol><li><b>List the contestants.</b> One person or one team climbs at a time. Everyone else watches, prays and cheers.</li>
<li><b>Climb 15 steps.</b> Each step is a multiple-choice question with four choices, A to D. Steps 1 to 5 are Easy, 6 to 10 Average and 11 to 15 Difficult.</li>
<li><b>“Is that your final answer?”</b> The contestant chooses, the host locks it in, and after a short wait the board shows green for right or red for wrong.</li>
<li><b>Safe steps.</b> Steps 5 (1,000 points) and 10 (32,000 points) are safe. A wrong answer drops the contestant to the last safe step they passed.</li>
<li><b>Walk away.</b> Not sure? The contestant may stop and keep the points they already have.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>One player:</b> On the game page, choose <b>🙋 Solo Mode</b> to play by yourself (or <b>👥 Group Mode</b> for the projector game). Type your answer and press Enter on a phone, tablet or laptop. No sign-up, and your best score is saved on your device. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Read the Solo Mode guide</a>.</li><li><b>Host from your phone:</b> In Group Mode, press <b>📱 Phone remote</b> and scan the QR code. The answers and host buttons show on your phone, and the TV shows only what the players see. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Read the phone remote guide</a>.</li>
<li><b>Climb 15 steps alone.</b> Tap a choice, or type the letter or the answer. You can turn on a 30-second timer.</li>
<li><b>Lifelines:</b> 50:50, 📖 Bible hint (adds time) and Other question.</li>
<li>A wrong answer drops you to your last safe step, and you can walk away any time.</li></ul>
<h2>Lifelines (one use each per climb)</h2>
<table><tbody><tr><td><b>½ 50:50</b></td><td>Removes two wrong answers</td></tr><tr><td><b>👥 Ask the church</b></td><td>The audience raises hands for A, B, C or D; the host taps to count and the board shows the bars</td></tr><tr><td><b>📞 Call a friend</b></td><td>30 seconds to ask one friend in the room</td></tr><tr><td><b>📖 Open the Bible</b></td><td>60 seconds to search the Bible for the answer</td></tr></tbody></table>
<p>The game picks questions at random from 300 ready-made Bible questions in English and Tagalog, fresh ones first, so a second climb gets new questions. <b>New questions are added every month</b>, so come back for a fresh climb. You can add your own and save them with the same church code and PIN as Bible Bakbakan and Bible Quiz Bee.</p>
<h2>Keyboard shortcuts</h2>
<table><tbody><tr><td><b>A–D</b></td><td>Choose an answer</td></tr><tr><td><b>Enter</b></td><td>Final answer</td></tr><tr><td><b>Space</b></td><td>Next step or next contestant</td></tr><tr><td><b>5–8</b></td><td>Lifelines</td></tr><tr><td><b>W</b></td><td>Walk away</td></tr><tr><td><b>S</b></td><td>Results</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr></tbody></table>
<div class="verse">“The fear of the LORD is the beginning of wisdom.” (Proverbs 9:10)</div>"""
AK_TL = """<h2>Paano ito gumagana</h2>
<ol><li><b>Ilista ang contestants.</b> Isang tao o isang team ang aakyat bawat round. Manonood, mananalangin at magche-cheer ang iba.</li>
<li><b>Umakyat sa 15 hakbang.</b> Bawat hakbang ay multiple-choice na tanong na may apat na pagpipilian, A hanggang D. Easy ang hakbang 1 hanggang 5, Average ang 6 hanggang 10 at Difficult ang 11 hanggang 15.</li>
<li><b>“Final answer mo na ba iyan?”</b> Pipili ang contestant, ila-lock ito ng host, at pagkatapos ng sandaling paghihintay, berde ang ipapakita ng board kung tama o pula kung mali.</li>
<li><b>Safe steps.</b> Ligtas ang hakbang 5 (1,000 points) at 10 (32,000 points). Kapag nagkamali, babalik ang contestant sa huling safe step na nalampasan niya.</li>
<li><b>Walk away.</b> Hindi sigurado? Puwedeng huminto ang contestant at iuwi ang points na nakuha na niya.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>Para sa isang player:</b> Sa game page, piliin ang <b>🙋 Solo Mode</b> para maglaro nang mag-isa (o <b>👥 Group Mode</b> para sa projector). I-type ang sagot at pindutin ang Enter sa phone, tablet o laptop. Walang sign-up, at naka-save sa device ang best score mo. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Basahin ang gabay sa Solo Mode</a>.</li><li><b>Phone mo ang host:</b> Sa Group Mode, pindutin ang <b>📱 Phone remote</b> at i-scan ang QR code. Sa phone mo lalabas ang sagot at host buttons, at sa TV, ang para sa players lang. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Basahin ang gabay sa phone remote</a>.</li>
<li><b>Umakyat sa 15 hakbang nang mag-isa.</b> I-tap ang sagot, o i-type ang letra o ang sagot. Puwedeng i-on ang 30-second timer.</li>
<li><b>Lifelines:</b> 50:50, 📖 Bible hint (may dagdag na oras) at Ibang tanong.</li>
<li>Kapag nagkamali, babalik ka sa huling safe step, at puwede kang mag-walk away anumang oras.</li></ul>
<h2>Lifelines (isang beses bawat pag-akyat)</h2>
<table><tbody><tr><td><b>½ 50:50</b></td><td>Tinatanggal ang dalawang maling sagot</td></tr><tr><td><b>👥 Tanong sa kongregasyon</b></td><td>Itataas ng audience ang kamay para sa A, B, C o D; ita-tap ng host para bilangin at ipapakita ng board ang bars</td></tr><tr><td><b>📞 Tawag sa kaibigan</b></td><td>30 segundo para magtanong sa isang kaibigan sa loob ng kuwarto</td></tr><tr><td><b>📖 Buklatin ang Biblia</b></td><td>60 segundo para hanapin ang sagot sa Biblia</td></tr></tbody></table>
<p>Random na pumipili ang laro mula sa 300 ready-made na Bible questions sa English at Tagalog, inuuna ang hindi pa nalalaro, kaya bago ang tanong sa susunod na pag-akyat. <b>May bagong tanong na idinadagdag bawat buwan</b>, kaya bumalik para sa bagong pag-akyat. Puwede kang magdagdag ng sariling tanong at i-save gamit ang parehong church code at PIN sa Bible Bakbakan at Bible Quiz Bee.</p>
<h2>Keyboard shortcuts</h2>
<table><tbody><tr><td><b>A–D</b></td><td>Pumili ng sagot</td></tr><tr><td><b>Enter</b></td><td>Final answer</td></tr><tr><td><b>Space</b></td><td>Susunod na hakbang o susunod na contestant</td></tr><tr><td><b>5–8</b></td><td>Lifelines</td></tr><tr><td><b>W</b></td><td>Walk away</td></tr><tr><td><b>S</b></td><td>Results</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr></tbody></table>
<div class="verse">“The fear of the LORD is the beginning of wisdom.” (Proverbs 9:10)</div>"""
page('/climb/', 'Bible Climb: Free Millionaire-Style Bible Quiz for Church',
     'Free Millionaire-style Bible quiz: climb 15 steps with lifelines. Group Mode for the projector and Solo Mode for one player. Libre, walang sign-up.',
     f"""{crumb(('Dunong Laro', '/'), ('Bible Climb', '/climb/'))}
<a href="/climb/play/"><picture><source media="(max-width:700px)" srcset="/climb/title-640.jpg"><img src="/climb/title.jpg" alt="Bible Climb" width="1280" height="720" style="width:100%;height:auto;border-radius:16px;display:block;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)"></picture></a>
<p><a class="btn" href="/climb/play/">▶ {T('Open Bible Climb', 'Buksan ang Bible Climb')}</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-climb/">{T('How to play', 'Paano laruin')}</a></p>
{B(AK_EN, AK_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['climb'], limit=6)}{all_guides()}</section>""",
     hero=hero('Bible Climb', 'Bible Climb',
               'A Millionaire-style Bible quiz: climb 15 steps, use your lifelines, and reach the top of the ladder of wisdom.',
               'Millionaire-style na Bible quiz: umakyat sa 15 hakbang, gamitin ang lifelines, at abutin ang tuktok ng hagdan ng karunungan.'),
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Bible Climb", "url": SITE + "/climb/",
         "genre": ["Quiz", "Bible game", "Party game"], "gamePlatform": ["Web browser"], "applicationCategory": "Game", "operatingSystem": "Any",
         "isAccessibleForFree": True, "inLanguage": ["en", "fil"], "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1},
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free Millionaire-style Bible quiz for church groups with a 15-step ladder, safe steps, four lifelines and a leaderboard.",
         "image": SITE + "/climb/og.jpg",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}},
     og_image=SITE + '/climb/og.jpg')

# ---------- Bible Henyo ----------
HY_EN = """<h2>How it works</h2>
<ol><li><b>Name the teams and press Start.</b> The game page has 3 steps: teams, words (already ready) and Play. Each turn, a team sends a pair: one <b>guesser</b> and one <b>answerer</b>.</li>
<li><b>The guesser turns away from the screen.</b> The answerer and the audience face it. When the host starts the timer, the Bible word appears.</li>
<li><b>Ask yes-or-no questions.</b> “Is it a person?” “Is it in the Old Testament?” The answerer may only say <b>Oo</b> (yes), <b>Hindi</b> (no) or <b>Pwede</b> (maybe or partly).</li>
<li><b>Guess the word before time runs out.</b> The host presses ✓ Nahulaan when the guesser says it.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>One player:</b> On the game page, choose <b>🙋 Solo Mode</b> to play by yourself (or <b>👥 Group Mode</b> for the projector game). Type your answer and press Enter on a phone, tablet or laptop. No sign-up, and your best score is saved on your device. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Read the Solo Mode guide</a>.</li><li><b>Host from your phone:</b> In Group Mode, press <b>📱 Phone remote</b> and scan the QR code. The answers and host buttons show on your phone, and the TV shows only what the players see. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Read the phone remote guide</a>.</li>
<li><b>Guess the hidden Bible word</b> by typing. Letters are revealed little by little as time runs.</li>
<li><b>Help:</b> 💡 Hint (−1 point), 📖 Bible reference (−2) or Pass. Timer: 60, 90 or 120 seconds, or no timer.</li></ul>
<h2>Two ways to play</h2>
<table><tbody><tr><td><b>Classic</b></td><td>One word per turn. Easy words are worth 1 point, Average 2 and Difficult 3.</td></tr><tr><td><b>Rapid</b></td><td>Guess as many words as you can before time runs out, with a limited number of passes.</td></tr></tbody></table>
<p>The game has 540 ready-made Bible words in English and Tagalog: people, places, things, animals and events, at three levels. <b>New words are added every month.</b> It picks fresh words first. You can add your own words and save them with the same church code and PIN as the other Dunong Bible games. You can also choose the time per turn (1 to 3 minutes), how many turns each team gets, and whether to show the category.</p>
<h2>Keyboard shortcuts</h2>
<table><tbody><tr><td><b>Space</b></td><td>Start or pause the timer, or go to the next team</td></tr><tr><td><b>Enter</b></td><td>Nahulaan (got it)</td></tr><tr><td><b>P</b></td><td>Pass (Rapid)</td></tr><tr><td><b>N</b></td><td>Next team</td></tr><tr><td><b>S</b></td><td>Scores</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr></tbody></table>
<div class="verse">“It is the glory of God to conceal a thing: but the honour of kings is to search out a matter.” (Proverbs 25:2)</div>"""
HY_TL = """<h2>Paano ito gumagana</h2>
<ol><li><b>Pangalanan ang teams at pindutin ang Start.</b> May 3 hakbang ang game page: teams, salita (handa na) at Maglaro. Bawat turn, magpapadala ang team ng pares: isang <b>manghuhula</b> at isang <b>sasagot</b>.</li>
<li><b>Tatalikod sa screen ang manghuhula.</b> Nakaharap dito ang sasagot at ang audience. Kapag sinimulan ng host ang oras, lalabas ang salita mula sa Biblia.</li>
<li><b>Magtanong ng oo-o-hindi.</b> “Tao ba ito?” “Nasa Lumang Tipan ba?” <b>Oo</b>, <b>Hindi</b> o <b>Pwede</b> (puwede o bahagya) lang ang puwedeng isagot.</li>
<li><b>Hulaan ang salita bago maubos ang oras.</b> Pipindutin ng host ang ✓ Nahulaan kapag nasabi na ito ng manghuhula.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>Para sa isang player:</b> Sa game page, piliin ang <b>🙋 Solo Mode</b> para maglaro nang mag-isa (o <b>👥 Group Mode</b> para sa projector). I-type ang sagot at pindutin ang Enter sa phone, tablet o laptop. Walang sign-up, at naka-save sa device ang best score mo. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Basahin ang gabay sa Solo Mode</a>.</li><li><b>Phone mo ang host:</b> Sa Group Mode, pindutin ang <b>📱 Phone remote</b> at i-scan ang QR code. Sa phone mo lalabas ang sagot at host buttons, at sa TV, ang para sa players lang. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Basahin ang gabay sa phone remote</a>.</li>
<li><b>Hulaan ang nakatagong salita mula sa Biblia</b> sa pag-type. Unti-unting lumalabas ang mga letra habang tumatakbo ang oras.</li>
<li><b>Tulong:</b> 💡 Hint (−1 point), 📖 Bible reference (−2) o Pass. Timer: 60, 90 o 120 segundo, o walang timer.</li></ul>
<h2>Dalawang paraan ng paglalaro</h2>
<table><tbody><tr><td><b>Classic</b></td><td>Isang salita bawat turn. 1 point ang Easy, 2 ang Average at 3 ang Difficult.</td></tr><tr><td><b>Rapid</b></td><td>Hulaan ang pinakamaraming salita bago maubos ang oras, may limitadong pass.</td></tr></tbody></table>
<p>May 540 ready-made na salita mula sa Biblia sa English at Tagalog ang laro: tao, lugar, bagay, hayop at pangyayari, sa tatlong level. <b>May bagong salita na idinadagdag bawat buwan.</b> Inuuna nito ang hindi pa nalalaro. Puwede kang magdagdag ng sariling salita at i-save gamit ang parehong church code at PIN sa ibang Dunong Bible games. Puwede mo ring piliin ang oras bawat turn (1 hanggang 3 minuto), ilang turn bawat team, at kung ipapakita ang kategorya.</p>
<h2>Keyboard shortcuts</h2>
<table><tbody><tr><td><b>Space</b></td><td>Simulan o i-pause ang oras, o lumipat sa susunod na team</td></tr><tr><td><b>Enter</b></td><td>Nahulaan</td></tr><tr><td><b>P</b></td><td>Pass (Rapid)</td></tr><tr><td><b>N</b></td><td>Susunod na team</td></tr><tr><td><b>S</b></td><td>Scores</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr></tbody></table>
<div class="verse">“It is the glory of God to conceal a thing: but the honour of kings is to search out a matter.” (Proverbs 25:2)</div>"""
page('/henyo/', 'Bible Henyo: Free Pinoy Henyo-Style Bible Guessing Game',
     'Free Pinoy Henyo-style Bible guessing game: Group Mode for the projector (Oo, Hindi, Pwede) and Solo Mode for one player. Libre, walang sign-up.',
     f"""{crumb(('Dunong Laro', '/'), ('Bible Henyo', '/henyo/'))}
<a href="/henyo/play/"><picture><source media="(max-width:700px)" srcset="/henyo/title-640.jpg"><img src="/henyo/title.jpg" alt="Bible Henyo" width="1280" height="720" style="width:100%;height:auto;border-radius:16px;display:block;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)"></picture></a>
<p><a class="btn" href="/henyo/play/">▶ {T('Open Bible Henyo', 'Buksan ang Bible Henyo')}</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-henyo/">{T('How to play', 'Paano laruin')}</a></p>
{B(HY_EN, HY_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['henyo'], limit=6)}{all_guides()}</section>""",
     hero=hero('Bible Henyo', 'Bible Henyo',
               'A Pinoy Henyo-style Bible guessing game: one player guesses, the partner may only answer Oo, Hindi or Pwede.',
               'Pinoy Henyo-style na Bible guessing game: isa ang manghuhula, Oo, Hindi o Pwede lang ang sagot ng partner.'),
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Bible Henyo", "url": SITE + "/henyo/",
         "genre": ["Guessing game", "Bible game", "Party game"], "gamePlatform": ["Web browser"], "applicationCategory": "Game", "operatingSystem": "Any",
         "isAccessibleForFree": True, "inLanguage": ["en", "fil"], "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 2},
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free Pinoy Henyo-style Bible guessing game for church groups with teams, a timer, Classic and Rapid modes and 540 ready-made Bible words.",
         "image": SITE + "/henyo/og.jpg",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}},
     og_image=SITE + '/henyo/og.jpg')

# ---------- Bible Sino Ako? ----------
SA_EN = """<h2>The rules (simple!)</h2>
<ol><li><b>The board shows Clue 1</b> about a hidden Bible person, written as if the person is talking: “I planted a vineyard.”</li>
<li><b>Know the answer? Raise your hand.</b> The host calls on the first team.</li>
<li><b>Right answer = points.</b> After Clue 1 = 5 points, Clue 2 = 4, Clue 3 = 3, Clue 4 = 2, Clue 5 = 1. The earlier you guess, the more you get.</li>
<li><b>Wrong answer?</b> That team sits out the rest of that question, and the next clue is shown for everyone else.</li>
<li><b>Nobody gets it after Clue 5?</b> The answer is shown and nobody scores. The team with the most points at the end wins.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>One player:</b> On the game page, choose <b>🙋 Solo Mode</b> to play by yourself (or <b>👥 Group Mode</b> for the projector game). Type your answer and press Enter on a phone, tablet or laptop. No sign-up, and your best score is saved on your device. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Read the Solo Mode guide</a>.</li><li><b>Host from your phone:</b> In Group Mode, press <b>📱 Phone remote</b> and scan the QR code. The answers and host buttons show on your phone, and the TV shows only what the players see. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Read the phone remote guide</a>.</li>
<li><b>Clues come one at a time.</b> Type the name: 5 points if you get it on the first clue, down to 1 on the last.</li>
<li>Press <b>Next clue</b> for another clue, or <b>Give up</b> to see the answer.</li></ul>
<h2>Sino Ako? or Ano Ako?</h2>
<table><tbody><tr><td><b>🙋 Sino Ako?</b></td><td>Guess the Bible person: Noah, Esther, Zacchaeus, Barnabas…</td></tr><tr><td><b>📦 Ano Ako?</b></td><td>Guess the thing, place, event or animal: Noah’s ark, the Red Sea, Pentecost, Balaam’s donkey…</td></tr><tr><td><b>🔀 Both</b></td><td>A mix of both.</td></tr></tbody></table>
<h2>Two ways to answer</h2>
<table><tbody><tr><td><b>✋ Raise hands</b></td><td>Any team can answer after any clue. The fastest hand gets the chance. Best for youth and adults.</td></tr><tr><td><b>🔄 Take turns</b></td><td>Each clue goes to the next team. Best for kids and small groups, so nobody is left out.</td></tr></tbody></table>
<p>The game has 200 ready-made questions in English and Tagalog, each with 5 clues and a Bible reference, at three levels. <b>New questions are added every month.</b> It picks questions you haven’t played first. You can make your own questions and save them with the same church code and PIN as the other Dunong Bible games.</p>
<h2>Keyboard shortcuts for the host</h2>
<table><tbody><tr><td><b>Space</b></td><td>Next clue, then show the answer, then next question</td></tr><tr><td><b>1–9</b></td><td>Choose the team that answered</td></tr><tr><td><b>Enter</b></td><td>Right</td></tr><tr><td><b>X</b></td><td>Wrong</td></tr><tr><td><b>R</b></td><td>Show the answer now</td></tr><tr><td><b>S</b></td><td>Scores</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr></tbody></table>
<div class="verse">“Now we see through a glass, darkly; but then face to face: now I know in part; but then shall I know even as also I am known.” (1 Corinthians 13:12)</div>"""
SA_TL = """<h2>Ang rules (simple lang!)</h2>
<ol><li><b>Lalabas sa board ang Clue 1</b> tungkol sa isang nakatagong tao sa Biblia, na parang siya mismo ang nagsasalita: “Nagtanim ako ng ubasan.”</li>
<li><b>Alam mo ang sagot? Magtaas ng kamay.</b> Tatawagin ng host ang unang team.</li>
<li><b>Tamang sagot = points.</b> Sa Clue 1 = 5 points, Clue 2 = 4, Clue 3 = 3, Clue 4 = 2, Clue 5 = 1. Mas maagang hula, mas malaking points.</li>
<li><b>Mali ang sagot?</b> Hindi na makakasagot ang team na iyon sa tanong na iyon, at ipapakita ang susunod na clue para sa iba.</li>
<li><b>Walang nakahula pagkatapos ng Clue 5?</b> Ipapakita ang sagot at walang makakakuha ng points. Panalo ang team na may pinakamaraming points sa dulo.</li></ol>
<h2>Solo Mode</h2>
<ul><li><b>Para sa isang player:</b> Sa game page, piliin ang <b>🙋 Solo Mode</b> para maglaro nang mag-isa (o <b>👥 Group Mode</b> para sa projector). I-type ang sagot at pindutin ang Enter sa phone, tablet o laptop. Walang sign-up, at naka-save sa device ang best score mo. <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Basahin ang gabay sa Solo Mode</a>.</li><li><b>Phone mo ang host:</b> Sa Group Mode, pindutin ang <b>📱 Phone remote</b> at i-scan ang QR code. Sa phone mo lalabas ang sagot at host buttons, at sa TV, ang para sa players lang. <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/">Basahin ang gabay sa phone remote</a>.</li>
<li><b>Isa-isang lumalabas ang clue.</b> I-type ang pangalan: 5 points kung nahulaan sa unang clue, hanggang 1 sa huli.</li>
<li>Pindutin ang <b>Susunod na clue</b> para sa isa pang clue, o <b>Sumuko</b> para makita ang sagot.</li></ul>
<h2>Sino Ako? o Ano Ako?</h2>
<table><tbody><tr><td><b>🙋 Sino Ako?</b></td><td>Hulaan ang tao sa Biblia: Noah, Esther, Zacchaeus, Barnabas…</td></tr><tr><td><b>📦 Ano Ako?</b></td><td>Hulaan ang bagay, lugar, pangyayari o hayop: arko ni Noah, Red Sea, Pentecost, asno ni Balaam…</td></tr><tr><td><b>🔀 Pareho</b></td><td>Halo ng dalawa.</td></tr></tbody></table>
<h2>Dalawang paraan ng pagsagot</h2>
<table><tbody><tr><td><b>✋ Taas-kamay</b></td><td>Puwedeng sumagot ang kahit anong team pagkatapos ng kahit anong clue. Ang pinakamabilis na kamay ang may pagkakataon. Bagay sa kabataan at matatanda.</td></tr><tr><td><b>🔄 Salitan</b></td><td>Bawat clue ay para sa susunod na team. Bagay sa mga bata at maliit na grupo, para walang maiwan.</td></tr></tbody></table>
<p>May 200 ready-made na tanong ang laro sa English at Tagalog, bawat isa may 5 clue at Bible reference, sa tatlong level. <b>May bagong tanong na idinadagdag bawat buwan.</b> Inuuna nito ang hindi pa nalalaro. Puwede kang gumawa ng sariling tanong at i-save gamit ang parehong church code at PIN sa ibang Dunong Bible games.</p>
<h2>Keyboard shortcuts para sa host</h2>
<table><tbody><tr><td><b>Space</b></td><td>Susunod na clue, tapos ipakita ang sagot, tapos susunod na tanong</td></tr><tr><td><b>1–9</b></td><td>Piliin ang team na sumagot</td></tr><tr><td><b>Enter</b></td><td>Tama</td></tr><tr><td><b>X</b></td><td>Mali</td></tr><tr><td><b>R</b></td><td>Ipakita agad ang sagot</td></tr><tr><td><b>S</b></td><td>Scores</td></tr><tr><td><b>U</b></td><td>Undo</td></tr><tr><td><b>F</b></td><td>Full screen</td></tr></tbody></table>
<div class="verse">“Now we see through a glass, darkly; but then face to face: now I know in part; but then shall I know even as also I am known.” (1 Corinthians 13:12)</div>"""
page('/sinoako/', 'Bible Sino Ako?: Free Clue-by-Clue Bible Guessing Game',
     'Free clue-by-clue Bible guessing game: guess the Bible person or thing from 5 clues. Group Mode for the projector and Solo Mode for one player. Libre, walang sign-up.',
     f"""{crumb(('Dunong Laro', '/'), ('Bible Sino Ako?', '/sinoako/'))}
<a href="/sinoako/play/"><picture><source media="(max-width:700px)" srcset="/sinoako/title-640.jpg"><img src="/sinoako/title.jpg" alt="Bible Sino Ako?" width="1280" height="720" style="width:100%;height:auto;border-radius:16px;display:block;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)"></picture></a>
<p><a class="btn" href="/sinoako/play/">▶ {T('Open Bible Sino Ako?', 'Buksan ang Bible Sino Ako?')}</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-sino-ako/">{T('How to play', 'Paano laruin')}</a></p>
{B(SA_EN, SA_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['sinoako'], limit=6)}{all_guides()}</section>""",
     hero=hero('Bible Sino Ako?', 'Bible Sino Ako?',
               'A clue-by-clue Bible guessing game: guess the hidden person or thing. The earlier you guess, the more points!',
               'Clue-by-clue na Bible guessing game: hulaan ang nakatagong tao o bagay. Mas maagang hula, mas malaking points!'),
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Bible Sino Ako?", "url": SITE + "/sinoako/",
         "genre": ["Guessing game", "Bible game", "Party game"], "gamePlatform": ["Web browser"], "applicationCategory": "Game", "operatingSystem": "Any",
         "isAccessibleForFree": True, "inLanguage": ["en", "fil"], "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 2},
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free clue-by-clue Bible guessing game for church groups: Sino Ako? (people) and Ano Ako? (things, places, events) with 200 ready-made questions, 5 clues each.",
         "image": SITE + "/sinoako/og.jpg",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}},
     og_image=SITE + '/sinoako/og.jpg')

# ---------- Bible Sabayan ----------
SB_EN = """<h2>How it works</h2>
<ol><li><b>The host opens a room</b> on a laptop connected to the TV or projector. A 5-letter code and a QR code show on the screen.</li>
<li><b>Players join on their phones:</b> they scan the QR code, or go to <b>laro.dunong.org/j</b> and type the code and a name. No app and no sign-up.</li>
<li><b>Everyone answers at the same time.</b> The question and up to four coloured choices show on the TV and on every phone. Tap your answer before the time runs out.</li>
<li><b>Fast and right scores the most.</b> A right answer is worth 500 to 1,000 points. The faster you answer, the more you get. Several right answers in a row add a bonus.</li>
<li><b>After each question</b> the screen shows the right answer, its Bible reference, how many chose each answer, and the leaderboard. At the end there is a podium for the top three.</li></ol>
<h2>What is in the game</h2>
<ul><li><b>Individuals, or individuals and teams.</b> With teams, each player picks a team on the phone. A team’s score is the average of its members, so a small team can beat a big one.</li>
<li><b>More than 450 ready-made questions</b> from Bible Climb and Bible Quiz Bee, each with a Bible reference: Easy, Average, Difficult, or Mixed (easy first, then harder). New questions come every month.</li>
<li><b>Your own questions.</b> Make questions for your lesson, camp or anniversary, save them online with the same account as the other Bible games, and share them in the public library.</li>
<li><b>Up to 250 players</b> in one room, with 5 to 30 questions and 10 to 45 seconds for each.</li>
<li><b>Made for real rooms.</b> A phone that locks or loses signal comes back into the game with its score. The host can remove a name or lock the room.</li>
<li><b>English and Tagalog.</b></li></ul>
<h2>What you need</h2>
<ul><li>A laptop with a TV or projector (for a small group, one phone or tablet as the screen is enough).</li><li>A phone for each player, or one phone for each pair.</li><li>Internet for the laptop and for every phone: church Wi-Fi or mobile data.</li></ul>
<div class="box">Names show on the big screen, so use a first name or nickname. Names and scores are kept only while the room is open. Read the <a href="/privacy/">privacy notice</a>.</div>
<div class="verse">“Behold, how good and how pleasant it is for brethren to dwell together in unity!” (Psalm 133:1)</div>"""
SB_TL = """<h2>Paano ito gumagana</h2>
<ol><li><b>Magbubukas ng room ang host</b> sa laptop na nakakabit sa TV o projector. Lalabas sa screen ang 5-letter code at QR code.</li>
<li><b>Sasali ang players gamit ang phone:</b> i-scan ang QR code, o pumunta sa <b>laro.dunong.org/j</b> at i-type ang code at pangalan. Walang app at walang sign-up.</li>
<li><b>Sabay-sabay sasagot ang lahat.</b> Lalabas ang tanong at hanggang apat na choices na may kulay sa TV at sa bawat phone. I-tap ang sagot bago maubos ang oras.</li>
<li><b>Mabilis at tama ang pinakamataas.</b> 500 hanggang 1,000 points ang tamang sagot. Mas mabilis ang sagot, mas malaki ang points. May bonus kapag sunod-sunod ang tama.</li>
<li><b>Pagkatapos ng bawat tanong,</b> ipapakita sa screen ang tamang sagot, ang Bible reference nito, kung ilan ang pumili sa bawat sagot, at ang leaderboard. Sa dulo, may podium para sa top three.</li></ol>
<h2>Ano ang nasa game</h2>
<ul><li><b>Isa-isa, o isa-isa at teams.</b> Kapag may teams, pipili ng team ang bawat player sa phone. Average ng members ang score ng team, kaya kayang manalo ng maliit na team laban sa malaki.</li>
<li><b>Mahigit 450 ready-made na tanong</b> mula sa Bible Climb at Bible Quiz Bee, may Bible reference ang bawat isa: Easy, Average, Difficult, o Halo (madali muna, pahirap). May bagong tanong bawat buwan.</li>
<li><b>Sariling tanong.</b> Gumawa ng tanong para sa lesson, camp o anniversary ninyo, i-save online gamit ang parehong account sa ibang Bible games, at ibahagi sa public library.</li>
<li><b>Hanggang 250 players</b> sa isang room, 5 hanggang 30 tanong, at 10 hanggang 45 segundo bawat tanong.</li>
<li><b>Ginawa para sa totoong sitwasyon.</b> Kapag nag-lock ang phone o nawalan ng signal, makakabalik ito sa game dala ang score. Puwedeng mag-alis ng pangalan o mag-lock ng room ang host.</li>
<li><b>English at Tagalog.</b></li></ul>
<h2>Ano ang kailangan</h2>
<ul><li>Laptop na may TV o projector (sa maliit na grupo, sapat na ang isang phone o tablet bilang screen).</li><li>Phone para sa bawat player, o isang phone sa bawat magkapares.</li><li>Internet para sa laptop at sa bawat phone: church Wi-Fi o mobile data.</li></ul>
<div class="box">Lalabas ang pangalan sa malaking screen, kaya first name o nickname lang ang gamitin. Naka-save lang ang pangalan at score habang bukas ang room. Basahin ang <a href="/privacy/">privacy notice</a>.</div>
<div class="verse">“Behold, how good and how pleasant it is for brethren to dwell together in unity!” (Psalm 133:1)</div>"""
page('/sabayan/', 'Bible Sabayan: Free Live Bible Quiz on Phones for Church Groups',
     'Free live Bible quiz for church groups: the question shows on the TV, everyone answers on their own phone at the same time. Individuals or teams, up to 250 players. Libre, walang app, walang sign-up.',
     f"""{crumb(('Dunong Laro', '/'), ('Bible Sabayan', '/sabayan/'))}
<a href="/sabayan/play/"><picture><source media="(max-width:700px)" srcset="/sabayan/title-640.jpg"><img src="/sabayan/title.jpg" alt="Bible Sabayan" width="1280" height="720" style="width:100%;height:auto;border-radius:16px;display:block;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)"></picture></a>
<p><a class="btn" href="/sabayan/play/">▶ {T('Host a game', 'Mag-host ng game')}</a><a class="btn alt" href="/j/">📱 {T('Join with a code', 'Sumali gamit ang code')}</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-sabayan/">{T('How to play', 'Paano laruin')}</a></p>
{B(SB_EN, SB_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['sabayan'], limit=6)}{all_guides()}</section>""",
     hero=hero('Bible Sabayan', 'Bible Sabayan',
               'The live Bible quiz on phones: everyone answers at the same time, and the fastest right answers score the most!',
               'Ang live Bible quiz sa phone: sabay-sabay sasagot ang lahat, at pinakamataas ang pinakamabilis na tamang sagot!'),
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Bible Sabayan", "url": SITE + "/sabayan/",
         "genre": ["Quiz game", "Bible game", "Party game"], "gamePlatform": ["Web browser"], "applicationCategory": "Game", "operatingSystem": "Any",
         "isAccessibleForFree": True, "inLanguage": ["en", "fil"], "numberOfPlayers": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 250},
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free live Bible quiz for church groups: the question shows on the TV and everyone answers on their own phone at the same time. Individuals or teams, ready-made questions and your own.",
         "image": SITE + "/sabayan/og.jpg",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}},
     og_image=SITE + '/sabayan/og.jpg')

# ---------- Bible Pa-Quiz ----------
PQ_EN = """<h2>What it is</h2>
<p>Bible Pa-Quiz makes a ready-to-post Bible question for your Facebook group or page: <b>Tanong ng Araw — i-comment ang sagot mo!</b> Every question has 2 photos: the Question and the Answer. On Facebook, share the Question first and the Answer later; on Instagram, share both as a swipe post. It’s free, with no sign-up and no app.</p>
<h2>How it works</h2>
<ol><li><b>Pick a format</b>, or choose <b>All formats</b> for a mix.</li>
<li><b>Pick a category and level</b> (or leave them on All), and the question language: Tagalog or English.</li>
<li>Press <b>🎲 Random na Tanong</b>. Not your favorite? Press it again.</li>
<li><b>Choose one of 12 templates</b> and a size: 4:5 portrait (best in the FB feed) or 1:1 square. You can add your group’s name.</li>
<li><b>Download</b> or <b>Share to FB</b>, and copy the ready caption.</li>
<li>When you press Share or Download, choose <b>Question only</b>, <b>Answer only</b> or <b>Both</b>. After you share a Question, Pa-Quiz keeps its Answer ready: come back later and tap <b>Share the Answer</b>.</li></ol>
<h2>The 11 formats</h2>
<table><tbody>
<tr><td><b>🅰️ Pa-Quiz (A/B/C/D)</b></td><td>Multiple choice. People comment the letter.</td></tr>
<tr><td><b>✅ Tama o Mali?</b></td><td>A true-or-false statement.</td></tr>
<tr><td><b>🕵️ Sino Ako?</b></td><td>Three clues about a Bible person.</td></tr>
<tr><td><b>📦 Ano Ako?</b></td><td>Three clues about a Bible thing, place or event.</td></tr>
<tr><td><b>📖 Kumpletuhin ang Verse</b></td><td>A verse with a missing word.</td></tr>
<tr><td><b>🔢 Ilan?</b></td><td>The answer is a number.</td></tr>
<tr><td><b>😄 Emoji Bible</b></td><td>A Bible story told in emojis.</td></tr>
<tr><td><b>🔤 Ayusin ang Letra</b></td><td>Unscramble a Bible word.</td></tr>
<tr><td><b>📚 Anong Book?</b></td><td>Name the book of the Bible where a story or verse is found.</td></tr>
<tr><td><b>📊 Hulaan ang Kulang</b></td><td>Family Feud style: all the top answers but one are shown. Guess the hidden one.</td></tr>
<tr><td><b>⚡ Quick Tanong</b></td><td>A short-answer question.</td></tr>
</tbody></table>
<p>More than 1,400 questions. Every Bible question has a Bible reference. Many come from the other Dunong Laro Bible games, so <b>new questions arrive every month</b>. The randomizer gives you questions you haven’t posted yet first.</p>
<div class="verse">“Let the word of Christ dwell in you richly in all wisdom; teaching and admonishing one another.” (Colossians 3:16)</div>"""
PQ_TL = """<h2>Ano ito?</h2>
<p>Gumagawa ang Bible Pa-Quiz ng Bible question na ready nang i-post sa FB group o page mo: <b>Tanong ng Araw — i-comment ang sagot mo!</b> May 2 photo ang bawat tanong: ang Tanong at ang Sagot. Sa Facebook, i-share muna ang Tanong at mamaya ang Sagot; sa Instagram, pareho bilang swipe post. Libre, walang sign-up at walang app.</p>
<h2>Paano ito gumagana</h2>
<ol><li><b>Pumili ng format</b>, o piliin ang <b>Lahat ng format</b> para halo-halo.</li>
<li><b>Pumili ng category at level</b> (o iwan sa Lahat), at ang wika ng tanong: Tagalog o English.</li>
<li>Pindutin ang <b>🎲 Random na Tanong</b>. Hindi mo type? Pindutin ulit.</li>
<li><b>Pumili sa 12 template</b> at ng size: 4:5 patayo (pinakamaganda sa FB feed) o 1:1 square. Puwedeng ilagay ang pangalan ng group ninyo.</li>
<li><b>I-download</b> o <b>I-share sa FB</b>, at kopyahin ang ready na caption.</li>
<li>Pagpindot ng I-share o I-download, piliin ang <b>Tanong lang</b>, <b>Sagot lang</b> o <b>Pareho</b>. Pagka-share ng Tanong, nakahanda na ang Sagot nito: bumalik mamaya at pindutin ang <b>I-share ang Sagot</b>.</li></ol>
<h2>Ang 11 format</h2>
<table><tbody>
<tr><td><b>🅰️ Pa-Quiz (A/B/C/D)</b></td><td>Multiple choice. Letter ang ico-comment.</td></tr>
<tr><td><b>✅ Tama o Mali?</b></td><td>Totoo ba o hindi ang pahayag?</td></tr>
<tr><td><b>🕵️ Sino Ako?</b></td><td>Tatlong clue tungkol sa isang tao sa Biblia.</td></tr>
<tr><td><b>📦 Ano Ako?</b></td><td>Tatlong clue tungkol sa bagay, lugar o pangyayari sa Biblia.</td></tr>
<tr><td><b>📖 Kumpletuhin ang Verse</b></td><td>Talatang may nawawalang salita.</td></tr>
<tr><td><b>🔢 Ilan?</b></td><td>Number ang sagot.</td></tr>
<tr><td><b>😄 Emoji Bible</b></td><td>Bible story na sinabi sa emojis.</td></tr>
<tr><td><b>🔤 Ayusin ang Letra</b></td><td>Ayusin ang ginulong salita mula sa Biblia.</td></tr>
<tr><td><b>📚 Anong Book?</b></td><td>Saang aklat ng Biblia makikita ang kuwento o talata?</td></tr>
<tr><td><b>📊 Hulaan ang Kulang</b></td><td>Family Feud style: kita ang lahat ng top answers maliban sa isa. Hulaan ang nakatago.</td></tr>
<tr><td><b>⚡ Quick Tanong</b></td><td>Tanong na maikli lang ang sagot.</td></tr>
</tbody></table>
<p>Mahigit 1,400 tanong. May Bible reference ang bawat Bible question. Marami ang galing sa ibang Bible games ng Dunong Laro, kaya <b>may bagong tanong bawat buwan</b>. Inuuna ng randomizer ang mga tanong na hindi mo pa nai-post.</p>
<div class="verse">“Let the word of Christ dwell in you richly in all wisdom; teaching and admonishing one another.” (Colossians 3:16)</div>"""
page('/pa-quiz/', 'Bible Pa-Quiz: Free Bible Quiz Post Maker for FB Groups',
     'Tanong ng Araw — i-comment ang sagot mo! Free Bible quiz post maker for church FB groups: 11 formats, randomizer, 12 modern templates, question and answer photos, and captions. Libre, walang sign-up.',
     f"""{crumb(('Dunong Laro', '/'), ('Bible Pa-Quiz', '/pa-quiz/'))}
<a href="/pa-quiz/play/"><img src="/pa-quiz/title.jpg" alt="Bible Pa-Quiz: Tanong ng Araw" width="1280" height="720" style="width:100%;height:auto;border-radius:16px;display:block;box-shadow:0 18px 40px -20px rgba(0,0,0,.6)"></a>
<p><a class="btn" href="/pa-quiz/play/">▶ {T('Make a post', 'Gumawa ng post')}</a><a class="btn alt" href="/guides/paano-gamitin-ang-bible-pa-quiz/">{T('How to use', 'Paano gamitin')}</a></p>
{B(PQ_EN, PQ_TL, 'article')}
<section class="sec"><h2>Guides</h2>{guide_cards(first=search_guides.GAME_FIRST['pa-quiz'], limit=6)}{all_guides()}</section>""",
     hero=hero('Bible Pa-Quiz', 'Bible Pa-Quiz',
               'Tanong ng Araw — i-comment ang sagot mo! Make a Bible quiz post for your FB group in seconds.',
               'Tanong ng Araw — i-comment ang sagot mo! Gumawa ng Bible quiz post para sa FB group mo sa ilang segundo.'),
     ld={"@context": "https://schema.org", "@type": "WebApplication", "name": "Bible Pa-Quiz", "url": SITE + "/pa-quiz/",
         "applicationCategory": "DesignApplication", "operatingSystem": "Any", "isAccessibleForFree": True, "inLanguage": ["en", "fil"],
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free Bible quiz post maker for church Facebook groups: 11 formats, a randomizer, 12 templates, question and answer photos and captions.",
         "image": SITE + "/pa-quiz/og.jpg",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}},
     og_image=SITE + '/pa-quiz/og.jpg')

# ---------- guides ----------
def guide_sections():
    return ''.join(f'<section class="gsec" id="{k}">{B(html.escape(he), html.escape(ht), "h2")}{B(html.escape(pe), html.escape(pt), "p")}{guide_cards(only=k)}</section>'
                   for k, he, ht, pe, pt in search_guides.SECTIONS)


page('/guides/', 'Bible Game Guides: Group Games, Rules at Ready-made na Tanong | Dunong Laro',
     'Guides para sa church leader, youth leader, teacher at magulang: Top 15 games ayon sa okasyon, laro para sa kids, youth, ladies at adults, Bible quiz at Family Feud-style questions na may sagot, at paano laruin ang bawat laro. English and Tagalog.',
     crumb(('Dunong Laro', '/'), ('Guides', '/guides/')) + guide_sections(),
     hero=hero('Bible game guides and ready-made questions', 'Bible game guides at ready-made na tanong',
               'For church leaders, youth leaders, teachers and parents: game ideas, lists of questions with answers, and how to play each game.',
               'Para sa church leader, youth leader, teacher at magulang: game ideas, listahan ng tanong na may sagot, at paano laruin ang bawat laro.'),
     ld={"@context": "https://schema.org", "@type": "CollectionPage", "name": "Bible game guides and ready-made questions", "url": SITE + "/guides/", "inLanguage": ["fil", "en"],
         "hasPart": [{"@type": "Article", "headline": g[2], "url": f"{SITE}/guides/{g[0]}/"} for g in GUIDES],
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}})

G = {}
G['paano-laruin-ang-shepherd-squad'] = ('''
<p>Shepherd Squad: Road to Zion is a running game: the player runs by itself, so your job is to jump at the right time. The controls are simple, but there are many ways to raise your score.</p>
<h2>Controls</h2>
<table><tbody>
<tr><td><b>Jump</b></td><td>Tap the screen, or Space / ↑ / W on a keyboard</td></tr>
<tr><td><b>Double jump</b></td><td>Tap again while in the air</td></tr>
<tr><td><b>Higher jump</b></td><td>Hold the tap or key longer</td></tr>
<tr><td><b>Pause</b></td><td>⏸ button, or P / Esc</td></tr>
<tr><td><b>Sound</b></td><td>🔊 button, or M</td></tr>
<tr><td><b>Full screen</b></td><td>⛶ button, or F. On a phone, turn it sideways for a bigger game.</td></tr>
<tr><td><b>Language</b></td><td>TL | EN switch at the top of the game's home screen</td></tr>
</tbody></table>
<h2>The four rounds</h2>
<ol>
<li><b>Moses: The Rescue.</b> Leave Egypt, jump clear when Pharaoh's chariots come after you on the road to the sea, cross the Red Sea, and gather manna in the wilderness.</li>
<li><b>Joshua: The Strategy.</b> Cross the wild hills and the Jordan River. Pick up the 12 Stones of Remembrance, then march around Jericho until the walls fall.</li>
<li><b>David: The Heart.</b> Chase away the lions and bears in the wilderness, then join the joyful procession of the Ark up to Mount Zion. Collect praise notes.</li>
<li><b>Jesus: The Glory.</b> Find every lost sheep in the Night Pasture, cross the Cross Bridge, and climb Spiritual Mount Zion.</li>
</ol>
<p>The next round opens when you finish the one before it. Your progress is saved on your device, so you don't need to sign up.</p>
<h2>How to raise your score</h2>
<ul>
<li><b>Reach the goal.</b> You get +200 for reaching the round's goal (shown at the top, e.g. 🍞 12/20).</li>
<li><b>Look for the ⇈ signs.</b> Double jump there to get golden treasures (+50 each).</li>
<li><b>Land on animals.</b> Jump and come down on top of them. Glowing, fast ones are worth double.</li>
<li><b>Keep your hearts.</b> Each heart left at the end gives +40.</li>
<li><b>Try a harder level.</b> Scores are ×1.5 on Sheep and ×2 on Shepherds.</li>
<li><b>Secret crowns.</b> In the last round, when you see a shining golden plank, double jump from it (+100 when you get them all).</li>
</ul>
<h2>When you run out of hearts</h2>
<p>You can restart the whole round, or go back to the last <b>rest stop ⛺</b> you passed with full hearts again. Don't give up! As the verse in the game says: <span class="verse">“Whenever I am afraid, I will trust in You.” (Psalm 56:3, NKJV)</span></p>
<p><a class="btn" href="/shepherd-squad/play/">▶ Play now</a></p>
''', '''
<p>Ang Shepherd Squad: Road to Zion ay running game: kusa nang tumatakbo ang player, kaya ang trabaho mo ay tumalon sa tamang oras. Simple ang controls, pero maraming paraan para tumaas ang score.</p>
<h2>Controls</h2>
<table><tbody>
<tr><td><b>Talon</b></td><td>Tap sa screen, o Space / ↑ / W sa keyboard</td></tr>
<tr><td><b>Double jump</b></td><td>Tap ulit habang nasa ere</td></tr>
<tr><td><b>Mas mataas na talon</b></td><td>Hawakan nang matagal ang tap o key</td></tr>
<tr><td><b>Pause</b></td><td>⏸ button, o P / Esc</td></tr>
<tr><td><b>Sound</b></td><td>🔊 button, o M</td></tr>
<tr><td><b>Full screen</b></td><td>⛶ button, o F. Sa phone, i-ikot nang pahiga para mas malaki.</td></tr>
<tr><td><b>Wika</b></td><td>TL | EN switch sa taas ng home screen ng laro</td></tr>
</tbody></table>
<h2>Ang apat na round</h2>
<ol>
<li><b>Moses: The Rescue.</b> Lumabas sa Egypt, tumalon kapag humabol ang chariots ni Pharaoh sa daan papunta sa dagat, tumawid sa Red Sea, at mangolekta ng manna sa wilderness.</li>
<li><b>Joshua: The Strategy.</b> Tumawid sa wild hills at sa Jordan River. Kunin ang 12 Stones of Remembrance, tapos mag-march sa paligid ng Jericho hanggang bumagsak ang walls.</li>
<li><b>David: The Heart.</b> Paalisin ang lions at bears sa wilderness, tapos sumama sa joyful procession ng Ark papunta sa Mount Zion. Mangolekta ng praise notes.</li>
<li><b>Jesus: The Glory.</b> Hanapin ang bawat lost sheep sa Night Pasture, tumawid sa Cross Bridge, at umakyat sa Spiritual Mount Zion.</li>
</ol>
<p>Nagbubukas ang susunod na round kapag natapos mo ang nauna. Naka-save ito sa device mo, kaya hindi kailangang mag-sign up.</p>
<h2>Paano tumaas ang score</h2>
<ul>
<li><b>Abutin ang goal.</b> May +200 kapag naabot mo ang goal ng round (makikita sa taas: hal. 🍞 12/20).</li>
<li><b>Hanapin ang ⇈ signs.</b> Double jump doon para makuha ang golden treasures (+50 bawat isa).</li>
<li><b>Tapakan ang animals.</b> Tumalon at bumagsak sa ibabaw nila. Ang kumikinang at mabilis ay doble ang points.</li>
<li><b>Ingatan ang hearts.</b> May +40 bawat heart na natira sa dulo.</li>
<li><b>Subukan ang mas mahirap na level.</b> ×1.5 ang score sa Sheep at ×2 sa Shepherds.</li>
<li><b>Secret crowns.</b> Sa huling round, kapag nakakita ka ng kumikinang na golden plank, mag-double jump mula roon (+100 kapag nakuha mo lahat).</li>
</ul>
<h2>Kapag naubos ang hearts</h2>
<p>Puwedeng ulitin ang buong round, o bumalik sa huling <b>rest stop ⛺</b> na nadaanan mo nang puno ulit ang hearts. Huwag sumuko! Gaya ng verse sa laro: <span class="verse">“Whenever I am afraid, I will trust in You.” (Psalm 56:3, NKJV)</span></p>
<p><a class="btn" href="/shepherd-squad/play/">▶ Maglaro na</a></p>
''')
G['paano-laruin-ang-shepherd-squad-tactics'] = ('''
<p>Shepherd Squad: Tactics is a turn-based strategy game. Nothing moves until you decide. You move each of your people once, then the enemy moves. Because you can see the whole map, every win comes from a good plan, not fast fingers.</p>
<h2>Controls</h2>
<div style="overflow-x:auto"><table><tbody>
<tr><td><b>Select and move</b></td><td>Tap one of your people (blue circle), then tap a blue tile</td></tr>
<tr><td><b>Exact placement</b></td><td>Arrow buttons move the cursor one tile; <b>Select</b> picks, <b>Cancel</b> goes back. On a keyboard: arrow keys, Z, X</td></tr>
<tr><td><b>End Turn</b></td><td>✓ button, or Enter. The turn also ends when everyone has acted</td></tr>
<tr><td><b>Other keys</b></td><td>C = Cloud or Trumpet, D = Danger tiles, H = Help, M = Chapters, F = Full screen, S = Sound. On a computer, each button shows its key</td></tr>
<tr><td><b>See enemy reach</b></td><td>Tap an enemy. Red striped tiles (⚠ <b>Danger</b>) show every tile the enemy can reach next turn</td></tr>
<tr><td><b>Full screen</b></td><td>⛶ button. On a phone, turn it sideways for a bigger map</td></tr>
<tr><td><b>Story</b></td><td>Tap to show the next line, or <b>Skip</b></td></tr>
<tr><td><b>Chapters</b></td><td>☰ button. Parts and battles open one at a time, but the first one in every chapter is always open</td></tr>
</tbody></table></div>
<h2>Easy, Hard and stars</h2>
<ul>
<li><b>Easy:</b> the chase starts one turn later, you get more Clouds (3 Trumpets in Chapters 3 and 4), enemies are weaker, and your leaders have more HP. Start here.</li>
<li><b>Hard:</b> less time, fewer Clouds (2 Trumpets), full-strength enemies and more surprise enemies. A straight charge will not win: use each map's new feature. When you escort families or messengers, at least 3 of the 6 must arrive. Stars are kept separately for each difficulty.</li>
<li><b>Three stars per level:</b> win the level, finish within the turn limit, and complete the bonus objective. The mission card before each level shows all three, with a Bible verse.</li>
<li><b>Surprises:</b> new enemies can appear in the middle of a level, and characters speak during the battle. In <i>Through the Sea</i> the chariot wheels come off (Exodus 14:25), and in <i>The Hands of Moses</i> the Chief charges once Moses' hands are steady.</li>
</ul>
<h2>How every chapter works</h2>
<p>There are 4 chapters with 4 parts or battles each. <b>Every one lasts at least 12 turns</b>, and more people or enemies arrive while you play. Each one adds one new thing to the map, and the last one in a chapter uses them all. Every story screen shows the Bible passage it comes from (📖), so you can read it together afterwards.</p>
<h2>Chapter 1: Crossing the Red Sea</h2>
<p><b>Goal:</b> bring <b>everyone</b>, even the sheep, to the green arrows on the right. There is no fighting in this chapter. If an Egyptian stops next to one of your people, that person is caught and you must try again.</p>
<div style="overflow-x:auto"><table><thead><tr><th>Unit</th><th>Moves per turn</th><th>Special</th></tr></thead><tbody>
<tr><td>Moses</td><td>3</td><td><b>Carry:</b> after moving, he can lift a friend next to him to his other side</td></tr>
<tr><td>Joshua</td><td>3</td><td>Can't be caught, and enemies can't walk through him</td></tr>
<tr><td>Israelite</td><td>3</td><td></td></tr>
<tr><td>Sheep</td><td>2</td><td>Slow, so let Moses carry them</td></tr>
<tr><td>Egyptian soldier</td><td>3</td><td></td></tr>
<tr><td>Chariot</td><td>4</td><td>Very slow in sand; cannot cross rocky ground</td></tr>
<tr><td>Pharaoh</td><td>5</td><td>The fastest of all</td></tr>
</tbody></table></div>
<div style="overflow-x:auto"><table><thead><tr><th>Part</th><th>New on the map</th><th>Goal</th></tr></thead><tbody>
<tr><td>1. Leaving Egypt</td><td><b>Marked doors.</b> When a door's light comes on, end a move next to it to bring the family out. Moses must also visit Joseph's tomb</td><td>Nobody chases you, but you must bring everyone out before the turn limit (22 on Easy, 20 on Hard). The last door opens on turn 9. Pick up the 4 gifts for the bonus star</td></tr>
<tr><td>2. Into the Wilderness</td><td><b>The cloud is a covering.</b> The white area around the pillar is under the cloud. Egyptians cannot enter it or catch anyone inside it. It moves every turn, and a dotted ring shows where it goes next</td><td>The chariots chase from the start and you cannot outrun them. End every turn with everyone under the cloud; anyone outside can be caught. Sheep fall behind in sand, so let Moses carry them and let Joshua block. The exit opens on turn 12. On Hard there is one more sheep</td></tr>
<tr><td>3. By the Sea</td><td><b>The cloud comes down.</b> On turn 9 the pillar stands along the dotted line and the Egyptians cannot pass it. Anyone still on the Egyptian side is lost. Then Moses must stand on the ★ rock for 3 turns of east wind</td><td>The camp is scattered and the Egyptians can go anywhere until turn 9. Bring everyone through the gaps in the rocks and past the line without being caught: the middle gap is fastest, the other two are deep sand. Then wait for the sea to open, and cross</td></tr>
<tr><td>4. Through the Sea</td><td><b>Rocky ground.</b> Chariots cannot cross it. Also families arriving in groups, the Cloud button and a ★ rock</td><td>Families enter on turns 2, 4 and 6. Then the Egyptians rush in, and they are faster than you. Get everyone to the far shore, which is safe. When morning comes on turn 12 and all the others are across, bring Moses to the ★ rock</td></tr>
</tbody></table></div>
<ul>
<li>Sand costs 2 movement (3 for chariots). Rocks, trees and houses block the way.</li>
<li>The Egyptians wait a few turns before they chase. The chip at the top shows the turn.</li>
<li><b>Cloud</b> button: the Egyptians lose their next turn. Part 3: 1 use on Easy, none on Hard. Part 4: 2 uses on Easy, 1 on Hard.</li>
</ul>
<h2>Chapter 2: The Battle with Amalek</h2>
<p>Now your people fight. Every fighter has <b>HP</b> (life), <b>Attack</b>, <b>Defense</b> and <b>Move</b>. Damage is Attack minus Defense (at least 1). A fighter who is hit strikes back if he can reach the attacker.</p>
<h3>Sword, axe and bow</h3>
<div style="overflow-x:auto"><table><thead><tr><th>Fighter</th><th>Strong against</th><th>Weak against</th><th>Notes</th></tr></thead><tbody>
<tr><td>Swordsman</td><td>Axeman</td><td>Archer</td><td>Good defense</td></tr>
<tr><td>Axeman</td><td>Archer</td><td>Swordsman</td><td>Hits hardest, low defense</td></tr>
<tr><td>Archer</td><td>Swordsman</td><td>Axeman</td><td>Shoots from 2 tiles away and can't be hit back by fighters up close; can't attack someone right next to him</td></tr>
</tbody></table></div>
<p>When you are strong against the enemy you deal 3 extra damage; when you are weak you deal 2 less. Before you attack, the red number on each enemy shows the damage you will do ("KO" means it falls).</p>
<h3>The heroes</h3>
<div style="overflow-x:auto"><table><thead><tr><th>Hero</th><th>HP</th><th>Attack</th><th>Defense</th><th>Move</th><th>Ability</th></tr></thead><tbody>
<tr><td>Joshua (sword)</td><td>26</td><td>9</td><td>4</td><td>4</td><td><b>Double Strike:</b> attacks twice in one turn</td></tr>
<tr><td>Caleb (axe)</td><td>28</td><td>8</td><td>5</td><td>3</td><td><b>Courage:</b> friends next to him get +2 Attack and +2 Defense</td></tr>
</tbody></table></div>
<p>Joshua and Caleb must survive every battle. If either falls, the battle is lost.</p>
<h3>The four battles</h3>
<div style="overflow-x:auto"><table><thead><tr><th>Battle</th><th>New on the map</th><th>Goal</th></tr></thead><tbody>
<tr><td>1. Ambush at Rephidim</td><td><b>The spring.</b> A fighter next to the rock with water heals 3 HP every turn</td><td>Hold off the raiders while the families reach the green exit. They come in three groups. <b>Every family saved becomes a fighter</b> in the next three battles (at least 3, up to 6). On Hard, at least 3 of the 6 families must arrive</td></tr>
<tr><td>2. The Valley of Rephidim</td><td><b>Hills.</b> +2 Defense, but 2 movement to climb</td><td>Defeat every Amalekite. More keep coming until turn 12</td></tr>
<tr><td>3. The Narrow Pass</td><td><b>Guard posts.</b> Guards with a yellow mark hold a gap in the rock wall until you come within reach</td><td>Break through and defeat everyone. On turn 12 every guard charges</td></tr>
<tr><td>4. The Hands of Moses</td><td><b>Moses' hill and the stone.</b> Also the spring, hills and guard posts</td><td>On turn 3 Moses' hands grow heavy: −2 Attack and −2 Defense. Send Aaron or Hur to the ★ stone and back beside Moses, and every fighter heals and gets +2 and +2. Then hold on until sunset, the end of turn 12. Aaron and Hur must survive too</td></tr>
</tbody></table></div>
<h2>Chapters 3 and 4: Eleazar joins</h2>
<p>Forty years later, Israel meets two kings. Your fighters are stronger now, and so are the enemies.</p>
<ul>
<li><b>Eleazar the priest</b> joins in Chapter 3, Battle 3. Fighters standing next to him heal 3 HP every turn. His <b>Trumpet</b> 🎺 gives every fighter 8 HP back and +2 Attack for one turn (3 uses on Easy, 2 on Hard). He must survive.</li>
</ul>
<h2>Chapter 3: Sihon and the Amorites</h2>
<div style="overflow-x:auto"><table><thead><tr><th>Battle</th><th>New on the map</th><th>Goal</th></tr></thead><tbody>
<tr><td>1. Words of Peace</td><td><b>Fords.</b> A river can be crossed only at a ford. It costs 2 movement, and anyone standing in it has −2 Defense</td><td>Bring the messengers home. They come in three groups, so keep both fords open. Each one saved brings a fighter (at least 4, up to 6). On Hard, at least 3 of the 6 messengers must arrive</td></tr>
<tr><td>2. Defend the Camp</td><td><b>Barricades.</b> Enemies must break them or go around</td><td>Keep the families safe until the end of turn 12. Raiders run straight for the tents, and some come from the sides, so do not charge out: fight in the gaps</td></tr>
<tr><td>3. The Battle of Jahaz</td><td><b>War tents.</b> A new enemy comes out every few turns until the tent is destroyed</td><td>Pull down the tents, then defeat King Sihon, who arrives on turn 12. He uses a sword, so send archers</td></tr>
<tr><td>4. The Gates of Heshbon</td><td><b>Walls and gates.</b> Archers shoot over walls. Also fords, barricades and war tents</td><td>Bring <b>Caleb</b> to the ★ city square: across the stream, through the outer gate, the street barricade and the inner gate</td></tr>
</tbody></table></div>
<h2>Chapter 4: Og, the Giant King of Bashan</h2>
<div style="overflow-x:auto"><table><thead><tr><th>Battle</th><th>New on the map</th><th>Goal</th></tr></thead><tbody>
<tr><td>1. The Road to Bashan</td><td><b>Night and beacons.</b> You see only 3 tiles around your people and cannot attack what you cannot see. End a move next to a beacon to light it</td><td>Defeat every soldier. A surprise comes on turn 9</td></tr>
<tr><td>2. The Captains of Bashan</td><td><b>Oak woods.</b> Arrows cannot hit anyone in the woods. They cost 2 movement</td><td>Defeat three captains. The third arrives on turn 12</td></tr>
<tr><td>3. Fear Him Not</td><td><b>Banner posts.</b> The army starts afraid (−2 Attack, −2 Defense). Each banner raised by Joshua or Caleb heals the fighters and gives +1 and +1</td><td>Raise all 3 banners, then defeat every soldier</td></tr>
<tr><td>4. Og, the Giant King</td><td><b>Boulders.</b> A ✖ shows where a boulder will land when you end your turn. Also night, beacons, woods and banners</td><td>Defeat Og, who comes out on turn 10. His Giant Swing hurts everyone next to his target, and his iron armor lets him lose only 40 HP each turn</td></tr>
</tbody></table></div>
<p>Joshua, Caleb and Eleazar must survive every battle.</p>
<h2>Tips for a better score</h2>
<ul>
<li>The hero stats above are for Hard; on Easy, Joshua and Caleb have 6 more HP. In Chapter 2, Battle 1, the second and third stars come from saving at least 4 families, then all 6.</li>
<li>Turn on ⚠ <b>Danger</b> before every move. Ending a turn outside the red tiles keeps your people safe.</li>
<li>Let enemies come to you. A fighter who waits on a hill and strikes back is stronger than one who charges.</li>
<li>Finish an enemy off instead of hitting many a little. A defeated enemy can't strike back next turn.</li>
<li>Keep Caleb in the middle of your line, so more friends get his Courage bonus.</li>
<li>In Chapter 2, Battle 4, send Hur toward the ★ stone on turns 1 and 2, before Moses' hands grow heavy. Stay near the hill and the spring until the stone is back.</li>
<li>Save the Trumpet for a turn when most of your fighters are hurt and close enough to attack.</li>
<li>In the long battles, do not rush. More enemies are coming, so keep your fighters together, rest hurt fighters next to Eleazar, and finish each new feature (tents, beacons, banners) early.</li>
</ul>
<h2>For VBS and Sunday School</h2>
<p>Every part opens with the Bible story, and Chapter 2 ends with Moses building the altar <b>Yahweh Nissi</b>, "The LORD is my Banner" (Exodus 17:15). After playing, ask: "Who really won the battle: Joshua's sword, or the LORD?" After Chapter 4, read Deuteronomy 3:22 and ask: "What is your giant this week, and what has God promised you?" The game is in English; progress is saved on the device, so no account is needed.</p>
<div class="verse">“The LORD shall fight for you, and ye shall hold your peace.” (Exodus 14:14)</div>
''', '''
<p>Ang Shepherd Squad: Tactics ay turn-based strategy game. Walang gumagalaw hangga't hindi ka nagpapasya. Isa-isa mong ginagalaw ang iyong mga tao, tapos kalaban naman ang gagalaw. Dahil kita mo ang buong mapa, nanggagaling ang bawat panalo sa magandang plano, hindi sa bilis ng daliri.</p>
<h2>Controls</h2>
<div style="overflow-x:auto"><table><tbody>
<tr><td><b>Pumili at gumalaw</b></td><td>I-tap ang isa sa iyong mga tao (asul na bilog), tapos i-tap ang asul na tile</td></tr>
<tr><td><b>Eksaktong puwesto</b></td><td>Inililipat ng arrow buttons ang cursor nang isang tile; <b>Select</b> para pumili, <b>Cancel</b> para umatras. Sa keyboard: arrow keys, Z, X</td></tr>
<tr><td><b>End Turn</b></td><td>✓ button, o Enter. Natatapos din ang turn kapag nakakilos na ang lahat</td></tr>
<tr><td><b>Iba pang keys</b></td><td>C = Cloud o Trumpet, D = Danger tiles, H = Help, M = Chapters, F = Full screen, S = Sound. Sa computer, nakasulat sa bawat button ang key nito</td></tr>
<tr><td><b>Abot ng kalaban</b></td><td>I-tap ang kalaban. Ipinapakita ng pulang guhit na tiles (⚠ <b>Danger</b>) kung saan makakaabot ang kalaban sa susunod na turn</td></tr>
<tr><td><b>Full screen</b></td><td>⛶ button. Sa phone, i-rotate ito para mas malaki ang mapa</td></tr>
<tr><td><b>Kuwento</b></td><td>Tap para sa susunod na linya, o <b>Skip</b></td></tr>
<tr><td><b>Chapters</b></td><td>☰ button. Isa-isang nabubuksan ang parts at battles, pero laging bukas ang una sa bawat chapter</td></tr>
</tbody></table></div>
<h2>Easy, Hard at stars</h2>
<ul>
<li><b>Easy:</b> isang turn na mas huli ang habulan, mas marami ang Cloud (3 ang Trumpet sa Chapters 3 at 4), mas mahina ang mga kalaban, at mas mataas ang HP ng mga lider mo. Dito magsimula.</li>
<li><b>Hard:</b> mas maikli ang oras, mas kaunti ang Cloud (2 Trumpets), buong lakas ang mga kalaban at mas maraming surprise enemies. Hindi sapat ang basta sugod: gamitin ang bagong feature ng bawat mapa. Kapag may inihahatid na pamilya o messengers, hindi bababa sa 3 sa 6 ang dapat makarating. Hiwalay ang stars ng bawat difficulty.</li>
<li><b>Tatlong stars bawat level:</b> manalo, matapos sa loob ng turn limit, at magawa ang bonus objective. Makikita ang tatlo sa mission card bago ang bawat level, kasama ang isang Bible verse.</li>
<li><b>Surprises:</b> puwedeng may lumitaw na bagong kalaban sa gitna ng level, at nagsasalita ang characters habang naglalaban. Sa <i>Through the Sea</i>, natatanggal ang gulong ng chariots (Exodus 14:25), at sa <i>The Hands of Moses</i>, susugod ang Chief kapag nakataas na ang mga kamay ni Moses.</li>
</ul>
<h2>Paano tumatakbo ang bawat chapter</h2>
<p>May 4 na chapter, at 4 na part o battle ang bawat isa. <b>Hindi bababa sa 12 turns ang bawat isa</b>, at may dumarating pang mga tao o kalaban habang naglalaro. May isang bagong bagay sa mapa ang bawat isa, at pinagsasama ang lahat sa huli ng chapter. Nakasulat sa bawat story screen ang Bible passage na pinagkunan nito (📖), para mabasa ninyo ito nang sama-sama pagkatapos.</p>
<h2>Chapter 1: Pagtawid sa Red Sea</h2>
<p><b>Layunin:</b> dalhin ang <b>lahat</b>, pati ang mga tupa, sa berdeng arrows sa kanan. Walang labanan sa chapter na ito. Kapag tumigil ang isang Ehipsiyo sa tabi ng isa sa iyong mga tao, nahuli siya at uulitin mo ang part.</p>
<div style="overflow-x:auto"><table><thead><tr><th>Unit</th><th>Galaw bawat turn</th><th>Espesyal</th></tr></thead><tbody>
<tr><td>Moses</td><td>3</td><td><b>Buhat:</b> pagkatapos gumalaw, kaya niyang ilipat ang katabing kasama sa kabilang side niya</td></tr>
<tr><td>Joshua</td><td>3</td><td>Hindi nahuhuli, at hindi siya nalulusutan ng kalaban</td></tr>
<tr><td>Israelita</td><td>3</td><td></td></tr>
<tr><td>Tupa</td><td>2</td><td>Mabagal, kaya ipabuhat kay Moses</td></tr>
<tr><td>Kawal ng Egypt</td><td>3</td><td></td></tr>
<tr><td>Chariot</td><td>4</td><td>Napakabagal sa buhangin; hindi makadaan sa mabatong lupa</td></tr>
<tr><td>Pharaoh</td><td>5</td><td>Pinakamabilis sa lahat</td></tr>
</tbody></table></div>
<div style="overflow-x:auto"><table><thead><tr><th>Part</th><th>Bago sa mapa</th><th>Layunin</th></tr></thead><tbody>
<tr><td>1. Leaving Egypt</td><td><b>Marked doors.</b> Kapag umilaw ang pinto, tapusin ang galaw sa tabi nito para lumabas ang pamilya. Kailangan ding puntahan ni Moses ang libingan ni Joseph</td><td>Walang humahabol, pero kailangang mailabas ang lahat bago ang turn limit (22 sa Easy, 20 sa Hard). Sa turn 9 bubukas ang huling pinto. Kunin ang 4 na gifts para sa bonus star</td></tr>
<tr><td>2. Into the Wilderness</td><td><b>Panakip ang ulap.</b> Nasa ilalim ng ulap ang puting bahagi sa paligid ng haligi. Hindi makakapasok doon ang mga Ehipsiyo, at wala silang mahuhuli sa loob. Gumagalaw ito bawat turn, at ipinapakita ng tuldok-tuldok na hugis kung saan ito susunod na pupunta</td><td>Humahabol na ang chariots sa simula pa lang, at hindi ninyo sila matatakbuhan. Tapusin ang bawat turn na nasa ilalim ng ulap ang lahat; puwedeng mahuli ang nasa labas. Naiiwan ang mga tupa sa buhangin, kaya ipabuhat sila kay Moses at ipaharang kay Joshua. Sa turn 12 bubukas ang labasan. Sa Hard, may isa pang tupa</td></tr>
<tr><td>3. By the Sea</td><td><b>Bababa ang ulap.</b> Sa turn 9, tatayo ang haligi sa tuldok-tuldok na linya at hindi na ito malalampasan ng mga Ehipsiyo. Talo kapag may naiwan pa sa panig ng mga Ehipsiyo. Pagkatapos, kailangang tumayo si Moses sa ★ na bato nang 3 turns habang umiihip ang hanging silangan</td><td>Kalat-kalat ang kampo, at kahit saan puwedeng pumunta ang mga Ehipsiyo hanggang turn 9. Idaan ang lahat sa mga puwang ng batuhan at lampas sa linya nang walang nahuhuli: pinakamabilis ang gitnang puwang, at malalim na buhangin ang dalawa pa. Saka hintaying mahati ang dagat, at tumawid</td></tr>
<tr><td>4. Through the Sea</td><td><b>Mabatong lupa.</b> Hindi ito madadaanan ng chariots. Kasama rin ang mga pamilyang dumarating nang grupo-grupo, ang Cloud button at isang ★ na bato</td><td>Papasok ang mga pamilya sa turns 2, 4 at 6. Pagkatapos, susugod ang mga Ehipsiyo, at mas mabilis sila sa inyo. Dalhin ang lahat sa kabilang pampang, na ligtas. Pagsapit ng umaga sa turn 12 at nakatawid na ang lahat ng iba, dalhin si Moses sa ★ na bato</td></tr>
</tbody></table></div>
<ul>
<li>2 ang bawas sa galaw ng buhangin (3 para sa chariots). Hindi madadaanan ang bato, puno at bahay.</li>
<li>Ilang turn munang naghihintay ang mga Ehipsiyo bago humabol. Nasa chip sa itaas kung anong turn.</li>
<li><b>Cloud</b> button: hindi makagagalaw ang mga Ehipsiyo sa susunod nilang turn. Part 3: 1 beses sa Easy, wala sa Hard. Part 4: 2 beses sa Easy, 1 sa Hard.</li>
</ul>
<h2>Chapter 2: Ang Labanan sa Amalek</h2>
<p>Ngayon, lalaban na ang iyong mga tao. May <b>HP</b> (buhay), <b>Attack</b>, <b>Defense</b> at <b>Move</b> ang bawat mandirigma. Ang damage ay Attack bawas Defense (hindi bababa sa 1). Gumaganti ang tinamaan kung naaabot niya ang umatake.</p>
<h3>Sword, axe at bow</h3>
<div style="overflow-x:auto"><table><thead><tr><th>Mandirigma</th><th>Malakas laban sa</th><th>Mahina laban sa</th><th>Tandaan</th></tr></thead><tbody>
<tr><td>Swordsman</td><td>Axeman</td><td>Archer</td><td>Mataas ang defense</td></tr>
<tr><td>Axeman</td><td>Archer</td><td>Swordsman</td><td>Pinakamalakas tumama, mababa ang defense</td></tr>
<tr><td>Archer</td><td>Swordsman</td><td>Axeman</td><td>Pumapana mula 2 tiles ang layo at hindi magantihan ng malapit na kalaban; hindi niya maatake ang katabi niya</td></tr>
</tbody></table></div>
<p>Kapag malakas ka laban sa kalaban, may dagdag na 3 damage; kapag mahina, bawas na 2. Bago umatake, ipinapakita ng pulang numero sa bawat kalaban ang damage na magagawa mo ("KO" kung babagsak siya).</p>
<h3>Ang mga bayani</h3>
<div style="overflow-x:auto"><table><thead><tr><th>Bayani</th><th>HP</th><th>Attack</th><th>Defense</th><th>Move</th><th>Ability</th></tr></thead><tbody>
<tr><td>Joshua (sword)</td><td>26</td><td>9</td><td>4</td><td>4</td><td><b>Double Strike:</b> dalawang beses umaatake sa isang turn</td></tr>
<tr><td>Caleb (axe)</td><td>28</td><td>8</td><td>5</td><td>3</td><td><b>Courage:</b> +2 Attack at +2 Defense ang mga katabi niya</td></tr>
</tbody></table></div>
<p>Dapat mabuhay sina Joshua at Caleb sa bawat battle. Kapag may bumagsak sa kanila, talo ang battle.</p>
<h3>Ang apat na battle</h3>
<div style="overflow-x:auto"><table><thead><tr><th>Battle</th><th>Bago sa mapa</th><th>Layunin</th></tr></thead><tbody>
<tr><td>1. Ambush at Rephidim</td><td><b>Ang bukal.</b> Gumagaling nang 3 HP bawat turn ang mandirigmang katabi ng batong may tubig</td><td>Harangin ang raiders habang papunta ang mga pamilya sa berdeng labasan. Tatlong grupo silang darating. <b>Bawat pamilyang maililigtas ay magiging mandirigma</b> sa susunod na tatlong battle (hindi bababa sa 3, hanggang 6). Sa Hard, hindi bababa sa 3 sa 6 na pamilya ang dapat makarating</td></tr>
<tr><td>2. The Valley of Rephidim</td><td><b>Hills.</b> +2 Defense, pero 2 ang bawas sa galaw para umakyat</td><td>Talunin ang lahat ng Amalekita. May darating pa hanggang turn 12</td></tr>
<tr><td>3. The Narrow Pass</td><td><b>Guard posts.</b> Hindi umaalis sa puwang ng pader na bato ang mga bantay na may dilaw na marka hangga't hindi ka nila abot</td><td>Lumusot at talunin ang lahat. Sa turn 12, susugod ang lahat ng bantay</td></tr>
<tr><td>4. The Hands of Moses</td><td><b>Ang burol ni Moses at ang bato.</b> Kasama rin ang bukal, hills at guard posts</td><td>Sa turn 3, bibigat ang mga kamay ni Moses: −2 Attack at −2 Defense. Papuntahin si Aaron o si Hur sa ★ na bato at pabalikin sa tabi ni Moses, at gagaling ang bawat mandirigma at magkakaroon ng +2 at +2. Saka kumapit hanggang paglubog ng araw, sa pagtatapos ng turn 12. Dapat ding mabuhay sina Aaron at Hur</td></tr>
</tbody></table></div>
<h2>Chapters 3 at 4: kasama na si Eleazar</h2>
<p>Makalipas ang apatnapung taon, dalawang hari ang hinarap ng Israel. Mas malakas na ang iyong mga mandirigma, at ganoon din ang mga kalaban.</p>
<ul>
<li>Sumasama si <b>Eleazar na pari</b> simula Chapter 3, Battle 3. Gumagaling nang 3 HP bawat turn ang mga mandirigmang katabi niya. Sa kanyang <b>Trumpet</b> 🎺, may balik na 8 HP at +2 Attack sa isang turn ang bawat mandirigma (3 beses sa Easy, 2 sa Hard). Dapat siyang mabuhay.</li>
</ul>
<h2>Chapter 3: Si Sihon at ang mga Amoreo</h2>
<div style="overflow-x:auto"><table><thead><tr><th>Battle</th><th>Bago sa mapa</th><th>Layunin</th></tr></thead><tbody>
<tr><td>1. Words of Peace</td><td><b>Fords.</b> Sa ford lang puwedeng tumawid ng ilog. 2 ang bawas sa galaw, at −2 Defense ang sinumang nakatayo roon</td><td>Iuwi ang messengers. Tatlong grupo silang darating, kaya panatilihing bukas ang dalawang ford. Bawat maililigtas ay may dalang mandirigma (hindi bababa sa 4, hanggang 6). Sa Hard, hindi bababa sa 3 sa 6 na messengers ang dapat makarating</td></tr>
<tr><td>2. Defend the Camp</td><td><b>Barricades.</b> Kailangan itong sirain o ikutan ng kalaban</td><td>Panatilihing ligtas ang mga pamilya hanggang matapos ang turn 12. Diretso sa mga tolda ang takbo ng raiders, at may galing pa sa gilid, kaya huwag sumugod palabas: sa mga puwang lumaban</td></tr>
<tr><td>3. The Battle of Jahaz</td><td><b>War tents.</b> May lumalabas na bagong kalaban kada ilang turn hangga't hindi nasisira ang tent</td><td>Gibain ang tents, tapos talunin si King Sihon na darating sa turn 12. Espada ang gamit niya, kaya archers ang ipadala</td></tr>
<tr><td>4. The Gates of Heshbon</td><td><b>Walls at gates.</b> Kayang pumana ng archers sa ibabaw ng pader. Kasama rin ang fords, barricades at war tents</td><td>Dalhin si <b>Caleb</b> sa ★ na plaza ng lungsod: tawid sa sapa, lusot sa outer gate, sa barricade sa kalye at sa inner gate</td></tr>
</tbody></table></div>
<h2>Chapter 4: Si Og, ang higanteng hari ng Bashan</h2>
<div style="overflow-x:auto"><table><thead><tr><th>Battle</th><th>Bago sa mapa</th><th>Layunin</th></tr></thead><tbody>
<tr><td>1. The Road to Bashan</td><td><b>Gabi at beacons.</b> 3 tiles lang sa paligid ng iyong mga tao ang kita mo, at hindi mo maaatake ang hindi mo nakikita. Tapusin ang galaw sa tabi ng beacon para sindihan ito</td><td>Talunin ang lahat ng kawal. May sorpresa sa turn 9</td></tr>
<tr><td>2. The Captains of Bashan</td><td><b>Oak woods.</b> Hindi tinatamaan ng pana ang nasa loob ng woods. 2 ang bawas sa galaw</td><td>Talunin ang tatlong captain. Darating ang ikatlo sa turn 12</td></tr>
<tr><td>3. Fear Him Not</td><td><b>Banner posts.</b> Takot ang hukbo sa simula (−2 Attack, −2 Defense). Bawat banner na itataas ni Joshua o ni Caleb ay nagpapagaling sa mga mandirigma at nagbibigay ng +1 at +1</td><td>Itaas ang 3 banners, tapos talunin ang lahat ng kawal</td></tr>
<tr><td>4. Og, the Giant King</td><td><b>Boulders.</b> Ipinapakita ng ✖ kung saan babagsak ang bato pagkatapos ng turn mo. Kasama rin ang gabi, beacons, woods at banners</td><td>Talunin si Og, na lalabas sa turn 10. Tinatamaan ng Giant Swing niya ang lahat ng katabi ng inaatake niya, at dahil sa iron armor niya, 40 HP lang ang nababawas sa kanya bawat turn</td></tr>
</tbody></table></div>
<p>Dapat mabuhay sa bawat battle sina Joshua, Caleb at Eleazar.</p>
<h2>Tips para sa mas mataas na score</h2>
<ul>
<li>Para sa Hard ang hero stats sa itaas; sa Easy, dagdag na 6 HP sina Joshua at Caleb. Sa Chapter 2, Battle 1, ang ikalawa at ikatlong star ay galing sa pagligtas ng hindi bababa sa 4 na pamilya, tapos lahat ng 6.</li>
<li>Buksan ang ⚠ <b>Danger</b> bago gumalaw. Ligtas ang iyong mga tao kapag natapos ang turn sa labas ng pulang tiles.</li>
<li>Hayaang lumapit ang kalaban. Mas malakas ang mandirigmang naghihintay sa burol at gumaganti kaysa sa sumusugod.</li>
<li>Tapusin ang isang kalaban sa halip na tamaan nang kaunti ang marami. Hindi na makagaganti ang natalong kalaban.</li>
<li>Ilagay si Caleb sa gitna ng linya, para mas maraming kasama ang makakuha ng Courage bonus.</li>
<li>Sa Chapter 2, Battle 4, papuntahin na si Hur sa ★ na bato sa turns 1 at 2, bago bumigat ang mga kamay ni Moses. Manatili malapit sa burol at sa bukal hangga't hindi naibabalik ang bato.</li>
<li>Itabi ang Trumpet para sa turn na karamihan sa mga mandirigma mo ay sugatan at sapat ang lapit para umatake.</li>
<li>Sa mahahabang battle, huwag magmadali. May darating pang kalaban, kaya huwag maghiwa-hiwalay, ipahinga ang sugatan sa tabi ni Eleazar, at unahin ang bagong feature ng mapa (tents, beacons, banners).</li>
</ul>
<h2>Para sa VBS at Sunday School</h2>
<p>Nagsisimula ang bawat bahagi sa kuwento mula sa Biblia, at nagtatapos ang Chapter 2 sa pagtatayo ni Moses ng altar na <b>Yahweh Nissi</b>, "Ang PANGINOON ang aking Bandila" (Exodus 17:15). Pagkatapos maglaro, itanong: "Sino ba talaga ang nagpanalo sa labanan: ang espada ni Joshua, o ang PANGINOON?" Pagkatapos ng Chapter 4, basahin ang Deuteronomy 3:22 at itanong: "Ano ang higante mo ngayong linggo, at ano ang ipinangako ng Diyos sa iyo?" English ang laro; naka-save ang progress sa device, kaya walang kailangang account.</p>
<div class="verse">“The LORD shall fight for you, and ye shall hold your peace.” (Exodus 14:14)</div>
''')
G['paano-gamitin-ang-shepherd-squad-training-camp'] = ('''
<p>Shepherd Squad: Training Camp is a set of eight Bible activities. Every activity uses the lesson of one mission day (Moses, Joshua, David or Jesus) and has a level for each age group. There is nothing to install and no account to make.</p>
<h2>Three choices, then play</h2>
<ol>
<li><b>Who is playing?</b> Primary (4–6), Middlers (7–9), Juniors (10–12) or Teens (13–16).</li>
<li><b>Choose a mission day.</b> Day 1 Moses: The Rescue. Day 2 Joshua: The Strategy. Day 3 David: The Heart. Day 4 Jesus: The Glory. The screen shows the day's Big Idea, lesson and memory verse for that age group.</li>
<li><b>Pick an activity.</b> Each card says which ages it suits best. You can still change the level and the day inside any activity.</li>
</ol>
<h2>The eight activities</h2>
<table><tbody>
<tr><th>Activity</th><th>What the child does</th><th>How the levels differ</th></tr>
<tr><td>📜 <b>Verse Builder</b></td><td>Puts the memory verse back in order, then says it out loud</td><td>Primary: big phrase pieces, read aloud. Teens: every word, with decoy words</td></tr>
<tr><td>❓ <b>Squad Quiz</b></td><td>Answers five questions about the day's Bible story</td><td>Each age group has its own questions from the Field Manual</td></tr>
<tr><td>🌀 <b>Wilderness Maze</b></td><td>Leads the sheep to the finish, one step for each tap of an arrow</td><td>Small maze for Primary, a huge dark maze with a lantern for Teens</td></tr>
<tr><td>🖍️ <b>Coloring Pages</b></td><td>Taps to color a picture from the story; it can be saved or printed</td><td>Big simple shapes for the youngest, fine details for older children</td></tr>
<tr><td>🃏 <b>Memory Match</b></td><td>Finds the matching pairs</td><td>Picture pairs for younger children, word and meaning pairs for older ones</td></tr>
<tr><td>🔍 <b>Spot the Difference</b></td><td>Finds what changed between two pictures</td><td>3 easy differences up to 9 tricky ones</td></tr>
<tr><td>🔤 <b>Word Search</b></td><td>Finds the day's vocabulary words in the grid</td><td>Left to right only for Primary, every direction for Teens</td></tr>
<tr><td>✏️ <b>Crossword</b></td><td>Solves the crossword with the day's vocabulary</td><td>Picture clues and first letters for Primary, harder clues for Teens</td></tr>
</tbody></table>
<h2>Stars</h2>
<p>Every activity gives up to three stars for each day and level. The stars stay on the device, and they are added to the stars from <a href="/shepherd-squad/">Road to Zion</a> and <a href="/tactics/">Tactics</a> in the ⭐ at the top of the screen.</p>
<h2>Tips for teachers</h2>
<ul>
<li><b>After the story:</b> open the Squad Quiz on the TV and let the class answer together, then let children try the Verse Builder one at a time.</li>
<li><b>No gadgets for everyone?</b> Print the crossword, word search and coloring pages. Open the activity, choose the level, then use the Print button. Each one fits a sheet of A4 paper and has a line for the child's name.</li>
<li><b>Mixed ages:</b> give each group its own level. The words and questions follow the Field Manual for that age.</li>
<li><b>Sound:</b> Primary questions and verses can be read aloud. The 🔊 at the top turns sound on or off for all three Shepherd Squad games.</li>
</ul>
<div class="box"><b>For parents:</b> ten minutes is enough. Do the Verse Builder and one puzzle, then ask your child to say the memory verse without looking.</div>
<p><a class="btn" href="/training-camp/play/">▶ Open Training Camp</a></p>
''', '''
<p>Ang Shepherd Squad: Training Camp ay walong Bible activities. Gamit ng bawat activity ang lesson ng isang mission day (Moses, Joshua, David o Jesus), at may level ito para sa bawat age group. Walang i-install at walang account na gagawin.</p>
<h2>Tatlong pili, tapos laro na</h2>
<ol>
<li><b>Sino ang maglalaro?</b> Primary (4–6), Middlers (7–9), Juniors (10–12) o Teens (13–16).</li>
<li><b>Pumili ng mission day.</b> Day 1 Moses: The Rescue. Day 2 Joshua: The Strategy. Day 3 David: The Heart. Day 4 Jesus: The Glory. Makikita sa screen ang Big Idea, lesson at memory verse ng araw para sa age group na iyon.</li>
<li><b>Pumili ng activity.</b> Nakasulat sa bawat card kung anong edad ang pinakabagay. Puwede pa ring palitan ang level at ang araw sa loob ng kahit anong activity.</li>
</ol>
<h2>Ang walong activities</h2>
<table><tbody>
<tr><th>Activity</th><th>Ano ang gagawin ng bata</th><th>Pagkakaiba ng levels</th></tr>
<tr><td>📜 <b>Verse Builder</b></td><td>Aayusin ang memory verse sa tamang order, tapos sasabihin nang malakas</td><td>Primary: malalaking piraso, may read aloud. Teens: bawat word, may decoy words pa</td></tr>
<tr><td>❓ <b>Squad Quiz</b></td><td>Sasagot ng limang tanong tungkol sa Bible story ng araw</td><td>May sariling tanong mula sa Field Manual ang bawat age group</td></tr>
<tr><td>🌀 <b>Wilderness Maze</b></td><td>Gagabayan ang tupa hanggang finish, isang hakbang bawat tap ng arrow</td><td>Maliit na maze para sa Primary, napakalaking madilim na maze na may lantern para sa Teens</td></tr>
<tr><td>🖍️ <b>Coloring Pages</b></td><td>Ita-tap para kulayan ang larawan mula sa kuwento; puwedeng i-save o i-print</td><td>Malalaki at simpleng hugis para sa pinakabata, pinong detalye para sa mas matanda</td></tr>
<tr><td>🃏 <b>Memory Match</b></td><td>Hahanapin ang magkaparehas</td><td>Picture pairs para sa mas bata, word at kahulugan para sa mas matanda</td></tr>
<tr><td>🔍 <b>Spot the Difference</b></td><td>Hahanapin ang nagbago sa dalawang larawan</td><td>Mula 3 madaling pagkakaiba hanggang 9 na mahirap</td></tr>
<tr><td>🔤 <b>Word Search</b></td><td>Hahanapin sa grid ang vocabulary words ng araw</td><td>Kaliwa pakanan lang para sa Primary, lahat ng direksyon para sa Teens</td></tr>
<tr><td>✏️ <b>Crossword</b></td><td>Sasagutan ang crossword gamit ang vocabulary ng araw</td><td>Picture clues at unang letra para sa Primary, mas mahirap na clues para sa Teens</td></tr>
</tbody></table>
<h2>Stars</h2>
<p>Hanggang tatlong stars ang bawat activity para sa bawat araw at level. Naka-save ang stars sa device, at isinasama ito sa stars mula sa <a href="/shepherd-squad/">Road to Zion</a> at <a href="/tactics/">Tactics</a> sa ⭐ sa taas ng screen.</p>
<h2>Tips para sa teachers</h2>
<ul>
<li><b>Pagkatapos ng kuwento:</b> buksan ang Squad Quiz sa TV at sabay-sabay na sumagot ang klase, tapos isa-isang subukan ng mga bata ang Verse Builder.</li>
<li><b>Kulang ang gadgets?</b> I-print ang crossword, word search at coloring pages. Buksan ang activity, piliin ang level, tapos pindutin ang Print. Kasya ang bawat isa sa isang A4 at may linya para sa pangalan ng bata.</li>
<li><b>Halo-halo ang edad:</b> bigyan ang bawat grupo ng sarili nitong level. Sumusunod ang words at tanong sa Field Manual para sa edad na iyon.</li>
<li><b>Sound:</b> may read aloud ang tanong at verses ng Primary. Ang 🔊 sa taas ang nag-o-on o nag-o-off ng sound para sa tatlong Shepherd Squad games.</li>
</ul>
<div class="box"><b>Para sa magulang:</b> sapat na ang sampung minuto. Gawin ang Verse Builder at isang puzzle, tapos ipasabi sa anak ang memory verse nang hindi tumitingin.</div>
<p><a class="btn" href="/training-camp/play/">▶ Buksan ang Training Camp</a></p>
''')
G['shepherd-squad-isang-kuwento-tatlong-laro'] = ('''
<p>Shepherd Squad has three games that tell one story: the journey of God's people from Egypt to Spiritual Zion, led by four shepherds. Each game lets children meet the same story in a different way.</p>
<h2>The three games</h2>
<table><tbody>
<tr><th>Game</th><th>Kind of game</th><th>What it is for</th><th>Best for</th></tr>
<tr><td>🏃 <a href="/shepherd-squad/"><b>Road to Zion</b></a></td><td>Running game</td><td>Run the whole journey in four rounds, one for each mission day. Shared leaderboard.</td><td>Ages 4 and up</td></tr>
<tr><td>⛺ <a href="/training-camp/"><b>Training Camp</b></a></td><td>Puzzles and activities</td><td>Learn each day's lesson, vocabulary and memory verse with eight activities. Worksheets can be printed.</td><td>Ages 4–16, with a level for each age group</td></tr>
<tr><td>🛡️ <a href="/tactics/"><b>Tactics</b></a></td><td>Strategy game</td><td>Lead Israel through 16 battles between the Red Sea and the Promised Land. The story is in English.</td><td>Ages 8 and up (needs reading)</td></tr>
</tbody></table>
<h2>What is the same in all three</h2>
<ul>
<li><b>The four mission days:</b> Day 1 Moses: The Rescue. Day 2 Joshua: The Strategy. Day 3 David: The Heart. Day 4 Jesus: The Glory.</li>
<li><b>The theme verse:</b> “My sheep hear My voice, and I know them, and they follow Me.” (John 10:27, NKJV)</li>
<li><b>The level names:</b> Little Lambs (easy), Sheep (normal) and Shepherds (hard). Training Camp uses the four age groups.</li>
<li><b>Stars:</b> every level gives up to three stars, and the ⭐ at the top of the screen adds up the stars from the three games on that device.</li>
<li><b>One sound switch and one language switch</b> (TL | EN) for all three.</li>
</ul>
<h2>Which level for which age?</h2>
<table><tbody>
<tr><th>Level</th><th>Road to Zion</th><th>Tactics</th></tr>
<tr><td>🐑 <b>Little Lambs</b> (easy)</td><td>Ages 4–9: 5 hearts, slower</td><td>Ages 8–12: more time, weaker enemies</td></tr>
<tr><td>🐏 <b>Sheep</b> (normal)</td><td>Ages 10–12: 3 hearts</td><td>—</td></tr>
<tr><td>🧑‍🌾 <b>Shepherds</b> (hard)</td><td>Ages 13 and up: fast, tricky planks</td><td>Ages 13 and up: less time, more surprises</td></tr>
</tbody></table>
<p>These ages are a guide. A child who finds a level too easy can move up at any time.</p>
<h2>A simple four-day plan</h2>
<ol>
<li><b>Tell the Bible story</b> of the day from your lesson.</li>
<li><b>Training Camp:</b> do the Squad Quiz together, then the Verse Builder for the memory verse.</li>
<li><b>Road to Zion:</b> let children take turns at the round of the day, and save scores to the leaderboard for a small prize.</li>
<li><b>For older children and teens:</b> give Tactics as a take-home challenge. Chapter 1 goes with Day 1 (the Red Sea). Chapters 2 to 4 follow Moses and Joshua through the wilderness, which leads into Day 2.</li>
</ol>
<div class="box"><b>Where Tactics fits in the story:</b> its battles happen between Day 1 and Day 2. It begins with the Exodus, and its epilogue goes on to Joshua, to David the shepherd king, and to Jesus the Good Shepherd.</div>
<p><a class="btn" href="/shepherd-squad/play/">▶ Road to Zion</a><a class="btn alt" href="/training-camp/play/">Training Camp</a><a class="btn alt" href="/tactics/play/">Tactics</a></p>
''', '''
<p>May tatlong laro ang Shepherd Squad na iisa ang kuwento: ang journey ng bayan ng Diyos mula Egypt hanggang Spiritual Zion, sa pangunguna ng apat na shepherd. Sa bawat laro, iba ang paraan ng pagkilala ng mga bata sa parehong kuwento.</p>
<h2>Ang tatlong laro</h2>
<table><tbody>
<tr><th>Laro</th><th>Uri ng laro</th><th>Para saan</th><th>Bagay sa</th></tr>
<tr><td>🏃 <a href="/shepherd-squad/"><b>Road to Zion</b></a></td><td>Running game</td><td>Takbuhin ang buong journey sa apat na round, isa bawat mission day. May shared leaderboard.</td><td>Edad 4 pataas</td></tr>
<tr><td>⛺ <a href="/training-camp/"><b>Training Camp</b></a></td><td>Puzzles at activities</td><td>Pag-aralan ang lesson, vocabulary at memory verse ng bawat araw sa walong activities. Puwedeng i-print ang worksheets.</td><td>Edad 4–16, may level bawat age group</td></tr>
<tr><td>🛡️ <a href="/tactics/"><b>Tactics</b></a></td><td>Strategy game</td><td>Pangunahan ang Israel sa 16 na laban mula Red Sea hanggang sa Promised Land. English ang kuwento.</td><td>Edad 8 pataas (kailangang marunong bumasa)</td></tr>
</tbody></table>
<h2>Ano ang pareho sa tatlo</h2>
<ul>
<li><b>Ang apat na mission day:</b> Day 1 Moses: The Rescue. Day 2 Joshua: The Strategy. Day 3 David: The Heart. Day 4 Jesus: The Glory.</li>
<li><b>Ang theme verse:</b> “My sheep hear My voice, and I know them, and they follow Me.” (John 10:27, NKJV)</li>
<li><b>Ang pangalan ng levels:</b> Little Lambs (madali), Sheep (katamtaman) at Shepherds (mahirap). Sa Training Camp, ang apat na age group ang levels.</li>
<li><b>Stars:</b> hanggang tatlong stars bawat level, at pinagsasama ng ⭐ sa taas ng screen ang stars mula sa tatlong laro sa device na iyon.</li>
<li><b>Iisang sound switch at iisang language switch</b> (TL | EN) para sa tatlo.</li>
</ul>
<h2>Anong level para sa anong edad?</h2>
<table><tbody>
<tr><th>Level</th><th>Road to Zion</th><th>Tactics</th></tr>
<tr><td>🐑 <b>Little Lambs</b> (madali)</td><td>Edad 4–9: 5 hearts, mas mabagal</td><td>Edad 8–12: mas maraming oras, mas mahinang kalaban</td></tr>
<tr><td>🐏 <b>Sheep</b> (katamtaman)</td><td>Edad 10–12: 3 hearts</td><td>—</td></tr>
<tr><td>🧑‍🌾 <b>Shepherds</b> (mahirap)</td><td>Edad 13 pataas: mabilis, tricky planks</td><td>Edad 13 pataas: mas kaunting oras, mas maraming sorpresa</td></tr>
</tbody></table>
<p>Gabay lang ang mga edad na ito. Puwedeng umakyat ng level anumang oras ang batang nadadalian.</p>
<h2>Simpleng four-day plan</h2>
<ol>
<li><b>Ikuwento ang Bible story</b> ng araw mula sa lesson ninyo.</li>
<li><b>Training Camp:</b> sabay-sabay na sagutan ang Squad Quiz, tapos Verse Builder para sa memory verse.</li>
<li><b>Road to Zion:</b> magpalitan ang mga bata sa round ng araw, at i-save ang scores sa leaderboard para sa maliit na prize.</li>
<li><b>Para sa mas matatandang bata at teens:</b> ibigay ang Tactics bilang take-home challenge. Kasabay ng Day 1 ang Chapter 1 (ang Red Sea). Sinusundan ng Chapters 2 hanggang 4 sina Moses at Joshua sa wilderness, na papunta na sa Day 2.</li>
</ol>
<div class="box"><b>Saan pumapasok ang Tactics sa kuwento:</b> nangyayari ang mga laban nito sa pagitan ng Day 1 at Day 2. Nagsisimula ito sa Exodus, at umaabot ang epilogue nito kay Joshua, kay David na shepherd king, at kay Jesus na Good Shepherd.</div>
<p><a class="btn" href="/shepherd-squad/play/">▶ Road to Zion</a><a class="btn alt" href="/training-camp/play/">Training Camp</a><a class="btn alt" href="/tactics/play/">Tactics</a></p>
''')
G['bible-game-sa-vbs-at-sunday-school'] = ('''
<p>Children love to play. When a game has a story and a verse from the Bible, it becomes a way for them to remember the lesson even after class. Here is how you can use Shepherd Squad in VBS or Sunday School.</p>
<h2>1. Match the round to the lesson</h2>
<table><thead><tr><th>Lesson</th><th>Round</th><th>Lesson point</th></tr></thead><tbody>
<tr><td>Day 1</td><td>Moses: The Rescue</td><td>God calls us and equips us. He rescues us and guides us.</td></tr>
<tr><td>Day 2</td><td>Joshua: The Strategy</td><td>God leads us to victory through courage and obedience.</td></tr>
<tr><td>Day 3</td><td>David: The Heart</td><td>God looks at the heart. He invites us into His presence through praise and worship.</td></tr>
<tr><td>Day 4</td><td>Jesus: The Glory</td><td>Jesus is the Good Shepherd who leads us to our Highest Home.</td></tr>
</tbody></table>
<p>After the lesson, let the children play that round. Each round ends with the lesson and the memory verse, so it's a good moment to talk about it again as a class.</p>
<h2>2. Show it on a TV or projector</h2>
<p>Open the <a href="/shepherd-squad/play/">game</a> on a laptop connected to the TV, then press F for full screen. Children can take turns, one round each, while the others cheer. No account is needed.</p>
<h2>3. Use the leaderboard for prizes</h2>
<ul>
<li><b>Daily prize:</b> check the <b>Today</b> tab at the end of the day.</li>
<li><b>Weekly prize:</b> check the <b>This Week</b> tab every Sunday (the week starts on Monday).</li>
<li><b>Monthly prize:</b> check the <b>This Month</b> tab at the end of the month.</li>
<li>Each round has its own tab, so you can also give a prize for “Best in Day 3: David”.</li>
</ul>
<p>Each player appears only once on the leaderboard (with their best score), so one child can't fill the whole list. Have them choose the right group (Primary, Middlers, Juniors, Teens) so it's easy to see the winner for each age.</p>
<div class="box"><b>Tip for fairness:</b> give a prize per age group, or for the top score on the Little Lambs level, so younger children have a chance too.</div>
<h2>4. A word about names</h2>
<p>Teach the children to type only a first name or nickname, and they may add an initial (e.g. “Joy C.”). If an unsuitable name appears on the leaderboard, the Dunong admin can remove it.</p>
<h2>5. Talk about it afterward</h2>
<ul>
<li>“What did Moses do when the chariots chased them?”</li>
<li>“Why did they need to pick up 12 stones from the Jordan River?”</li>
<li>“Who is Jesus looking for in the Night Pasture? How does He look for you?”</li>
</ul>
<p><a class="btn" href="/shepherd-squad/">Open Shepherd Squad</a></p>
''', '''
<p>Mahilig maglaro ang mga bata. Kapag ang laro ay may kuwento at verse mula sa Biblia, nagiging paraan ito para maalala nila ang aral kahit tapos na ang klase. Ganito puwedeng gamitin ang Shepherd Squad sa VBS o Sunday School.</p>
<h2>1. Itugma ang round sa lesson</h2>
<table><thead><tr><th>Lesson</th><th>Round</th><th>Aral</th></tr></thead><tbody>
<tr><td>Day 1</td><td>Moses: The Rescue</td><td>Tinatawag at ini-equip tayo ng Diyos. Inililigtas Niya tayo at ginagabayan.</td></tr>
<tr><td>Day 2</td><td>Joshua: The Strategy</td><td>Dinadala tayo ng Diyos sa tagumpay sa pamamagitan ng tapang at pagsunod.</td></tr>
<tr><td>Day 3</td><td>David: The Heart</td><td>Tinitingnan ng Diyos ang puso. Iniimbitahan Niya tayo sa Kanyang presensya sa praise at worship.</td></tr>
<tr><td>Day 4</td><td>Jesus: The Glory</td><td>Si Jesus ang Good Shepherd na nagdadala sa atin sa ating Highest Home.</td></tr>
</tbody></table>
<p>Pagkatapos ng lesson, ipalaro ang round na iyon. Sa dulo ng bawat round, lumalabas ang aral at memory verse, kaya magandang pag-usapan ito ulit bilang klase.</p>
<h2>2. Ipakita sa TV o projector</h2>
<p>Buksan ang <a href="/shepherd-squad/play/">laro</a> sa laptop na nakakabit sa TV, tapos pindutin ang F para full screen. Puwedeng magpalitan ang mga bata, isang round bawat isa, habang nagchi-cheer ang iba. Hindi kailangan ng account.</p>
<h2>3. Gamitin ang leaderboard para sa prizes</h2>
<ul>
<li><b>Daily prize:</b> tingnan ang <b>Today</b> tab sa dulo ng araw.</li>
<li><b>Weekly prize:</b> tingnan ang <b>This Week</b> tab tuwing Linggo (nagsisimula ang week tuwing Lunes).</li>
<li><b>Monthly prize:</b> tingnan ang <b>This Month</b> tab sa katapusan ng buwan.</li>
<li>May hiwalay na tab bawat round, kaya puwede ring may prize para sa “Best in Day 3: David”.</li>
</ul>
<p>Isang linya lang bawat player sa leaderboard (ang pinakamataas niyang score), kaya hindi mapupuno ng iisang bata ang listahan. Piliin din ang tamang group (Primary, Middlers, Juniors, Teens) para madaling makita kung sino ang nanalo sa bawat edad.</p>
<div class="box"><b>Tip para patas:</b> magbigay ng prize bawat age group, o para sa pinakamataas sa Little Lambs level, para may pagkakataon din ang mas maliliit.</div>
<h2>4. Paalala sa pangalan</h2>
<p>Turuan ang mga bata na first name o nickname lang ang i-type, at puwedeng dagdagan ng initial (hal. “Joy C.”). Kung may hindi angkop na pangalan sa leaderboard, puwede itong alisin ng Dunong admin.</p>
<h2>5. Pag-usapan pagkatapos</h2>
<ul>
<li>“Ano ang ginawa ni Moses nang humabol ang chariots?”</li>
<li>“Bakit kailangang kunin ang 12 stones sa Jordan River?”</li>
<li>“Sino ang hinahanap ni Jesus sa Night Pasture? Paano ka Niya hinahanap?”</li>
</ul>
<p><a class="btn" href="/shepherd-squad/">Buksan ang Shepherd Squad</a></p>
''')
G['ligtas-na-online-games-para-sa-bata'] = ('''
<p>Online games can be a good companion for learning, as long as adults guide them. Here are some simple reminders for parents and teachers.</p>
<h2>Screen time</h2>
<ul>
<li>Set a limit, e.g. one round or 15 minutes, then a break.</li>
<li>Play together with your child now and then. It's more fun, and you see what they're playing.</li>
<li>Avoid playing right before bedtime.</li>
</ul>
<h2>Names and personal information</h2>
<ul>
<li>On the leaderboard, use only a first name or nickname. Never type a full name, address, school or phone number.</li>
<li>Dunong Laro has no sign-up, email or password. Game progress is saved only on the device.</li>
<li>Read our <a href="/privacy/">privacy notice</a> to see what the leaderboard keeps.</li>
</ul>
<h2>Choose the right game</h2>
<ul>
<li>Choose games without unsuitable ads and without chat with strangers.</li>
<li>Games with a clear lesson, like stories from the Bible, are better.</li>
<li>Check whether it needs payment or in-app purchases. Every game on Dunong Laro is free.</li>
</ul>
<h2>Make it a chance to talk</h2>
<p>After playing, ask your child: “What did you learn in that round?” The memory verse at the end of each round is a good start for a talk at home.</p>
<div class="verse">“My sheep hear My voice, and I know them, and they follow Me.” (John 10:27, NKJV)</div>
''', '''
<p>Puwedeng maging mabuting kasama sa pag-aaral ang online games, basta may gabay ang matatanda. Narito ang ilang simpleng paalala para sa magulang at teacher.</p>
<h2>Screen time</h2>
<ul>
<li>Magtakda ng oras, hal. isang round o 15 minuto, tapos pahinga.</li>
<li>Maglaro kasama ang bata paminsan-minsan. Mas masaya, at nakikita mo kung ano ang nilalaro niya.</li>
<li>Iwasan ang paglalaro bago matulog.</li>
</ul>
<h2>Pangalan at personal na impormasyon</h2>
<ul>
<li>Sa leaderboard, first name o nickname lang. Huwag ilagay ang buong pangalan, address, school o phone number.</li>
<li>Walang sign-up, email o password sa Dunong Laro. Ang progress ng laro ay naka-save lang sa device.</li>
<li>Basahin ang aming <a href="/privacy/">privacy notice</a> para malaman kung ano ang naka-save sa leaderboard.</li>
</ul>
<h2>Piliin ang tamang laro</h2>
<ul>
<li>Pumili ng laro na walang ads na hindi angkop sa bata at walang chat sa estranghero.</li>
<li>Mas mabuti ang laro na may malinaw na aral, gaya ng kuwento mula sa Biblia.</li>
<li>Tingnan kung kailangan ng bayad o in-app purchases. Libre ang lahat ng laro sa Dunong Laro.</li>
</ul>
<h2>Gawing pagkakataon para mag-usap</h2>
<p>Pagkatapos maglaro, tanungin ang bata: “Ano ang natutunan mo sa round na iyon?” Ang memory verse sa dulo ng bawat round ay magandang simula ng usapan sa bahay.</p>
<div class="verse">“My sheep hear My voice, and I know them, and they follow Me.” (John 10:27, NKJV)</div>
''')
G['paano-maglaro-ng-bible-family-feud'] = ('''
<p><b>Bible Bakbakan</b> is a free Family Feud-style game for church groups. Two teams try to guess the most popular answers to a question, like “Name a book of the Bible.” It works for youth fellowships, family days, VBS, Christmas parties and Bible studies, because kids, teens and adults can all play on the same team.</p>
<p><a class="btn" href="/bakbakan/play/">▶ Open Bible Bakbakan</a></p>
<h2>What you need</h2>
<ul>
<li>A laptop, tablet or phone with internet. A TV or projector is best so everyone can see the board.</li>
<li>Two teams of 3 to 6 players. Mix ages on each team.</li>
<li>A <b>host</b> who runs the board, and if you like, a helper who watches who answers first.</li>
<li>Optional: a table and a bell or a “buzzer” for the face-off. The game also has a keyboard buzzer (Z for Team 1, M for Team 2).</li>
</ul>
<h2>Step 1: Prepare the questions</h2>
<p>Open Bible Bakbakan and choose one of three ways:</p>
<ol>
<li><b>Ready-made questions.</b> Over 90 questions: Bible basics, Old Testament stories, Jesus and the New Testament, youth, kids, Pinoy family, church life, Christmas and Easter. Choose English or Tagalog for the questions, and who is playing (<b>Kids</b>, <b>Youth</b> or <b>Adults</b>) so the game only picks questions that fit them. Each question is tagged, for example “All ages” or “Kids”. Their points are sample answers, good for a quick game. New questions are added on the 1st of every month, tagged “New”.</li>
<li><b>Survey your church.</b> This is the most fun, because the answers come from your own people. Make a survey, show the QR code after the service or send the link to your group chat, and let people answer on their phones. After 20 or more answers, add the top 8 to your game.</li>
<li><b>Type your own.</b> Write a question with answers and points.</li>
<li><b>Use the library or question ideas.</b> Add a set another church shared, or pick from over 80 question ideas by topic.</li>
</ol>
<p><b>Save your church's sets online.</b> Make a free church or personal account (only a name and a PIN, no email). Press <b>💾 Save as a set</b> and your questions are kept online, so any leader with your church code and PIN can open them next Sunday on another laptop. You can also share a set in the library for other churches.</p>
<p>Four to six rounds take about 30 to 45 minutes. Make the last rounds ×2 or ×3 so the game stays exciting until the end.</p>
<h2>Step 2: How a round is played</h2>
<ol>
<li><b>Face-off.</b> One player from each team comes to the front. The host reads the question. The first to buzz in answers. If their answer is on the board but not the top answer, the other player may try to beat it.</li>
<li><b>Play or pass.</b> The team that won the face-off chooses to play the question or pass it to the other team.</li>
<li><b>Guessing.</b> Players on the playing team answer one at a time. A correct answer is revealed (press its number) and its points go to the round bank. A wrong answer gets a <b>strike</b> (press X).</li>
<li><b>Three strikes.</b> After three strikes, the other team gets one chance to <b>steal</b>. They agree on one answer. If it is on the board, they win the whole bank; if not, the playing team keeps it.</li>
<li><b>Award the points.</b> Press A or B (or tap the team's score) to give the bank to the winning team. Press R to show the answers nobody guessed, then → for the next round.</li>
</ol>
<h2>Scoring</h2>
<p>When the answers come from a survey, each answer's points are the percent of people who gave it. If 40 people answered and 18 said “David,” then “David” is worth 45 points. In ×2 and ×3 rounds, every answer is worth double or triple. The team with the most points after the last round wins.</p>
<h2>Bonus round: Fast Money</h2>
<p>After the last round, press <b>⚡ Fast Money</b> on the winner screen (or set it up first from the game page). Two players from the winning team answer the same 5 quick questions. Press 🎲 to pick the questions at random (all 5, or one at a time), or choose them yourself. If you start without choosing, the game picks them at random.</p>
<ol>
<li><b>Player 2 steps out</b> of the room, or wears headphones, so they can't hear Player 1.</li>
<li><b>Player 1 has 20 seconds.</b> Press T to start the clock and read the questions quickly. For each answer, press the number of the matching answer on your sheet, or 0 if it doesn't match. Press Space to reveal the answers and points one by one.</li>
<li><b>Player 2 has 25 seconds.</b> Player 1's answers are covered. If Player 2 repeats one of Player 1's answers, press its number and the game buzzes; ask for another answer.</li>
<li><b>Reach 200 points together</b> and the team wins Fast Money. You can add the total to the team's score.</li>
</ol>
<h2>Tips for mixed ages</h2>
<ul>
<li>Let the youngest player on each team take the first face-off. Small children love buzzing in.</li>
<li>Accept answers that clearly mean the same thing (“Noah's ark” and “the ark”). The host decides.</li>
<li>Use the two-screen mode so the TV shows only the board while your laptop shows you the answers. If you have only one screen, print the host answer sheet.</li>
<li>Keep it friendly. Cheer for both teams, and end with a short prayer or a Bible verse.</li>
</ul>
<h2>Question ideas</h2>
<ul>
<li>Name something Noah needed for the ark.</li>
<li>Name someone in the Bible who prayed.</li>
<li>Name a song you sing in church.</li>
<li>Name something a Christian can do to help a neighbor.</li>
<li>Name a place where you can read your Bible.</li>
</ul>
<p>Good questions have many possible answers. Avoid questions with only one correct answer, which work better in a quiz bee.</p>
<div class="verse">“Behold, how good and how pleasant it is for brethren to dwell together in unity!” (Psalm 133:1)</div>
''', '''
<p>Ang <b>Bible Bakbakan</b> ay libreng Family Feud-style na laro para sa church groups. Huhulaan ng dalawang team ang pinakasikat na sagot sa isang tanong, gaya ng “Magbigay ng isang aklat ng Biblia.” Swak ito sa youth fellowship, family day, VBS, Christmas party at Bible study, kasi puwedeng magkakasama sa isang team ang kids, teens at adults.</p>
<p><a class="btn" href="/bakbakan/play/">▶ Buksan ang Bible Bakbakan</a></p>
<h2>Ano ang kailangan</h2>
<ul>
<li>Laptop, tablet o phone na may internet. Mas maganda kung may TV o projector para kita ng lahat ang board.</li>
<li>Dalawang team na may 3 hanggang 6 na players. Paghaluin ang edad sa bawat team.</li>
<li>Isang <b>host</b> na hahawak sa board, at kung gusto ninyo, isang helper na titingin kung sino ang unang sumagot.</li>
<li>Optional: mesa at bell o “buzzer” para sa face-off. May keyboard buzzer din ang laro (Z para sa Team 1, M para sa Team 2).</li>
</ul>
<h2>Step 1: Ihanda ang mga tanong</h2>
<p>Buksan ang Bible Bakbakan at pumili sa tatlong paraan:</p>
<ol>
<li><b>Ready-made questions.</b> Mahigit 90 tanong: Bible basics, kuwento sa Lumang Tipan, si Jesus at ang Bagong Tipan, kabataan, mga bata, pamilyang Pinoy, buhay simbahan, Pasko at Easter. Piliin kung English o Tagalog ang mga tanong, at kung sino ang maglalaro (<b>Kids</b>, <b>Youth</b> o <b>Adults</b>) para ang mga bagay na tanong lang ang piliin ng laro. May tag ang bawat tanong, gaya ng “Lahat ng edad” o “Kids”. Sample na sagot ang points nila, maganda para sa mabilisang laro. May bagong tanong tuwing ika-1 ng buwan, may tag na “Bago”.</li>
<li><b>I-survey ang church.</b> Ito ang pinakamasaya, kasi galing sa sarili ninyong members ang mga sagot. Gumawa ng survey, ipakita ang QR code pagkatapos ng service o ipadala ang link sa group chat, at hayaang sumagot ang mga tao sa phone nila. Kapag may 20 o higit pang sagot, idagdag ang top 8 sa laro.</li>
<li><b>Mag-type ng sarili.</b> Isulat ang tanong, mga sagot at points.</li>
<li><b>Gamitin ang library o question ideas.</b> Magdagdag ng set na ibinahagi ng ibang church, o pumili sa mahigit 80 question ideas ayon sa topic.</li>
</ol>
<p><b>I-save online ang sets ng church ninyo.</b> Gumawa ng libreng church o personal na account (pangalan at PIN lang, walang email). Pindutin ang <b>💾 I-save bilang set</b> at mase-save online ang questions ninyo, kaya mabubuksan ito ng kahit sinong leader na may church code at PIN sa susunod na Linggo, kahit sa ibang laptop. Puwede rin ninyong ibahagi ang set sa library para sa ibang churches.</p>
<p>Ang apat hanggang anim na round ay mga 30 hanggang 45 minuto. Gawing ×2 o ×3 ang huling rounds para exciting hanggang dulo.</p>
<h2>Step 2: Paano nilalaro ang isang round</h2>
<ol>
<li><b>Face-off.</b> Pupunta sa harap ang isang player mula sa bawat team. Babasahin ng host ang tanong. Ang unang mag-buzz ang sasagot. Kung nasa board ang sagot niya pero hindi ito ang top answer, puwedeng subukang lampasan ito ng kalaban.</li>
<li><b>Play o pass.</b> Ang team na nanalo sa face-off ang pipili kung lalaruin nila ang tanong o ipapasa sa kabilang team.</li>
<li><b>Hulaan.</b> Isa-isang sasagot ang players ng naglalarong team. Ipapakita ang tamang sagot (pindutin ang number nito) at mapupunta ang points sa round bank. Ang maling sagot ay may <b>strike</b> (pindutin ang X).</li>
<li><b>Tatlong strike.</b> Pagkatapos ng tatlong strike, may isang pagkakataon ang kabilang team na mag-<b>steal</b>. Magkakasundo sila sa isang sagot. Kung nasa board ito, sa kanila ang buong bank; kung wala, sa naglalarong team ito.</li>
<li><b>Ibigay ang points.</b> Pindutin ang A o B (o i-tap ang score ng team) para ibigay ang bank sa nanalong team. Pindutin ang R para ipakita ang hindi nahulaang sagot, tapos → para sa susunod na round.</li>
</ol>
<h2>Scoring</h2>
<p>Kapag galing sa survey ang mga sagot, ang points ng bawat sagot ay ang porsiyento ng taong nagbigay nito. Kung 40 tao ang sumagot at 18 ang nagsabing “David,” 45 points ang “David.” Sa ×2 at ×3 rounds, doble o triple ang bawat sagot. Ang team na may pinakamaraming points pagkatapos ng huling round ang panalo.</p>
<h2>Bonus round: Fast Money</h2>
<p>Pagkatapos ng huling round, pindutin ang <b>⚡ Fast Money</b> sa winner screen (o i-set up muna ito sa game page). Dalawang player mula sa nanalong team ang sasagot sa parehong 5 mabibilis na tanong. Pindutin ang 🎲 para random na pumili ng tanong (lahat ng 5, o isa-isa), o piliin mo mismo. Kapag sinimulan nang walang napili, random na pipili ang laro.</p>
<ol>
<li><b>Lalabas muna si Player 2</b> sa kuwarto, o magsusuot ng headphones, para hindi niya marinig si Player 1.</li>
<li><b>May 20 segundo si Player 1.</b> Pindutin ang T para simulan ang oras at basahin nang mabilis ang mga tanong. Sa bawat sagot, pindutin ang numero ng katugmang sagot sa sheet mo, o 0 kung walang tugma. Pindutin ang Space para isa-isang ipakita ang mga sagot at points.</li>
<li><b>May 25 segundo si Player 2.</b> Natatakpan ang mga sagot ni Player 1. Kapag inulit ni Player 2 ang sagot ni Player 1, pindutin ang numero nito at tutunog ang buzzer; humingi ng ibang sagot.</li>
<li><b>Umabot sa 200 points nang magkasama</b> at panalo ang team sa Fast Money. Puwedeng idagdag ang total sa score ng team.</li>
</ol>
<h2>Tips para sa iba-ibang edad</h2>
<ul>
<li>Hayaang ang pinakabata sa bawat team ang unang mag-face-off. Gustong-gusto ng maliliit na bata ang mag-buzz.</li>
<li>Tanggapin ang mga sagot na malinaw na pareho ang ibig sabihin (“Noah's ark” at “arko”). Ang host ang magdedesisyon.</li>
<li>Gamitin ang two-screen mode para board lang ang nasa TV habang nakikita mo ang mga sagot sa laptop. Kung isang screen lang, i-print ang answer sheet ng host.</li>
<li>Panatilihing friendly. Palakpakan ang dalawang team, at tapusin sa maikling panalangin o Bible verse.</li>
</ul>
<h2>Question ideas</h2>
<ul>
<li>Magbigay ng kailangan ni Noah para sa arko.</li>
<li>Magbigay ng tauhan sa Biblia na nanalangin.</li>
<li>Magbigay ng kantang kinakanta sa church.</li>
<li>Magbigay ng puwedeng gawin ng Kristiyano para tulungan ang kapitbahay.</li>
<li>Magbigay ng lugar kung saan puwede kang magbasa ng Biblia.</li>
</ul>
<p>Ang magandang tanong ay may maraming posibleng sagot. Iwasan ang tanong na iisa lang ang tamang sagot; mas bagay iyon sa quiz bee.</p>
<div class="verse">“Behold, how good and how pleasant it is for brethren to dwell together in unity!” (Psalm 133:1)</div>
''')
G['paano-gumawa-ng-bible-quiz-bee'] = ('''
<p>A Bible quiz bee is one of the easiest ways to make a whole church study the Bible together. Kids, youth and adults can compete as teams, and the answers are checked right away with a Bible reference. Here is a simple plan, using the free <a href="/quizbee/">Bible Quiz Bee</a> board.</p>
<p><a class="btn" href="/quizbee/play/">▶ Open Bible Quiz Bee</a></p>
<h2>What you need</h2>
<ul><li>A laptop and a TV or projector. A phone also works for small groups.</li>
<li>For each team: a small whiteboard (or bond paper), a marker and an eraser. For the Sword Drill: one Bible per player, all the same translation if possible.</li>
<li>A <b>quizmaster</b> who reads the questions and runs the board, and one or two <b>judges</b> who check the boards.</li></ul>
<h2>Teams</h2>
<p>Use 2 to 10 teams of 3 to 5 players. Mix ages on each team, or hold separate categories (Kids, Youth, Adults) with their own questions. Give each team a name; the board shows each team with its own color and number key.</p>
<h2>Rounds and scoring</h2>
<table><tbody><tr><td><b>Easy</b></td><td>1 point · 15 seconds · multiple choice and true or false</td></tr>
<tr><td><b>Average</b></td><td>3 points · 30 seconds · short answers</td></tr>
<tr><td><b>Difficult</b></td><td>5 points · 60 seconds · short answers</td></tr>
<tr><td><b>Sword Drill</b></td><td>3, 2 and 1 points for the first three teams to find the verse</td></tr>
<tr><td><b>Clincher</b></td><td>Tie-breaker for the top teams only</td></tr></tbody></table>
<p>Five to ten questions per round take about 45 to 60 minutes. You can change every number on the setup page.</p>
<h2>How each question goes</h2>
<ol><li>The quizmaster reads the question (press <b>Space</b> to start the timer).</li>
<li>Teams write their answer on the whiteboard and keep it hidden.</li>
<li>When time is up, the board says “Time’s up! Raise your boards!”</li>
<li>Show the answer and its Bible reference, then tap the teams that got it right (or press <b>1–9</b> and <b>0</b>). The scores update at once.</li></ol>
<p>Tip: decide your rules before the game. For example, spelling mistakes are fine if the answer is clear, but the answer must be written before time is up.</p>
<h2>English, Tagalog or both</h2>
<p>Every ready-made question has an English and a Tagalog version. On the setup page, choose <b>Board language</b>: English, Tagalog, or English + Tagalog. When you type your own question, you can add a Tagalog version too.</p>
<h2>Ready-made questions</h2>
<p>The game has 300 ready-made Bible questions (100 Easy, 100 Average, 100 Difficult) with answers and Bible references, plus Sword Drill verses and all 66 books. <b>New questions are added every month</b>, tagged “New”, so your church can hold another quiz bee with fresh questions. The fastest way to start: on the setup page choose a quiz length (Short, about 20 minutes; Regular, about 45; Long, about 70) and press <b>🎲 Make a quiz for me</b>. It picks questions your church has not played yet first.</p>
<h2>Sample program</h2>
<ol><li>Opening prayer and a short Bible reading (5 minutes)</li><li>Easy round (10 minutes)</li><li>Sword Drill (10 minutes)</li><li>Average round (10 minutes)</li><li>Difficult round (10 minutes)</li><li>Clincher if needed, awarding and closing prayer (10 minutes)</li></ol>
<h2>Save and share your questions</h2>
<p>Make a free church or personal account (just a name and a PIN) to save your quiz online and open it on another laptop. You can also share it in the library so other churches can use it.</p>
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''', '''
<p>Ang Bible quiz bee ay isa sa pinakamadaling paraan para sabay-sabay na mag-aral ng Biblia ang buong church. Puwedeng maglaban bilang teams ang kids, youth at adults, at agad na tinitingnan ang sagot gamit ang Bible reference. Narito ang simpleng plano, gamit ang libreng <a href="/quizbee/">Bible Quiz Bee</a> board.</p>
<p><a class="btn" href="/quizbee/play/">▶ Buksan ang Bible Quiz Bee</a></p>
<h2>Ano ang kailangan</h2>
<ul><li>Laptop at TV o projector. Puwede rin ang phone para sa maliit na grupo.</li>
<li>Para sa bawat team: maliit na whiteboard (o bond paper), marker at pambura. Para sa Sword Drill: isang Biblia bawat player, iisang translation kung maaari.</li>
<li>Isang <b>quizmaster</b> na magbabasa ng tanong at hahawak ng board, at isa o dalawang <b>judge</b> na titingin sa boards.</li></ul>
<h2>Teams</h2>
<p>Gumamit ng 2 hanggang 10 teams na may 3 hanggang 5 players. Paghaluin ang edad sa bawat team, o gumawa ng hiwalay na kategorya (Kids, Youth, Adults) na may sariling tanong. Bigyan ng pangalan ang bawat team; may sariling kulay at number key ang bawat team sa board.</p>
<h2>Rounds at scoring</h2>
<table><tbody><tr><td><b>Easy</b></td><td>1 point · 15 segundo · multiple choice at tama o mali</td></tr>
<tr><td><b>Average</b></td><td>3 points · 30 segundo · maikling sagot</td></tr>
<tr><td><b>Difficult</b></td><td>5 points · 60 segundo · maikling sagot</td></tr>
<tr><td><b>Sword Drill</b></td><td>3, 2 at 1 point para sa unang tatlong team na makahanap ng talata</td></tr>
<tr><td><b>Clincher</b></td><td>Tie-breaker para sa nangungunang teams lang</td></tr></tbody></table>
<p>Ang lima hanggang sampung tanong bawat round ay mga 45 hanggang 60 minuto. Puwedeng baguhin ang lahat ng numero sa setup page.</p>
<h2>Paano tumatakbo ang bawat tanong</h2>
<ol><li>Babasahin ng quizmaster ang tanong (pindutin ang <b>Space</b> para simulan ang timer).</li>
<li>Isusulat ng teams ang sagot sa whiteboard at itatago muna.</li>
<li>Pagkaubos ng oras, lalabas sa board ang “Tapos na ang oras! Itaas ang boards!”</li>
<li>Ipakita ang sagot at ang Bible reference, tapos i-tap ang teams na tama (o pindutin ang <b>1–9</b> at <b>0</b>). Agad na magbabago ang scores.</li></ol>
<p>Tip: pagkasunduan ang rules bago magsimula. Halimbawa, ayos lang ang maling spelling kung malinaw ang sagot, pero dapat nakasulat ang sagot bago maubos ang oras.</p>
<h2>English, Tagalog o pareho</h2>
<p>May English at Tagalog na bersyon ang bawat ready-made na tanong. Sa setup page, piliin ang <b>Wika sa board</b>: English, Tagalog, o English + Tagalog. Kapag nag-type ka ng sariling tanong, puwede ka ring maglagay ng Tagalog na bersyon.</p>
<h2>Ready-made na tanong</h2>
<p>May 300 ready-made na Bible questions (100 Easy, 100 Average, 100 Difficult) ang laro na may sagot at Bible reference, pati Sword Drill verses at ang 66 na aklat. <b>May bagong tanong na idinadagdag bawat buwan</b>, may tag na “Bago”, kaya puwedeng mag-quiz bee ulit ang church ninyo na may sariwang tanong. Pinakamabilis na simula: sa setup page, pumili ng haba ng quiz (Maikli, mga 20 minuto; Karaniwan, mga 45; Mahaba, mga 70) at pindutin ang <b>🎲 Gawan ako ng quiz</b>. Inuuna nito ang tanong na hindi pa nalalaro ng church ninyo.</p>
<h2>Sample program</h2>
<ol><li>Panimulang panalangin at maikling pagbasa ng Biblia (5 minuto)</li><li>Easy round (10 minuto)</li><li>Sword Drill (10 minuto)</li><li>Average round (10 minuto)</li><li>Difficult round (10 minuto)</li><li>Clincher kung kailangan, awarding at pangwakas na panalangin (10 minuto)</li></ol>
<h2>I-save at ibahagi ang mga tanong</h2>
<p>Gumawa ng libreng church o personal na account (pangalan at PIN lang) para ma-save online ang quiz at mabuksan sa ibang laptop. Puwede mo rin itong ibahagi sa library para magamit ng ibang churches.</p>
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''')
G['sword-drill-sa-church'] = ('''
<p>A <b>Sword Drill</b> is a race to find a Bible verse. It takes its name from Ephesians 6:17, which calls the word of God “the sword of the Spirit.” It helps kids and youth learn the order of the books of the Bible and find verses quickly. Run it on a projector with the free <a href="/quizbee/">Bible Quiz Bee</a> board.</p>
<p><a class="btn" href="/quizbee/play/">▶ Open Bible Quiz Bee</a></p>
<h2>The commands</h2>
<ol><li><b>“Attention!”</b> Players stand straight with their Bibles closed, held at their side.</li>
<li><b>“Draw swords!”</b> Players hold their Bibles flat in front of them, closed, with hands on the covers. No fingers between the pages.</li>
<li>The leader reads the <b>reference</b> clearly, two times (for example, “John 3:16 … John 3:16”). The board shows it in big letters.</li>
<li><b>“Charge!”</b> Players open their Bibles and race to find the verse. The first to find it steps forward (or stands up) and reads it aloud.</li></ol>
<h2>Judging fairly</h2>
<ul><li>A player only wins if they read the correct verse. If they read the wrong verse, the next player gets the chance.</li>
<li>Anyone who opens the Bible before “Charge!” is out for that verse.</li>
<li>Use one translation for everyone if you can, so the reading is easy to check.</li>
<li>On the board, tap the teams in the order they finished: 1st, 2nd, 3rd (3, 2 and 1 points by default).</li></ul>
<h2>Two levels</h2>
<ul><li><b>Find the book</b> (for younger kids): the leader says only the name of a book, such as “Exodus” or “Habakkuk.” The first to open to that book wins.</li>
<li><b>Find the verse</b> (for older kids, youth and adults): use full references. The board can pick well-known verses, and you can include harder books such as Nahum or Zephaniah.</li></ul>
<h2>Practice tips</h2>
<ul><li>Learn the books in order with a song, in groups: Law, History, Poetry, Prophets, Gospels, History, Letters, Prophecy.</li>
<li>Remember where the middle is: Psalms is near the middle of the Bible.</li>
<li>Practice the short books that are easy to miss: Obadiah, Philemon, 2 John, 3 John, Jude.</li></ul>
<div class="verse">“And take the helmet of salvation, and the sword of the Spirit, which is the word of God.” (Ephesians 6:17)</div>
''', '''
<p>Ang <b>Sword Drill</b> ay paligsahan sa paghanap ng talata sa Biblia. Galing ang pangalan nito sa Ephesians 6:17, na tinatawag ang salita ng Diyos na “tabak ng Espiritu.” Tinutulungan nito ang kids at youth na matutunan ang pagkakasunod-sunod ng mga aklat ng Biblia at mabilis na makahanap ng talata. Patakbuhin ito sa projector gamit ang libreng <a href="/quizbee/">Bible Quiz Bee</a> board.</p>
<p><a class="btn" href="/quizbee/play/">▶ Buksan ang Bible Quiz Bee</a></p>
<h2>Ang commands</h2>
<ol><li><b>“Attention!”</b> Nakatayo nang tuwid ang players, sarado ang Biblia at nasa tagiliran.</li>
<li><b>“Draw swords!”</b> Hawak ang Biblia nang pahiga sa harap, sarado, nakapatong ang kamay sa cover. Walang daliring nakasingit sa pahina.</li>
<li>Babasahin nang malinaw ng leader ang <b>reference</b>, dalawang beses (halimbawa, “John 3:16 … John 3:16”). Ipapakita ito ng board sa malalaking letra.</li>
<li><b>“Charge!”</b> Bubuksan ng players ang Biblia at mag-uunahang hanapin ang talata. Ang unang makahanap ay hahakbang paharap (o tatayo) at babasahin ito nang malakas.</li></ol>
<h2>Patas na paghuhusga</h2>
<ul><li>Panalo lang ang player kung tama ang talatang binasa. Kung mali, ang susunod na player ang may pagkakataon.</li>
<li>Out sa talatang iyon ang sinumang nagbukas ng Biblia bago ang “Charge!”</li>
<li>Kung maaari, iisang translation ang gamitin ng lahat para madaling tingnan ang binasa.</li>
<li>Sa board, i-tap ang teams ayon sa pagkakasunod ng pagtapos: 1st, 2nd, 3rd (3, 2 at 1 point bilang default).</li></ul>
<h2>Dalawang level</h2>
<ul><li><b>Hanapin ang aklat</b> (para sa mas batang kids): pangalan lang ng aklat ang sasabihin ng leader, gaya ng “Exodus” o “Habakkuk.” Panalo ang unang makabuklat sa aklat na iyon.</li>
<li><b>Hanapin ang talata</b> (para sa mas malaking kids, youth at adults): buong reference ang gamitin. Puwedeng pumili ang board ng kilalang talata, at puwedeng isama ang mas mahirap na aklat gaya ng Nahum o Zephaniah.</li></ul>
<h2>Practice tips</h2>
<ul><li>Kabisaduhin ang mga aklat ayon sa pagkakasunod gamit ang kanta, nang pa-grupo: Kautusan, Kasaysayan, Panulaan, mga Propeta, mga Ebanghelyo, Kasaysayan, mga Sulat, Propesiya.</li>
<li>Tandaan kung nasaan ang gitna: malapit sa gitna ng Biblia ang Psalms.</li>
<li>Sanayin ang maiikling aklat na madaling malaktawan: Obadiah, Philemon, 2 John, 3 John, Jude.</li></ul>
<div class="verse">“And take the helmet of salvation, and the sword of the Spirit, which is the word of God.” (Ephesians 6:17)</div>
''')
G['paano-laruin-ang-bible-climb'] = ('''
<p>Bible Climb is a Bible quiz in the style of the TV game show “Who Wants to Be a Millionaire?”. One contestant at a time climbs a ladder of 15 questions, each harder than the last, while the whole church watches on a projector. It works for youth night, family day, a church anniversary or a Sunday School party. Everything below uses the free <a href="/climb/">Bible Climb</a> board.</p>
<p><a class="btn" href="/climb/play/">▶ Open Bible Climb</a></p>
<h2>What you need</h2>
<ul><li>A laptop and a projector or TV. A phone works for small groups.</li><li>A host who reads the questions with some drama.</li><li>A few Bibles for the “Open the Bible” lifeline.</li><li>Small prizes, if you like: snacks, a Bible bookmark, or simply applause.</li></ul>
<h2>The ladder</h2>
<p>There are 15 steps. Steps 1 to 5 are Easy, 6 to 10 Average and 11 to 15 Difficult. The points double almost every step, from 100 up to 1,000,000. They are only for fun and bragging rights; no money is involved.</p>
<p>Steps 5 and 10 are <b>safe steps</b>. Once a contestant passes step 5, a wrong answer can never drop them below 1,000 points. After step 10, they keep at least 32,000.</p>
<h2>How one climb goes</h2>
<ol><li>The host reads the question and the four choices, A to D.</li>
<li>The contestant answers. The host clicks the choice (or presses A–D) and asks, “Is that your final answer?” The choice turns orange.</li>
<li>If the contestant changes their mind, press <b>Esc</b>. If not, press <b>Enter</b>. After a short wait the answer turns green if right, or red if wrong and the right answer flashes green.</li>
<li>Right: press <b>Space</b> to climb to the next step. Wrong: the contestant keeps the points of the last safe step.</li>
<li>Before answering, the contestant may <b>walk away</b> (press <b>W</b>) and keep the points they already have.</li></ol>
<h2>The four lifelines</h2>
<p>Each contestant may use each lifeline once per climb. You can turn off any lifeline on the setup page.</p>
<ul><li><b>50:50</b> removes two wrong answers.</li>
<li><b>Ask the church</b>: everyone raises a hand for A, then B, then C, then D. The host taps +1 or +5 to count, and the board shows the bars.</li>
<li><b>Call a friend</b>: the contestant may ask one person in the room, with a 30-second timer.</li>
<li><b>Open the Bible</b>: the contestant gets 60 seconds to search the Bible. This one teaches the most, because they learn where the answer is.</li></ul>
<h2>Many players? Use teams</h2>
<p>Only one contestant climbs at a time, so a big group can take long. For 20 or more people, make teams of 3 to 5 who decide together, and give each team one climb. A climb takes about 5 to 10 minutes. The results screen shows who reached the highest step.</p>
<h2>Two screens: only the host sees the answer</h2>
<p>On the game screen, press <b>🖥 Two screens</b> and drag the new window to the projector. The TV shows the board. Your laptop shows the same board, with the right answer softly outlined so you can build the suspense.</p>
<h2>Setting up: 3 steps</h2>
<p>The game page has three numbered steps. <b>1. Who will climb?</b> Type the contestants’ names (optional). <b>2. Questions</b> are already ready: just choose the board language. <b>3. Play!</b> Press <b>Start climbing</b>. Lifelines and the ladder are under <b>⚙ Settings</b> if you want to change them.</p>
<h2>The questions, and new ones every month</h2>
<p>The game already has 300 ready-made questions in English and Tagalog, and it picks fresh ones first. <b>New questions are added every month</b>, so your church can come back for a fresh climb. To add your own, press <b>Type your own</b>, choose the level, type four choices and tick the right one. Make a free church or personal account (a name and a PIN) to save them online and share them with other churches.</p>
<h2>Hosting tips</h2>
<ul><li>Pause before the reveal. The waiting is half the fun.</li><li>Read the Bible reference after each answer, so everyone learns something.</li><li>Cheer for every climber, even a wrong answer at step 2. Make it a safe place to try.</li><li>End in prayer, thanking God for His word.</li></ul>
<div class="verse">“If any of you lack wisdom, let him ask of God, that giveth to all men liberally.” (James 1:5)</div>
''', '''
<p>Ang Bible Climb ay Bible quiz na hango sa TV game show na “Who Wants to Be a Millionaire?”. Isa-isang contestant ang aakyat sa hagdan ng 15 tanong na palalim nang palalim, habang nanonood ang buong church sa projector. Bagay ito sa youth night, family day, church anniversary o Sunday School party. Lahat ng nasa ibaba ay gamit ang libreng <a href="/climb/">Bible Climb</a> board.</p>
<p><a class="btn" href="/climb/play/">▶ Buksan ang Bible Climb</a></p>
<h2>Ang kailangan</h2>
<ul><li>Laptop at projector o TV. Puwede ang phone sa maliit na grupo.</li><li>Host na magbabasa ng tanong nang may konting drama.</li><li>Ilang Biblia para sa lifeline na “Buklatin ang Biblia”.</li><li>Maliliit na premyo kung gusto: snacks, Bible bookmark, o palakpak lang.</li></ul>
<h2>Ang hagdan</h2>
<p>May 15 hakbang. Easy ang hakbang 1 hanggang 5, Average ang 6 hanggang 10 at Difficult ang 11 hanggang 15. Halos dumodoble ang points bawat hakbang, mula 100 hanggang 1,000,000. Pang-katuwaan lang ang points; walang perang kasali.</p>
<p>Ang hakbang 5 at 10 ay <b>safe steps</b>. Kapag nalampasan na ang hakbang 5, hindi na bababa sa 1,000 points ang contestant kahit magkamali. Pagkatapos ng hakbang 10, may 32,000 na siyang siguradong iuuwi.</p>
<h2>Paano ang isang pag-akyat</h2>
<ol><li>Babasahin ng host ang tanong at ang apat na pagpipilian, A hanggang D.</li>
<li>Sasagot ang contestant. I-click ng host ang sagot (o pindutin ang A–D) at itatanong, “Final answer mo na ba iyan?” Magiging orange ang sagot.</li>
<li>Kung magbabago ang isip ng contestant, pindutin ang <b>Esc</b>. Kung hindi, pindutin ang <b>Enter</b>. Pagkatapos ng sandaling paghihintay, magiging berde ang sagot kung tama, o pula kung mali at kikislap nang berde ang tamang sagot.</li>
<li>Tama: pindutin ang <b>Space</b> para umakyat sa susunod na hakbang. Mali: iuuwi ng contestant ang points ng huling safe step.</li>
<li>Bago sumagot, puwedeng <b>mag-walk away</b> ang contestant (pindutin ang <b>W</b>) at iuwi ang points na nakuha na niya.</li></ol>
<h2>Ang apat na lifelines</h2>
<p>Isang beses lang magagamit ng contestant ang bawat lifeline sa bawat pag-akyat. Puwedeng i-off ang kahit anong lifeline sa setup page.</p>
<ul><li><b>50:50</b>: tinatanggal ang dalawang maling sagot.</li>
<li><b>Tanong sa kongregasyon</b>: itataas ng lahat ang kamay para sa A, tapos B, tapos C, tapos D. Ita-tap ng host ang +1 o +5 para bilangin, at ipapakita ng board ang bars.</li>
<li><b>Tawag sa kaibigan</b>: puwedeng magtanong ang contestant sa isang tao sa loob ng kuwarto, may 30 segundong timer.</li>
<li><b>Buklatin ang Biblia</b>: may 60 segundo ang contestant para maghanap sa Biblia. Ito ang pinakanakapagtuturo, dahil natututunan nila kung saan makikita ang sagot.</li></ul>
<h2>Maraming players? Gumamit ng teams</h2>
<p>Isa-isa lang ang umaakyat, kaya puwedeng tumagal sa malaking grupo. Kung 20 o higit pa ang tao, gumawa ng teams na may 3 hanggang 5 miyembro na sabay na magpapasya, at bigyan ang bawat team ng isang pag-akyat. Mga 5 hanggang 10 minuto ang isang pag-akyat. Ipapakita ng results screen kung sino ang nakaabot sa pinakamataas na hakbang.</p>
<h2>Two screens: ang host lang ang nakakakita ng sagot</h2>
<p>Sa game screen, pindutin ang <b>🖥 Two screens</b> at i-drag ang bagong window sa projector. Board ang makikita sa TV. Sa laptop mo, pareho ang board pero may mahinang outline ang tamang sagot para mapanatili mo ang suspense.</p>
<h2>Pag-set up: 3 hakbang</h2>
<p>May tatlong numbered na hakbang ang game page. <b>1. Sino ang aakyat?</b> I-type ang pangalan ng contestants (optional). <b>2. Mga tanong</b>: handa na ang mga ito, piliin lang ang wika sa board. <b>3. Maglaro!</b> Pindutin ang <b>Simulan ang pag-akyat</b>. Nasa <b>⚙ Settings</b> ang lifelines at ang hagdan kung gusto mong baguhin.</p>
<h2>Ang mga tanong, at bagong tanong bawat buwan</h2>
<p>May 300 ready-made na tanong na ang laro sa English at Tagalog, at inuuna nito ang hindi pa nalalaro. <b>May bagong tanong na idinadagdag bawat buwan</b>, kaya puwedeng bumalik ang church ninyo para sa bagong pag-akyat. Para magdagdag ng sarili, pindutin ang <b>Mag-type ng sarili</b>, piliin ang level, i-type ang apat na pagpipilian at i-tsek ang tama. Gumawa ng libreng church o personal na account (pangalan at PIN) para ma-save online at maibahagi sa ibang churches.</p>
<h2>Tips sa pag-host</h2>
<ul><li>Huminto sandali bago ipakita ang sagot. Kalahati ng saya ay ang paghihintay.</li><li>Basahin ang Bible reference pagkatapos ng bawat sagot para may matutunan ang lahat.</li><li>Palakpakan ang bawat umakyat, kahit magkamali sa hakbang 2. Gawin itong ligtas na lugar para sumubok.</li><li>Tapusin sa panalangin, nagpapasalamat sa Diyos para sa Kanyang salita.</li></ul>
<div class="verse">“If any of you lack wisdom, let him ask of God, that giveth to all men liberally.” (James 1:5)</div>
''')
G['paano-laruin-ang-bible-henyo'] = ('''
<p>Bible Henyo is the Filipino guessing game “Henyo” with Bible words. One player guesses a hidden word. Their partner can see it, but may only answer “Oo”, “Hindi” or “Pwede”. It is quick to learn, loud, and fun for every age: Sunday School, youth night, family day or a church anniversary. Everything below uses the free <a href="/henyo/">Bible Henyo</a> board.</p>
<p><a class="btn" href="/henyo/play/">▶ Open Bible Henyo</a></p>
<h2>What you need</h2>
<ul><li>A laptop and a projector or TV. A phone works for small groups.</li><li>Two or more teams. Each turn, a team sends a pair.</li><li>A host who runs the timer and decides when a word is guessed.</li></ul>
<h2>How one turn goes</h2>
<ol><li>The <b>guesser</b> stands with their back to the screen. The <b>answerer</b> stands facing the screen, next to the guesser.</li>
<li>The screen shows only “?” and the category (for example “Person” or “Place”). When the pair is ready, the host presses <b>Space</b> to start the timer and the word appears.</li>
<li>The guesser asks yes-or-no questions: “Is it a person?” “Is he a king?” “Is it in the New Testament?”</li>
<li>The answerer may only say <b>Oo</b> (yes), <b>Hindi</b> (no) or <b>Pwede</b> (maybe, partly, or “close”). No hints, no acting, no pointing.</li>
<li>When the guesser says the word, the host presses <b>Enter</b> (✓ Nahulaan). If time runs out first, the word is shown and the turn ends.</li>
<li>Press <b>Space</b> for the next team.</li></ol>
<h2>Classic or Rapid</h2>
<ul><li><b>Classic</b>: one word per turn. Easy words are worth 1 point, Average 2, Difficult 3.</li>
<li><b>Rapid</b>: as many words as possible before time runs out. A team may pass a hard word (press <b>P</b>); you choose how many passes are allowed.</li></ul>
<h2>Choosing the words</h2>
<p>The game has 540 ready-made Bible words in English and Tagalog, sorted into people, places, things, animals and events. New words are added every month. The words are ready as soon as you open the game: just pick English, Tagalog or both on the board. It picks words that have not been played yet first. To choose a level (Easy is best for kids), turn categories on or off, or switch to Rapid, open <b>⚙ Settings</b> under the Start button. To add your own (for example, words from this month’s sermon series), press <b>Add your own word</b>. Make a free church or personal account to save them online and share them.</p>
<h2>Fair-play rules</h2>
<ul><li>The answerer may not say any part of the word, act it out, or make sounds.</li><li>“Pwede” is for answers that are partly true. Use it honestly.</li><li>The host’s decision is final. If a word is too hard or unclear, press 🔁 <b>Other word</b> before the timer starts.</li></ul>
<h2>Good questions to teach the guessers</h2>
<ul><li>Is it a person, a place or a thing?</li><li>Is it in the Old Testament?</li><li>Is it a man? Is he a king? A prophet? A disciple?</li><li>Is it connected to Jesus? To Moses?</li><li>Can you eat it? Is it alive?</li></ul>
<h2>Hosting tips</h2>
<ul><li>Use <b>🖥 Two screens</b> so you can see the next word on your laptop before the TV shows it.</li><li>After each word, read the Bible reference and say one sentence about it. The game becomes a short Bible lesson.</li><li>Let younger kids play in pairs with an older youth as the answerer.</li></ul>
<div class="verse">“It is the glory of God to conceal a thing: but the honour of kings is to search out a matter.” (Proverbs 25:2)</div>
''', '''
<p>Ang Bible Henyo ay ang paboritong Pinoy na hulaang “Henyo” gamit ang mga salita mula sa Biblia. Huhulaan ng isang player ang nakatagong salita. Nakikita ito ng partner niya, pero “Oo”, “Hindi” o “Pwede” lang ang puwede niyang isagot. Madaling matutunan, maingay, at masaya sa lahat ng edad: Sunday School, youth night, family day o church anniversary. Lahat ng nasa ibaba ay gamit ang libreng <a href="/henyo/">Bible Henyo</a> board.</p>
<p><a class="btn" href="/henyo/play/">▶ Buksan ang Bible Henyo</a></p>
<h2>Ang kailangan</h2>
<ul><li>Laptop at projector o TV. Puwede ang phone sa maliit na grupo.</li><li>Dalawa o higit pang teams. Bawat turn, magpapadala ang team ng isang pares.</li><li>Host na hahawak ng oras at magpapasya kung nahulaan ang salita.</li></ul>
<h2>Paano ang isang turn</h2>
<ol><li>Nakatalikod sa screen ang <b>manghuhula</b>. Nakaharap sa screen ang <b>sasagot</b>, katabi ng manghuhula.</li>
<li>“?” at ang kategorya lang (halimbawa “Tao” o “Lugar”) ang nasa screen. Kapag handa na ang pares, pipindutin ng host ang <b>Space</b> para simulan ang oras at lalabas ang salita.</li>
<li>Magtatanong ang manghuhula ng oo-o-hindi: “Tao ba ito?” “Hari ba siya?” “Nasa Bagong Tipan ba?”</li>
<li><b>Oo</b>, <b>Hindi</b> o <b>Pwede</b> (puwede, bahagya, o “malapit na”) lang ang puwedeng sagot. Bawal ang hint, pag-arte o pagturo.</li>
<li>Kapag nasabi na ng manghuhula ang salita, pipindutin ng host ang <b>Enter</b> (✓ Nahulaan). Kapag naubos muna ang oras, ipapakita ang salita at tapos na ang turn.</li>
<li>Pindutin ang <b>Space</b> para sa susunod na team.</li></ol>
<h2>Classic o Rapid</h2>
<ul><li><b>Classic</b>: isang salita bawat turn. 1 point ang Easy, 2 ang Average, 3 ang Difficult.</li>
<li><b>Rapid</b>: pinakamaraming salita bago maubos ang oras. Puwedeng mag-pass sa mahirap na salita (pindutin ang <b>P</b>); ikaw ang pipili kung ilang pass ang puwede.</li></ul>
<h2>Pagpili ng mga salita</h2>
<p>May 540 ready-made na salita mula sa Biblia ang laro sa English at Tagalog, nakaayos sa tao, lugar, bagay, hayop at pangyayari. May bagong salita na idinadagdag bawat buwan. Handa na ang mga salita pagbukas mo ng laro: piliin lang ang English, Tagalog o pareho sa board. Inuuna nito ang hindi pa nalalaro. Para pumili ng level (pinakamainam ang Easy sa mga bata), mag-on o mag-off ng kategorya, o lumipat sa Rapid, buksan ang <b>⚙ Settings</b> sa ilalim ng Start button. Para magdagdag ng sarili (halimbawa, mga salita mula sa sermon series ngayong buwan), pindutin ang <b>Magdagdag ng sariling salita</b>. Gumawa ng libreng church o personal na account para ma-save online at maibahagi.</p>
<h2>Patas na laro</h2>
<ul><li>Bawal sabihin ng sasagot ang kahit anong bahagi ng salita, bawal umarte o gumawa ng tunog.</li><li>Ang “Pwede” ay para sa sagot na bahagyang totoo. Gamitin ito nang tapat.</li><li>Pinal ang desisyon ng host. Kung masyadong mahirap o malabo ang salita, pindutin ang 🔁 <b>Ibang salita</b> bago simulan ang oras.</li></ul>
<h2>Magagandang tanong na ituturo sa manghuhula</h2>
<ul><li>Tao, lugar o bagay ba ito?</li><li>Nasa Lumang Tipan ba?</li><li>Lalaki ba? Hari ba? Propeta? Alagad?</li><li>May kinalaman ba kay Jesus? Kay Moses?</li><li>Nakakain ba? Buhay ba?</li></ul>
<h2>Tips sa pag-host</h2>
<ul><li>Gamitin ang <b>🖥 Two screens</b> para makita mo sa laptop ang susunod na salita bago ito lumabas sa TV.</li><li>Pagkatapos ng bawat salita, basahin ang Bible reference at magsabi ng isang pangungusap tungkol dito. Magiging maikling Bible lesson ang laro.</li><li>Ipares ang maliliit na bata sa isang mas nakatatandang kabataan bilang sasagot.</li></ul>
<div class="verse">“It is the glory of God to conceal a thing: but the honour of kings is to search out a matter.” (Proverbs 25:2)</div>
''')
G['paano-laruin-ang-bible-sabayan'] = ('''
<p>Bible Sabayan is a live Bible quiz. The question shows on the TV or projector, and everyone answers on their own phone at the same time. The faster you answer correctly, the more points you get. It works for youth night, Sunday School, camp, family day, cell group, and even an online fellowship.</p>
<p><a class="btn" href="/sabayan/play/">▶ Host a game</a><a class="btn alt" href="/j/">📱 Join with a code</a></p>
<h2>What you need</h2>
<ul><li>A laptop connected to a TV or projector. This is the big screen.</li><li>A phone for each player. Two players can share one phone.</li><li>Internet for the laptop and for every phone (Wi-Fi or mobile data).</li></ul>
<h2>For the host: three steps</h2>
<ol><li><b>Choose the questions.</b> Use the ready-made questions (Easy, Average, Difficult or Mixed), your own questions, or both. Choose how many questions (5 to 30) and the time for each (10 to 45 seconds).</li>
<li><b>Choose individuals, or individuals and teams.</b> With teams, type the team names (2 to 6 teams).</li>
<li><b>Press “Open the room.”</b> The screen shows the address <b>laro.dunong.org/j</b>, a 5-letter code and a QR code. When the names are on the screen, press <b>Start the game</b>.</li></ol>
<h2>For the players</h2>
<ol><li>Scan the QR code with the phone camera, or open <b>laro.dunong.org/j</b> and type the code.</li>
<li>Type a first name or nickname. If there are teams, tap your team.</li>
<li>When the question shows, tap one of the coloured choices. You can answer only once, so read first.</li>
<li>After each question, the phone shows if you were right, your points and your place.</li></ol>
<h2>Scoring</h2>
<table><tbody><tr><td><b>Right answer</b></td><td>500 to 1,000 points. An answer in the first second gets almost 1,000. An answer at the last second gets about 500.</td></tr>
<tr><td><b>Wrong answer or no answer</b></td><td>0 points. There is no minus.</td></tr>
<tr><td><b>Streak bonus</b></td><td>+50 for 2 right answers in a row, +100 for 3, +150 for 4, and +200 for 5 or more. One wrong answer starts the count again.</td></tr>
<tr><td><b>Team score</b></td><td>The average of the points of all members. A member who misses a question pulls the average down, so help each other stay in the game.</td></tr></tbody></table>
<h2>The flow of each question</h2>
<ol><li>The screen says “Question 3” for two seconds so everyone can look up.</li><li>The question and choices show on the TV and the phones, and the clock starts.</li><li>When everyone has answered, or the time is up, the right answer shows with its Bible reference and how many chose each answer. The host can also press <b>Show the answer now</b>.</li><li>The host presses <b>Leaderboard</b> to show the top five (and the teams), then <b>Next question</b>.</li></ol>
<p>After the last question, the podium shows third place, then second, then first, and then the full list.</p>
<h2>Common questions</h2>
<h3>My phone locked or I closed the page. Am I out?</h3>
<p>No. Open the page again and you go back into the game with your score. If you miss a question while away, you get 0 for that question only.</p>
<h3>Can someone join late?</h3>
<p>Yes, any time before the final results, unless the host locked the room. A late player starts at 0.</p>
<h3>Someone typed a bad name. What can the host do?</h3>
<p>Tap the name on the lobby screen, or press 👥 at the top and press <b>Remove</b>. The game also blocks some bad words.</p>
<h3>Do players need an account or an app?</h3>
<p>No. Players only type the code and a name. Only a host who wants to save their own questions online needs an account, and it is the same code and PIN used in the other Bible games.</p>
<p>Ready to host? Read the <a href="/guides/paano-mag-host-ng-live-bible-quiz-sa-phone/">hosting guide</a> for internet tips and a 30-minute program.</p>
<div class="verse">“Behold, how good and how pleasant it is for brethren to dwell together in unity!” (Psalm 133:1)</div>
''', '''
<p>Ang Bible Sabayan ay live Bible quiz. Lalabas ang tanong sa TV o projector, at sabay-sabay sasagot ang lahat sa sariling phone. Mas mabilis ang tamang sagot, mas malaki ang points. Bagay ito sa youth night, Sunday School, camp, family day, cell group, at pati sa online fellowship.</p>
<p><a class="btn" href="/sabayan/play/">▶ Mag-host ng game</a><a class="btn alt" href="/j/">📱 Sumali gamit ang code</a></p>
<h2>Ano ang kailangan</h2>
<ul><li>Laptop na nakakabit sa TV o projector. Ito ang malaking screen.</li><li>Phone para sa bawat player. Puwedeng maghati ang dalawang player sa isang phone.</li><li>Internet para sa laptop at sa bawat phone (Wi-Fi o mobile data).</li></ul>
<h2>Para sa host: tatlong steps</h2>
<ol><li><b>Piliin ang tanong.</b> Gamitin ang ready-made na tanong (Easy, Average, Difficult o Halo), ang sariling tanong, o pareho. Piliin kung ilang tanong (5 hanggang 30) at ang oras sa bawat isa (10 hanggang 45 segundo).</li>
<li><b>Piliin kung isa-isa, o isa-isa at teams.</b> Kapag may teams, i-type ang pangalan ng teams (2 hanggang 6 teams).</li>
<li><b>Pindutin ang “Buksan ang room.”</b> Lalabas sa screen ang address na <b>laro.dunong.org/j</b>, ang 5-letter code at ang QR code. Kapag nasa screen na ang pangalan ng players, pindutin ang <b>Simulan ang game</b>.</li></ol>
<h2>Para sa players</h2>
<ol><li>I-scan ang QR code gamit ang camera ng phone, o buksan ang <b>laro.dunong.org/j</b> at i-type ang code.</li>
<li>I-type ang first name o nickname. Kapag may teams, i-tap ang team mo.</li>
<li>Paglabas ng tanong, i-tap ang isa sa choices na may kulay. Isang beses lang puwedeng sumagot, kaya basahin muna.</li>
<li>Pagkatapos ng bawat tanong, makikita sa phone kung tama ka, ang points mo at ang puwesto mo.</li></ol>
<h2>Scoring</h2>
<table><tbody><tr><td><b>Tamang sagot</b></td><td>500 hanggang 1,000 points. Halos 1,000 ang sagot sa unang segundo. Mga 500 ang sagot sa huling segundo.</td></tr>
<tr><td><b>Maling sagot o walang sagot</b></td><td>0 points. Walang bawas.</td></tr>
<tr><td><b>Streak bonus</b></td><td>+50 kapag 2 sunod-sunod na tama, +100 kapag 3, +150 kapag 4, at +200 kapag 5 o higit pa. Babalik sa simula ang bilang kapag nagkamali.</td></tr>
<tr><td><b>Score ng team</b></td><td>Average ng points ng lahat ng members. Bumababa ang average kapag may member na hindi nakasagot, kaya magtulungan para walang maiwan.</td></tr></tbody></table>
<h2>Ang takbo ng bawat tanong</h2>
<ol><li>Lalabas sa screen ang “Tanong 3” nang dalawang segundo para tumingin ang lahat.</li><li>Lalabas ang tanong at choices sa TV at sa bawat phone, at magsisimula ang oras.</li><li>Kapag nakasagot na ang lahat, o ubos na ang oras, lalabas ang tamang sagot, ang Bible reference nito at kung ilan ang pumili sa bawat sagot. Puwede ring pindutin ng host ang <b>Ipakita na ang sagot</b>.</li><li>Pipindutin ng host ang <b>Leaderboard</b> para ipakita ang top five (at ang teams), tapos <b>Susunod na tanong</b>.</li></ol>
<p>Pagkatapos ng huling tanong, lalabas sa podium ang third place, tapos second, tapos first, at saka ang buong listahan.</p>
<h2>Mga karaniwang tanong</h2>
<h3>Nag-lock ang phone ko o naisara ko ang page. Tanggal na ba ako?</h3>
<p>Hindi. Buksan ulit ang page at babalik ka sa game dala ang score mo. Kapag may tanong na hindi mo naabutan, 0 ka sa tanong na iyon lang.</p>
<h3>Puwede bang humabol ang late?</h3>
<p>Oo, anumang oras bago ang final results, maliban kung ni-lock ng host ang room. Magsisimula sa 0 ang late na player.</p>
<h3>May nag-type ng hindi magandang pangalan. Ano ang magagawa ng host?</h3>
<p>I-tap ang pangalan sa lobby screen, o pindutin ang 👥 sa itaas at pindutin ang <b>Alisin</b>. May ilang salita ring hinaharang ng game.</p>
<h3>Kailangan ba ng players ng account o app?</h3>
<p>Hindi. Code at pangalan lang ang ita-type ng players. Ang host lang na gustong mag-save online ng sariling tanong ang kailangan ng account, at pareho ito sa code at PIN na gamit sa ibang Bible games.</p>
<p>Handa nang mag-host? Basahin ang <a href="/guides/paano-mag-host-ng-live-bible-quiz-sa-phone/">gabay sa pag-host</a> para sa tips sa internet at 30-minutong program.</p>
<div class="verse">“Behold, how good and how pleasant it is for brethren to dwell together in unity!” (Psalm 133:1)</div>
''')
G['paano-mag-host-ng-live-bible-quiz-sa-phone'] = ('''
<p>A live quiz on phones is one of the easiest ways to get a whole room to join a Bible review: nobody waits for a turn, and even shy players answer. This guide shows how to host one with <a href="/sabayan/">Bible Sabayan</a>, which is free and needs no app.</p>
<p><a class="btn" href="/sabayan/play/">▶ Host a game</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-sabayan/">Rules and scoring</a></p>
<h2>Before the day</h2>
<ul><li><b>Try it once at home.</b> Open the room on your laptop and join with your own phone. Five questions are enough to see the whole flow.</li>
<li><b>Decide the questions.</b> For a mixed group, use Ready-made on Mixed: it starts easy and gets harder. For a lesson review, make 5 to 10 of your own questions from the lesson and choose Both.</li>
<li><b>Sign in if you will make your own questions,</b> then press Save online. You can open the set on any laptop on the day.</li>
<li><b>Check the place:</b> a TV or projector everyone can read from the back, and a speaker if you want the sounds.</li></ul>
<h2>Internet and Wi-Fi</h2>
<ul><li>The laptop and every phone need internet. They do not need to be on the same Wi-Fi.</li>
<li>The game uses very little data: a few short messages for each question. Mobile data is fine.</li>
<li>If the church Wi-Fi is weak with many phones, ask players with mobile data to use it, and keep the laptop on the most stable connection.</li>
<li>If the laptop reconnects, the game continues where it stopped. If a phone drops, it comes back with its score when the page is opened again.</li></ul>
<h2>A 30-minute program</h2>
<table><tbody><tr><td><b>5 minutes</b></td><td>Show the lobby screen. Everyone joins. Read the names aloud as they come in. Remove any name that is not right for church.</td></tr>
<tr><td><b>3 minutes</b></td><td>Explain: answer once, fast and right scores the most, no talking out the answer. Play is by honour: no searching on the phone.</td></tr>
<tr><td><b>15 minutes</b></td><td>10 questions at 20 seconds each. After each answer, read the Bible reference and say one sentence about it.</td></tr>
<tr><td><b>5 minutes</b></td><td>Final results and podium. Honour the top three and the winning team.</td></tr>
<tr><td><b>2 minutes</b></td><td>Close with the verse of the lesson and prayer.</td></tr></tbody></table>
<h2>Individuals or teams?</h2>
<ul><li><b>Individuals</b> are best for a small group, a class, or a review before a quiz bee.</li>
<li><b>Individuals and teams</b> are best for youth night, camp and family day. Use your existing groups: cell groups, age groups, or boys and girls. The team score is an average, so teams do not have to be the same size.</li>
<li>For kids, let an older player sit beside each younger one, or let pairs share one phone.</li></ul>
<h2>Making good questions of your own</h2>
<ul><li>Keep the question short, so it can be read in five seconds on a phone.</li><li>Keep each choice short: a name, a number, a place, or a few words.</li><li>Make the wrong choices believable, but never a trick.</li><li>Add the Bible reference. It shows with the answer, and it turns the game into a lesson.</li><li>Base each answer on the plain words of the Bible, so there is no argument.</li></ul>
<h2>Hosting online</h2>
<p>For an online fellowship, share the laptop screen in your video call. Players open <b>laro.dunong.org/j</b> on their phone, or in another tab, and type the code. The question and choices also show on each phone, so a player with a slow video still sees them on time.</p>
<h2>Tips from the room</h2>
<ul><li>Press <b>F11</b> or the ⛶ button for full screen. Press <b>Space</b> or <b>Enter</b> to go to the next step.</li><li>Press 👥 to see who is connected, to remove a name, or to lock the room.</li><li>Use <b>Play again with the same players</b> for a second round with new questions. Nobody needs to join again.</li><li>The game tries to give questions you have not played yet on that laptop.</li><li>Give a small prize for the winning team, not only for the fastest player, so everyone keeps playing to the end.</li></ul>
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''', '''
<p>Ang live quiz sa phone ay isa sa pinakamadaling paraan para makasali ang buong grupo sa Bible review: walang naghihintay ng turn, at pati ang mahiyain ay sumasagot. Ipapakita ng gabay na ito kung paano mag-host gamit ang <a href="/sabayan/">Bible Sabayan</a>, na libre at walang kailangang app.</p>
<p><a class="btn" href="/sabayan/play/">▶ Mag-host ng game</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-sabayan/">Rules at scoring</a></p>
<h2>Bago ang araw ng laro</h2>
<ul><li><b>Subukan muna sa bahay.</b> Buksan ang room sa laptop at sumali gamit ang sariling phone. Sapat na ang limang tanong para makita ang buong takbo.</li>
<li><b>Pagpasyahan ang tanong.</b> Sa halo-halong grupo, gamitin ang Ready-made sa Halo: madali sa simula at pahirap. Para sa lesson review, gumawa ng 5 hanggang 10 sariling tanong mula sa lesson at piliin ang Pareho.</li>
<li><b>Mag-sign in kung gagawa ng sariling tanong,</b> tapos pindutin ang I-save online. Mabubuksan ang set sa kahit anong laptop sa araw ng laro.</li>
<li><b>Tingnan ang lugar:</b> TV o projector na nababasa hanggang sa likod, at speaker kung gusto ninyo ng tunog.</li></ul>
<h2>Internet at Wi-Fi</h2>
<ul><li>Kailangan ng internet ng laptop at ng bawat phone. Hindi kailangang nasa iisang Wi-Fi.</li>
<li>Napakaliit ng data na gamit ng game: ilang maikling message lang sa bawat tanong. Puwede ang mobile data.</li>
<li>Kapag mahina ang church Wi-Fi dahil maraming phone, ipagamit ang mobile data sa players na mayroon nito, at ilagay ang laptop sa pinaka-stable na connection.</li>
<li>Kapag nag-reconnect ang laptop, itutuloy ang game kung saan ito huminto. Kapag na-disconnect ang isang phone, babalik ito dala ang score kapag binuksan ulit ang page.</li></ul>
<h2>30-minutong program</h2>
<table><tbody><tr><td><b>5 minuto</b></td><td>Ipakita ang lobby screen. Sasali ang lahat. Basahin nang malakas ang pangalan ng bawat pumapasok. Alisin ang pangalang hindi angkop sa church.</td></tr>
<tr><td><b>3 minuto</b></td><td>Ipaliwanag: isang beses lang sasagot, pinakamataas ang mabilis at tama, at walang magsasabi ng sagot. Tapat na laro: walang magse-search sa phone.</td></tr>
<tr><td><b>15 minuto</b></td><td>10 tanong, 20 segundo bawat isa. Pagkatapos ng bawat sagot, basahin ang Bible reference at magsabi ng isang pangungusap tungkol dito.</td></tr>
<tr><td><b>5 minuto</b></td><td>Final results at podium. Parangalan ang top three at ang nanalong team.</td></tr>
<tr><td><b>2 minuto</b></td><td>Tapusin sa verse ng lesson at panalangin.</td></tr></tbody></table>
<h2>Isa-isa o teams?</h2>
<ul><li><b>Isa-isa</b> ang bagay sa maliit na grupo, sa klase, o sa review bago ang quiz bee.</li>
<li><b>Isa-isa at teams</b> ang bagay sa youth night, camp at family day. Gamitin ang mga grupong mayroon na: cell groups, age groups, o boys at girls. Average ang score ng team, kaya hindi kailangang magkasindami ang teams.</li>
<li>Para sa kids, patabihin ang mas matandang player sa bawat bata, o maghati ang magkapares sa isang phone.</li></ul>
<h2>Paggawa ng magandang sariling tanong</h2>
<ul><li>Iklian ang tanong, para mabasa sa loob ng limang segundo sa phone.</li><li>Iklian ang bawat choice: pangalan, bilang, lugar, o ilang salita lang.</li><li>Gawing kapani-paniwala ang maling choices, pero huwag kailanman manlinlang.</li><li>Ilagay ang Bible reference. Lalabas ito kasama ng sagot, at nagiging lesson ang laro.</li><li>Ibatay ang bawat sagot sa malinaw na salita ng Biblia, para walang pagtatalo.</li></ul>
<h2>Pag-host online</h2>
<p>Sa online fellowship, i-share ang screen ng laptop sa video call ninyo. Bubuksan ng players ang <b>laro.dunong.org/j</b> sa phone, o sa ibang tab, at ita-type ang code. Lumalabas din ang tanong at choices sa bawat phone, kaya nakikita pa rin ito sa tamang oras ng player na mabagal ang video.</p>
<h2>Tips mula sa aktuwal na laro</h2>
<ul><li>Pindutin ang <b>F11</b> o ang ⛶ para sa full screen. Pindutin ang <b>Space</b> o <b>Enter</b> para sa susunod na step.</li><li>Pindutin ang 👥 para makita kung sino ang konektado, mag-alis ng pangalan, o i-lock ang room.</li><li>Gamitin ang <b>Maglaro ulit, parehong players</b> para sa second round na may bagong tanong. Hindi na kailangang sumali ulit.</li><li>Sinisikap ng game na magbigay ng tanong na hindi pa nalalaro sa laptop na iyon.</li><li>Magbigay ng maliit na prize sa nanalong team, hindi lang sa pinakamabilis na player, para tuloy ang laro ng lahat hanggang dulo.</li></ul>
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''')
G['paano-laruin-ang-bible-sino-ako'] = ('''
<p>Bible Sino Ako? is a guessing game with clues. The board shows clues about a hidden Bible person, one at a time, from hardest to easiest. Teams try to guess who it is as early as possible, because early guesses are worth more points. It works for Sunday School, youth night, family day and Bible study groups. Everything below uses the free <a href="/sinoako/">Bible Sino Ako?</a> board.</p>
<p><a class="btn" href="/sinoako/play/">▶ Open Bible Sino Ako?</a></p>
<h2>What you need</h2>
<ul><li>A laptop and a projector or TV. A phone works for small groups.</li><li>Two or more teams. Two to four teams work best.</li><li>A host who reads the clues and decides if an answer is right.</li></ul>
<h2>The rules</h2>
<ol><li>The board shows <b>Clue 1</b>. The clues sound like the person is talking: “I planted a vineyard.”</li>
<li>A team that knows the answer raises a hand. The host calls on the first team.</li>
<li>If the answer is right, the team gets points: <b>5 points after Clue 1, 4 after Clue 2, 3 after Clue 3, 2 after Clue 4, and 1 after Clue 5.</b></li>
<li>If the answer is wrong, that team cannot answer again on this question, and the next clue is shown for the other teams.</li>
<li>If nobody gets it after Clue 5, the answer is shown and nobody scores.</li>
<li>After all the questions, the team with the most points wins.</li></ol>
<h2>Sino Ako? and Ano Ako?</h2>
<p>In step 2 of the game page, choose <b>🙋 Sino Ako?</b> for Bible people, <b>📦 Ano Ako?</b> for things, places, events and animals (like Noah’s ark, the Red Sea or Pentecost), or <b>🔀 Both</b> for a mix.</p>
<h2>Raise hands or take turns</h2>
<ul><li><b>✋ Raise hands</b> (default): any team can answer after any clue. Fast and exciting for youth and adults.</li>
<li><b>🔄 Take turns</b>: Clue 1 goes to Team 1, Clue 2 to Team 2, and so on. A team can answer or say “Pass”. Best for kids, so the quick ones don’t answer every time.</li></ul>
<p>Choose this in <b>⚙ Settings</b> in step 3, together with the number of questions (5, 10, 15 or 20) and the level.</p>
<h2>How the host runs it</h2>
<ul><li>Press <b>Space</b> to show the next clue. After Clue 5, Space shows the answer. Then Space goes to the next question.</li>
<li>When a team answers, press their number (<b>1</b>, <b>2</b>, <b>3</b>…), then <b>Enter</b> if right or <b>X</b> if wrong. You can also tap the ✓ and ✗ buttons next to each team.</li>
<li>Made a mistake? Press <b>U</b> to undo.</li>
<li>Use <b>🖥 Two screens</b> so the TV shows only the clues, while your laptop also shows you the answer.</li></ul>
<h2>Your own questions</h2>
<p>The game has 200 ready-made questions in English and Tagalog, and new ones are added every month. To make your own (for example, about this month’s sermon series), press <b>Make your own</b> in step 2. Type the answer and 5 clues, from hardest to easiest. Make a free church or personal account to save them online and share them with other churches.</p>
<h2>Tips for good clues</h2>
<ul><li>Start with a true but less-known fact, and end with the most famous one.</li><li>Never write the answer inside a clue.</li><li>Use the Bible reference after each answer to share one short lesson.</li></ul>
<div class="verse">“Now we see through a glass, darkly; but then face to face.” (1 Corinthians 13:12)</div>
''', '''
<p>Ang Bible Sino Ako? ay hulaang may clues. Isa-isang ipapakita sa board ang clues tungkol sa isang nakatagong tao sa Biblia, mula pinakamahirap hanggang pinakamadali. Susubukan ng teams na hulaan kung sino siya nang pinakamaaga, dahil mas malaki ang points ng maagang hula. Bagay ito sa Sunday School, youth night, family day at Bible study groups. Lahat ng nasa ibaba ay gamit ang libreng <a href="/sinoako/">Bible Sino Ako?</a> board.</p>
<p><a class="btn" href="/sinoako/play/">▶ Buksan ang Bible Sino Ako?</a></p>
<h2>Ang kailangan</h2>
<ul><li>Laptop at projector o TV. Puwede ang phone sa maliit na grupo.</li><li>Dalawa o higit pang teams. Pinakamaganda ang dalawa hanggang apat.</li><li>Host na magbabasa ng clues at magpapasya kung tama ang sagot.</li></ul>
<h2>Ang rules</h2>
<ol><li>Lalabas sa board ang <b>Clue 1</b>. Parang ang tao mismo ang nagsasalita: “Nagtanim ako ng ubasan.”</li>
<li>Magtataas ng kamay ang team na alam ang sagot. Tatawagin ng host ang unang team.</li>
<li>Kung tama, may points ang team: <b>5 points sa Clue 1, 4 sa Clue 2, 3 sa Clue 3, 2 sa Clue 4, at 1 sa Clue 5.</b></li>
<li>Kung mali, hindi na makakasagot ulit ang team na iyon sa tanong na ito, at ipapakita ang susunod na clue para sa ibang teams.</li>
<li>Kung walang nakahula pagkatapos ng Clue 5, ipapakita ang sagot at walang makakakuha ng points.</li>
<li>Pagkatapos ng lahat ng tanong, panalo ang team na may pinakamaraming points.</li></ol>
<h2>Sino Ako? at Ano Ako?</h2>
<p>Sa step 2 ng game page, piliin ang <b>🙋 Sino Ako?</b> para sa mga tao sa Biblia, <b>📦 Ano Ako?</b> para sa bagay, lugar, pangyayari at hayop (gaya ng arko ni Noah, Red Sea o Pentecost), o <b>🔀 Pareho</b> para sa halo.</p>
<h2>Taas-kamay o salitan</h2>
<ul><li><b>✋ Taas-kamay</b> (default): puwedeng sumagot ang kahit anong team pagkatapos ng kahit anong clue. Mabilis at masaya para sa kabataan at matatanda.</li>
<li><b>🔄 Salitan</b>: ang Clue 1 ay para sa Team 1, ang Clue 2 sa Team 2, at iba pa. Puwedeng sumagot o magsabi ng “Pass” ang team. Bagay sa mga bata, para hindi palaging ang mabibilis ang sumasagot.</li></ul>
<p>Piliin ito sa <b>⚙ Settings</b> sa step 3, kasama ang bilang ng tanong (5, 10, 15 o 20) at ang level.</p>
<h2>Paano patakbuhin ng host</h2>
<ul><li>Pindutin ang <b>Space</b> para ipakita ang susunod na clue. Pagkatapos ng Clue 5, ipapakita ng Space ang sagot. Tapos, Space ulit para sa susunod na tanong.</li>
<li>Kapag sumagot ang isang team, pindutin ang numero nila (<b>1</b>, <b>2</b>, <b>3</b>…), tapos <b>Enter</b> kung tama o <b>X</b> kung mali. Puwede ring i-tap ang ✓ at ✗ sa tabi ng bawat team.</li>
<li>Nagkamali? Pindutin ang <b>U</b> para i-undo.</li>
<li>Gamitin ang <b>🖥 Two screens</b> para clues lang ang nasa TV, habang makikita mo rin ang sagot sa laptop mo.</li></ul>
<h2>Sariling tanong</h2>
<p>May 200 ready-made na tanong ang laro sa English at Tagalog, at may bagong idinadagdag bawat buwan. Para gumawa ng sarili (halimbawa, tungkol sa sermon series ngayong buwan), pindutin ang <b>Gumawa ng sarili</b> sa step 2. I-type ang sagot at 5 clue, mula pinakamahirap hanggang pinakamadali. Gumawa ng libreng church o personal na account para ma-save online at maibahagi sa ibang churches.</p>
<h2>Tips para sa magandang clues</h2>
<ul><li>Magsimula sa totoo pero hindi gaanong kilalang detalye, at tapusin sa pinakakilala.</li><li>Huwag isulat ang sagot sa loob ng clue.</li><li>Gamitin ang Bible reference pagkatapos ng bawat sagot para magbahagi ng maikling aral.</li></ul>
<div class="verse">“Now we see through a glass, darkly; but then face to face.” (1 Corinthians 13:12)</div>
''')
G['paano-maglaro-ng-bible-games-solo-mode'] = ('''
<p>Every Bible game on Dunong Laro has two modes. <b>Group Mode</b> is for a church group on a projector or TV. <b>Solo Mode</b> is for one person who wants to play alone on a phone, tablet or laptop: you read the question, type your answer, and the game checks it. It’s free, there’s no sign-up, and your best score stays on your device. Here’s how Solo Mode works in each game.</p>
<h2>How to start Solo Mode</h2>
<ol><li>Open one of the five Bible games: <a href="/bakbakan/play/#solo">Bible Bakbakan</a>, <a href="/quizbee/play/#solo">Bible Quiz Bee</a>, <a href="/climb/play/#solo">Bible Climb</a>, <a href="/henyo/play/#solo">Bible Henyo</a> or <a href="/sinoako/play/#solo">Bible Sino Ako?</a></li>
<li>At the top of the game page, choose <b>🙋 Solo Mode</b>. (<b>👥 Group Mode</b> is the projector game.)</li>
<li>Type your name if you like (it’s optional), choose the settings, then press <b>▶ Start</b>.</li>
<li>Type your answer in the box and press <b>✓ Answer</b> or Enter. English or Tagalog both work.</li></ol>
<p>The game gives you questions you haven’t played yet first, so the next game has fresh ones.</p>
<h2>Bible Bakbakan (Family Feud-style)</h2>
<ul><li><b>Set up:</b> choose who is playing (Everyone, Kids, Youth or Adults), a question pack, 3, 5 or 10 questions and the language.</li>
<li><b>Play:</b> each question has hidden top answers. Type a guess: a right one shows on the board with its points. Three wrong guesses end the question, and <b>🏳 Give up</b> shows the rest.</li>
<li><b>Tip:</b> one key word is often enough. “Donkey” finds “Jesus rode a donkey”, and a different verb form such as “nagwawagayway” still counts.</li>
<li>In Solo Mode the points are sample answers made by Dunong, not from a real survey.</li></ul>
<h2>Bible Quiz Bee</h2>
<ul><li><b>Set up:</b> choose the level (Easy, Average, Difficult, or Mix from Easy to Difficult), 10, 15 or 20 questions, and the timer: quiz-bee timing (15, 30 and 60 seconds), 15, 30 or 60 seconds for every question, or no timer.</li>
<li><b>Play:</b> tap the answer for multiple choice and true or false, or type it for identification. For multiple choice you can also type the letter.</li>
<li><b>Points:</b> Easy 1, Average 3, Difficult 5. <b>⏭ Skip</b> gives 0 points.</li>
<li>The Sword Drill round is only in Group Mode, because you need a Bible in your hands.</li></ul>
<h2>Bible Climb (Millionaire-style)</h2>
<ul><li><b>Set up:</b> choose the question language and turn the 30-second timer on or off.</li>
<li><b>Play:</b> answer 15 questions, one step each. Steps 1 to 5 are Easy, 6 to 10 Average and 11 to 15 Difficult. Tap A–D, or type the letter or the answer itself.</li>
<li><b>Safe steps:</b> step 5 (1,000 pts) and step 10 (32,000 pts). A wrong answer ends the climb, but you keep the points of the last safe step you passed. You can walk away at any time and keep what you have.</li>
<li><b>Lifelines, once each:</b> ½ 50:50 removes two wrong answers, 📖 Bible hint shows where in the Bible the answer is (plus 60 seconds when the timer is on), and 🔁 Other question gives you a new question at the same level.</li></ul>
<h2>Bible Henyo</h2>
<ul><li><b>Set up:</b> choose the level (Easy, Average, Difficult or Mix), one category or all, 5, 10 or 15 words, the time per word (1, 1½ or 2 minutes, or no timer) and whether the letter blanks are in English or Tagalog.</li>
<li><b>Play:</b> you see the category and a blank for each letter. Letters appear as time runs. Type your guess in English or Tagalog.</li>
<li><b>Points:</b> each word starts at 10. You lose 1 for each letter shown (by time or by 💡 Hint) and 2 for the 📖 Bible reference. A right guess always earns at least 1 point; Pass or running out of time earns 0.</li></ul>
<h2>Bible Sino Ako?</h2>
<ul><li><b>Set up:</b> choose Sino Ako? (Bible people), Ano Ako? (things, places, events and animals) or both, the level, 5, 10 or 15 questions, and the language of the clues.</li>
<li><b>Play:</b> Clue 1 shows first. Type your guess. Right on Clue 1 = 5 points, Clue 2 = 4, Clue 3 = 3, Clue 4 = 2, Clue 5 = 1.</li>
<li>A wrong guess shows the next clue. You can also press <b>➡ Next clue</b>, or <b>🏳 Give up</b> to see the answer.</li></ul>
<h2>Tips for typing answers</h2>
<ul><li>Short answers work best: type the name or the word.</li><li>Spelling doesn’t have to be perfect. Small typos are usually accepted.</li><li>English or Tagalog both work, like “Moses” or “Moises”.</li><li>Missed one? Read the Bible reference that shows after the answer. That’s where the learning happens.</li></ul>
<h2>Your score</h2>
<p>Your best score, your last game and how many games you’ve played show at the top of each Solo Mode setup. They are saved only on your device, so there’s no account and nothing to sign up for. On another phone, or after clearing your browser, the scores start over.</p>
<h2>Who Solo Mode is for</h2>
<ul><li>Kids and youth who want to practice before a church quiz bee or Bible game night.</li><li>Sunday School classes: the teacher can ask everyone to play at home and bring their best score.</li><li>Anyone who wants a short Bible review on the bus, at break time or before bed.</li></ul>
<p>Planning a daily habit? Read <a href="/guides/bible-quiz-sa-phone-para-sa-sarili/">Free Bible Quiz on Your Phone</a>.</p>
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''', '''
<p>May dalawang mode ang bawat Bible game sa Dunong Laro. Ang <b>Group Mode</b> ay para sa church group, sa projector o TV. Ang <b>Solo Mode</b> ay para sa isang tao na gustong maglaro nang mag-isa sa phone, tablet o laptop: babasahin mo ang tanong, ita-type ang sagot, at titingnan ng laro kung tama. Libre ito, walang sign-up, at naka-save sa device mo ang best score mo. Ganito ang Solo Mode sa bawat game.</p>
<h2>Paano simulan ang Solo Mode</h2>
<ol><li>Buksan ang isa sa limang Bible games: <a href="/bakbakan/play/#solo">Bible Bakbakan</a>, <a href="/quizbee/play/#solo">Bible Quiz Bee</a>, <a href="/climb/play/#solo">Bible Climb</a>, <a href="/henyo/play/#solo">Bible Henyo</a> o <a href="/sinoako/play/#solo">Bible Sino Ako?</a></li>
<li>Sa itaas ng game page, piliin ang <b>🙋 Solo Mode</b>. (Ang <b>👥 Group Mode</b> ay para sa projector.)</li>
<li>I-type ang pangalan mo kung gusto mo (optional ito), piliin ang settings, tapos pindutin ang <b>▶ Simulan</b>.</li>
<li>I-type ang sagot sa box at pindutin ang <b>✓ Sagot</b> o Enter. Puwede ang English o Tagalog.</li></ol>
<p>Inuuna ng laro ang mga tanong na hindi mo pa nalalaro, kaya bago ang tanong sa susunod mong laro.</p>
<h2>Bible Bakbakan (Family Feud-style)</h2>
<ul><li><b>I-set up:</b> piliin kung sino ang maglalaro (Everyone, Kids, Youth o Adults), ang question pack, 3, 5 o 10 tanong at ang wika.</li>
<li><b>Maglaro:</b> may nakatagong top sagot ang bawat tanong. Mag-type ng hula: lalabas sa board ang tamang hula kasama ang points nito. Tapos ang tanong kapag 3 na ang maling hula, at ipapakita ng <b>🏳 Sumuko</b> ang natitirang sagot.</li>
<li><b>Tip:</b> madalas sapat na ang isang key word. Lalabas ang “Jesus rode a donkey” kapag “donkey” ang tinype mo, at tama pa rin ang ibang anyo ng pandiwa gaya ng “nagwawagayway”.</li>
<li>Sa Solo Mode, sample na sagot ang points, gawa ng Dunong at hindi galing sa totoong survey.</li></ul>
<h2>Bible Quiz Bee</h2>
<ul><li><b>I-set up:</b> piliin ang level (Easy, Average, Difficult, o Mix mula Easy hanggang Difficult), 10, 15 o 20 tanong, at ang timer: quiz-bee timing (15, 30 at 60 segundo), 15, 30 o 60 segundo sa bawat tanong, o walang timer.</li>
<li><b>Maglaro:</b> i-tap ang sagot sa multiple choice at tama o mali, o i-type ito sa identification. Sa multiple choice, puwede ring i-type ang letra.</li>
<li><b>Points:</b> 1 ang Easy, 3 ang Average, 5 ang Difficult. 0 points ang <b>⏭ Laktawan</b>.</li>
<li>Sa Group Mode lang ang Sword Drill round, kasi kailangan mo ng Biblia na hawak mo.</li></ul>
<h2>Bible Climb (Millionaire-style)</h2>
<ul><li><b>I-set up:</b> piliin ang wika ng tanong at i-on o i-off ang 30-second timer.</li>
<li><b>Maglaro:</b> sagutin ang 15 tanong, isang hakbang bawat isa. Easy ang hakbang 1 hanggang 5, Average ang 6 hanggang 10 at Difficult ang 11 hanggang 15. I-tap ang A–D, o i-type ang letra o ang mismong sagot.</li>
<li><b>Safe steps:</b> hakbang 5 (1,000 pts) at hakbang 10 (32,000 pts). Kapag nagkamali, tapos na ang pag-akyat, pero iuuwi mo ang points ng huling safe step na nalampasan mo. Puwede kang tumigil anumang oras at iuwi ang hawak mo na.</li>
<li><b>Lifelines, tig-isang beses:</b> tinatanggal ng ½ 50:50 ang dalawang maling sagot, ipinapakita ng 📖 Bible hint kung saan sa Biblia makikita ang sagot (may dagdag na 60 segundo kapag naka-on ang timer), at bibigyan ka ng 🔁 Ibang tanong ng bagong tanong sa parehong level.</li></ul>
<h2>Bible Henyo</h2>
<ul><li><b>I-set up:</b> piliin ang level (Easy, Average, Difficult o Mix), isang kategorya o lahat, 5, 10 o 15 salita, ang oras bawat salita (1, 1½ o 2 minuto, o walang timer), at kung English o Tagalog ang blanks ng letra.</li>
<li><b>Maglaro:</b> makikita mo ang kategorya at may blank para sa bawat letra. May lumalabas na letra habang tumatakbo ang oras. I-type ang hula mo sa English o Tagalog.</li>
<li><b>Points:</b> 10 ang simula ng bawat salita. Bawas 1 sa bawat letrang lumabas (dahil sa oras o sa 💡 Hint) at bawas 2 sa 📖 Bible reference. May 1 point ka man lang kapag nahulaan mo; 0 kapag nag-Pass o naubos ang oras.</li></ul>
<h2>Bible Sino Ako?</h2>
<ul><li><b>I-set up:</b> piliin ang Sino Ako? (tao sa Biblia), Ano Ako? (bagay, lugar, pangyayari at hayop) o pareho, ang level, 5, 10 o 15 tanong, at ang wika ng clues.</li>
<li><b>Maglaro:</b> unang lalabas ang Clue 1. I-type ang hula mo. Tama sa Clue 1 = 5 points, Clue 2 = 4, Clue 3 = 3, Clue 4 = 2, Clue 5 = 1.</li>
<li>Kapag mali ang hula, lalabas ang susunod na clue. Puwede mo ring pindutin ang <b>➡ Susunod na clue</b>, o ang <b>🏳 Sumuko</b> para makita ang sagot.</li></ul>
<h2>Tips sa pag-type ng sagot</h2>
<ul><li>Mas mabuti ang maikling sagot: i-type lang ang pangalan o ang salita.</li><li>Hindi kailangang perpekto ang spelling. Kadalasang tinatanggap ang maliit na typo.</li><li>Puwede ang English o Tagalog, gaya ng “Moses” o “Moises”.</li><li>Nagkamali? Basahin ang Bible reference na lumalabas pagkatapos ng sagot. Doon ka matututo.</li></ul>
<h2>Ang score mo</h2>
<p>Makikita sa itaas ng setup ng bawat Solo Mode ang best score mo, ang huli mong laro at kung ilang beses ka nang naglaro. Sa device mo lang ito naka-save, kaya walang account at walang kailangang sign-up. Sa ibang phone, o kapag nilinis ang browser, magsisimula ulit ang scores.</p>
<h2>Para kanino ang Solo Mode</h2>
<ul><li>Kids at youth na gustong mag-practice bago ang church quiz bee o Bible game night.</li><li>Sunday School classes: puwedeng ipalaro ng teacher sa bahay at ipadala sa klase ang best score nila.</li><li>Kahit sinong gusto ng maikling Bible review sa biyahe, sa break o bago matulog.</li></ul>
<p>Gusto mo itong gawing araw-araw na habit? Basahin ang <a href="/guides/bible-quiz-sa-phone-para-sa-sarili/">Libreng Bible Quiz sa Phone</a>.</p>
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''')
G['bible-quiz-sa-phone-para-sa-sarili'] = ('''
<p>You don’t need a group to enjoy a Bible game. With Solo Mode on Dunong Laro, you can play a short Bible quiz on your own phone, tablet or laptop, any time. It’s free, with no app to install and no sign-up. Here’s a simple way to turn it into a daily Bible review.</p>
<p><a class="btn" href="/quizbee/play/#solo">▶ Start a Solo Quiz Bee</a></p>
<h2>Why a short daily review helps</h2>
<p>Bible facts stick when we see them again and again. A few minutes a day is easier to keep than one long session a week. Most questions also come with a Bible reference, so you can open your Bible and read the verse behind the answer.</p>
<h2>A 5-minute plan for the week</h2>
<ul><li><b>Monday:</b> Bible Quiz Bee, Easy, 10 questions.</li>
<li><b>Tuesday:</b> Bible Sino Ako?, 5 Bible people.</li>
<li><b>Wednesday:</b> Bible Henyo, 5 words.</li>
<li><b>Thursday:</b> Bible Quiz Bee, Average, 10 questions.</li>
<li><b>Friday:</b> Bible Bakbakan, 3 questions.</li>
<li><b>Saturday:</b> Bible Climb. How high can you go?</li>
<li><b>Sunday:</b> rest, or play together with your family after church in Group Mode.</li></ul>
<p>Each game remembers what you’ve already played and gives you new questions first. How each game works is in the <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Solo Mode guide</a>.</p>
<h2>For Sunday School teachers and youth leaders</h2>
<ul><li>Give a weekly challenge: “Play Bible Climb in Solo Mode and bring your best score next Sunday.”</li>
<li>Match the game to the lesson: Sino Ako? for a lesson about a Bible person, or Quiz Bee before your church quiz bee.</li>
<li>Scores stay on each player’s own device, so kids can just show their screen. There’s no class list or account to set up.</li>
<li>For a game the whole class plays together, switch to Group Mode on a projector or TV.</li></ul>
<h2>For families</h2>
<ul><li>Take turns on one phone and compare scores at dinner.</li>
<li>Let younger kids choose Easy, and older kids Average or Difficult.</li>
<li>After a hard question, read the Bible reference out loud together.</li></ul>
<h2>Good habits</h2>
<ul><li>Keep it short. One game is enough: the goal is to know God’s Word, not to beat a high score.</li>
<li>For kids, let an adult set the time limit. See <a href="/guides/ligtas-na-online-games-para-sa-bata/">Safe Online Games for Kids</a>.</li>
<li>When you miss a question, read the verse. That’s where the learning happens.</li></ul>
<div class="verse">“Thy word have I hid in mine heart, that I might not sin against thee.” (Psalm 119:11)</div>
''', '''
<p>Hindi mo kailangan ng grupo para mag-enjoy sa Bible game. Gamit ang Solo Mode ng Dunong Laro, puwede kang maglaro ng maikling Bible quiz sa sarili mong phone, tablet o laptop, anumang oras. Libre ito, walang app na ii-install at walang sign-up. Ganito ito gawing araw-araw na Bible review.</p>
<p><a class="btn" href="/quizbee/play/#solo">▶ Simulan ang Solo Quiz Bee</a></p>
<h2>Bakit nakakatulong ang maikling review araw-araw</h2>
<p>Mas natatandaan natin ang Bible facts kapag paulit-ulit natin itong nakikita. Mas madaling ituloy ang ilang minuto araw-araw kaysa sa isang mahabang session bawat linggo. May Bible reference din ang karamihan ng tanong, kaya puwede mong buksan ang Biblia mo at basahin ang talata sa likod ng sagot.</p>
<h2>5-minutong plano para sa isang linggo</h2>
<ul><li><b>Lunes:</b> Bible Quiz Bee, Easy, 10 tanong.</li>
<li><b>Martes:</b> Bible Sino Ako?, 5 tao sa Biblia.</li>
<li><b>Miyerkules:</b> Bible Henyo, 5 salita.</li>
<li><b>Huwebes:</b> Bible Quiz Bee, Average, 10 tanong.</li>
<li><b>Biyernes:</b> Bible Bakbakan, 3 tanong.</li>
<li><b>Sabado:</b> Bible Climb. Gaano kataas ang kaya mo?</li>
<li><b>Linggo:</b> pahinga, o maglaro kasama ang pamilya pagkatapos ng service gamit ang Group Mode.</li></ul>
<p>Naaalala ng bawat game ang nalaro mo na at inuuna ang bagong tanong. Nasa <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">gabay sa Solo Mode</a> kung paano laruin ang bawat isa.</p>
<h2>Para sa Sunday School teachers at youth leaders</h2>
<ul><li>Magbigay ng weekly challenge: “Laruin ang Bible Climb sa Solo Mode at dalhin ang best score mo sa susunod na Linggo.”</li>
<li>Itugma ang game sa lesson: Sino Ako? para sa lesson tungkol sa isang tao sa Biblia, o Quiz Bee bago ang church quiz bee ninyo.</li>
<li>Nasa sariling device ng bawat player ang score, kaya ipakita lang ng kids ang screen nila. Walang class list o account na kailangang i-set up.</li>
<li>Para sa larong sabay-sabay ang buong klase, lumipat sa Group Mode sa projector o TV.</li></ul>
<h2>Para sa pamilya</h2>
<ul><li>Magsalitan sa iisang phone at ikumpara ang scores sa hapunan.</li>
<li>Easy ang piliin ng maliliit na bata, at Average o Difficult ang mas malalaki.</li>
<li>Pagkatapos ng mahirap na tanong, sabay-sabay na basahin nang malakas ang Bible reference.</li></ul>
<h2>Magandang habits</h2>
<ul><li>Gawing maikli. Sapat na ang isang laro: ang layunin ay makilala ang Salita ng Diyos, hindi lang talunin ang high score.</li>
<li>Para sa kids, hayaang magtakda ng oras ang isang adult. Basahin ang <a href="/guides/ligtas-na-online-games-para-sa-bata/">Ligtas na Online Games para sa Bata</a>.</li>
<li>Kapag nagkamali, basahin ang talata. Doon ka matututo.</li></ul>
<div class="verse">“Thy word have I hid in mine heart, that I might not sin against thee.” (Psalm 119:11)</div>
''')
G['paano-gamitin-ang-phone-remote-sa-bible-games'] = ('''
<p>In <b>Group Mode</b>, the laptop is connected to the TV or projector so everyone can see the game. With the <b>📱 Phone remote</b>, your phone becomes the host’s screen: the answers and the host buttons show only on your phone, and the TV shows only what the players should see. No more turning the laptop away so the answers stay hidden. It works in all five Bible games, and it’s free, with no app to install and no sign-up.</p>
<h2>What you need</h2>
<ul><li>A laptop or computer connected to the TV or projector.</li>
<li>A phone with a camera. No camera? You can type a code instead.</li>
<li>Internet on both. Wi-Fi or mobile data both work, and they don’t have to be on the same Wi-Fi.</li></ul>
<h2>How to set it up</h2>
<ol><li>On the laptop, open one of the five Bible games: <a href="/bakbakan/play/">Bible Bakbakan</a>, <a href="/quizbee/play/">Bible Quiz Bee</a>, <a href="/climb/play/">Bible Climb</a>, <a href="/henyo/play/">Bible Henyo</a> or <a href="/sinoako/play/">Bible Sino Ako?</a> Choose <b>👥 Group Mode</b>, set up the game and press <b>Start</b>.</li>
<li>Press <b>📱 Phone remote</b> in the host buttons. A QR code and a 6-letter code will show.</li>
<li>Scan the QR code with your phone’s camera. No QR scanner? On your phone, open <a href="/r/">laro.dunong.org/r</a> and type the code.</li>
<li>When the laptop shows <b>📱 Phone linked</b>, show the laptop on the TV. Run the game from your phone.</li></ol>
<div class="box"><b>Tip:</b> scan the code before you show the laptop on the TV, so only your phone can link. Only one phone can link to a laptop at a time.</div>
<h2>What the host sees on the phone</h2>
<ul><li><b>Bible Bakbakan:</b> every answer on the board, even the hidden ones, plus the buttons to reveal answers, give a strike and add points to a team. The TV shows an answer only when you reveal it.</li>
<li><b>Bible Quiz Bee:</b> the right answer is marked on your phone, with the timer and the score buttons for each team. The TV shows the question and the timer, without the answer.</li>
<li><b>Bible Climb:</b> the right answer has a gold outline on your phone, with the lifelines and <b>Final answer</b>. The answer the player picks shows on the TV too.</li>
<li><b>Bible Henyo:</b> your phone shows the secret word before the timer starts, so you can show it to the partner. The TV shows the word only after you press the button to start the timer, when the guesser’s back is turned to the screen. You also press <b>✓ Nahulaan</b> on your phone.</li>
<li><b>Bible Sino Ako?:</b> the answer and its Bible reference are in a box on your phone that the TV doesn’t show (scroll down if you don’t see it), with the buttons for the next clue and for ✓ right or ✗ wrong for each team.</li></ul>
<h2>How to end it</h2>
<ul><li>On the laptop, press <b>Back to laptop</b>.</li>
<li>Or on the phone, press <b>✕</b> on the small bar at the top, then confirm.</li></ul>
<p>Either way, the laptop gets the host buttons back and you can carry on with the game there.</p>
<h2>If something goes wrong</h2>
<ul><li><b>The laptop keeps saying “Waiting for your phone…”:</b> check that the phone has internet, then scan again or type the code at <a href="/r/">laro.dunong.org/r</a>.</li>
<li><b>“This laptop code was not found”:</b> the QR code must still be open on the laptop. Press 📱 Phone remote again for a new code.</li>
<li><b>“Another phone is already linked”:</b> on the laptop, press Back to laptop, then make a new code for this phone.</li>
<li><b>The phone says “Reconnecting…”:</b> the internet dropped for a moment. Wait a few seconds. If the laptop can no longer be reached, make a new QR code on the laptop and scan it again.</li>
<li><b>It won’t link at all:</b> some school, office or church Wi-Fi blocks this kind of connection. Try mobile data on the phone, or share your phone’s hotspot with the laptop.</li>
<li><b>Keep the phone awake:</b> if the phone locks or you switch to another app, the link may drop. It reconnects when you come back.</li>
<li><b>No internet?</b> Group Mode still works on the laptop alone, like before.</li></ul>
<h2>Is it safe?</h2>
<p>There’s no account and nothing to sign up for. Each code is new, and only one phone can link to it. The phone and the laptop link through free public services: PeerJS for a direct link, and public relay servers when a direct link can’t be made, like on mobile data or a strict Wi-Fi. Only the game itself is sent between them.</p>
<p>New to the games? Read <a href="/guides/paano-maglaro-ng-bible-family-feud/">How to Play Bible Family Feud in Church</a> or <a href="/guides/paano-gumawa-ng-bible-quiz-bee/">How to Run a Bible Quiz Bee in Church</a>.</p>
<div class="verse">“Let all things be done decently and in order.” (1 Corinthians 14:40)</div>
''', '''
<p>Sa <b>Group Mode</b>, nakakabit ang laptop sa TV o projector para makita ng lahat ang laro. Sa <b>📱 Phone remote</b>, ang phone mo ang nagiging screen ng host: sa phone mo lang lalabas ang sagot at ang host buttons, at sa TV, ang makikita lang ay ang para sa players. Hindi mo na kailangang italikod ang laptop para hindi makita ang sagot. Gumagana ito sa limang Bible games, libre, walang app na ii-install at walang sign-up.</p>
<h2>Ano ang kailangan</h2>
<ul><li>Laptop o computer na nakakabit sa TV o projector.</li>
<li>Phone na may camera. Walang camera? Puwede ring i-type ang code.</li>
<li>Internet sa dalawa. Puwede ang Wi-Fi o mobile data, at hindi kailangang iisang Wi-Fi ang gamit nila.</li></ul>
<h2>Paano i-set up</h2>
<ol><li>Sa laptop, buksan ang isa sa limang Bible games: <a href="/bakbakan/play/">Bible Bakbakan</a>, <a href="/quizbee/play/">Bible Quiz Bee</a>, <a href="/climb/play/">Bible Climb</a>, <a href="/henyo/play/">Bible Henyo</a> o <a href="/sinoako/play/">Bible Sino Ako?</a> Piliin ang <b>👥 Group Mode</b>, i-set up ang laro, tapos pindutin ang <b>Simulan</b>.</li>
<li>Pindutin ang <b>📱 Phone remote</b> sa host buttons. Lalabas ang QR code at isang 6-letter code.</li>
<li>I-scan ang QR code gamit ang camera ng phone mo. Walang QR scanner? Sa phone, buksan ang <a href="/r/">laro.dunong.org/r</a> at i-type ang code.</li>
<li>Kapag lumabas sa laptop ang <b>📱 Naka-link ang phone</b>, i-project na ang laptop sa TV. Sa phone mo na patakbuhin ang laro.</li></ol>
<div class="box"><b>Tip:</b> i-scan muna ang code bago i-project ang laptop sa TV, para phone mo lang ang maka-link. Isang phone lang ang puwedeng maka-link sa isang laptop.</div>
<h2>Ano ang makikita ng host sa phone</h2>
<ul><li><b>Bible Bakbakan:</b> lahat ng sagot sa board, kahit ang nakatago pa, at ang buttons para i-reveal ang sagot, magbigay ng strike at magdagdag ng points sa team. Sa TV, lalabas lang ang sagot kapag ni-reveal mo.</li>
<li><b>Bible Quiz Bee:</b> may marka sa phone mo ang tamang sagot, kasama ang timer at ang score buttons ng bawat team. Sa TV, ang tanong at timer lang, walang sagot.</li>
<li><b>Bible Climb:</b> may gold na outline sa phone mo ang tamang sagot, kasama ang lifelines at <b>Final answer</b>. Lalabas din sa TV ang sagot na pinili ng player.</li>
<li><b>Bible Henyo:</b> makikita sa phone mo ang salita bago magsimula ang oras, kaya puwede mo itong ipakita sa partner. Sa TV, lalabas lang ang salita kapag pinindot mo na ang button para simulan ang oras, habang nakatalikod na sa screen ang manghuhula. Sa phone mo rin pipindutin ang <b>✓ Nahulaan</b>.</li>
<li><b>Bible Sino Ako?:</b> nasa box sa phone mo ang sagot at ang Bible reference nito, at hindi ito lumalabas sa TV (i-scroll pababa kung hindi mo makita). Nandiyan din ang buttons para sa susunod na clue at ang ✓ tama o ✗ mali para sa bawat team.</li></ul>
<h2>Paano tapusin</h2>
<ul><li>Sa laptop, pindutin ang <b>Ibalik sa laptop</b>.</li>
<li>O sa phone, pindutin ang <b>✕</b> sa maliit na bar sa itaas, tapos kumpirmahin.</li></ul>
<p>Alinman dito, babalik sa laptop ang host buttons at doon mo na itutuloy ang laro.</p>
<h2>Kapag may problema</h2>
<ul><li><b>“Hinihintay ang phone mo…” lang ang nasa laptop:</b> tingnan kung may internet ang phone, tapos i-scan ulit o i-type ang code sa <a href="/r/">laro.dunong.org/r</a>.</li>
<li><b>“Hindi makita ang laptop na may ganitong code”:</b> dapat bukas pa ang QR code sa laptop. Pindutin ulit ang 📱 Phone remote para sa bagong code.</li>
<li><b>“May ibang phone nang naka-link”:</b> sa laptop, pindutin ang Ibalik sa laptop, tapos gumawa ng bagong code para sa phone na ito.</li>
<li><b>“Kumokonekta ulit…” ang nasa phone:</b> nawalan sandali ng internet. Maghintay ng ilang segundo. Kapag hindi na maabot ang laptop, gumawa ulit ng QR code sa laptop at i-scan ulit.</li>
<li><b>Ayaw talagang mag-link:</b> may ilang Wi-Fi sa school, office o church na nagba-block ng ganitong connection. Subukan ang mobile data sa phone, o i-share ang hotspot ng phone mo sa laptop.</li>
<li><b>Huwag hayaang mag-lock ang phone:</b> kapag nag-lock ang phone o lumipat ka sa ibang app, baka maputol ang link. Kokonekta ulit ito pagbalik mo.</li>
<li><b>Walang internet?</b> Gumagana pa rin ang Group Mode sa laptop lang, gaya ng dati.</li></ul>
<h2>Ligtas ba ito?</h2>
<p>Walang account at walang kailangang sign-up. Bago ang bawat code, at isang phone lang ang puwedeng maka-link dito. Nagli-link ang phone at laptop gamit ang libreng public services: PeerJS para sa direktang link, at public relay servers kapag hindi puwede ang direkta, gaya sa mobile data o mahigpit na Wi-Fi. Ang laro lang ang ipinapasa sa pagitan nila.</p>
<p>Bago ka sa games? Basahin ang <a href="/guides/paano-maglaro-ng-bible-family-feud/">Paano Maglaro ng Bible Family Feud sa Church</a> o ang <a href="/guides/paano-gumawa-ng-bible-quiz-bee/">Paano Magpatakbo ng Bible Quiz Bee sa Church</a>.</p>
<div class="verse">“Let all things be done decently and in order.” (1 Corinthians 14:40)</div>
''')
G['paano-gamitin-ang-bible-pa-quiz'] = ('''
<p>Bible Pa-Quiz makes a Bible question you can post in your church’s Facebook group or page in under a minute. Every post says <b>Tanong ng Araw — i-comment ang sagot mo!</b>, so members know exactly what to do: answer in the comments. Every question has 2 photos, the Question and the Answer. It’s free, with no app and no sign-up.</p>
<p><a class="btn" href="/pa-quiz/play/">▶ Open Bible Pa-Quiz</a></p>
<h2>Step by step</h2>
<ol><li><b>Choose a format.</b> Pick one of the 11 formats below, or <b>All formats (mixed)</b> to get a different kind of question each time.</li>
<li><b>Narrow it down if you want.</b> Choose a category (for example, Life of Jesus or the Prophets), a level (Easy, Average or Difficult) and the question language (Tagalog or English). Leave them on All for the widest choice.</li>
<li><b>Press 🎲 Random na Tanong.</b> Don’t like it? Press it again. <b>↩ Previous</b> brings back the last one.</li>
<li><b>Choose a template.</b> There are 12, from Neon Night to Editorial and Dunong Gold. Pick 4:5 portrait for the FB feed (it fills more of the screen) or 1:1 square. Type your group’s name if you want it on the post.</li>
<li><b>Download or share.</b> <b>📤 Share to FB</b> opens your phone’s share menu; choose Facebook, then pick your group. The caption is copied for you, so just paste it. Pa-Quiz first asks what to share: <b>Question only</b>, <b>Answer only</b> or <b>Both</b>. On a laptop, the photo downloads and a short guide shows how to post it.</li>
<li><b>Share the Answer later.</b> After you share a Question only, it waits in <b>⏳ Answers to post</b> at the top of the maker, even if you close the page. A few hours later or tomorrow, tap <b>📤 Share the Answer</b>. The Answer photo shows the right answer, the Bible reference and a short note, with its own caption. Want a reminder? Tap <b>📅</b> and choose tonight at 7 PM, in 3 hours or tomorrow at 7 AM; your phone’s calendar opens with the event ready to save. It’s optional, and you can turn it off.</li></ol>
<h2>Facebook or Instagram?</h2>
<p>Under <b>Where will you post?</b>, choose Facebook or Instagram. <b>Facebook:</b> share the <b>Question only</b>; the photo says <b>✋ I-COMMENT ANG SAGOT MO! Sagot mamaya 👀</b>. Facebook shows a 2-photo post side by side, so sharing both at once would show the answer right away. <b>Instagram:</b> share <b>Both</b>. Instagram turns 2 photos into a swipe post, and photo 1 says <b>✋ SAGUTIN MUNA BAGO MAG-SWIPE!</b></p>
<h2>The 11 formats and how people answer</h2>
<table><tbody>
<tr><td><b>🅰️ Pa-Quiz (A/B/C/D)</b></td><td>Comment the letter: “B”. The fastest to answer, so it usually gets the most comments.</td></tr>
<tr><td><b>✅ Tama o Mali?</b></td><td>Comment “Tama” or “Mali”. Invite people to add why.</td></tr>
<tr><td><b>🕵️ Sino Ako?</b></td><td>Three clues; comment the name.</td></tr>
<tr><td><b>📦 Ano Ako?</b></td><td>Three clues about a thing, place or event; comment what it is.</td></tr>
<tr><td><b>📖 Kumpletuhin ang Verse</b></td><td>Comment the missing word. Good for memory verses.</td></tr>
<tr><td><b>🔢 Ilan?</b></td><td>Comment a number.</td></tr>
<tr><td><b>😄 Emoji Bible</b></td><td>A Bible story in emojis; comment the story. Very popular with kids and youth.</td></tr>
<tr><td><b>🔤 Ayusin ang Letra</b></td><td>Scrambled letters with a hint; comment the word.</td></tr>
<tr><td><b>📚 Anong Book?</b></td><td>Comment the book of the Bible.</td></tr>
<tr><td><b>📊 Hulaan ang Kulang</b></td><td>Family Feud style: every top answer is on the board except one. Comment the hidden answer. Questions come from Bible Bakbakan.</td></tr>
<tr><td><b>⚡ Quick Tanong</b></td><td>Comment a short answer.</td></tr>
</tbody></table>
<h2>Changing the words</h2>
<p>Open <b>✏️ Edit the text on this post</b> to change the question, the choices, the answer, the note or the reference. Your changes show on the image and in the caption right away. They are not saved, so press <b>Back to the original text</b> to undo them.</p>
<h2>Where the questions come from</h2>
<p>There are more than 1,400 questions. Every Bible question has a Bible reference. Many come from the other Dunong Laro Bible games (Bible Climb, Bible Quiz Bee, Bible Sino Ako?, Bible Henyo and Bible Bakbakan), so when those games get their monthly new questions, Pa-Quiz gets them too. All questions follow the 66 books of the Bible. Hulaan ang Kulang uses Bible Bakbakan’s answers, which are sample answers written by Dunong, not a real survey.</p>
<h2>The “posted” list</h2>
<p>When you download, share or copy a post, that question is marked as posted <b>on your device</b>, and the randomizer gives you fresh questions first. Nothing is sent to a server, and there is no account. You can clear the list with <b>Reset posted list</b>.</p>
<p>Want more comments? Read <a href="/guides/paano-dumami-ang-comments-sa-church-fb-group/">10 tips for more comments in your church FB group</a> and the <a href="/guides/bible-tanong-ng-araw-posting-plan/">4-week posting plan</a>.</p>
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''', '''
<p>Gumagawa ang Bible Pa-Quiz ng Bible question na puwede mong i-post sa FB group o page ng church ninyo sa loob ng isang minuto. Nakasulat sa bawat post ang <b>Tanong ng Araw — i-comment ang sagot mo!</b>, kaya alam agad ng members ang gagawin: sumagot sa comments. May 2 photo ang bawat tanong, ang Tanong at ang Sagot. Libre, walang app at walang sign-up.</p>
<p><a class="btn" href="/pa-quiz/play/">▶ Buksan ang Bible Pa-Quiz</a></p>
<h2>Step by step</h2>
<ol><li><b>Pumili ng format.</b> Pumili sa 11 format sa ibaba, o <b>Lahat ng format (halo-halo)</b> para iba-iba ang lalabas na tanong.</li>
<li><b>Paliitin kung gusto mo.</b> Pumili ng category (hal. Buhay ni Jesus o Mga Propeta), level (Easy, Average o Difficult) at wika ng tanong (Tagalog o English). Iwan sa Lahat para pinakamaraming pagpipilian.</li>
<li><b>Pindutin ang 🎲 Random na Tanong.</b> Ayaw mo? Pindutin ulit. Ibinabalik ng <b>↩ Nakaraan</b> ang huling tanong.</li>
<li><b>Pumili ng template.</b> May 12, mula Neon Night hanggang Editorial at Dunong Gold. Piliin ang 4:5 patayo para sa FB feed (mas malaki sa screen) o 1:1 square. I-type ang pangalan ng group ninyo kung gusto mo itong makita sa post.</li>
<li><b>I-download o i-share.</b> Binubuksan ng <b>📤 I-share sa FB</b> ang share menu ng phone mo; piliin ang Facebook, tapos ang group mo. Naka-copy na ang caption, kaya i-paste mo na lang. Itatanong muna ng Pa-Quiz kung ano ang ise-share: <b>Tanong lang</b>, <b>Sagot lang</b> o <b>Pareho</b>. Sa laptop, mada-download ang photo at may maikling gabay kung paano ito i-post.</li>
<li><b>I-share ang Sagot mamaya.</b> Pagka-share ng Tanong lang, maghihintay ito sa <b>⏳ Sagot na hindi pa nai-post</b> sa itaas ng maker, kahit isara mo ang page. Pagkalipas ng ilang oras o bukas, pindutin ang <b>📤 I-share ang Sagot</b>. Nasa Sagot photo ang tamang sagot, ang Bible reference at maikling note, at may sarili itong caption. Gusto mo ng paalala? Pindutin ang <b>📅</b> at piliin ang mamayang 7 PM, sa loob ng 3 oras o bukas ng 7 AM; bubukas ang calendar ng phone mo na handa nang i-save ang event. Optional ito, at puwedeng i-off.</li></ol>
<h2>Facebook o Instagram?</h2>
<p>Sa <b>Saan ipo-post?</b>, piliin ang Facebook o Instagram. <b>Facebook:</b> i-share ang <b>Tanong lang</b>; nakasulat sa photo ang <b>✋ I-COMMENT ANG SAGOT MO! Sagot mamaya 👀</b>. Magkatabing ipinapakita ng Facebook ang 2 photo ng isang post, kaya kapag sabay na-share, makikita agad ang sagot. <b>Instagram:</b> i-share ang <b>Pareho</b>. Ginagawang swipe post ng Instagram ang 2 photo, at nakasulat sa photo 1 ang <b>✋ SAGUTIN MUNA BAGO MAG-SWIPE!</b></p>
<h2>Ang 11 format at paano sasagot ang mga tao</h2>
<table><tbody>
<tr><td><b>🅰️ Pa-Quiz (A/B/C/D)</b></td><td>I-comment ang letter: “B”. Pinakamabilis sagutin, kaya kadalasan ito ang may pinakamaraming comments.</td></tr>
<tr><td><b>✅ Tama o Mali?</b></td><td>I-comment ang “Tama” o “Mali”. Hikayatin silang idagdag kung bakit.</td></tr>
<tr><td><b>🕵️ Sino Ako?</b></td><td>Tatlong clue; i-comment ang pangalan.</td></tr>
<tr><td><b>📦 Ano Ako?</b></td><td>Tatlong clue tungkol sa bagay, lugar o pangyayari; i-comment kung ano ito.</td></tr>
<tr><td><b>📖 Kumpletuhin ang Verse</b></td><td>I-comment ang nawawalang salita. Bagay sa memory verses.</td></tr>
<tr><td><b>🔢 Ilan?</b></td><td>I-comment ang number.</td></tr>
<tr><td><b>😄 Emoji Bible</b></td><td>Bible story sa emojis; i-comment ang kuwento. Paborito ng kids at kabataan.</td></tr>
<tr><td><b>🔤 Ayusin ang Letra</b></td><td>Ginulong letra na may hint; i-comment ang salita.</td></tr>
<tr><td><b>📚 Anong Book?</b></td><td>I-comment ang aklat ng Biblia.</td></tr>
<tr><td><b>📊 Hulaan ang Kulang</b></td><td>Family Feud style: nasa board ang lahat ng top answers maliban sa isa. I-comment ang nakatagong sagot. Galing ang mga tanong sa Bible Bakbakan.</td></tr>
<tr><td><b>⚡ Quick Tanong</b></td><td>I-comment ang maikling sagot.</td></tr>
</tbody></table>
<h2>Pagpalit ng salita</h2>
<p>Buksan ang <b>✏️ I-edit ang text ng post na ito</b> para palitan ang tanong, ang choices, ang sagot, ang note o ang reference. Lalabas agad sa image at sa caption ang binago mo. Hindi ito sine-save, kaya pindutin ang <b>Ibalik sa original</b> para ibalik.</p>
<h2>Saan galing ang mga tanong</h2>
<p>Mahigit 1,400 tanong. May Bible reference ang bawat Bible question. Marami ang galing sa ibang Bible games ng Dunong Laro (Bible Climb, Bible Quiz Bee, Bible Sino Ako?, Bible Henyo at Bible Bakbakan), kaya kapag nadagdagan ng bagong tanong ang mga ito bawat buwan, nadadagdagan din ang Pa-Quiz. Lahat ng tanong ay ayon sa 66 na aklat ng Biblia. Sa Hulaan ang Kulang, galing ang mga sagot sa Bible Bakbakan: sample answers ito na isinulat ng Dunong, hindi totoong survey.</p>
<h2>Ang listahan ng “nai-post na”</h2>
<p>Kapag nag-download, nag-share o nag-copy ka ng post, mamarkahan ang tanong na nai-post na <b>sa device mo</b>, at uunahin ng randomizer ang mga bagong tanong. Walang ipinapadala sa server at walang account. Puwedeng i-clear ang listahan gamit ang <b>I-reset ang nai-post</b>.</p>
<p>Gusto mo ng mas maraming comments? Basahin ang <a href="/guides/paano-dumami-ang-comments-sa-church-fb-group/">10 tips para dumami ang comments sa church FB group</a> at ang <a href="/guides/bible-tanong-ng-araw-posting-plan/">4-week na posting plan</a>.</p>
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''')
G['paano-dumami-ang-comments-sa-church-fb-group'] = ('''
<p>A church FB group comes alive when members talk, not just scroll. A simple Bible question every day is one of the easiest ways to get people commenting, and it keeps God’s Word in front of them during the week. Here are 10 practical tips, with free posts from <a href="/pa-quiz/">Bible Pa-Quiz</a>.</p>
<h2>1. Ask a real question</h2>
<p>People comment when the answer takes a few seconds and they feel they might know it. Start with Easy questions and multiple choice (Pa-Quiz A/B/C/D), then mix in harder ones.</p>
<h2>2. Say exactly how to answer</h2>
<p>“I-comment ang letter ng sagot mo!” works better than “What do you think?” Every Pa-Quiz post tells people what to type: a letter, Tama or Mali, a name or a number.</p>
<h2>3. Post at the same time every day</h2>
<p>A daily habit (“Tanong ng Araw”) teaches members to look for it. Early morning, lunch break and evening are common times; watch which one gets the most comments in your group.</p>
<h2>4. Post the answer as a second post</h2>
<p>Don’t answer in the comments. Share the Question only, then the Answer photo a few hours later or the next day: Pa-Quiz keeps it ready for you. Everyone gets time to try, and the answer post gets its own comments: “Tama ako!” (On Instagram, a 2-photo swipe post works too.)</p>
<h2>5. Reply to comments</h2>
<p>A quick “Ayos!” or a heart on the first answers shows people that someone is reading. Be kind to wrong answers. Never make fun of anyone: the goal is learning, not winning.</p>
<h2>6. Change the format</h2>
<p>Use different formats on different days: Emoji Bible, Sino Ako?, Kumpletuhin ang Verse, Ayusin ang Letra. Variety keeps it fresh. The <a href="/guides/bible-tanong-ng-araw-posting-plan/">4-week posting plan</a> has a ready schedule.</p>
<h2>7. Ask for the verse too</h2>
<p>Add “Sagot + verse!” to the caption now and then. Members open their Bibles, and the comments are harder to copy.</p>
<h2>8. Avoid “engagement bait”</h2>
<p>Facebook shows fewer people posts that only ask for reactions or set words, like “React ❤️ for A, 😮 for B”, “Comment AMEN”, or “Share if you love Jesus”. A real question with a real answer is fine. Keep your posts as genuine questions.</p>
<h2>9. Make it look good on a phone</h2>
<p>Most members see your post on a phone. Use the 4:5 portrait size, keep text short, and pick a template with strong contrast. Pa-Quiz templates are made for this.</p>
<h2>10. Let members take turns</h2>
<p>Ask a youth member to post the Tanong ng Araw for a week. Pa-Quiz needs no account, so anyone can make the post on their phone.</p>
<div class="verse">“And let us consider one another to provoke unto love and to good works.” (Hebrews 10:24)</div>
''', '''
<p>Buhay ang church FB group kapag nag-uusap ang members, hindi lang nag-i-scroll. Isa sa pinakamadaling paraan para mag-comment ang mga tao ay ang simpleng Bible question araw-araw, at napapaalala rin nito ang Salita ng Diyos sa buong linggo. Narito ang 10 praktikal na tips, gamit ang libreng posts mula sa <a href="/pa-quiz/">Bible Pa-Quiz</a>.</p>
<h2>1. Magtanong ng totoong tanong</h2>
<p>Nagco-comment ang mga tao kapag ilang segundo lang ang sagot at pakiramdam nila ay alam nila ito. Magsimula sa Easy at multiple choice (Pa-Quiz A/B/C/D), tapos isingit ang mas mahihirap.</p>
<h2>2. Sabihin kung paano sasagot</h2>
<p>Mas epektibo ang “I-comment ang letter ng sagot mo!” kaysa “Ano sa tingin ninyo?” Sinasabi ng bawat Pa-Quiz post kung ano ang ita-type: letter, Tama o Mali, pangalan o number.</p>
<h2>3. Mag-post sa parehong oras araw-araw</h2>
<p>Natututo ang members na abangan ang araw-araw na “Tanong ng Araw”. Karaniwang oras ang umaga, tanghalian at gabi; tingnan kung alin ang may pinakamaraming comments sa group ninyo.</p>
<h2>4. Hiwalay na post ang sagot</h2>
<p>Huwag sumagot sa comments. I-share ang Tanong lang, tapos ang Sagot photo pagkalipas ng ilang oras o kinabukasan: nakahanda ito sa Pa-Quiz. May oras ang lahat na sumubok, at may sariling comments ang answer post: “Tama ako!” (Sa Instagram, puwede rin ang 2-photo swipe post.)</p>
<h2>5. Sagutin ang comments</h2>
<p>Ipinapakita ng mabilis na “Ayos!” o heart sa mga unang sagot na may nagbabasa. Maging mabait sa maling sagot. Huwag pagtawanan ang kahit sino: pag-aaral ang layunin, hindi panalo.</p>
<h2>6. Palitan ang format</h2>
<p>Iba-ibang format sa iba-ibang araw: Emoji Bible, Sino Ako?, Kumpletuhin ang Verse, Ayusin ang Letra. Mas fresh kapag iba-iba. May ready na schedule ang <a href="/guides/bible-tanong-ng-araw-posting-plan/">4-week na posting plan</a>.</p>
<h2>7. Hingin din ang verse</h2>
<p>Paminsan-minsan, idagdag sa caption ang “Sagot + verse!” Bubuksan ng members ang Biblia nila, at mas mahirap kopyahin ang comments.</p>
<h2>8. Iwasan ang “engagement bait”</h2>
<p>Mas kaunti ang pinapakitaan ng Facebook ng posts na reactions o partikular na salita lang ang hinihingi, gaya ng “React ❤️ kung A, 😮 kung B”, “Comment AMEN” o “I-share kung mahal mo si Jesus”. Ayos lang ang totoong tanong na may totoong sagot. Panatilihing totoong tanong ang posts mo.</p>
<h2>9. Gawing maganda sa phone</h2>
<p>Sa phone nakikita ng karamihan ng members ang post mo. Gamitin ang 4:5 patayo, gawing maikli ang text, at pumili ng template na malinaw ang kulay. Ginawa para dito ang Pa-Quiz templates.</p>
<h2>10. Magsalitan ang members</h2>
<p>Hilingin sa isang kabataan na siya ang mag-post ng Tanong ng Araw sa loob ng isang linggo. Walang account ang Pa-Quiz, kaya kahit sino ay puwedeng gumawa ng post sa phone nila.</p>
<div class="verse">“And let us consider one another to provoke unto love and to good works.” (Hebrews 10:24)</div>
''')
G['bible-tanong-ng-araw-posting-plan'] = ('''
<p>A plan makes a daily Bible question easy to keep up. This 4-week plan uses <a href="/pa-quiz/">Bible Pa-Quiz</a>: each day has a format, each week has a part of the Bible, and every question gets an answer post. Change it to fit your group.</p>
<p><a class="btn" href="/pa-quiz/play/">▶ Open Bible Pa-Quiz</a></p>
<h2>The weekly rhythm</h2>
<table><tbody>
<tr><td><b>Monday</b></td><td>🅰️ Pa-Quiz (A/B/C/D): an easy start to the week</td></tr>
<tr><td><b>Tuesday</b></td><td>😄 Emoji Bible</td></tr>
<tr><td><b>Wednesday</b></td><td>📖 Kumpletuhin ang Verse</td></tr>
<tr><td><b>Thursday</b></td><td>🕵️ Sino Ako? or 📦 Ano Ako?</td></tr>
<tr><td><b>Friday</b></td><td>✅ Tama o Mali?</td></tr>
<tr><td><b>Saturday</b></td><td>🔤 Ayusin ang Letra or 🔢 Ilan?</td></tr>
<tr><td><b>Sunday</b></td><td>📚 Anong Book?, or rest and post a thank-you to everyone who answered</td></tr>
</tbody></table>
<p>Share the Question photo in the morning and the Answer photo in the evening, or the next morning together with the new question. Pa-Quiz keeps each answer ready under <b>⏳ Answers to post</b>.</p>
<h2>One part of the Bible each week</h2>
<p>In Pa-Quiz, set the <b>Category</b> for the week:</p>
<ol><li><b>Week 1:</b> Beginnings &amp; Moses (Genesis–Deuteronomy)</li>
<li><b>Week 2:</b> Israel’s history (Joshua–Esther)</li>
<li><b>Week 3:</b> Life of Jesus (Matthew–John)</li>
<li><b>Week 4:</b> Early church, letters &amp; Revelation</li></ol>
<p>Next month, go through Psalms &amp; wisdom and the Prophets, or match the category to your church’s sermon series.</p>
<h2>Levels</h2>
<p>Use Easy on Mondays and for groups with many kids. Try Average midweek, and one Difficult question on Saturday as the “hard one” of the week.</p>
<h2>End-of-month recap</h2>
<p>On the last day of the month, thank everyone who answered and name the most faithful commenters (first names only). It encourages people, and it’s a good time to invite new members.</p>
<h2>Keeping track</h2>
<p>Pa-Quiz remembers on your device which questions you already posted, so you won’t repeat them. If two leaders take turns posting, agree on who posts which days.</p>
<div class="verse">“Thy word is a lamp unto my feet, and a light unto my path.” (Psalm 119:105)</div>
''', '''
<p>Mas madaling ituloy ang araw-araw na Bible question kapag may plano. Gamit ng 4-week plan na ito ang <a href="/pa-quiz/">Bible Pa-Quiz</a>: may format ang bawat araw, may bahagi ng Biblia ang bawat linggo, at may answer post ang bawat tanong. Baguhin ito ayon sa group ninyo.</p>
<p><a class="btn" href="/pa-quiz/play/">▶ Buksan ang Bible Pa-Quiz</a></p>
<h2>Ang lingguhang ritmo</h2>
<table><tbody>
<tr><td><b>Lunes</b></td><td>🅰️ Pa-Quiz (A/B/C/D): madaling simula ng linggo</td></tr>
<tr><td><b>Martes</b></td><td>😄 Emoji Bible</td></tr>
<tr><td><b>Miyerkules</b></td><td>📖 Kumpletuhin ang Verse</td></tr>
<tr><td><b>Huwebes</b></td><td>🕵️ Sino Ako? o 📦 Ano Ako?</td></tr>
<tr><td><b>Biyernes</b></td><td>✅ Tama o Mali?</td></tr>
<tr><td><b>Sabado</b></td><td>🔤 Ayusin ang Letra o 🔢 Ilan?</td></tr>
<tr><td><b>Linggo</b></td><td>📚 Anong Book?, o pahinga at mag-post ng pasasalamat sa lahat ng sumagot</td></tr>
</tbody></table>
<p>I-share ang Tanong photo sa umaga at ang Sagot photo sa gabi, o kinabukasan ng umaga kasabay ng bagong tanong. Nakahanda ang bawat sagot sa <b>⏳ Sagot na hindi pa nai-post</b>.</p>
<h2>Isang bahagi ng Biblia bawat linggo</h2>
<p>Sa Pa-Quiz, itakda ang <b>Category</b> para sa linggo:</p>
<ol><li><b>Week 1:</b> Simula at si Moses (Genesis–Deuteronomy)</li>
<li><b>Week 2:</b> Kasaysayan ng Israel (Joshua–Esther)</li>
<li><b>Week 3:</b> Buhay ni Jesus (Matthew–John)</li>
<li><b>Week 4:</b> Unang Iglesia, mga Sulat at Revelation</li></ol>
<p>Sa susunod na buwan, ang Awit at Karunungan at ang Mga Propeta naman, o itugma ang category sa sermon series ng church ninyo.</p>
<h2>Levels</h2>
<p>Easy tuwing Lunes at para sa groups na maraming bata. Average sa kalagitnaan ng linggo, at isang Difficult sa Sabado bilang “hard one” ng linggo.</p>
<h2>Recap sa dulo ng buwan</h2>
<p>Sa huling araw ng buwan, pasalamatan ang lahat ng sumagot at banggitin ang pinakamasipag mag-comment (first name lang). Nakakapagpalakas-loob ito, at magandang pagkakataon para mag-imbita ng bagong members.</p>
<h2>Pagsubaybay</h2>
<p>Naaalala ng Pa-Quiz sa device mo kung aling tanong ang nai-post mo na, kaya hindi ka mauulit. Kung dalawang leader ang nagsasalitan sa pag-post, pag-usapan kung sino ang magpo-post sa aling araw.</p>
<div class="verse">“Thy word is a lamp unto my feet, and a light unto my path.” (Psalm 119:105)</div>
''')
G['love-of-god-youth-night-bible-games'] = ('''
<p>For a Love of God Youth Night, keep the focus on <b>God’s love</b> and on friendship, not on couples. A simple plan is 90 minutes with three free Bible games: a <b>Sword Drill</b> with love verses, <b>Bible Sino Ako?</b> about friends in the Bible, and <b>Bible Bakbakan</b> with answers from your own church. Every game is team-based, so kids, teens and adults can join.</p>
<p><a class="btn" href="/bakbakan/">▶ Open Bible Bakbakan</a><a class="btn alt" href="/sinoako/">Bible Sino Ako?</a></p>
<div class="verse">“We love him, because he first loved us.” (1 John 4:19)</div>
<h2>A 90-minute program</h2>
<table><thead><tr><th>Time</th><th>Part</th><th>What happens</th></tr></thead><tbody>
<tr><td>0:00</td><td>Welcome</td><td>Prayer, a short song, and form mixed teams (ages and groups mixed).</td></tr>
<tr><td>0:10</td><td>Sword Drill: love verses</td><td>15 minutes on the <a href="/quizbee/">Bible Quiz Bee</a> board.</td></tr>
<tr><td>0:25</td><td>Sino Ako?: friends in the Bible</td><td>20 minutes, 5 to 10 questions.</td></tr>
<tr><td>0:45</td><td>Bible Bakbakan</td><td>25 minutes, 4 rounds, with answers from your church survey.</td></tr>
<tr><td>1:10</td><td>Short message</td><td>15 minutes on God’s love (John 3:16; John 15:13).</td></tr>
<tr><td>1:25</td><td>Closing</td><td>Prayer, prizes for the winning team, snacks.</td></tr>
</tbody></table>
<h2>1. Sword Drill with love verses</h2>
<p>Use the commands from the <a href="/guides/sword-drill-sa-church/">Sword Drill guide</a> (“Attention!”, “Draw swords!”, “Charge!”). Use these references:</p>
<ul><li>John 3:16</li><li>John 13:34</li><li>John 15:13</li><li>Romans 5:8</li><li>1 Corinthians 13:4</li><li>1 John 4:7</li><li>1 John 4:19</li></ul>
<p>After each verse is read, ask one quick question: “What does this verse say about how God loves us?”</p>
<h2>2. Sino Ako?: friends in the Bible</h2>
<p>In <a href="/sinoako/play/">Bible Sino Ako?</a>, press <b>Make your own</b> in step 2 and type the answer and 5 clues, from hardest to easiest. Here is one ready example:</p>
<div class="box"><b>Answer: Jonathan</b> (1 Samuel 14; 18:1–4; 20)<ol>
<li>I was the son of a king, but I never became king.</li>
<li>I climbed a cliff with my armor-bearer to fight the Philistines.</li>
<li>I gave my friend my robe, my sword, my bow and my belt.</li>
<li>I shot arrows in a field to warn my friend to run away.</li>
<li>I was David’s best friend.</li></ol></div>
<p>More friends and helpers to write about: <b>Ruth</b> and Naomi (Ruth 1:16), <b>Barnabas</b>, who stood up for Paul (Acts 9:27), <b>Dorcas</b>, who made clothes for widows (Acts 9:36–39), and the <b>Good Samaritan</b> (Luke 10:30–37).</p>
<h2>3. Bible Bakbakan with your church’s answers</h2>
<p>A week before, make a survey in <a href="/bakbakan/">Bible Bakbakan</a> and send the link to your youth group chat. After 20 or more answers, add the top 8 to your game. Survey questions that fit the night:</p>
<ul><li>Name a way to show God’s love to a friend.</li>
<li>Name a Bible person who showed love to others.</li>
<li>Name something a good friend does.</li>
<li>Name a Bible verse about love (book name is enough).</li></ul>
<p>See the <a href="/guides/paano-maglaro-ng-bible-family-feud/">Bible Family Feud guide</a> for the full rules, scoring and Fast Money.</p>
<h2>Keep it safe and right for all ages</h2>
<ul><li>Play in teams. Skip games that pair boys and girls as couples, and skip dares.</li>
<li>Have adult leaders in the room, and tell parents when the night starts and ends.</li>
<li>Make it a night for everyone, including those who are single, new or shy. The point is God’s love and good friendships.</li>
<li>If you post photos, ask permission first, and use first names only.</li></ul>
<h2>Bible references</h2>
<ul><li>John 3:16; John 13:34; John 15:13; Romans 5:8</li><li>1 Corinthians 13:4–7; 1 John 4:7; 1 John 4:19</li><li>1 Samuel 18:1–4; 1 Samuel 20; Ruth 1:16; Acts 9:27; Acts 9:36–39; Luke 10:30–37</li></ul>
<p><small>Last checked: December 23, 2026. Verses quoted from the King James Version.</small></p>
<div class="verse">“A new commandment I give unto you, That ye love one another; as I have loved you, that ye also love one another.” (John 13:34)</div>
''', '''
<p>Sa Love of God Youth Night, gawing sentro ang <b>pag-ibig ng Diyos</b> at ang pagkakaibigan, hindi ang couples. Simpleng plano: 90 minuto na may tatlong libreng Bible game, ang <b>Sword Drill</b> gamit ang love verses, ang <b>Bible Sino Ako?</b> tungkol sa magkaibigan sa Biblia, at ang <b>Bible Bakbakan</b> na ang sagot ay galing sa sarili ninyong church. Pang-team ang lahat ng laro, kaya puwedeng sumali ang kids, teens at adults.</p>
<p><a class="btn" href="/bakbakan/">▶ Buksan ang Bible Bakbakan</a><a class="btn alt" href="/sinoako/">Bible Sino Ako?</a></p>
<div class="verse">“We love him, because he first loved us.” (1 John 4:19)</div>
<h2>90-minutong program</h2>
<table><thead><tr><th>Oras</th><th>Bahagi</th><th>Ano ang gagawin</th></tr></thead><tbody>
<tr><td>0:00</td><td>Pagbati</td><td>Panalangin, maikling kanta, at pagbuo ng teams (halo-halo ang edad at grupo).</td></tr>
<tr><td>0:10</td><td>Sword Drill: love verses</td><td>15 minuto gamit ang <a href="/quizbee/">Bible Quiz Bee</a> board.</td></tr>
<tr><td>0:25</td><td>Sino Ako?: magkaibigan sa Biblia</td><td>20 minuto, 5 hanggang 10 tanong.</td></tr>
<tr><td>0:45</td><td>Bible Bakbakan</td><td>25 minuto, 4 na round, gamit ang sagot mula sa church survey ninyo.</td></tr>
<tr><td>1:10</td><td>Maikling mensahe</td><td>15 minuto tungkol sa pag-ibig ng Diyos (John 3:16; John 15:13).</td></tr>
<tr><td>1:25</td><td>Pagtatapos</td><td>Panalangin, prize para sa nanalong team, at merienda.</td></tr>
</tbody></table>
<h2>1. Sword Drill gamit ang love verses</h2>
<p>Gamitin ang commands sa <a href="/guides/sword-drill-sa-church/">Sword Drill guide</a> (“Attention!”, “Draw swords!”, “Charge!”). Gamitin ang mga reference na ito:</p>
<ul><li>John 3:16</li><li>John 13:34</li><li>John 15:13</li><li>Romans 5:8</li><li>1 Corinthians 13:4</li><li>1 John 4:7</li><li>1 John 4:19</li></ul>
<p>Pagkabasa ng bawat talata, magtanong ng isang mabilis na tanong: “Ano ang sinasabi ng talatang ito tungkol sa pag-ibig ng Diyos sa atin?”</p>
<h2>2. Sino Ako?: magkaibigan sa Biblia</h2>
<p>Sa <a href="/sinoako/play/">Bible Sino Ako?</a>, pindutin ang <b>Make your own</b> sa step 2 at i-type ang sagot at 5 clue, mula pinakamahirap hanggang pinakamadali. Narito ang isang ready na halimbawa:</p>
<div class="box"><b>Sagot: Jonathan</b> (1 Samuel 14; 18:1–4; 20)<ol>
<li>Anak ako ng hari, pero hindi ako naging hari.</li>
<li>Inakyat ko ang isang bangin kasama ang armor-bearer ko para labanan ang mga Filisteo.</li>
<li>Ibinigay ko sa kaibigan ko ang robe, espada, pana at sinturon ko.</li>
<li>Pumana ako ng palaso sa bukid para babalaan ang kaibigan ko na tumakas.</li>
<li>Ako ang matalik na kaibigan ni David.</li></ol></div>
<p>Iba pang magkaibigan at matulungin na puwedeng gawan ng clues: si <b>Ruth</b> at si Naomi (Ruth 1:16), si <b>Barnabas</b> na nagtanggol kay Paul (Acts 9:27), si <b>Dorcas</b> na nagtahi ng damit para sa mga balo (Acts 9:36–39), at ang <b>Good Samaritan</b> (Luke 10:30–37).</p>
<h2>3. Bible Bakbakan gamit ang sagot ng church ninyo</h2>
<p>Isang linggo bago ang event, gumawa ng survey sa <a href="/bakbakan/">Bible Bakbakan</a> at i-send ang link sa youth group chat ninyo. Kapag may 20 o higit pang sagot, idagdag ang top 8 sa laro. Survey questions na bagay sa gabi:</p>
<ul><li>Magbigay ng paraan para ipakita ang pag-ibig ng Diyos sa kaibigan.</li>
<li>Magbigay ng tao sa Biblia na nagpakita ng pag-ibig sa kapwa.</li>
<li>Ano ang ginagawa ng isang mabuting kaibigan?</li>
<li>Magbigay ng Bible verse tungkol sa pag-ibig (sapat na ang pangalan ng book).</li></ul>
<p>Basahin ang <a href="/guides/paano-maglaro-ng-bible-family-feud/">Bible Family Feud guide</a> para sa buong rules, scoring at Fast Money.</p>
<h2>Ligtas at angkop sa lahat ng edad</h2>
<ul><li>Maglaro nang pa-team. Iwasan ang laro na nagpapares sa lalaki at babae bilang couple, at iwasan ang dares.</li>
<li>Siguraduhing may adult leaders sa loob, at sabihan ang mga magulang kung anong oras magsisimula at matatapos.</li>
<li>Gawin itong gabi para sa lahat, kasama ang single, bago o mahiyain. Ang punto ay ang pag-ibig ng Diyos at mabuting pagkakaibigan.</li>
<li>Kung magpo-post ng photos, magpaalam muna, at first name lang ang gamitin.</li></ul>
<h2>Bible references</h2>
<ul><li>John 3:16; John 13:34; John 15:13; Romans 5:8</li><li>1 Corinthians 13:4–7; 1 John 4:7; 1 John 4:19</li><li>1 Samuel 18:1–4; 1 Samuel 20; Ruth 1:16; Acts 9:27; Acts 9:36–39; Luke 10:30–37</li></ul>
<p><small>Huling na-check: December 23, 2026. Ang mga talata ay mula sa King James Version.</small></p>
<div class="verse">“A new commandment I give unto you, That ye love one another; as I have loved you, that ye also love one another.” (John 13:34)</div>
''')
G.update(search_guides.PAGES)
MONTHS_TL = {'January': 'Enero', 'February': 'Pebrero', 'March': 'Marso', 'April': 'Abril', 'May': 'Mayo', 'June': 'Hunyo', 'July': 'Hulyo',
             'August': 'Agosto', 'September': 'Setyembre', 'October': 'Oktubre', 'November': 'Nobyembre', 'December': 'Disyembre'}
for slug, te, tt, de, dt in GUIDES:
    en, tl = G[slug]
    de, dt = GUIDE_HERO.get(slug, (de, dt))
    # the date shown under the title is the guide's own "Last checked" date, not the build date
    m = re.search(r'Last checked: ([A-Z][a-z]+ \d{1,2}, \d{4})', en)
    upd = f'<small class="upd">{T("Last checked: " + m.group(1), "Huling na-check: " + m.group(1))}</small>' if m else ''
    page(f'/guides/{slug}/', f'{tt} | {te}', f'{dt} {de}',
         B(en, tl, 'article')
         + '<section class="sec">' + B('Related guides', 'Kaugnay na guides', 'h2') + guide_cards(slug, limit=6) + all_guides() + '</section>',
         hero=crumb(('Dunong Laro', '/'), ('Guides', '/guides/')) + hero(html.escape(te), html.escape(tt), html.escape(de), html.escape(dt), '🎮 Dunong Laro • Guide', '🎮 Dunong Laro • Gabay') + upd,
         slim=True,
         ld=[{"@context": "https://schema.org", "@type": "Article", "headline": tt, "alternativeHeadline": te, "description": dt, "inLanguage": ["fil", "en"],
              "url": f'{SITE}/guides/{slug}/', "dateModified": TODAY, "author": {"@type": "Organization", "name": "Dunong"},
              "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}}] + search_guides.LD_EXTRA.get(slug, []))

# ---------- privacy ----------
page('/privacy/', 'Privacy Notice | Dunong Laro',
     'What is saved when you play on Dunong Laro and save a score to the leaderboard. Ano ang naka-save kapag nag-save ka ng score.',
     crumb(('Dunong Laro', '/'), ('Privacy', '/privacy/')) + B('''
<h2>No account</h2>
<p>Dunong Laro has no sign-up, email or password. Your game progress (rounds unlocked, best scores, level, language) is saved only on your device.</p>
<h2>When you save a score</h2>
<p>When you press <b>Save</b>, the game sends to the Dunong server (api.dunong.org): the name you typed, your group (e.g. Middlers), the round, level, score and time. Everyone can see the name and score on the leaderboard. We also keep a short code made from your internet address to stop spam; it does not show who you are.</p>
<p>So use only a first name or nickname. Never type a full name or any personal information.</p>
<h2>Removing a score</h2>
<p>If you want a name or score removed from the leaderboard, tell your church or teacher, or contact Dunong at <a href="https://dunong.org/">dunong.org</a>. The Dunong admin can remove it.</p>
<h2>Bible Bakbakan surveys</h2>
<p>When you answer a Bible Bakbakan survey, the Dunong server keeps your answers, the time, and a random code made by your device (so you can change your answers). It does not ask for your name. Only the person who made the survey can see the answers. A short code made from your internet address is kept to stop spam. Surveys and their answers are erased after 90 days, or sooner if the host deletes them.</p>
<h2>Bible Sabayan live rooms</h2>
<p>When you join a Bible Sabayan room, the Dunong server keeps the name you typed, your team, your answers and your score only while that room is open. Everyone in the room can see names and scores on the big screen. The room and everything in it are erased when the host ends the game, or after 3 hours with no activity. Players need no account. Use a first name or nickname.</p>
<h2>Dunong Laro accounts (church or personal)</h2>
<p>An account can be for a church or group, or for one person. It keeps only the name you type (a church or group name, or your own name), a PIN (stored scrambled, so nobody can read it), the question sets you save, and a list of which questions were already played and when, so the random pickers can give you fresh ones. You can clear that list any time with <b>Reset played list</b>. If you share a set in the library, everyone can see the set and the account name. Anyone can report a set; sets with several reports are hidden until Dunong checks them. You can delete your account, its sets and its played list at any time: sign in and press <b>Delete account</b>. If you forget your PIN, press <b>Forgot the PIN? Ask for a reset</b> on the sign-in page. Your request (church, your name and how to reach you) is sent by email to the Dunong admin and kept for up to a year, only so we can help you.</p>
<h2>No ads or tracking in the game</h2>
<p>There are no ads and no tracking cookies inside the game.</p>''', '''
<h2>Walang account</h2>
<p>Walang sign-up, email o password sa Dunong Laro. Ang progress mo sa laro (bukas na rounds, best scores, level, wika) ay naka-save lang sa iyong device.</p>
<h2>Kapag nag-save ka ng score</h2>
<p>Kapag pinindot mo ang <b>Save</b>, ipinapadala sa Dunong server (api.dunong.org) ang: pangalang itinype mo, group (hal. Middlers), round, level, score at oras. Nakikita ng lahat ang pangalan at score sa leaderboard. Nagse-save din kami ng maikling code mula sa internet address para mapigilan ang spam; hindi nito ipinapakita kung sino ka.</p>
<p>Kaya first name o nickname lang ang gamitin. Huwag ilagay ang buong pangalan o anumang personal na impormasyon.</p>
<h2>Pag-alis ng score</h2>
<p>Kung gusto mong ipaalis ang isang pangalan o score sa leaderboard, sabihin sa church o teacher mo, o makipag-ugnayan sa Dunong sa <a href="https://dunong.org/">dunong.org</a>. Puwede itong alisin ng Dunong admin.</p>
<h2>Mga survey ng Bible Bakbakan</h2>
<p>Kapag sumagot ka sa Bible Bakbakan survey, iniingatan ng Dunong server ang mga sagot mo, ang oras, at isang random code na gawa ng device mo (para mapalitan mo ang sagot mo). Hindi nito hinihingi ang pangalan mo. Ang gumawa lang ng survey ang makakakita ng mga sagot. May maikling code mula sa internet address para mapigilan ang spam. Binubura ang survey at mga sagot pagkalipas ng 90 araw, o mas maaga kung buburahin ito ng host.</p>
<h2>Live rooms ng Bible Sabayan</h2>
<p>Kapag sumali ka sa room ng Bible Sabayan, iniingatan ng Dunong server ang pangalang itinype mo, ang team mo, ang mga sagot mo at ang score mo habang bukas lang ang room na iyon. Nakikita ng lahat ng nasa room ang pangalan at score sa malaking screen. Binubura ang room at lahat ng laman nito kapag tinapos ng host ang game, o pagkalipas ng 3 oras na walang gumagalaw. Walang kailangang account ang players. First name o nickname lang ang gamitin.</p>
<h2>Accounts sa Dunong Laro (church o personal)</h2>
<p>Puwedeng para sa church o grupo ang account, o para sa isang tao. Iniingatan lang nito ang pangalang itina-type ninyo (pangalan ng church o grupo, o sarili mong pangalan), PIN (naka-scramble, kaya walang makakabasa nito), ang question sets na sine-save ninyo, at listahan ng mga tanong na nalaro na at kung kailan, para makapili ng bagong tanong ang random pickers. Puwedeng i-clear ang listahang ito anumang oras gamit ang <b>I-reset ang nalaro na</b>. Kapag ibinahagi ninyo ang set sa library, makikita ng lahat ang set at ang pangalan ng account. Puwedeng i-report ng kahit sino ang set; itinatago ang set na maraming report hanggang masuri ng Dunong. Puwede ninyong burahin anumang oras ang account, ang sets nito at ang listahan ng nalaro na: mag-sign in at pindutin ang <b>Burahin ang account</b>. Kapag nakalimutan ang PIN, pindutin ang <b>Nakalimutan ang PIN? Mag-request ng reset</b> sa sign-in page. Ipapadala sa email ng Dunong admin ang request mo (church, pangalan mo at paano ka makokontak) at iingatan nang hanggang isang taon, para lang matulungan ka.</p>
<h2>Walang ads o tracking sa laro</h2>
<p>Walang ads at walang tracking cookies sa loob ng laro.</p>''', 'article'),
     hero=hero('Privacy Notice', 'Privacy Notice', 'Simple and clear: what is saved and why.', 'Simple at malinaw: ano ang naka-save at bakit.'))

page('/404.html', 'Page not found | Dunong Laro', 'This page was not found.',
     f'<p style="margin-top:56px"><a class="btn" href="/">{T("Back to Dunong Laro", "Bumalik sa Dunong Laro")}</a><a class="btn alt" href="/shepherd-squad/">{T("Play Shepherd Squad", "Laruin ang Shepherd Squad")}</a></p>',
     hero=hero('A sheep got lost!', 'Naligaw ang tupa!', "We couldn't find this page.", 'Hindi namin nahanap ang page na ito.'))

# ---------- sitemap ----------
urls = ['/', '/shepherd-squad/', '/training-camp/', '/tactics/', '/bakbakan/', '/quizbee/', '/climb/', '/henyo/', '/sinoako/', '/sabayan/', '/pa-quiz/', '/guides/'] + [f'/guides/{g[0]}/' for g in GUIDES] + ['/privacy/']
with open(os.path.join(ROOT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
with open(os.path.join(ROOT, 'robots.txt'), 'w') as f:
    f.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
# Dunong bar (lamp + strand name) at the top of every page with the Dunong strip, hand-written pages included
import dunong_bar
dunong_bar.apply_all(ROOT, 'laro')
print('built', len(urls), 'pages')
