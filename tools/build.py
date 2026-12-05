#!/usr/bin/env python3
"""Builds the Dunong Laro pages (everything except the games themselves).

Run from the repo folder:  python3 tools/build.py
It rewrites index.html, shepherd-squad/index.html, guides/, privacy/, 404.html and sitemap.xml.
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
.top nav a{color:var(--acd)}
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
.card img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:10px;display:block;background:#1d1408}
.sec{margin-top:44px}
.sec>h2{font-size:26px;margin:0 0 14px}
.btn{display:inline-block;background:var(--gold);color:#2b1d0e;font-weight:700;font-size:18px;padding:12px 22px;border-radius:12px;text-decoration:none;box-shadow:0 5px 0 #a8770f;margin:6px 8px 6px 0}
.btn.alt{background:var(--card);color:var(--ink);border:2px solid var(--line);box-shadow:none}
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
@media(prefers-reduced-motion:reduce){a.card{transition:none}}
"""

FAMILY = ('<!-- dunong-family --><nav class="dfam" aria-label="Dunong sites"><style>.dfam{border-top:1px solid rgba(127,140,150,.28);padding:22px max(5vw,16px) 26px;font:14px/1.45 system-ui,sans-serif;color:inherit}.dfam-in{max-width:980px;margin:0 auto}.dfam-h{margin:0 0 10px;font-size:13px;letter-spacing:.04em;text-transform:uppercase;opacity:.72}.dfam-h a{color:inherit;font-weight:700}.dfam ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}.dfam li>*{display:block;height:100%;box-sizing:border-box;padding:10px 12px;border:1px solid rgba(127,140,150,.28);border-left:4px solid var(--dfc);border-radius:10px;color:inherit;text-decoration:none}.dfam a.dfam-c:hover,.dfam a.dfam-c:focus-visible{background:rgba(127,140,150,.10)}.dfam b{display:block;font-size:15px}.dfam span{display:block;opacity:.75}.dfam em{font-style:normal;font-size:12px;opacity:.7}@media print{.dfam{display:none!important}}</style><div class="dfam-in"><p class="dfam-h">Bahagi ng <a href="https://dunong.org/">Dunong</a></p><ul>'
          '<li style="--dfc:#ffb733"><a class="dfam-c" href="https://balita.dunong.org/"><b>☀️ Balitang Panalo</b><span>Good news para sa bawat Pilipino, araw-araw</span></a></li>'
          '<li style="--dfc:#63cccb"><a class="dfam-c" href="https://basa.dunong.org/"><b>📖 Dunong Basa</b><span>Bible-based reading practice para sa mga bata</span></a></li>'
          '<li style="--dfc:#e3c786"><a class="dfam-c" href="https://agapay.dunong.org/"><b>⭐ Dunong Agapay</b><span>Libreng tools para sa church, school at iba pang organization</span></a></li>'
          '<li style="--dfc:#8fcf6a"><div aria-current="page"><b>🎮 Dunong Laro</b><span>Libreng Bible games para sa mga bata at kabataan</span><em>Nandito ka</em></div></li>'
          '</ul></div></nav><!-- /dunong-family -->')

GUIDES = [
    ('paano-laruin-ang-shepherd-squad', 'Paano Laruin ang The Shepherd Squad: Road to Zion',
     'Controls, tips at paano kumuha ng mataas na score sa libreng Bible running game na The Shepherd Squad.'),
    ('bible-game-sa-vbs-at-sunday-school', 'Paano Gamitin ang Bible Game sa VBS at Sunday School',
     'Isang simpleng plano para gamitin ang The Shepherd Squad sa VBS o Sunday School, kasama ang daily, weekly at monthly prizes.'),
    ('ligtas-na-online-games-para-sa-bata', 'Ligtas na Online Games para sa Bata: Gabay para sa Magulang at Teacher',
     'Mga praktikal na paalala tungkol sa screen time, pangalan sa leaderboard at paglalaro nang ligtas.'),
]


def page(path, title, desc, body, *, hero=None, ld=None, og_image=SITE + '/shepherd-squad/og.png', lang='fil'):
    url = SITE + path
    head = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#8fcf6a">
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
<header class="top"><a href="/"><img src="/favicon.svg" alt="" width="30" height="30">Dunong Laro</a><nav><a href="/shepherd-squad/">Shepherd Squad</a><a href="/guides/">Guides</a></nav></header>
'''
    hero_html = ''
    if hero:
        hero_html = f'<section class="hero">{hero}</section>\n'
    foot = f'''<footer>Dunong Laro • Libreng Bible games, walang sign-up. <a href="/privacy/">Privacy</a> • <a href="/guides/">Guides</a> • Part of <a href="https://dunong.org/">Dunong</a>.</footer>
{FAMILY}
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/404.html' else os.path.join(ROOT, '404.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(head + hero_html + '<main><div class="wrap">\n' + body + '\n</div></main>\n' + foot)


def guide_cards():
    return '<div class="grid">' + ''.join(
        f'<a class="card" href="/guides/{s}/"><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p><span class="go">Basahin →</span></a>'
        for s, t, d in GUIDES) + '</div>'


def crumb(*parts):
    return '<p class="crumb">' + ' › '.join(f'<a href="{h}">{html.escape(n)}</a>' for n, h in parts) + '</p>'


# ---------- home ----------
page('/', 'Dunong Laro: Libreng Bible Games para sa mga Bata at Kabataan',
     'Dunong Laro: libreng Bible games na puwedeng laruin sa phone, tablet o computer. Walang sign-up. Simulan sa The Shepherd Squad: Road to Zion.',
     f'''<div class="grid">
<a class="card" href="/shepherd-squad/"><img src="/shepherd-squad/og.png" alt="The Shepherd Squad: Road to Zion game screen" loading="lazy"><h2>The Shepherd Squad: Road to Zion</h2><p>Tumakbo kasama sina Moses, Joshua, David at Jesus mula Egypt hanggang Spiritual Zion. May shared leaderboard para sa daily, weekly at monthly prizes.</p><span class="go">Maglaro →</span></a>
<div class="card soon"><h2>Mas maraming laro, soon</h2><p>Gumagawa pa kami ng iba pang Bible games para sa mga bata at kabataan. Balikan mo kami!</p></div>
</div>
<section class="sec"><h2>Guides para sa magulang at teacher</h2>{guide_cards()}</section>''',
     hero='<small>🎮 Dunong Laro</small><h1>Libreng Bible games para sa mga bata at kabataan</h1><p>Laro na may aral mula sa Biblia. Gumagana sa phone, tablet at computer. Walang sign-up, walang account, walang password na kailangang tandaan.</p>',
     ld={"@context": "https://schema.org", "@type": "WebSite", "name": "Dunong Laro", "url": SITE + "/", "inLanguage": "fil",
         "description": "Libreng Bible games para sa mga bata at kabataan.", "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}})

# ---------- Shepherd Squad ----------
ROUNDS = [
    ('Day 1', 'Moses: The Rescue', 'Egypt → Red Sea → Desert of Shur', 'Psalm 25:9'),
    ('Day 2', 'Joshua: The Strategy', 'Wild Hills → Jordan River → Jericho', 'Psalm 56:3'),
    ('Day 3', 'David: The Heart', "Shepherd's Wilderness → Procession to Zion", 'Psalm 23:1'),
    ('Day 4', 'Jesus: The Glory', 'Night Pasture → Cross Bridge → Spiritual Mount Zion', 'John 10:14'),
]
rows = ''.join(f'<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in ROUNDS)
page('/shepherd-squad/', 'The Shepherd Squad: Road to Zion | Libreng Bible Running Game',
     'Laruin nang libre ang The Shepherd Squad: Road to Zion, isang Bible running game. Tumakbo mula Egypt hanggang Spiritual Zion kasama sina Moses, Joshua, David at Jesus.',
     f'''{crumb(('Dunong Laro', '/'), ('Shepherd Squad', '/shepherd-squad/'))}
<div class="game"><iframe src="/shepherd-squad/play/" title="The Shepherd Squad: Road to Zion" allow="fullscreen; autoplay" allowfullscreen loading="lazy"></iframe></div>
<p><a class="btn" href="/shepherd-squad/play/">▶ Play full screen</a><a class="btn alt" href="/guides/paano-laruin-ang-shepherd-squad/">Paano laruin</a></p>
<article>
<h2>Tungkol sa laro</h2>
<p>Ang <b>The Shepherd Squad: Road to Zion</b> ay libreng Bible running game para sa mga bata at kabataan. Kasama ang Squad at ang kanilang mga tupa, tatakbo ka mula Egypt, dadaan sa wilderness at Promised Land, aakyat sa Mount Zion, hanggang makarating sa Spiritual Zion, ang ating Highest Home. Bawat round ay may aral at Bible verse sa dulo.</p>
<table><thead><tr><th>Round</th><th>Leader</th><th>Daan</th><th>Verse</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Paano maglaro</h2>
<ul><li>I-tap ang screen, o pindutin ang <b>Space</b> o <b>↑</b>, para tumalon. Tap ulit habang nasa ere para sa <b>double jump</b>.</li>
<li>Hawakan nang matagal para mas mataas ang talon.</li>
<li>Kunin ang goal items (manna, Stones of Remembrance, praise notes, lost sheep) at ang golden treasures sa itaas ng <b>⇈ signs</b>.</li>
<li>Tapakan ang wild animals para paalisin sila. Ang mga kumikinang at mabibilis ay doble ang points.</li></ul>
<p>Tatlong level: <b>Little Lambs</b> (easy, 5 hearts), <b>Sheep</b> (normal, score ×1.5) at <b>Shepherds</b> (hard, score ×2).</p>
<h2>Shared leaderboard at prizes</h2>
<p>Pagkatapos ng bawat round, puwedeng i-save ang score sa shared leaderboard. May Today, This Week, This Month at All-Time na listahan, kaya puwedeng magbigay ang church o teacher ng daily, weekly at monthly prizes. Isang linya lang bawat player (ang pinakamataas niyang score), para iba-iba ang mananalo.</p>
<div class="box">Paalala: nakikita ng lahat ang leaderboard. Gamitin lang ang first name o nickname. Basahin ang <a href="/privacy/">privacy notice</a>.</div>
<h2>Para sa VBS at Sunday School</h2>
<p>Ginawa ang larong ito para sa VBS na <b>The Shepherd Squad</b>, pero puwede itong gamitin ng kahit anong church o Sunday School class. Basahin ang <a href="/guides/bible-game-sa-vbs-at-sunday-school/">gabay para sa teachers</a>.</p>
</article>
<section class="sec"><h2>Guides</h2>{guide_cards()}</section>''',
     hero='<small>🎮 Dunong Laro</small><h1>The Shepherd Squad: Road to Zion</h1><p>Libreng Bible running game. Tumakbo, tumalon at sundan ang Good Shepherd hanggang Spiritual Zion.</p>',
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "The Shepherd Squad: Road to Zion", "url": SITE + "/shepherd-squad/",
         "image": SITE + "/shepherd-squad/og.png", "genre": ["Running game", "Bible game", "Educational"], "gamePlatform": ["Web browser", "Mobile", "Tablet"],
         "applicationCategory": "Game", "operatingSystem": "Any", "isAccessibleForFree": True, "inLanguage": "en",
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "PHP"},
         "description": "A free Bible running game: run with Moses, Joshua, David and Jesus from Egypt to Spiritual Zion.",
         "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}})

# ---------- guides ----------
page('/guides/', 'Guides: Bible Games para sa Bata | Dunong Laro',
     'Mga gabay para sa magulang, teacher at VBS worker: paano laruin ang The Shepherd Squad, paano gamitin ito sa VBS at Sunday School, at ligtas na paglalaro.',
     crumb(('Dunong Laro', '/'), ('Guides', '/guides/')) + guide_cards(),
     hero='<small>🎮 Dunong Laro</small><h1>Guides</h1><p>Para sa magulang, teacher at VBS worker na gustong gamitin nang maayos ang aming Bible games.</p>')

G = {}
G['paano-laruin-ang-shepherd-squad'] = '''
<p>Ang The Shepherd Squad: Road to Zion ay running game: kusa nang tumatakbo ang player, kaya ang trabaho mo ay tumalon sa tamang oras. Simple ang controls, pero maraming paraan para tumaas ang score.</p>
<h2>Controls</h2>
<table><tbody>
<tr><td><b>Talon</b></td><td>Tap sa screen, o Space / ↑ / W sa keyboard</td></tr>
<tr><td><b>Double jump</b></td><td>Tap ulit habang nasa ere</td></tr>
<tr><td><b>Mas mataas na talon</b></td><td>Hawakan nang matagal ang tap o key</td></tr>
<tr><td><b>Pause</b></td><td>⏸ button, o P / Esc</td></tr>
<tr><td><b>Sound</b></td><td>🔊 button, o M</td></tr>
<tr><td><b>Full screen</b></td><td>⛶ button, o F. Sa phone, i-ikot nang pahiga para mas malaki.</td></tr>
</tbody></table>
<h2>Ang apat na round</h2>
<ol>
<li><b>Moses: The Rescue.</b> Lumabas sa Egypt habang hinahabol ng chariots ni Pharaoh, tumawid sa Red Sea, at dumaan sa Desert of Shur. Mangolekta ng manna.</li>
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
'''
G['bible-game-sa-vbs-at-sunday-school'] = '''
<p>Mahilig maglaro ang mga bata. Kapag ang laro ay may kuwento at verse mula sa Biblia, nagiging paraan ito para maalala nila ang aral kahit tapos na ang klase. Ganito puwedeng gamitin ang The Shepherd Squad sa VBS o Sunday School.</p>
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
'''
G['ligtas-na-online-games-para-sa-bata'] = '''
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
<li>Pumili ng laro na walang ads na hindi angkop sa bata at walang chat sa mga estranghero.</li>
<li>Mas mabuti ang laro na may malinaw na aral, gaya ng mga kuwento mula sa Biblia.</li>
<li>Tingnan kung kailangan ng bayad o in-app purchases. Libre ang lahat ng laro sa Dunong Laro.</li>
</ul>
<h2>Gawing pagkakataon para mag-usap</h2>
<p>Pagkatapos maglaro, tanungin ang bata: “Ano ang natutunan mo sa round na iyon?” Ang memory verse sa dulo ng bawat round ay magandang simula ng usapan sa bahay.</p>
<div class="verse">“My sheep hear My voice, and I know them, and they follow Me.” (John 10:27, NKJV)</div>
'''
for slug, title, desc in GUIDES:
    page(f'/guides/{slug}/', f'{title} | Dunong Laro', desc,
         crumb(('Dunong Laro', '/'), ('Guides', '/guides/')) + '<article>' + G[slug] + '</article>'
         + '<section class="sec"><h2>Iba pang guides</h2>' + guide_cards() + '</section>',
         hero=f'<small>🎮 Dunong Laro • Guide</small><h1>{html.escape(title)}</h1><p>{html.escape(desc)}</p>',
         ld={"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": "fil",
             "url": f'{SITE}/guides/{slug}/', "dateModified": TODAY, "author": {"@type": "Organization", "name": "Dunong"},
             "publisher": {"@type": "Organization", "name": "Dunong", "url": "https://dunong.org/"}})

# ---------- privacy ----------
page('/privacy/', 'Privacy Notice | Dunong Laro',
     'Ano ang naka-save kapag naglaro ka sa Dunong Laro at nag-save ng score sa leaderboard.',
     crumb(('Dunong Laro', '/'), ('Privacy', '/privacy/')) + '''<article>
<h2>Walang account</h2>
<p>Walang sign-up, email o password sa Dunong Laro. Ang progress mo sa laro (mga round na bukas na, best scores, level) ay naka-save lang sa iyong device.</p>
<h2>Kapag nag-save ka ng score</h2>
<p>Kapag pinindot mo ang <b>Save</b>, ipinapadala sa Dunong server (api.dunong.org) ang: pangalang itinype mo, group (hal. Middlers), round, level, score at oras. Nakikita ng lahat ang pangalan at score sa leaderboard. Nagse-save din kami ng maikling code mula sa internet address para mapigilan ang spam; hindi nito ipinapakita kung sino ka.</p>
<p>Kaya first name o nickname lang ang gamitin. Huwag ilagay ang buong pangalan o anumang personal na impormasyon.</p>
<h2>Pag-alis ng score</h2>
<p>Kung gusto mong ipaalis ang isang pangalan o score sa leaderboard, sabihin sa church o teacher mo, o makipag-ugnayan sa Dunong sa <a href="https://dunong.org/">dunong.org</a>. Puwede itong alisin ng Dunong admin.</p>
<h2>Walang ads o tracking sa laro</h2>
<p>Walang ads at walang tracking cookies sa loob ng laro.</p>
</article>''',
     hero='<small>🎮 Dunong Laro</small><h1>Privacy Notice</h1><p>Simple at malinaw: ano ang naka-save at bakit.</p>')

page('/404.html', 'Hindi nahanap ang page | Dunong Laro', 'Hindi nahanap ang page na ito.',
     '<p style="margin-top:56px"><a class="btn" href="/">Bumalik sa Dunong Laro</a><a class="btn alt" href="/shepherd-squad/">Laruin ang Shepherd Squad</a></p>',
     hero='<small>🎮 Dunong Laro</small><h1>Naligaw ang tupa!</h1><p>Hindi namin nahanap ang page na ito.</p>')

# ---------- sitemap ----------
urls = ['/', '/shepherd-squad/', '/guides/'] + [f'/guides/{s}/' for s, _, _ in GUIDES] + ['/privacy/']
with open(os.path.join(ROOT, 'sitemap.xml'), 'w') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + ''.join(f'  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) + '</urlset>\n')
with open(os.path.join(ROOT, 'robots.txt'), 'w') as f:
    f.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('built', len(urls), 'pages')
