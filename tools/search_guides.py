"""Search-aimed guide pages for Dunong Laro (added Dec 23, 2026).

These are the guides written for what people type into Google ("Bible games para sa youth",
"group games sa church", "Bible Family Feud questions", "Bible quiz bee questions with answers"),
not for the names of our games.

Five of them list real questions and words. Those lists are read from the games' own banks
(bakbakan/play/packs.js, quizbee/play/bank.js, climb/play/bank.js, sinoako/play/bank.js,
henyo/play/bank.js), so the pages always match what is in the games and every item has already
passed the doctrine rule and the "Bible names in English" rule (see README).

Reading the banks needs Node. The picked items are saved to tools/search_guides_data.json; if Node
is not there, build.py uses that saved copy, so the build never fails because of these pages.

build.py uses: GUIDES (same 5-item tuples as its own list), PAGES (slug -> (English, Tagalog)),
CATEGORY (slug -> section on the Guides page) and RELATED (slug -> guides shown first under "More guides").
"""
import html
import json
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CACHE = os.path.join(HERE, 'search_guides_data.json')
CHECKED = ('December 23, 2026', 'December 23, 2026')

NODE = r"""
global.window = {};
for (const f of ['bakbakan/play/packs.js', 'quizbee/play/bank.js', 'climb/play/bank.js', 'sinoako/play/bank.js', 'henyo/play/bank.js']) require(process.argv[1] + '/' + f);
const w = window;
// Bible Pa-Quiz ids (same hash and rules as pa-quiz/play/paquiz.js), so a page can open one question there
function hash(s) { var h = 5381; for (var i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0; return (h >>> 0).toString(36); }
w.AK_BANK.forEach(x => { x.pq = 'paquiz-' + hash('ak|' + x.q[0]); });
w.QB_BANK.forEach(x => {
  var f = x.t === 'mc' ? 'paquiz' : x.t === 'tf' ? 'tama' : x.q[0].indexOf('___') >= 0 ? 'verse' : /^(How (many|old)|For how many)\b/i.test(x.q[0]) ? 'ilan' : 'quick';
  x.pq = f + '-' + hash('qb|' + x.q[0]);
});
w.SA_BANK.forEach(x => { if (x.c && x.c.length >= 5) x.pq = (x.m === 'what' ? 'ano' : 'sino') + '-' + hash('sa|' + x.a[0]); });
process.stdout.write(JSON.stringify({feud: w.FEUD_PACKS, qb: w.QB_BANK, ak: w.AK_BANK, sa: w.SA_BANK, hy: w.HY_BANK}));
"""

LEVELS = ['easy', 'average', 'difficult']
FEUD_ORDER = ['bible', 'ot', 'nt', 'easter', 'christmas', 'kids', 'church', 'youth']
FEUD_MAX = 50
QB_MIX = {'easy': {'mc': 12, 'tf': 5, 'id': 3}, 'average': {'mc': 8, 'id': 9, 'tf': 3}, 'difficult': {'mc': 8, 'id': 9, 'tf': 3}}
TRIVIA_PER_LEVEL = 25
ADULT_MIX = (13, 12)  # per level: multiple choice, identification
FINISH_MAX = 15
SINO_MIX = {'easy': (10, 4), 'average': (10, 3), 'difficult': (10, 3)}  # (Sino Ako?, Ano Ako?)
HENYO_PER_CAT = 8
HENYO_CATS = ['person', 'place', 'thing', 'animal', 'event']


def _xmas(ref):
    """True when a reference is about the birth of Jesus (Luke 1 to 2:38, Matthew 1:16 to 2, and the prophecies)."""
    for part in re.split(r';\s*', ref)[:1]:  # the first reference decides
        part = part.strip()
        if re.match(r'(Isaiah 7:14|Isaiah 9:6|Micah 5:2)', part):
            return True
        m = re.match(r'(Luke|Matthew) (\d+)(?:[:](\d+))?(?:–(\d+)(?![\d:]))?', part)
        if not m:
            continue
        book, ch, verse = m.group(1), int(m.group(2)), int(m.group(3)) if m.group(3) else None
        if verse is None:  # whole chapters, e.g. "Luke 1–2"
            if ch in (1, 2):
                return True
            continue
        if book == 'Luke' and (ch == 1 or (ch == 2 and verse <= 38)):
            return True
        if book == 'Matthew' and ((ch == 1 and verse >= 16) or ch == 2):
            return True
    return False


def _quiz(q, level):
    """One quiz question in the shape the pages use."""
    t = q.get('t') if q.get('t') in ('mc', 'tf', 'id') else 'mc'
    out = {'lv': level, 't': t, 'q': q['q'], 'r': q['r'], 'pq': q.get('pq', '')}
    if t == 'mc':
        out['c'] = q['c']
        out['i'] = q['a']
        out['a'] = q['c'][q['a']]
    elif t == 'tf':
        out['a'] = ['True', 'Tama'] if q['a'] else ['False', 'Mali']
    else:
        out['a'] = q['a']
    return out


def select(b):
    d = {}
    # Family Feud-style questions: packs in a fixed order, the first FEUD_MAX questions
    packs = {p['id']: p for p in b['feud']}
    feud, n = [], 0
    for pid in FEUD_ORDER:
        p = packs.get(pid)
        if not p or n >= FEUD_MAX:
            continue
        items = [{'q': i['q'], 'a': i['a']} for i in p['items'][:FEUD_MAX - n]]
        n += len(items)
        feud.append({'id': pid, 'name': p['name'], 'items': items})
    d['feud'] = feud
    # Quiz Bee: a fixed mix per level
    qb = {}
    for lv in LEVELS:
        picked = []
        for t, k in QB_MIX[lv].items():
            picked += [_quiz(q, lv) for q in b['qb'] if q['lv'] == lv and q['t'] == t][:k]
        qb[lv] = picked
    d['qb'] = qb
    d['qb_total'] = len(b['qb'])
    used = {z['q'][0] for lv in LEVELS for z in qb[lv]}
    rest = [q for q in b['qb'] if q['q'][0] not in used and '___' not in q['q'][0]]
    d['adult'] = {lv: ([_quiz(q, lv) for q in rest if q['lv'] == lv and q['t'] == 'mc'][:ADULT_MIX[0]]
                       + [_quiz(q, lv) for q in rest if q['lv'] == lv and q['t'] == 'id'][:ADULT_MIX[1]]) for lv in ('average', 'difficult')}
    d['finish'] = [_quiz(q, q['lv']) for q in b['qb'] if q['t'] == 'id' and '___' in q['q'][0]][:FINISH_MAX]
    # Trivia: Bible Climb questions that are not also in the Quiz Bee bank
    in_qb = {q['q'][0] for q in b['qb']}
    d['trivia'] = {lv: [_quiz(dict(q, t='mc'), lv) for q in b['ak'] if q['t'] == lv and q['q'][0] not in in_qb][:TRIVIA_PER_LEVEL] for lv in LEVELS}
    d['ak_total'] = len(b['ak'])
    # Sino Ako? / Ano Ako?
    d['sino'] = {lv: {'who': [q for q in b['sa'] if q['t'] == lv and q['m'] == 'who'][:SINO_MIX[lv][0]],
                      'what': [q for q in b['sa'] if q['t'] == lv and q['m'] == 'what'][:SINO_MIX[lv][1]]} for lv in LEVELS}
    d['sa_total'] = len(b['sa'])
    # Henyo words
    d['henyo'] = {lv: {k: [x for x in b['hy'] if x['t'] == lv and x['k'] == k][:HENYO_PER_CAT] for k in HENYO_CATS} for lv in LEVELS}
    d['hy_total'] = len(b['hy'])
    # Christmas: everything in the banks about the birth of Jesus
    xq, seen = [], set()
    for lv in LEVELS:
        for q in [q for q in b['qb'] if q['lv'] == lv] + [dict(q, lv=lv, t='mc') for q in b['ak'] if q['t'] == lv]:
            if not _xmas(q['r']):
                continue
            z = _quiz(q, lv)
            key = (re.match(r'[^:]+:?\d*', q['r']).group(0), z['a'][0].split()[0].lower())
            if q['q'][0] in seen or key in seen:
                continue
            seen.update([q['q'][0], key])
            xq.append(z)
    d['xmas_quiz'] = xq[:24]
    xs = [q for q in b['sa'] if _xmas(q['r']) and not q['a'][0].startswith('John the Baptist')]
    d['xmas_sino'] = [q for q in xs if q['m'] == 'who'][:5] + [q for q in xs if q['m'] == 'what'][:3]
    d['xmas_henyo'] = [x for x in b['hy'] if _xmas(x['r'])][:30]
    d['xmas_feud'] = [{'q': i['q'], 'a': i['a']} for i in packs.get('christmas', {'items': []})['items']
                      if re.search(r'Christmas story|wise men', i['q'][0])]
    return d


def load():
    try:
        out = subprocess.run(['node', '-e', NODE, ROOT], capture_output=True, text=True, timeout=60, check=True).stdout
        d = select(json.loads(out))
        with open(CACHE, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=0)
        return d
    except Exception as e:  # no Node here: use the saved copy
        print('search_guides: using saved question lists (' + type(e).__name__ + ')')
        with open(CACHE, encoding='utf-8') as f:
            return json.load(f)


D = load()

# ---------- small HTML helpers (L = 0 for English, 1 for Tagalog) ----------
def E(s):
    return html.escape(str(s), quote=False)


LV = {'easy': ('Easy', 'Easy'), 'average': ('Average', 'Average'), 'difficult': ('Difficult', 'Difficult')}
ANS = ('Answer', 'Sagot')


PQ_TXT = ('📲 Post this in your FB group', '📲 I-post ito sa FB group')


def pq_link(pq, L):
    """Opens this exact question in Bible Pa-Quiz, ready to share as a question photo."""
    return f' <a class="pq noprint" href="/pa-quiz/play/#tanong={pq}">{PQ_TXT[L]}</a>' if pq else ''


def print_tools(L, answers=True):
    """Print buttons (the script and print styles are in build.py)."""
    one = ('🖨 Print this page', '🖨 I-print ang page na ito')[L]
    if not answers:
        return f'<p class="tools noprint"><button type="button" class="btn alt" data-print="1">{one}</button></p>'
    return ('<p class="tools noprint"><button type="button" class="btn alt" data-print="1">' + ('🖨 Print with answers', '🖨 I-print na may sagot')[L]
            + '</button><button type="button" class="btn alt" data-print="0">' + ('🖨 Print without answers', '🖨 I-print na walang sagot')[L] + '</button></p>')


def feud_box(i, item, L):
    return (f'<div class="box"><b>{i}. {E(item["q"][L])}</b><ol class="fa">'
            + ''.join(f'<li>{E(a[L])} <span class="pts">{a[2]}</span></li>' for a in item['a']) + '</ol></div>')


def quiz_list(items, L, start=1):
    out = [f'<ol class="ql" start="{start}">']
    for z in items:
        line = f'<li><b>{E(z["q"][L])}</b>'
        if z['t'] == 'mc':
            line += '<br>' + ' &nbsp; '.join(f'{"ABCD"[k]}. {E(c[L])}' for k, c in enumerate(z['c']))
            ans = f'{"ABCD"[z["i"]]}. {E(z["a"][L])}'
        elif z['t'] == 'tf':
            line += '<br>' + ('True or false?', 'Tama o mali?')[L]
            ans = E(z['a'][L])
        else:
            ans = E(z['a'][L])
        out.append(line + f'<br><span class="ans">{ANS[L]}: <b>{ans}</b> ({E(z["r"])})</span>{pq_link(z.get("pq"), L)}</li>')
    return ''.join(out) + '</ol>'


def sino_box(i, q, L):
    kind = (('Who am I?', 'Sino Ako?'), ('What am I?', 'Ano Ako?'))[q['m'] == 'what'][L]
    return (f'<div class="box"><b>{i}. {kind}</b><ol>' + ''.join(f'<li>{E(c[L])}</li>' for c in q['c'])
            + f'</ol><details><summary>{("Show the answer", "Ipakita ang sagot")[L]}</summary><p><b>{E(q["a"][L])}</b> ({E(q["r"])})</p></details>{pq_link(q.get("pq"), L)}</div>')


def words(items, L):
    return ', '.join(f'<b>{E(x["w"][L])}</b> ({E(x["r"])})' for x in items)


def last(L, kjv=True):
    return ('<p><small>' + (f'Last checked: {CHECKED[0]}.', f'Huling na-check: {CHECKED[1]}.')[L]
            + ((' Verses quoted from the King James Version.', ' Ang mga talata ay mula sa King James Version.')[L] if kjv else '') + '</small></p>')


N_FEUD = sum(len(p['items']) for p in D['feud'])
N_QB = sum(len(v) for v in D['qb'].values())
N_TRIVIA = sum(len(v) for v in D['trivia'].values())
N_SINO = sum(len(v['who']) + len(v['what']) for v in D['sino'].values())
N_HENYO = sum(len(v) for lv in D['henyo'].values() for v in lv.values())
N_XQ = len(D['xmas_quiz'])

PAGES = {}

# =====================================================================================
# 1. Bible games for youth fellowship
# =====================================================================================
PAGES['bible-games-para-sa-youth-fellowship'] = ('''
<p>Looking for Bible games for your youth group? Here are <b>10 games that work for youth fellowship, youth night and camp</b>: five that you play on a projector or TV with free ready-made questions, and five that need only Bibles and paper. All of them are team games, so shy members and new visitors can join without being put on the spot.</p>
<p><a class="btn" href="/#bible-games">▶ Open the free Bible games</a><a class="btn alt" href="/guides/group-games-sa-church/">12 games with no props</a></p>
<h2>The 10 games at a glance</h2>
<table><thead><tr><th>Game</th><th>Players</th><th>Time</th><th>You need</th></tr></thead><tbody>
<tr><td>1. Bible Bakbakan</td><td>2 teams</td><td>20–30 min</td><td>Projector or TV</td></tr>
<tr><td>2. Bible Quiz Bee</td><td>2 or more teams</td><td>20–30 min</td><td>Projector or TV</td></tr>
<tr><td>3. Bible Climb</td><td>One contestant at a time</td><td>10 min each</td><td>Projector or TV</td></tr>
<tr><td>4. Bible Henyo</td><td>Pairs from each team</td><td>15–20 min</td><td>Projector, TV or a phone</td></tr>
<tr><td>5. Bible Sino Ako?</td><td>2 or more teams</td><td>15–20 min</td><td>Projector or TV</td></tr>
<tr><td>6. Sword Drill</td><td>Any number</td><td>10–15 min</td><td>A Bible for each player</td></tr>
<tr><td>7. Bible Charades</td><td>2 teams</td><td>15 min</td><td>Slips of paper</td></tr>
<tr><td>8. Books of the Bible Relay</td><td>2 to 4 teams</td><td>10 min</td><td>Cards with book names</td></tr>
<tr><td>9. Memory Verse Relay</td><td>2 to 4 teams</td><td>10 min</td><td>Nothing</td></tr>
<tr><td>10. Tama o Mali Dash</td><td>Any number</td><td>10 min</td><td>Nothing</td></tr>
</tbody></table>
<h2>Five games for the projector or TV</h2>
<p>These are free on Dunong Laro, with no sign-up. Each has ready-made questions in English and Tagalog, and new ones are added every month.</p>
<h3>1. Bible Bakbakan (Family Feud-style)</h3>
<p>Two teams guess the most popular answers to questions like “Name a miracle of Jesus.” Three strikes and the other team can steal. You can also survey your own youth group on their phones during the week and play their answers on the night. <a href="/bakbakan/">Open Bible Bakbakan</a>, or see the <a href="/guides/bible-family-feud-questions-na-may-sagot/">ready questions with answers</a>.</p>
<h3>2. Bible Quiz Bee</h3>
<p>Easy, Average and Difficult rounds with a timer, a scoreboard, a Sword Drill round and a Clincher for ties. Good when you want every team answering at the same time. <a href="/quizbee/">Open Bible Quiz Bee</a>, or read the <a href="/guides/bible-quiz-bee-questions-na-may-sagot/">quiz bee questions with answers</a>.</p>
<h3>3. Bible Climb (Millionaire-style)</h3>
<p>One contestant climbs 15 steps of harder and harder questions, with lifelines and safe steps, while the whole group cheers. Pick one contestant from each team. <a href="/climb/">Open Bible Climb</a>.</p>
<h3>4. Bible Henyo (Pinoy Henyo-style)</h3>
<p>One player guesses a hidden Bible word while the partner may only answer Oo, Hindi or Pwede. It is loud, fast and funny, so it works well as the second game of the night. <a href="/henyo/">Open Bible Henyo</a>, or use the <a href="/guides/bible-henyo-words/">Bible word list</a> on paper.</p>
<h3>5. Bible Sino Ako? (Who Am I?)</h3>
<p>Teams guess a hidden Bible person, place or thing from up to five clues. An earlier guess scores more. <a href="/sinoako/">Open Bible Sino Ako?</a>, or read the <a href="/guides/bible-sino-ako-questions-na-may-sagot/">questions with clues and answers</a>.</p>
<h2>Five games that need only Bibles and paper</h2>
<h3>6. Sword Drill</h3>
<p>Everyone holds a closed Bible. The leader says “Attention!”, “Draw swords!”, gives a reference, then “Charge!” The first to find the verse stands and reads it. Verses that suit youth: Joshua 1:9, Psalm 119:9, Psalm 119:105, Proverbs 3:5–6, Philippians 4:13 and 1 Timothy 4:12. Full rules are in the <a href="/guides/sword-drill-sa-church/">Sword Drill guide</a>.</p>
<h3>7. Bible Charades</h3>
<p>Write Bible stories on slips of paper. A player acts one out without speaking while the team guesses within one minute. Stories that are easy to act:</p>
<ul><li>David and Goliath (1 Samuel 17)</li><li>The walls of Jericho (Joshua 6)</li><li>Jonah and the great fish (Jonah 1–2)</li><li>Daniel in the lions’ den (Daniel 6)</li><li>Jesus feeds the 5,000 (John 6:1–14)</li><li>Peter walks on the water (Matthew 14:22–33)</li><li>The Good Samaritan (Luke 10:30–37)</li><li>Zacchaeus climbs a tree (Luke 19:1–10)</li></ul>
<h3>8. Books of the Bible Relay</h3>
<p>Give each team a shuffled set of cards with Bible book names. One runner at a time places a card on the floor until the books are in the right order. Start with the first five books (Genesis, Exodus, Leviticus, Numbers, Deuteronomy) or the four Gospels (Matthew, Mark, Luke, John), then try a longer set.</p>
<h3>9. Memory Verse Relay</h3>
<p>Teams stand in a line. The first player says the first word of the verse, the next player the second word, and so on to the reference. A wrong word sends the team back to the start. Use a verse the group already knows, such as John 3:16, Psalm 119:105 or Philippians 4:13.</p>
<h3>10. Tama o Mali Dash</h3>
<p>Name one side of the room Tama and the other side Mali. Read a statement; players walk quickly to the side they choose. Those on the wrong side sit down. Sample statements:</p>
<ul><li>Noah built the ark. <b>Tama</b> (Genesis 6:14)</li><li>Jesus was born in Nazareth. <b>Mali</b>, in Bethlehem (Matthew 2:1)</li><li>David killed Goliath with a sling and a stone. <b>Tama</b> (1 Samuel 17:49–50)</li><li>Jonah was inside the great fish for three days and three nights. <b>Tama</b> (Jonah 1:17)</li><li>Paul wrote the book of Revelation. <b>Mali</b>, John wrote it (Revelation 1:1, 4)</li></ul>
<h2>A sample 60-minute youth fellowship</h2>
<table><thead><tr><th>Time</th><th>Part</th></tr></thead><tbody>
<tr><td>0:00</td><td>Welcome, prayer and mixed teams</td></tr>
<tr><td>0:05</td><td>Tama o Mali Dash (warm-up)</td></tr>
<tr><td>0:15</td><td>Bible Bakbakan, 4 rounds</td></tr>
<tr><td>0:40</td><td>Sword Drill, 6 verses on the night’s topic</td></tr>
<tr><td>0:50</td><td>Short message from one of the verses, then prayer</td></tr>
</tbody></table>
<h2>Tips for the host</h2>
<ul><li>Mix the teams, so friends do not all sit on one side and new visitors have a group at once.</li>
<li>Let the team answer together. Do not single out someone who does not know the Bible yet.</li>
<li>Keep prizes small. The point is God’s word and good friendships.</li>
<li>Skip dares and games that pair boys and girls as couples.</li>
<li>Close with one verse from the games and a short word about it.</li></ul>
<h2>Bible references</h2>
<ul><li>Joshua 1:9; Psalm 119:9, 105; Proverbs 3:5–6; Philippians 4:13; 1 Timothy 4:12; John 3:16</li><li>1 Samuel 17; Joshua 6; Jonah 1–2; Daniel 6; John 6:1–14; Matthew 14:22–33; Luke 10:30–37; Luke 19:1–10</li><li>Genesis 6:14; Matthew 2:1; Revelation 1:1, 4</li></ul>
''' + last(0) + '''
<div class="verse">“Let no man despise thy youth; but be thou an example of the believers, in word, in conversation, in charity, in spirit, in faith, in purity.” (1 Timothy 4:12)</div>
''', '''
<p>Naghahanap ka ba ng Bible games para sa youth group ninyo? Narito ang <b>10 laro na bagay sa youth fellowship, youth night at camp</b>: lima na nilalaro sa projector o TV na may libreng ready-made na tanong, at lima na Bible at papel lang ang kailangan. Pang-team ang lahat, kaya makakasali ang mahiyain at ang bagong bisita nang hindi napapahiya.</p>
<p><a class="btn" href="/#bible-games">▶ Buksan ang libreng Bible games</a><a class="btn alt" href="/guides/group-games-sa-church/">12 laro na walang props</a></p>
<h2>Ang 10 laro sa isang tingin</h2>
<table><thead><tr><th>Laro</th><th>Players</th><th>Oras</th><th>Kailangan</th></tr></thead><tbody>
<tr><td>1. Bible Bakbakan</td><td>2 team</td><td>20–30 minuto</td><td>Projector o TV</td></tr>
<tr><td>2. Bible Quiz Bee</td><td>2 o higit pang team</td><td>20–30 minuto</td><td>Projector o TV</td></tr>
<tr><td>3. Bible Climb</td><td>Isa-isang contestant</td><td>10 minuto bawat isa</td><td>Projector o TV</td></tr>
<tr><td>4. Bible Henyo</td><td>Magka-partner mula sa bawat team</td><td>15–20 minuto</td><td>Projector, TV o phone</td></tr>
<tr><td>5. Bible Sino Ako?</td><td>2 o higit pang team</td><td>15–20 minuto</td><td>Projector o TV</td></tr>
<tr><td>6. Sword Drill</td><td>Kahit ilan</td><td>10–15 minuto</td><td>Bible ng bawat player</td></tr>
<tr><td>7. Bible Charades</td><td>2 team</td><td>15 minuto</td><td>Maliliit na papel</td></tr>
<tr><td>8. Books of the Bible Relay</td><td>2 hanggang 4 na team</td><td>10 minuto</td><td>Cards na may pangalan ng books</td></tr>
<tr><td>9. Memory Verse Relay</td><td>2 hanggang 4 na team</td><td>10 minuto</td><td>Wala</td></tr>
<tr><td>10. Tama o Mali Takbuhan</td><td>Kahit ilan</td><td>10 minuto</td><td>Wala</td></tr>
</tbody></table>
<h2>Limang laro sa projector o TV</h2>
<p>Libre ang mga ito sa Dunong Laro at walang sign-up. May ready-made na tanong sa English at Tagalog ang bawat isa, at may bagong tanong bawat buwan.</p>
<h3>1. Bible Bakbakan (Family Feud-style)</h3>
<p>Huhulaan ng dalawang team ang pinakasikat na sagot sa tanong na gaya ng “Magbigay ng isang himala ni Jesus.” Tatlong mali, puwedeng agawin ng kabilang team ang points. Puwede ring i-survey ang sarili ninyong youth group sa phone nila sa loob ng linggo, tapos ang sagot nila ang lalaruin sa gabi ng fellowship. <a href="/bakbakan/">Buksan ang Bible Bakbakan</a>, o tingnan ang <a href="/guides/bible-family-feud-questions-na-may-sagot/">ready na questions na may sagot</a>.</p>
<h3>2. Bible Quiz Bee</h3>
<p>May Easy, Average at Difficult rounds, timer, scoreboard, Sword Drill round at Clincher kapag tabla. Bagay kapag gusto mong sabay-sabay sumasagot ang lahat ng team. <a href="/quizbee/">Buksan ang Bible Quiz Bee</a>, o basahin ang <a href="/guides/bible-quiz-bee-questions-na-may-sagot/">quiz bee questions na may sagot</a>.</p>
<h3>3. Bible Climb (Millionaire-style)</h3>
<p>Isang contestant ang aakyat sa 15 hakbang ng pahirap nang pahirap na tanong, may lifelines at safe steps, habang nagche-cheer ang buong grupo. Pumili ng isang contestant mula sa bawat team. <a href="/climb/">Buksan ang Bible Climb</a>.</p>
<h3>4. Bible Henyo (Pinoy Henyo-style)</h3>
<p>Huhulaan ng isang player ang nakatagong salita mula sa Biblia habang Oo, Hindi o Pwede lang ang sagot ng partner. Maingay, mabilis at nakakatawa, kaya bagay itong pangalawang laro ng gabi. <a href="/henyo/">Buksan ang Bible Henyo</a>, o gamitin sa papel ang <a href="/guides/bible-henyo-words/">listahan ng Bible words</a>.</p>
<h3>5. Bible Sino Ako?</h3>
<p>Huhulaan ng teams ang nakatagong tao, lugar o bagay sa Biblia mula sa hanggang limang clue. Mas maagang hula, mas malaking points. <a href="/sinoako/">Buksan ang Bible Sino Ako?</a>, o basahin ang <a href="/guides/bible-sino-ako-questions-na-may-sagot/">questions na may clues at sagot</a>.</p>
<h2>Limang laro na Bible at papel lang ang kailangan</h2>
<h3>6. Sword Drill</h3>
<p>Hawak ng lahat ang nakasarang Bible. Sasabihin ng leader ang “Attention!”, “Draw swords!”, ang reference, tapos “Charge!” Ang unang makahanap ng talata ang tatayo at babasa. Mga talatang bagay sa kabataan: Joshua 1:9, Psalm 119:9, Psalm 119:105, Proverbs 3:5–6, Philippians 4:13 at 1 Timothy 4:12. Nasa <a href="/guides/sword-drill-sa-church/">Sword Drill guide</a> ang buong rules.</p>
<h3>7. Bible Charades</h3>
<p>Isulat ang mga kuwento sa Biblia sa maliliit na papel. Iaarte ito ng isang player nang hindi nagsasalita habang hinuhulaan ng team niya sa loob ng isang minuto. Mga kuwentong madaling iarte:</p>
<ul><li>Si David at si Goliath (1 Samuel 17)</li><li>Ang pader ng Jericho (Joshua 6)</li><li>Si Jonah at ang malaking isda (Jonah 1–2)</li><li>Si Daniel sa yungib ng mga leon (Daniel 6)</li><li>Pinakain ni Jesus ang 5,000 (John 6:1–14)</li><li>Lumakad si Peter sa tubig (Matthew 14:22–33)</li><li>Ang Good Samaritan (Luke 10:30–37)</li><li>Umakyat si Zacchaeus sa puno (Luke 19:1–10)</li></ul>
<h3>8. Books of the Bible Relay</h3>
<p>Bigyan ang bawat team ng magkakahalong cards na may pangalan ng books ng Biblia. Isa-isang tatakbo ang players para ilapag ang card sa sahig hanggang tama na ang pagkakasunod-sunod. Simulan sa unang limang book (Genesis, Exodus, Leviticus, Numbers, Deuteronomy) o sa apat na Gospel (Matthew, Mark, Luke, John), tapos subukan ang mas mahaba.</p>
<h3>9. Memory Verse Relay</h3>
<p>Nakapila ang bawat team. Sasabihin ng unang player ang unang salita ng talata, ng kasunod ang pangalawang salita, hanggang sa reference. Kapag may nagkamali, babalik sa simula ang team. Gumamit ng talatang alam na ng grupo, gaya ng John 3:16, Psalm 119:105 o Philippians 4:13.</p>
<h3>10. Tama o Mali Takbuhan</h3>
<p>Gawing Tama ang isang gilid ng kuwarto at Mali ang kabila. Basahin ang isang pangungusap; mabilis na lalakad ang players sa gilid na pinili nila. Uupo ang nasa maling gilid. Halimbawa:</p>
<ul><li>Si Noah ang gumawa ng arko. <b>Tama</b> (Genesis 6:14)</li><li>Ipinanganak si Jesus sa Nazareth. <b>Mali</b>, sa Bethlehem (Matthew 2:1)</li><li>Pinatay ni David si Goliath gamit ang tirador at bato. <b>Tama</b> (1 Samuel 17:49–50)</li><li>Tatlong araw at tatlong gabi si Jonah sa loob ng malaking isda. <b>Tama</b> (Jonah 1:17)</li><li>Si Paul ang sumulat ng Revelation. <b>Mali</b>, si John ang sumulat (Revelation 1:1, 4)</li></ul>
<h2>Sample na 60-minutong youth fellowship</h2>
<table><thead><tr><th>Oras</th><th>Bahagi</th></tr></thead><tbody>
<tr><td>0:00</td><td>Pagbati, panalangin at pagbuo ng halo-halong teams</td></tr>
<tr><td>0:05</td><td>Tama o Mali Takbuhan (pampagising)</td></tr>
<tr><td>0:15</td><td>Bible Bakbakan, 4 na round</td></tr>
<tr><td>0:40</td><td>Sword Drill, 6 na talata tungkol sa topic ng gabi</td></tr>
<tr><td>0:50</td><td>Maikling mensahe mula sa isa sa mga talata, tapos panalangin</td></tr>
</tbody></table>
<h2>Tips para sa host</h2>
<ul><li>Paghaluin ang teams, para hindi magkakasama sa isang gilid ang magbabarkada at may grupo agad ang bagong bisita.</li>
<li>Hayaang sumagot nang sama-sama ang team. Huwag ituro ang isang taong hindi pa kabisado ang Biblia.</li>
<li>Maliit lang na prize. Ang punto ay ang salita ng Diyos at mabuting pagkakaibigan.</li>
<li>Iwasan ang dares at ang laro na nagpapares sa lalaki at babae bilang couple.</li>
<li>Tapusin sa isang talata mula sa mga laro at maikling paliwanag nito.</li></ul>
<h2>Bible references</h2>
<ul><li>Joshua 1:9; Psalm 119:9, 105; Proverbs 3:5–6; Philippians 4:13; 1 Timothy 4:12; John 3:16</li><li>1 Samuel 17; Joshua 6; Jonah 1–2; Daniel 6; John 6:1–14; Matthew 14:22–33; Luke 10:30–37; Luke 19:1–10</li><li>Genesis 6:14; Matthew 2:1; Revelation 1:1, 4</li></ul>
''' + last(1) + '''
<div class="verse">“Let no man despise thy youth; but be thou an example of the believers, in word, in conversation, in charity, in spirit, in faith, in purity.” (1 Timothy 4:12)</div>
''')

# =====================================================================================
# 2. Group games in church with few or no props
# =====================================================================================
PAGES['group-games-sa-church'] = ('''
<p>Here are <b>12 indoor group games for church that need few or no props</b>. They work for kids, youth, adults and mixed ages at a fellowship, family day, anniversary or camp. Each one is tied to a Bible story or verse, so the fun points back to God’s word.</p>
<p><a class="btn" href="/#bible-games">▶ Games for the projector</a><a class="btn alt" href="/guides/bible-games-para-sa-youth-fellowship/">Games for youth</a></p>
<h2>Icebreakers (5 minutes each)</h2>
<h3>1. Find Your Partner (Bible pairs)</h3>
<p>Write one name on each slip of paper and hand them out. Everyone looks for the person who holds the partner’s name, then the pair tells the group how the two are connected. Pairs to use:</p>
<ul><li>Abraham and Sarah (Genesis 17:15)</li><li>Moses and Aaron (Exodus 4:14–16)</li><li>Joshua and Caleb (Numbers 14:6)</li><li>Ruth and Naomi (Ruth 1:16)</li><li>David and Jonathan (1 Samuel 18:1)</li><li>Mary and Martha (Luke 10:38–39)</li><li>Paul and Silas (Acts 16:25)</li><li>Priscilla and Aquila (Acts 18:2)</li></ul>
<h3>2. Noah’s Ark Pairs</h3>
<p>Write each animal on two slips. Without talking, players make the animal’s sound or movement until they find their pair, then line up “two by two” (Genesis 7:8–9). Children love this one.</p>
<h3>3. Bible Initials</h3>
<p>In a circle, each person says their name and a Bible person or place that starts with the same letter: “I am Dan, like Daniel.” It helps a new group learn names quickly.</p>
<h2>Team games with no props</h2>
<h3>4. The Boat Is Sinking, Bible edition</h3>
<p>The leader says, “The boat is sinking! Group yourselves into the number of…” and names something from the Bible. Players who are left out sit down. Numbers to use:</p>
<ul><li>Gospels: 4 (Matthew, Mark, Luke, John)</li><li>Stones David picked from the brook: 5 (1 Samuel 17:40)</li><li>Fish the boy shared: 2, or loaves: 5 (John 6:9)</li><li>Days Lazarus had been in the tomb: 4 (John 11:39)</li><li>Days and nights Jonah was in the fish: 3 (Jonah 1:17)</li><li>Lepers Jesus healed: 10 (Luke 17:12–17)</li><li>Disciples Jesus chose: 12 (Matthew 10:1–4)</li></ul>
<h3>5. Bring Me, Bible edition</h3>
<p>The leader asks for an everyday thing with a Bible clue. The first team to bring it scores.</p>
<ul><li>What Moses took off at the burning bush: a sandal or shoe (Exodus 3:5)</li><li>What the woman lost and found: a coin (Luke 15:8–9)</li><li>What Jesus asked from the woman at the well: water (John 4:7)</li><li>What the boy shared with Jesus: bread or a biscuit (John 6:9)</li><li>What Dorcas made for the widows: a piece of clothing (Acts 9:39)</li><li>“A lamp unto my feet”: a flashlight or a phone light (Psalm 119:105)</li></ul>
<h3>6. Pass the Message</h3>
<p>Teams sit in a line. The leader whispers a short verse to the first player, who whispers it to the next, down to the last player, who says it aloud. The closest team wins. Try Psalm 23:1, Proverbs 3:5 or Philippians 4:13.</p>
<h3>7. Bible Alphabet</h3>
<p>In three minutes, each team lists Bible people and places from A to Z: Abraham (Genesis 12:1), Bethlehem (Micah 5:2), Caleb (Numbers 13:30), Daniel (Daniel 6:10), Esther (Esther 2:17) and so on. One point for each letter filled.</p>
<h3>8. Tama o Mali Dash</h3>
<p>One side of the room is Tama, the other is Mali. Read a statement and let players choose a side. Sample statements are in the <a href="/guides/bible-games-para-sa-youth-fellowship/">youth games guide</a>, and you can pull more from the <a href="/guides/bible-quiz-bee-questions-na-may-sagot/">quiz bee questions</a>.</p>
<h2>Team games with paper or a Bible</h2>
<h3>9. Build the Verse</h3>
<p>Write a verse on paper and cut it into single words. Give each team a shuffled set; the first to put the verse in order wins. Verses that work: Joshua 1:9, Psalm 119:105 and John 14:6.</p>
<h3>10. Bible Pictionary</h3>
<p>A player draws on a board or sheet of paper while the team guesses. No letters or numbers. Words to draw:</p>
<ul><li>Noah’s ark (Genesis 6:14)</li><li>Rainbow (Genesis 9:13)</li><li>Burning bush (Exodus 3:2)</li><li>Sling and stones (1 Samuel 17:40)</li><li>Lions’ den (Daniel 6:16)</li><li>Great fish (Jonah 1:17)</li><li>Manger (Luke 2:7)</li><li>Boat in a storm (Mark 4:37–39)</li><li>Five loaves and two fish (John 6:9)</li><li>Empty tomb (Luke 24:2–3)</li></ul>
<h3>11. Sword Drill</h3>
<p>The classic race to find a verse: “Attention!”, “Draw swords!”, the reference, “Charge!” See the <a href="/guides/sword-drill-sa-church/">Sword Drill guide</a> for commands, fair judging and scoring.</p>
<h3>12. Bible Charades</h3>
<p>Act out a Bible story without speaking while your team guesses. A list of stories is in the <a href="/guides/bible-games-para-sa-youth-fellowship/">youth games guide</a>.</p>
<h2>If you have a TV or projector</h2>
<p>These free games have ready-made questions, so you do not need to prepare anything:</p>
<ul><li><a href="/bakbakan/">Bible Bakbakan</a>, a Family Feud-style survey game (<a href="/guides/bible-family-feud-questions-na-may-sagot/">questions with answers</a>)</li>
<li><a href="/quizbee/">Bible Quiz Bee</a> with a Sword Drill round (<a href="/guides/bible-quiz-bee-questions-na-may-sagot/">questions with answers</a>)</li>
<li><a href="/climb/">Bible Climb</a>, a Millionaire-style quiz (<a href="/guides/bible-trivia-questions-tagalog/">trivia questions</a>)</li>
<li><a href="/henyo/">Bible Henyo</a>, a Pinoy Henyo-style guessing game (<a href="/guides/bible-henyo-words/">word list</a>)</li>
<li><a href="/sinoako/">Bible Sino Ako?</a>, a clue-by-clue guessing game (<a href="/guides/bible-sino-ako-questions-na-may-sagot/">questions with clues</a>)</li></ul>
<h2>Which game for which group</h2>
<table><thead><tr><th>Group</th><th>Good picks</th></tr></thead><tbody>
<tr><td>Kids</td><td>Noah’s Ark Pairs, Bring Me, Bible Pictionary, Tama o Mali Dash</td></tr>
<tr><td>Youth</td><td>The Boat Is Sinking, Bible Alphabet, Pass the Message, Sword Drill</td></tr>
<tr><td>Adults and seniors</td><td>Find Your Partner, Build the Verse, Bible Alphabet (seated)</td></tr>
<tr><td>Mixed ages</td><td>Bible Charades, Bring Me, Build the Verse, with every team a mix of ages</td></tr>
</tbody></table>
<h2>Keep it safe and right for all ages</h2>
<ul><li>Clear the floor before running games, and let anyone who cannot run be the team’s judge or reader.</li>
<li>Play in teams. Skip dares, and skip games that pair boys and girls as couples.</li>
<li>Keep score lightly and cheer for every team.</li></ul>
<h2>Bible references</h2>
<ul><li>Genesis 6:14; 7:8–9; 9:13; 12:1; 17:15; Exodus 3:2, 5; 4:14–16; Numbers 13:30; 14:6; Ruth 1:16</li><li>1 Samuel 17:40; 18:1; Esther 2:17; Psalm 23:1; 119:105; Proverbs 3:5; Daniel 6:10, 16; Jonah 1:17; Micah 5:2</li><li>Matthew 10:1–4; Mark 4:37–39; Luke 2:7; 10:38–39; 15:8–9; 17:12–17; 24:2–3; John 4:7; 6:9; 11:39; 14:6</li><li>Acts 9:39; 16:25; 18:2; Philippians 4:13; Joshua 1:9</li></ul>
''' + last(0) + '''
<div class="verse">“Behold, how good and how pleasant it is for brethren to dwell together in unity!” (Psalm 133:1)</div>
''', '''
<p>Narito ang <b>12 indoor group games sa church na kaunti o walang props</b>. Bagay sa kids, youth, adults at halo-halong edad sa fellowship, family day, anniversary o camp. May kaugnay na kuwento o talata sa Biblia ang bawat isa, kaya ang saya ay bumabalik sa salita ng Diyos.</p>
<p><a class="btn" href="/#bible-games">▶ Laro para sa projector</a><a class="btn alt" href="/guides/bible-games-para-sa-youth-fellowship/">Laro para sa youth</a></p>
<h2>Icebreakers (5 minuto bawat isa)</h2>
<h3>1. Hanapin ang Kapareha (Bible pairs)</h3>
<p>Isulat ang isang pangalan sa bawat papel at ipamigay. Hahanapin ng bawat isa ang may hawak ng pangalan ng kapareha niya, tapos sasabihin ng magkapareha sa grupo kung paano sila magkaugnay. Mga puwedeng gamitin:</p>
<ul><li>Abraham at Sarah (Genesis 17:15)</li><li>Moses at Aaron (Exodus 4:14–16)</li><li>Joshua at Caleb (Numbers 14:6)</li><li>Ruth at Naomi (Ruth 1:16)</li><li>David at Jonathan (1 Samuel 18:1)</li><li>Mary at Martha (Luke 10:38–39)</li><li>Paul at Silas (Acts 16:25)</li><li>Priscilla at Aquila (Acts 18:2)</li></ul>
<h3>2. Noah’s Ark Pairs</h3>
<p>Isulat ang bawat hayop sa dalawang papel. Nang hindi nagsasalita, gagayahin ng players ang tunog o galaw ng hayop hanggang mahanap ang kapareha, tapos pipila nang “dala-dalawa” (Genesis 7:8–9). Gustong-gusto ito ng mga bata.</p>
<h3>3. Bible Initials</h3>
<p>Nakabilog ang lahat. Sasabihin ng bawat isa ang pangalan niya at isang tao o lugar sa Biblia na pareho ang unang letra: “Ako si Dan, gaya ni Daniel.” Mabilis nitong naipapakilala ang isa’t isa sa bagong grupo.</p>
<h2>Team games na walang props</h2>
<h3>4. The Boat Is Sinking, Bible edition</h3>
<p>Sasabihin ng leader, “The boat is sinking! Group yourselves into the number of…” at babanggit ng bagay mula sa Biblia. Uupo ang hindi nakasama sa grupo. Mga bilang na puwedeng gamitin:</p>
<ul><li>Gospels: 4 (Matthew, Mark, Luke, John)</li><li>Batong pinulot ni David sa batis: 5 (1 Samuel 17:40)</li><li>Isdang ibinahagi ng bata: 2, o tinapay: 5 (John 6:9)</li><li>Araw na nasa libingan si Lazarus: 4 (John 11:39)</li><li>Araw at gabi ni Jonah sa loob ng isda: 3 (Jonah 1:17)</li><li>Ketonging pinagaling ni Jesus: 10 (Luke 17:12–17)</li><li>Alagad na pinili ni Jesus: 12 (Matthew 10:1–4)</li></ul>
<h3>5. Bring Me, Bible edition</h3>
<p>Hihingi ang leader ng pang-araw-araw na bagay gamit ang clue mula sa Biblia. Ang unang team na makapagdala ang may point.</p>
<ul><li>Hinubad ni Moses sa harap ng nagliliyab na puno: sandalyas o sapatos (Exodus 3:5)</li><li>Nawala at nahanap ng babae: barya (Luke 15:8–9)</li><li>Hiningi ni Jesus sa babae sa balon: tubig (John 4:7)</li><li>Ibinahagi ng bata kay Jesus: tinapay o biskwit (John 6:9)</li><li>Ginawa ni Dorcas para sa mga balo: damit (Acts 9:39)</li><li>“Ilawan sa aking mga paa”: flashlight o ilaw ng phone (Psalm 119:105)</li></ul>
<h3>6. Pasa-Mensahe</h3>
<p>Nakapila at nakaupo ang teams. Ibubulong ng leader ang isang maikling talata sa unang player, ibubulong niya ito sa kasunod, hanggang sa huli na magsasabi nito nang malakas. Panalo ang pinakamalapit sa tamang talata. Subukan ang Psalm 23:1, Proverbs 3:5 o Philippians 4:13.</p>
<h3>7. Bible Alphabet</h3>
<p>Sa loob ng tatlong minuto, ililista ng bawat team ang mga tao at lugar sa Biblia mula A hanggang Z: Abraham (Genesis 12:1), Bethlehem (Micah 5:2), Caleb (Numbers 13:30), Daniel (Daniel 6:10), Esther (Esther 2:17) at iba pa. Isang point sa bawat letrang may sagot.</p>
<h3>8. Tama o Mali Takbuhan</h3>
<p>Tama ang isang gilid ng kuwarto, Mali ang kabila. Basahin ang pangungusap at papiliin ng gilid ang players. May mga halimbawa sa <a href="/guides/bible-games-para-sa-youth-fellowship/">guide ng youth games</a>, at puwede kang kumuha ng iba pa sa <a href="/guides/bible-quiz-bee-questions-na-may-sagot/">quiz bee questions</a>.</p>
<h2>Team games na may papel o Bible</h2>
<h3>9. Buuin ang Verse</h3>
<p>Isulat ang isang talata sa papel at gupitin nang paisa-isang salita. Bigyan ang bawat team ng magkakahalong piraso; panalo ang unang makabuo ng talata. Mga talatang bagay: Joshua 1:9, Psalm 119:105 at John 14:6.</p>
<h3>10. Bible Pictionary</h3>
<p>Magdo-drawing ang isang player sa board o papel habang hinuhulaan ng team niya. Bawal ang letra at numero. Mga puwedeng i-drawing:</p>
<ul><li>Arko ni Noah (Genesis 6:14)</li><li>Bahaghari (Genesis 9:13)</li><li>Nagliliyab na puno (Exodus 3:2)</li><li>Tirador at mga bato (1 Samuel 17:40)</li><li>Yungib ng mga leon (Daniel 6:16)</li><li>Malaking isda (Jonah 1:17)</li><li>Sabsaban (Luke 2:7)</li><li>Bangka sa gitna ng bagyo (Mark 4:37–39)</li><li>Limang tinapay at dalawang isda (John 6:9)</li><li>Libingang walang laman (Luke 24:2–3)</li></ul>
<h3>11. Sword Drill</h3>
<p>Ang kilalang unahan sa paghanap ng talata: “Attention!”, “Draw swords!”, ang reference, “Charge!” Basahin ang <a href="/guides/sword-drill-sa-church/">Sword Drill guide</a> para sa commands, patas na paghuhusga at scoring.</p>
<h3>12. Bible Charades</h3>
<p>Iarte ang isang kuwento sa Biblia nang hindi nagsasalita habang hinuhulaan ng team mo. May listahan ng mga kuwento sa <a href="/guides/bible-games-para-sa-youth-fellowship/">guide ng youth games</a>.</p>
<h2>Kung may TV o projector</h2>
<p>May ready-made na tanong ang mga libreng larong ito, kaya wala ka nang ihahanda:</p>
<ul><li><a href="/bakbakan/">Bible Bakbakan</a>, Family Feud-style na survey game (<a href="/guides/bible-family-feud-questions-na-may-sagot/">questions na may sagot</a>)</li>
<li><a href="/quizbee/">Bible Quiz Bee</a> na may Sword Drill round (<a href="/guides/bible-quiz-bee-questions-na-may-sagot/">questions na may sagot</a>)</li>
<li><a href="/climb/">Bible Climb</a>, Millionaire-style na quiz (<a href="/guides/bible-trivia-questions-tagalog/">trivia questions</a>)</li>
<li><a href="/henyo/">Bible Henyo</a>, Pinoy Henyo-style na hulaan (<a href="/guides/bible-henyo-words/">listahan ng words</a>)</li>
<li><a href="/sinoako/">Bible Sino Ako?</a>, clue-by-clue na hulaan (<a href="/guides/bible-sino-ako-questions-na-may-sagot/">questions na may clues</a>)</li></ul>
<h2>Aling laro para sa aling grupo</h2>
<table><thead><tr><th>Grupo</th><th>Magandang piliin</th></tr></thead><tbody>
<tr><td>Kids</td><td>Noah’s Ark Pairs, Bring Me, Bible Pictionary, Tama o Mali Takbuhan</td></tr>
<tr><td>Youth</td><td>The Boat Is Sinking, Bible Alphabet, Pasa-Mensahe, Sword Drill</td></tr>
<tr><td>Adults at seniors</td><td>Hanapin ang Kapareha, Buuin ang Verse, Bible Alphabet (nakaupo)</td></tr>
<tr><td>Halo-halong edad</td><td>Bible Charades, Bring Me, Buuin ang Verse, at halo-halo ang edad sa bawat team</td></tr>
</tbody></table>
<h2>Ligtas at angkop sa lahat ng edad</h2>
<ul><li>Linisin ang sahig bago ang takbuhan, at gawing judge o tagabasa ng team ang hindi puwedeng tumakbo.</li>
<li>Maglaro nang pa-team. Iwasan ang dares at ang laro na nagpapares sa lalaki at babae bilang couple.</li>
<li>Huwag masyadong seryosohin ang score, at i-cheer ang bawat team.</li></ul>
<h2>Bible references</h2>
<ul><li>Genesis 6:14; 7:8–9; 9:13; 12:1; 17:15; Exodus 3:2, 5; 4:14–16; Numbers 13:30; 14:6; Ruth 1:16</li><li>1 Samuel 17:40; 18:1; Esther 2:17; Psalm 23:1; 119:105; Proverbs 3:5; Daniel 6:10, 16; Jonah 1:17; Micah 5:2</li><li>Matthew 10:1–4; Mark 4:37–39; Luke 2:7; 10:38–39; 15:8–9; 17:12–17; 24:2–3; John 4:7; 6:9; 11:39; 14:6</li><li>Acts 9:39; 16:25; 18:2; Philippians 4:13; Joshua 1:9</li></ul>
''' + last(1) + '''
<div class="verse">“Behold, how good and how pleasant it is for brethren to dwell together in unity!” (Psalm 133:1)</div>
''')


# =====================================================================================
# 3. Christmas party Bible games
# =====================================================================================
def christmas(L):
    t = lambda en, tl: (en, tl)[L]
    feud = ''.join(feud_box(i + 1, x, L) for i, x in enumerate(D['xmas_feud']))
    sino = ''.join(sino_box(i + 1, q, L) for i, q in enumerate(D['xmas_sino']))
    return t(f'''
<p>For a church Christmas party, the best games point back to the birth of Jesus in Luke 1–2 and Matthew 1–2. Here are <b>7 Christmas Bible games</b> for kids, youth and adults, with ready questions, clues and words, so the host has almost nothing to prepare.</p>
<p><a class="btn" href="/bakbakan/">▶ Open Bible Bakbakan</a><a class="btn alt" href="/quizbee/">Bible Quiz Bee</a></p>
{print_tools(L)}
<p class="noprint"><small>Tap <b>📲 Post this in your FB group</b> under a question to open it in Bible Pa-Quiz as a ready question photo, with the answer photo for later.</small></p>
<div class="verse">“For unto you is born this day in the city of David a Saviour, which is Christ the Lord.” (Luke 2:11)</div>
<h2>1. Christmas Bible Bakbakan</h2>
<p>A Family Feud-style round. Two teams guess the most popular answers. In <a href="/bakbakan/">Bible Bakbakan</a>, open <b>Ready-made questions</b> and tick the Christmas pack. Three questions from the pack:</p>
{feud}
<h2>2. Christmas Bible Quiz ({N_XQ} questions with answers)</h2>
<p>Read these aloud, or play them on the projector in <a href="/quizbee/">Bible Quiz Bee</a>. They go from easy to difficult.</p>
{quiz_list(D['xmas_quiz'], L)}
<h2>3. Christmas Sino Ako?</h2>
<p>Read one clue at a time. A team that guesses on an earlier clue scores more. Play more in <a href="/sinoako/">Bible Sino Ako?</a>.</p>
{sino}
<h2>4. Christmas Henyo</h2>
<p>One player guesses the word while the partner may only say Oo, Hindi or Pwede. Words from the Christmas story:</p>
<p>{words(D['xmas_henyo'], L)}</p>
<p>Play with a timer and scores in <a href="/henyo/">Bible Henyo</a>.</p>
<h2>5. Christmas Sword Drill</h2>
<p>“Attention!”, “Draw swords!”, the reference, “Charge!” The first to find the verse stands and reads it.</p>
<ul><li>Isaiah 7:14</li><li>Isaiah 9:6</li><li>Micah 5:2</li><li>Matthew 1:21</li><li>Matthew 1:23</li><li>Matthew 2:10–11</li><li>Luke 1:30–31</li><li>Luke 2:7</li><li>Luke 2:10–11</li><li>Luke 2:14</li><li>John 1:14</li><li>Galatians 4:4–5</li></ul>
<h2>6. Put the Story in Order</h2>
<p>Write these eight events from Luke 2:1–20 on strips of paper and shuffle them. The first team to put them in order wins. Then read the passage aloud to check.</p>
<ol><li>Caesar Augustus orders a census (Luke 2:1)</li><li>Joseph and Mary travel to Bethlehem (Luke 2:4–5)</li><li>Jesus is born and laid in a manger (Luke 2:6–7)</li><li>Shepherds watch their flock by night (Luke 2:8)</li><li>An angel tells them the good news (Luke 2:9–12)</li><li>A multitude of angels praises God (Luke 2:13–14)</li><li>The shepherds hurry to Bethlehem and find the baby (Luke 2:15–16)</li><li>The shepherds tell everyone and go back praising God (Luke 2:17–20)</li></ol>
<h2>7. Tama o Mali, Christmas edition</h2>
<p>One side of the room is Tama, the other is Mali. Read each statement and let players choose a side.</p>
<ul><li>The Bible says there were three wise men. <b>Mali.</b> It does not give their number; it names three gifts (Matthew 2:1, 11).</li>
<li>The wise men saw the young child in a house. <b>Tama</b> (Matthew 2:11).</li>
<li>Angels appeared to the shepherds at night. <b>Tama</b> (Luke 2:8–9).</li>
<li>An angel told Joseph in a dream to name the child Jesus. <b>Tama</b> (Matthew 1:20–21).</li>
<li>Mary laid Jesus in a manger because there was no room in the inn. <b>Tama</b> (Luke 2:7).</li>
<li>Jesus was born in Nazareth. <b>Mali</b>, in Bethlehem (Luke 2:4–7).</li></ul>
<h2>A 60-minute Christmas party program</h2>
<table><thead><tr><th>Time</th><th>Part</th></tr></thead><tbody>
<tr><td>0:00</td><td>Welcome, prayer and a Christmas song</td></tr>
<tr><td>0:05</td><td>Tama o Mali, Christmas edition</td></tr>
<tr><td>0:15</td><td>Christmas Bible Bakbakan, 4 rounds</td></tr>
<tr><td>0:35</td><td>Put the Story in Order, then read Luke 2:1–20</td></tr>
<tr><td>0:45</td><td>Short message on Luke 2:10–11, prayer</td></tr>
<tr><td>0:55</td><td>Prizes, gifts and food</td></tr>
</tbody></table>
<h2>Tips</h2>
<ul><li>Mix kids, youth and adults in each team, so families can play together.</li>
<li>Read the Christmas passage aloud at some point in the party. For some visitors it may be the first time they hear it.</li>
<li>Keep prizes simple and give something small to every team.</li></ul>
<h2>Bible references</h2>
<ul><li>Isaiah 7:14; 9:6; Micah 5:2; Matthew 1:20–23; Matthew 2:1–16</li><li>Luke 1:26–38; Luke 2:1–38; John 1:14; Galatians 4:4–5</li></ul>
{last(0)}
<div class="verse">“And the angel said unto them, Fear not: for, behold, I bring you good tidings of great joy, which shall be to all people.” (Luke 2:10)</div>
''', f'''
<p>Sa Christmas party ng church, ang pinakamagandang laro ay ang bumabalik sa kapanganakan ni Jesus sa Luke 1–2 at Matthew 1–2. Narito ang <b>7 Christmas Bible games</b> para sa kids, youth at adults, may ready na tanong, clues at words, kaya halos wala nang ihahanda ang host.</p>
<p><a class="btn" href="/bakbakan/">▶ Buksan ang Bible Bakbakan</a><a class="btn alt" href="/quizbee/">Bible Quiz Bee</a></p>
{print_tools(L)}
<p class="noprint"><small>I-tap ang <b>📲 I-post ito sa FB group</b> sa ilalim ng tanong para buksan ito sa Bible Pa-Quiz bilang ready na Tanong photo, may Sagot photo para mamaya.</small></p>
<div class="verse">“For unto you is born this day in the city of David a Saviour, which is Christ the Lord.” (Luke 2:11)</div>
<h2>1. Christmas Bible Bakbakan</h2>
<p>Family Feud-style na round. Huhulaan ng dalawang team ang pinakasikat na sagot. Sa <a href="/bakbakan/">Bible Bakbakan</a>, buksan ang <b>Ready-made questions</b> at i-tick ang Christmas pack. Tatlong tanong mula sa pack:</p>
{feud}
<h2>2. Christmas Bible Quiz ({N_XQ} tanong na may sagot)</h2>
<p>Basahin nang malakas, o laruin sa projector gamit ang <a href="/quizbee/">Bible Quiz Bee</a>. Mula madali hanggang mahirap ang pagkakasunod.</p>
{quiz_list(D['xmas_quiz'], L)}
<h2>3. Christmas Sino Ako?</h2>
<p>Basahin ang clue nang paisa-isa. Mas malaki ang points ng team na makahula sa mas maagang clue. Marami pa sa <a href="/sinoako/">Bible Sino Ako?</a>.</p>
{sino}
<h2>4. Christmas Henyo</h2>
<p>Huhulaan ng isang player ang salita habang Oo, Hindi o Pwede lang ang puwedeng sabihin ng partner. Mga salita mula sa kuwento ng Pasko:</p>
<p>{words(D['xmas_henyo'], L)}</p>
<p>Laruin nang may timer at scores sa <a href="/henyo/">Bible Henyo</a>.</p>
<h2>5. Christmas Sword Drill</h2>
<p>“Attention!”, “Draw swords!”, ang reference, “Charge!” Ang unang makahanap ng talata ang tatayo at babasa.</p>
<ul><li>Isaiah 7:14</li><li>Isaiah 9:6</li><li>Micah 5:2</li><li>Matthew 1:21</li><li>Matthew 1:23</li><li>Matthew 2:10–11</li><li>Luke 1:30–31</li><li>Luke 2:7</li><li>Luke 2:10–11</li><li>Luke 2:14</li><li>John 1:14</li><li>Galatians 4:4–5</li></ul>
<h2>6. Ayusin ang Kuwento</h2>
<p>Isulat sa mga piraso ng papel ang walong pangyayaring ito mula sa Luke 2:1–20 at paghaluin. Panalo ang unang team na makapag-ayos nito. Pagkatapos, basahin nang malakas ang talata para i-check.</p>
<ol><li>Nag-utos si Caesar Augustus ng census (Luke 2:1)</li><li>Naglakbay sina Joseph at Mary papuntang Bethlehem (Luke 2:4–5)</li><li>Ipinanganak si Jesus at inihiga sa sabsaban (Luke 2:6–7)</li><li>Nagbabantay ang mga pastol sa kanilang kawan sa gabi (Luke 2:8)</li><li>Sinabi ng isang anghel ang mabuting balita (Luke 2:9–12)</li><li>Nagpuri sa Diyos ang napakaraming anghel (Luke 2:13–14)</li><li>Nagmadali ang mga pastol papuntang Bethlehem at nakita ang sanggol (Luke 2:15–16)</li><li>Ibinalita ito ng mga pastol sa lahat at bumalik silang nagpupuri sa Diyos (Luke 2:17–20)</li></ol>
<h2>7. Tama o Mali, Christmas edition</h2>
<p>Tama ang isang gilid ng kuwarto, Mali ang kabila. Basahin ang bawat pangungusap at papiliin ng gilid ang players.</p>
<ul><li>Sinasabi ng Biblia na tatlo ang pantas (wise men). <b>Mali.</b> Hindi sinabi kung ilan sila; tatlong regalo ang binanggit (Matthew 2:1, 11).</li>
<li>Sa isang bahay nakita ng mga pantas ang bata. <b>Tama</b> (Matthew 2:11).</li>
<li>Nagpakita ang mga anghel sa mga pastol sa gabi. <b>Tama</b> (Luke 2:8–9).</li>
<li>Sinabi ng anghel kay Joseph sa panaginip na Jesus ang ipangalan sa bata. <b>Tama</b> (Matthew 1:20–21).</li>
<li>Inihiga ni Mary si Jesus sa sabsaban dahil wala nang lugar sa bahay-panuluyan. <b>Tama</b> (Luke 2:7).</li>
<li>Ipinanganak si Jesus sa Nazareth. <b>Mali</b>, sa Bethlehem (Luke 2:4–7).</li></ul>
<h2>60-minutong program ng Christmas party</h2>
<table><thead><tr><th>Oras</th><th>Bahagi</th></tr></thead><tbody>
<tr><td>0:00</td><td>Pagbati, panalangin at isang Christmas song</td></tr>
<tr><td>0:05</td><td>Tama o Mali, Christmas edition</td></tr>
<tr><td>0:15</td><td>Christmas Bible Bakbakan, 4 na round</td></tr>
<tr><td>0:35</td><td>Ayusin ang Kuwento, tapos basahin ang Luke 2:1–20</td></tr>
<tr><td>0:45</td><td>Maikling mensahe mula sa Luke 2:10–11, panalangin</td></tr>
<tr><td>0:55</td><td>Prizes, regalo at kainan</td></tr>
</tbody></table>
<h2>Tips</h2>
<ul><li>Paghaluin ang kids, youth at adults sa bawat team, para makapaglaro nang magkakasama ang pamilya.</li>
<li>Basahin nang malakas ang kuwento ng Pasko sa isang bahagi ng party. Para sa ilang bisita, baka ito ang unang beses na marinig nila ito.</li>
<li>Simple lang ang prizes, at bigyan ng kahit maliit ang bawat team.</li></ul>
<h2>Bible references</h2>
<ul><li>Isaiah 7:14; 9:6; Micah 5:2; Matthew 1:20–23; Matthew 2:1–16</li><li>Luke 1:26–38; Luke 2:1–38; John 1:14; Galatians 4:4–5</li></ul>
{last(1)}
<div class="verse">“And the angel said unto them, Fear not: for, behold, I bring you good tidings of great joy, which shall be to all people.” (Luke 2:10)</div>
''')


PAGES['christmas-party-games-sa-church'] = (christmas(0), christmas(1))


# =====================================================================================
# 4. Family Feud-style questions with answers
# =====================================================================================
def feud_page(L):
    t = lambda en, tl: (en, tl)[L]
    body, i = '', 0
    for p in D['feud']:
        body += f'<h2>{E(p["name"][L])}</h2>'
        for item in p['items']:
            i += 1
            body += feud_box(i, item, L)
    return t(f'''
<p>Here are <b>{N_FEUD} ready Family Feud-style Bible questions with answers and points</b>, for youth fellowship, family day, a Christmas party or Sunday School. Read them from this page, or play them free in Bible Bakbakan, which already has the board, strikes, scores and a Fast Money round.</p>
<p><a class="btn" href="/bakbakan/">▶ Play these in Bible Bakbakan</a><a class="btn alt" href="/guides/paano-maglaro-ng-bible-family-feud/">Full rules</a></p>
{print_tools(L)}
<div class="box"><b>About the points.</b> The points are sample answers written by Dunong, not a real survey of 100 people. For the real answers of your own church, make a survey in Bible Bakbakan and let members answer on their phones.</div>
<h2>How to play in one minute</h2>
<ol><li>Form two teams. Read the question.</li>
<li>The team in control gives answers one at a time. Each answer on the list scores its points.</li>
<li>Three wrong answers (strikes) and the other team may steal the round with one correct answer.</li>
<li>Play four or five questions. The team with the most points wins.</li></ol>
{body}
<h2>Tips for the host</h2>
<ul><li>For kids, use Bible Basics and For Kids. For youth and adults, add the Old and New Testament questions.</li>
<li>Accept an answer that means the same thing, even if the words differ.</li>
<li>In Bible Bakbakan, the Kids, Youth and Adults filter shows only the questions that fit your group, and new questions are added every month.</li></ul>
{last(0)}
<div class="verse">“Let the word of Christ dwell in you richly in all wisdom; teaching and admonishing one another in psalms and hymns and spiritual songs, singing with grace in your hearts to the Lord.” (Colossians 3:16)</div>
''', f'''
<p>Narito ang <b>{N_FEUD} ready na Family Feud-style na Bible questions na may sagot at points</b>, para sa youth fellowship, family day, Christmas party o Sunday School. Puwedeng basahin mula sa page na ito, o laruin nang libre sa Bible Bakbakan, na may board, strikes, scores at Fast Money round na.</p>
<p><a class="btn" href="/bakbakan/">▶ Laruin sa Bible Bakbakan</a><a class="btn alt" href="/guides/paano-maglaro-ng-bible-family-feud/">Buong rules</a></p>
{print_tools(L)}
<div class="box"><b>Tungkol sa points.</b> Sample na sagot lang ang points na isinulat ng Dunong, hindi galing sa totoong survey ng 100 tao. Para sa totoong sagot ng sarili ninyong church, gumawa ng survey sa Bible Bakbakan at pasagutin ang members sa phone nila.</div>
<h2>Paano laruin sa isang minuto</h2>
<ol><li>Bumuo ng dalawang team. Basahin ang tanong.</li>
<li>Isa-isang sasagot ang team na may hawak ng round. May points ang bawat sagot na nasa listahan.</li>
<li>Kapag tatlo na ang mali (strike), puwedeng agawin ng kabilang team ang round gamit ang isang tamang sagot.</li>
<li>Maglaro ng apat o limang tanong. Panalo ang team na may pinakamaraming points.</li></ol>
{body}
<h2>Tips para sa host</h2>
<ul><li>Para sa kids, gamitin ang Bible Basics at Para sa mga Bata. Para sa youth at adults, idagdag ang tanong mula sa Luma at Bagong Tipan.</li>
<li>Tanggapin ang sagot na pareho ang ibig sabihin kahit iba ang salita.</li>
<li>Sa Bible Bakbakan, ipinapakita ng Kids, Youth at Adults filter ang tanong na bagay lang sa grupo ninyo, at may bagong tanong bawat buwan.</li></ul>
{last(1)}
<div class="verse">“Let the word of Christ dwell in you richly in all wisdom; teaching and admonishing one another in psalms and hymns and spiritual songs, singing with grace in your hearts to the Lord.” (Colossians 3:16)</div>
''')


PAGES['bible-family-feud-questions-na-may-sagot'] = (feud_page(0), feud_page(1))


# =====================================================================================
# 5. Quiz bee questions with answers   6. Trivia questions (multiple choice)
# =====================================================================================
def leveled(src, L):
    body, n = '', 1
    for lv in LEVELS:
        items = src[lv]
        body += f'<h2>{LV[lv][L]} ({len(items)})</h2>' + quiz_list(items, L, n)
        n += len(items)
    return body


def qb_page(L):
    t = lambda en, tl: (en, tl)[L]
    return t(f'''
<p>Here are <b>{N_QB} Bible quiz bee questions with answers and Bible references</b>, sorted into Easy, Average and Difficult. Use them for a church quiz bee, Sunday School review, youth fellowship or family devotion. Every answer has its verse, so the quiz master can check it on the spot.</p>
<p><a class="btn" href="/quizbee/">▶ Play on the projector</a><a class="btn alt" href="/guides/paano-gumawa-ng-bible-quiz-bee/">How to run a quiz bee</a></p>
{print_tools(L)}
<p class="noprint"><small>Tap <b>📲 Post this in your FB group</b> under a question to open it in Bible Pa-Quiz as a ready question photo, with the answer photo for later.</small></p>
<div class="box"><b>Want more?</b> Bible Quiz Bee has {D['qb_total']} ready-made questions in English and Tagalog, with a timer, scoreboard, Sword Drill round and Clincher. New questions are added every month. Free, no sign-up.</div>
<h2>Suggested scoring</h2>
<table><tbody><tr><td><b>Easy</b></td><td>1 point, 15 seconds</td></tr><tr><td><b>Average</b></td><td>3 points, 30 seconds</td></tr><tr><td><b>Difficult</b></td><td>5 points, 60 seconds</td></tr></tbody></table>
{leveled(D['qb'], L)}
<h2>Tips for the quiz master</h2>
<ul><li>Read each question twice, then start the time.</li>
<li>For identification questions, accept the answer as it is written in the team’s own Bible translation.</li>
<li>If teams are tied at the end, ask one more Difficult question to the tied teams only.</li></ul>
{last(0)}
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''', f'''
<p>Narito ang <b>{N_QB} Bible quiz bee questions na may sagot at Bible reference</b>, hinati sa Easy, Average at Difficult. Gamitin sa quiz bee ng church, review sa Sunday School, youth fellowship o family devotion. May talata ang bawat sagot, kaya mache-check agad ng quiz master.</p>
<p><a class="btn" href="/quizbee/">▶ Laruin sa projector</a><a class="btn alt" href="/guides/paano-gumawa-ng-bible-quiz-bee/">Paano magpatakbo ng quiz bee</a></p>
{print_tools(L)}
<p class="noprint"><small>I-tap ang <b>📲 I-post ito sa FB group</b> sa ilalim ng tanong para buksan ito sa Bible Pa-Quiz bilang ready na Tanong photo, may Sagot photo para mamaya.</small></p>
<div class="box"><b>Kulang pa?</b> May {D['qb_total']} ready-made na tanong sa English at Tagalog ang Bible Quiz Bee, may timer, scoreboard, Sword Drill round at Clincher. May bagong tanong bawat buwan. Libre, walang sign-up.</div>
<h2>Suggested na scoring</h2>
<table><tbody><tr><td><b>Easy</b></td><td>1 point, 15 segundo</td></tr><tr><td><b>Average</b></td><td>3 points, 30 segundo</td></tr><tr><td><b>Difficult</b></td><td>5 points, 60 segundo</td></tr></tbody></table>
{leveled(D['qb'], L)}
<h2>Tips para sa quiz master</h2>
<ul><li>Basahin nang dalawang beses ang bawat tanong, saka simulan ang oras.</li>
<li>Sa identification, tanggapin ang sagot ayon sa pagkakasulat nito sa Bible translation ng team.</li>
<li>Kapag tabla sa dulo, magtanong ng isa pang Difficult para lang sa tablang teams.</li></ul>
{last(1)}
<div class="verse">“Study to shew thyself approved unto God, a workman that needeth not to be ashamed, rightly dividing the word of truth.” (2 Timothy 2:15)</div>
''')


PAGES['bible-quiz-bee-questions-na-may-sagot'] = (qb_page(0), qb_page(1))


def trivia_page(L):
    t = lambda en, tl: (en, tl)[L]
    return t(f'''
<p>Here are <b>{N_TRIVIA} multiple-choice Bible trivia questions with answers</b>, in English and Tagalog (use the language switch at the top). They are sorted into Easy, Average and Difficult, and every answer has its Bible reference. Use them for a game night, a Sunday School review, a group chat quiz or your own Bible review.</p>
<p><a class="btn" href="/climb/">▶ Play as Bible Climb</a><a class="btn alt" href="/guides/bible-quiz-bee-questions-na-may-sagot/">Quiz bee questions</a></p>
{print_tools(L)}
<p class="noprint"><small>Tap <b>📲 Post this in your FB group</b> under a question to open it in Bible Pa-Quiz as a ready question photo, with the answer photo for later.</small></p>
<div class="box"><b>Three ways to use these questions.</b> Play them on a projector as <a href="/climb/">Bible Climb</a>, a Millionaire-style quiz with lifelines ({D['ak_total']} questions). Answer them by yourself in <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Solo Mode</a> on your phone. Or post one a day in your church FB group with <a href="/pa-quiz/">Bible Pa-Quiz</a>.</div>
{leveled(D['trivia'], L)}
<h2>Tips</h2>
<ul><li>For kids, stay on Easy. For youth, mix Easy and Average. Keep Difficult for the final round.</li>
<li>After each answer, open the Bible to the reference and read the verse together.</li></ul>
{last(0)}
<div class="verse">“Thy word have I hid in mine heart, that I might not sin against thee.” (Psalm 119:11)</div>
''', f'''
<p>Narito ang <b>{N_TRIVIA} multiple-choice na Bible trivia questions na may sagot</b>, sa Tagalog at English (gamitin ang language switch sa itaas). Hinati sa Easy, Average at Difficult, at may Bible reference ang bawat sagot. Gamitin sa game night, review sa Sunday School, quiz sa group chat o sarili mong Bible review.</p>
<p><a class="btn" href="/climb/">▶ Laruin bilang Bible Climb</a><a class="btn alt" href="/guides/bible-quiz-bee-questions-na-may-sagot/">Quiz bee questions</a></p>
{print_tools(L)}
<p class="noprint"><small>I-tap ang <b>📲 I-post ito sa FB group</b> sa ilalim ng tanong para buksan ito sa Bible Pa-Quiz bilang ready na Tanong photo, may Sagot photo para mamaya.</small></p>
<div class="box"><b>Tatlong paraan para gamitin ang mga tanong.</b> Laruin sa projector bilang <a href="/climb/">Bible Climb</a>, Millionaire-style na quiz na may lifelines ({D['ak_total']} tanong). Sagutin nang mag-isa sa <a href="/guides/paano-maglaro-ng-bible-games-solo-mode/">Solo Mode</a> sa phone mo. O mag-post ng isa bawat araw sa church FB group ninyo gamit ang <a href="/pa-quiz/">Bible Pa-Quiz</a>.</div>
{leveled(D['trivia'], L)}
<h2>Tips</h2>
<ul><li>Para sa kids, Easy lang. Para sa youth, paghaluin ang Easy at Average. Itabi ang Difficult para sa final round.</li>
<li>Pagkatapos ng bawat sagot, buksan ang Bible sa reference at basahin nang sama-sama ang talata.</li></ul>
{last(1)}
<div class="verse">“Thy word have I hid in mine heart, that I might not sin against thee.” (Psalm 119:11)</div>
''')


PAGES['bible-trivia-questions-tagalog'] = (trivia_page(0), trivia_page(1))


# =====================================================================================
# 7. Sino Ako? questions with clues and answers
# =====================================================================================
def sino_page(L):
    t = lambda en, tl: (en, tl)[L]
    body, i = '', 0
    for lv in LEVELS:
        qs = D['sino'][lv]['who'] + D['sino'][lv]['what']
        body += f'<h2>{LV[lv][L]} ({len(qs)})</h2>'
        for q in qs:
            i += 1
            body += sino_box(i, q, L)
    return t(f'''
<p>Here are <b>{N_SINO} Bible “Who Am I?” questions with five clues each and the answers</b>. The clues go from hardest to easiest, so read them one at a time and let teams guess after each clue. Some are “What Am I?” questions about a thing, place or event in the Bible. Tap <b>Show the answer</b> to see the answer and its Bible reference.</p>
<p><a class="btn" href="/sinoako/">▶ Play on the projector</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-sino-ako/">Rules and scoring</a></p>
{print_tools(L)}
<p class="noprint"><small>Tap <b>📲 Post this in your FB group</b> under a question to open it in Bible Pa-Quiz as a ready question photo, with the answer photo for later.</small></p>
<div class="box"><b>How to score.</b> A correct guess scores 5 points after Clue 1, 4 after Clue 2, 3 after Clue 3, 2 after Clue 4 and 1 after Clue 5. <a href="/sinoako/">Bible Sino Ako?</a> has {D['sa_total']} questions and keeps the score for you. Free, no sign-up.</div>
{body}
<h2>Write your own</h2>
<p>Pick a Bible person, list five facts from the passage, and put them in order from the least known to the best known. In Bible Sino Ako?, press <b>Make your own</b> to type and save your own questions.</p>
{last(0, False)}
<div class="verse">“Thy word is a lamp unto my feet, and a light unto my path.” (Psalm 119:105)</div>
''', f'''
<p>Narito ang <b>{N_SINO} Bible “Sino Ako?” questions na may tig-limang clue at sagot</b>. Mula pinakamahirap hanggang pinakamadali ang clues, kaya basahin nang paisa-isa at pahulain ang teams pagkatapos ng bawat clue. May ilang “Ano Ako?” tungkol sa bagay, lugar o pangyayari sa Biblia. I-tap ang <b>Ipakita ang sagot</b> para makita ang sagot at ang Bible reference nito.</p>
<p><a class="btn" href="/sinoako/">▶ Laruin sa projector</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-sino-ako/">Rules at scoring</a></p>
{print_tools(L)}
<p class="noprint"><small>I-tap ang <b>📲 I-post ito sa FB group</b> sa ilalim ng tanong para buksan ito sa Bible Pa-Quiz bilang ready na Tanong photo, may Sagot photo para mamaya.</small></p>
<div class="box"><b>Paano mag-score.</b> Ang tamang hula ay 5 points sa Clue 1, 4 sa Clue 2, 3 sa Clue 3, 2 sa Clue 4 at 1 sa Clue 5. May {D['sa_total']} tanong ang <a href="/sinoako/">Bible Sino Ako?</a> at ito na ang magbibilang ng score. Libre, walang sign-up.</div>
{body}
<h2>Gumawa ng sarili mong tanong</h2>
<p>Pumili ng tao sa Biblia, maglista ng limang bagay tungkol sa kanya mula sa talata, at ayusin mula sa hindi gaanong alam hanggang sa pinakakilala. Sa Bible Sino Ako?, pindutin ang <b>Make your own</b> para i-type at i-save ang sarili mong tanong.</p>
{last(1, False)}
<div class="verse">“Thy word is a lamp unto my feet, and a light unto my path.” (Psalm 119:105)</div>
''')


PAGES['bible-sino-ako-questions-na-may-sagot'] = (sino_page(0), sino_page(1))

# =====================================================================================
# 8. Henyo word list
# =====================================================================================
CAT = {'person': ('People', 'Tao'), 'place': ('Places', 'Lugar'), 'thing': ('Things', 'Bagay'), 'animal': ('Animals', 'Hayop'), 'event': ('Events', 'Pangyayari')}


def henyo_page(L):
    t = lambda en, tl: (en, tl)[L]
    body = ''
    for lv in LEVELS:
        n = sum(len(v) for v in D['henyo'][lv].values())
        body += f'<h2>{LV[lv][L]} ({n})</h2><table><tbody>' + ''.join(
            f'<tr><td><b>{CAT[k][L]}</b></td><td>{words(D["henyo"][lv][k], L)}</td></tr>' for k in HENYO_CATS if D['henyo'][lv][k]) + '</tbody></table>'
    return t(f'''
<p>Here are <b>{N_HENYO} Bible words for a Pinoy Henyo-style guessing game</b>, sorted into Easy, Average and Difficult and grouped as people, places, things, animals and events. Every word has a Bible reference, so the host can settle any question. Use them for youth fellowship, family day, camp or a Christmas party.</p>
<p><a class="btn" href="/henyo/">▶ Play Bible Henyo</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-henyo/">Rules and scoring</a></p>
{print_tools(L, False)}
<div class="box"><b>How to play.</b> One player holds the word above the forehead without seeing it and asks questions. The partner may only answer <b>Oo</b>, <b>Hindi</b> or <b>Pwede</b>. Start with the category (“Tao ba?”), then narrow it down. The pair with the fastest time wins. <a href="/henyo/">Bible Henyo</a> has {D['hy_total']} words, a timer and scores, so you do not need to write anything on paper.</div>
{body}
<h2>Tips for the host</h2>
<ul><li>Give kids the Easy words, and tell the guesser the category before the timer starts.</li>
<li>For youth and adults, mix Average and Difficult, and keep the category secret.</li>
<li>Ask the partner to answer loudly and quickly. Long pauses use up the time.</li></ul>
{last(0, False)}
<div class="verse">“Thy word is a lamp unto my feet, and a light unto my path.” (Psalm 119:105)</div>
''', f'''
<p>Narito ang <b>{N_HENYO} Bible words para sa Pinoy Henyo-style na hulaan</b>, hinati sa Easy, Average at Difficult at pinagsama-sama bilang tao, lugar, bagay, hayop at pangyayari. May Bible reference ang bawat salita, kaya kayang sagutin ng host ang anumang tanong. Gamitin sa youth fellowship, family day, camp o Christmas party.</p>
<p><a class="btn" href="/henyo/">▶ Laruin ang Bible Henyo</a><a class="btn alt" href="/guides/paano-laruin-ang-bible-henyo/">Rules at scoring</a></p>
{print_tools(L, False)}
<div class="box"><b>Paano laruin.</b> Hawak ng isang player ang salita sa ibabaw ng noo niya nang hindi ito nakikita, at siya ang magtatanong. <b>Oo</b>, <b>Hindi</b> o <b>Pwede</b> lang ang puwedeng isagot ng partner. Magsimula sa category (“Tao ba?”), tapos paliitin nang paliitin. Panalo ang magka-partner na pinakamabilis. May {D['hy_total']} salita, timer at scores ang <a href="/henyo/">Bible Henyo</a>, kaya wala ka nang isusulat sa papel.</div>
{body}
<h2>Tips para sa host</h2>
<ul><li>Easy words ang ibigay sa kids, at sabihin sa manghuhula ang category bago magsimula ang timer.</li>
<li>Para sa youth at adults, paghaluin ang Average at Difficult, at huwag sabihin ang category.</li>
<li>Pasagutin ang partner nang malakas at mabilis. Nauubos ang oras sa mahabang paghinto.</li></ul>
{last(1, False)}
<div class="verse">“Thy word is a lamp unto my feet, and a light unto my path.” (Psalm 119:105)</div>
''')


PAGES['bible-henyo-words'] = (henyo_page(0), henyo_page(1))

# ---------- cards, titles and descriptions: (slug, English title, Tagalog title, English blurb, Tagalog blurb) ----------
GUIDES = [
    ('bible-games-para-sa-youth-fellowship',
     'Bible Games for Youth Group: 10 Games for Youth Fellowship', 'Bible Games para sa Youth Fellowship: 10 Laro para sa Kabataan',
     '10 Bible games for youth fellowship, youth night and camp: 5 for the projector with free ready-made questions and 5 that need only Bibles and paper, plus a sample 60-minute program.',
     '10 Bible games para sa youth fellowship, youth night at camp: 5 sa projector na may libreng ready-made na tanong at 5 na Bible at papel lang ang kailangan, may sample na 60-minutong program.'),
    ('group-games-sa-church',
     'Church Group Games: 12 Indoor Games with Few or No Props', 'Group Games sa Church: 12 Indoor Games na Kaunti o Walang Props',
     '12 indoor group games for church fellowship, family day and camp, for kids, youth, adults and mixed ages. Each one is tied to a Bible story or verse.',
     '12 indoor group games para sa church fellowship, family day at camp, para sa kids, youth, adults at halo-halong edad. May kaugnay na kuwento o talata sa Biblia ang bawat isa.'),
    ('bible-family-feud-questions-na-may-sagot',
     f'{N_FEUD} Bible Family Feud Questions and Answers for Church', f'{N_FEUD} Bible Family Feud Questions na may Sagot (Tagalog at English)',
     f'{N_FEUD} ready Family Feud-style Bible questions with answers and points for youth, kids and adults. Read them from the page or play them free on a projector.',
     f'{N_FEUD} ready na Family Feud-style na Bible questions na may sagot at points para sa youth, kids at adults. Basahin mula sa page o laruin nang libre sa projector.'),
    ('bible-quiz-bee-questions-na-may-sagot',
     f'{N_QB} Bible Quiz Bee Questions and Answers: Easy, Average, Difficult', f'{N_QB} Bible Quiz Bee Questions na may Sagot: Easy, Average at Difficult',
     f'{N_QB} Bible quiz bee questions with answers and Bible references, sorted by level, in English and Tagalog. For church quiz bees, Sunday School and youth fellowship.',
     f'{N_QB} Bible quiz bee questions na may sagot at Bible reference, hinati ayon sa level, sa Tagalog at English. Para sa quiz bee ng church, Sunday School at youth fellowship.'),
    ('bible-trivia-questions-tagalog',
     f'{N_TRIVIA} Bible Trivia Questions and Answers (Multiple Choice)', f'{N_TRIVIA} Bible Trivia Questions na may Sagot (Tagalog at English)',
     f'{N_TRIVIA} multiple-choice Bible trivia questions with answers and references, from easy to difficult, in English and Tagalog. For game night, review and group chat quizzes.',
     f'{N_TRIVIA} multiple-choice na Bible trivia questions na may sagot at reference, mula easy hanggang difficult, sa Tagalog at English. Para sa game night, review at quiz sa group chat.'),
    ('bible-sino-ako-questions-na-may-sagot',
     f'{N_SINO} Bible Who Am I? Questions with Clues and Answers', f'{N_SINO} Bible Sino Ako? Questions na may Clues at Sagot',
     f'{N_SINO} Bible “Who Am I?” questions with five clues each, from hardest to easiest, with answers and references. For youth, kids and family game nights.',
     f'{N_SINO} Bible “Sino Ako?” questions na may tig-limang clue, mula mahirap hanggang madali, may sagot at reference. Para sa youth, kids at family game night.'),
    ('bible-henyo-words',
     f'{N_HENYO} Bible Words for a Pinoy Henyo-Style Guessing Game', f'{N_HENYO} Bible Words para sa Pinoy Henyo: Easy, Average at Difficult',
     f'{N_HENYO} Bible words for a Pinoy Henyo-style game, sorted by level and category (people, places, things, animals, events), each with a Bible reference.',
     f'{N_HENYO} Bible words para sa Pinoy Henyo-style na laro, hinati ayon sa level at category (tao, lugar, bagay, hayop, pangyayari), may Bible reference ang bawat isa.'),
    ('christmas-party-games-sa-church',
     'Church Christmas Party Games: 7 Bible Games about the Birth of Jesus', 'Christmas Party Games sa Church: 7 Bible Games tungkol sa Kapanganakan ni Jesus',
     '7 Christmas Bible games for kids, youth and adults: a Family Feud-style round, a Christmas quiz with answers, Sino Ako?, Henyo words, Sword Drill verses and a 60-minute program.',
     '7 Christmas Bible games para sa kids, youth at adults: Family Feud-style na round, Christmas quiz na may sagot, Sino Ako?, Henyo words, Sword Drill verses at 60-minutong program.'),
]

# Section of each guide on the Guides page (guides not listed here go under "play")
CATEGORY = {g[0]: 'ideas' for g in GUIDES}
CATEGORY.update({
    'bible-games-para-sa-youth-fellowship': 'who', 'group-games-sa-church': 'who',
    'christmas-party-games-sa-church': 'top15', 'love-of-god-youth-night-bible-games': 'top15',
    'paano-laruin-ang-shepherd-squad': 'squad', 'paano-laruin-ang-shepherd-squad-tactics': 'squad',
    'paano-gamitin-ang-shepherd-squad-training-camp': 'squad', 'shepherd-squad-isang-kuwento-tatlong-laro': 'squad',
    'bible-game-sa-vbs-at-sunday-school': 'squad',
    'paano-gamitin-ang-bible-pa-quiz': 'fb', 'paano-dumami-ang-comments-sa-church-fb-group': 'fb', 'bible-tanong-ng-araw-posting-plan': 'fb',
    'ligtas-na-online-games-para-sa-bata': 'family', 'bible-quiz-sa-phone-para-sa-sarili': 'family',
})
SECTIONS = [  # (key, English heading, Tagalog heading, English line, Tagalog line)
    ('who', 'Games for each group', 'Laro para sa bawat grupo',
     'Kids, youth, ladies, adults and mixed groups: well-known games with a Bible twist, and icebreakers for new groups.',
     'Kids, youth, ladies, adults at halo-halong grupo: kilalang laro na may Bible twist, at icebreakers para sa bagong grupo.'),
    ('top15', 'Top 15 games and ready programs by occasion', 'Top 15 games at ready na program ayon sa okasyon',
     'Christmas break, workers’ retreat, camp, family day, anniversary, cell group, Christmas party and youth night.',
     'Christmas break, workers’ retreat, camp, family day, anniversary, cell group, Christmas party at youth night.'),
    ('ideas', 'Ready-made questions with answers', 'Ready-made na tanong na may sagot',
     'Lists you can read aloud or print: Family Feud-style questions, quiz bee and trivia questions, Sino Ako? clues and Henyo words.',
     'Listahang puwedeng basahin o i-print: Family Feud-style questions, quiz bee at trivia questions, Sino Ako? clues at Henyo words.'),
    ('play', 'How to play each Bible game', 'Paano laruin ang bawat Bible game',
     'Rules, setup, scoring and hosting tips for Bible Bakbakan, Quiz Bee, Sword Drill, Bible Climb, Bible Henyo and Bible Sino Ako?.',
     'Rules, setup, scoring at tips sa pag-host ng Bible Bakbakan, Quiz Bee, Sword Drill, Bible Climb, Bible Henyo at Bible Sino Ako?.'),
    ('squad', 'Shepherd Squad for kids, VBS and Sunday School', 'Shepherd Squad para sa kids, VBS at Sunday School',
     'How to play Road to Zion, Training Camp and Tactics, and how to use them in class.',
     'Paano laruin ang Road to Zion, Training Camp at Tactics, at paano gamitin sa klase.'),
    ('fb', 'Bible questions for your church FB group', 'Bible questions para sa church FB group',
     'Daily Bible question posts with Bible Pa-Quiz.', 'Bible question post araw-araw gamit ang Bible Pa-Quiz.'),
    ('family', 'For parents and personal review', 'Para sa magulang at sariling review',
     'Safe play for children and a short daily Bible review.', 'Ligtas na paglalaro ng mga bata at maikling Bible review araw-araw.'),
]

# Under "More guides" (and on a game's own page), these come first
RELATED = {
    'bible-games-para-sa-youth-fellowship': ['group-games-sa-church', 'bible-family-feud-questions-na-may-sagot', 'bible-quiz-bee-questions-na-may-sagot', 'love-of-god-youth-night-bible-games'],
    'group-games-sa-church': ['bible-games-para-sa-youth-fellowship', 'christmas-party-games-sa-church', 'bible-family-feud-questions-na-may-sagot'],
    'christmas-party-games-sa-church': ['group-games-sa-church', 'bible-family-feud-questions-na-may-sagot', 'bible-quiz-bee-questions-na-may-sagot'],
    'bible-family-feud-questions-na-may-sagot': ['paano-maglaro-ng-bible-family-feud', 'bible-quiz-bee-questions-na-may-sagot', 'bible-games-para-sa-youth-fellowship'],
    'bible-quiz-bee-questions-na-may-sagot': ['paano-gumawa-ng-bible-quiz-bee', 'bible-trivia-questions-tagalog', 'sword-drill-sa-church'],
    'bible-trivia-questions-tagalog': ['bible-quiz-bee-questions-na-may-sagot', 'paano-laruin-ang-bible-climb', 'bible-quiz-sa-phone-para-sa-sarili'],
    'bible-sino-ako-questions-na-may-sagot': ['paano-laruin-ang-bible-sino-ako', 'bible-henyo-words', 'bible-games-para-sa-youth-fellowship'],
    'bible-henyo-words': ['paano-laruin-ang-bible-henyo', 'bible-sino-ako-questions-na-may-sagot', 'bible-games-para-sa-youth-fellowship'],
    # existing how-to guides now point to their question lists
    'paano-maglaro-ng-bible-family-feud': ['bible-family-feud-questions-na-may-sagot', 'bible-games-para-sa-youth-fellowship'],
    'paano-gumawa-ng-bible-quiz-bee': ['bible-quiz-bee-questions-na-may-sagot', 'bible-trivia-questions-tagalog', 'sword-drill-sa-church'],
    'sword-drill-sa-church': ['bible-quiz-bee-questions-na-may-sagot', 'bible-games-para-sa-youth-fellowship'],
    'paano-laruin-ang-bible-climb': ['bible-trivia-questions-tagalog', 'bible-quiz-bee-questions-na-may-sagot'],
    'paano-laruin-ang-bible-henyo': ['bible-henyo-words', 'bible-games-para-sa-youth-fellowship'],
    'paano-laruin-ang-bible-sino-ako': ['bible-sino-ako-questions-na-may-sagot', 'bible-henyo-words'],
    'love-of-god-youth-night-bible-games': ['bible-games-para-sa-youth-fellowship', 'paano-maglaro-ng-bible-family-feud', 'group-games-sa-church'],
}
# Guides shown first on each game's own page
GAME_FIRST = {
    'bakbakan': ['bible-family-feud-questions-na-may-sagot', 'paano-maglaro-ng-bible-family-feud', 'bible-games-para-sa-youth-fellowship'],
    'quizbee': ['bible-quiz-bee-questions-na-may-sagot', 'paano-gumawa-ng-bible-quiz-bee', 'sword-drill-sa-church'],
    'climb': ['bible-trivia-questions-tagalog', 'paano-laruin-ang-bible-climb', 'bible-games-para-sa-youth-fellowship'],
    'henyo': ['bible-henyo-words', 'paano-laruin-ang-bible-henyo', 'bible-games-para-sa-youth-fellowship'],
    'sinoako': ['bible-sino-ako-questions-na-may-sagot', 'paano-laruin-ang-bible-sino-ako', 'bible-games-para-sa-youth-fellowship'],
    'sabayan': ['paano-laruin-ang-bible-sabayan', 'paano-mag-host-ng-live-bible-quiz-sa-phone', 'bible-quiz-bee-questions-na-may-sagot', 'bible-trivia-questions-tagalog', 'bible-games-para-sa-youth-fellowship', 'top-15-church-games'],
    'pa-quiz': ['paano-gamitin-ang-bible-pa-quiz', 'paano-dumami-ang-comments-sa-church-fb-group', 'bible-tanong-ng-araw-posting-plan', 'bible-trivia-questions-tagalog'],
    'squad': ['paano-laruin-ang-shepherd-squad', 'paano-gamitin-ang-shepherd-squad-training-camp', 'paano-laruin-ang-shepherd-squad-tactics', 'shepherd-squad-isang-kuwento-tatlong-laro', 'bible-game-sa-vbs-at-sunday-school'],
}

# ---------- audience pages and Top 15 lists (tools/game_lists.py, tools/game_catalog.py) ----------
LD_EXTRA = {}  # slug -> extra JSON-LD blocks (ItemList) for build.py
OLDER = []


def add_game_lists(older):
    """Called once by build.py with its own (older) guides, so the new pages can link to them by title."""
    import sys
    import game_lists
    global OLDER
    OLDER = list(older)
    guides, pages, category, rel, ld = game_lists.build(sys.modules[__name__])
    GUIDES[:0] = guides
    PAGES.update(pages)
    CATEGORY.update(category)
    for k, v in rel.items():
        RELATED[k] = v
    LD_EXTRA.update(ld)
    # the earlier search pages now point to the new lists too
    RELATED['bible-games-para-sa-youth-fellowship'] = ['top-15-games-church-camp', 'icebreakers-sa-church', 'group-games-sa-church', 'bible-family-feud-questions-na-may-sagot']
    RELATED['group-games-sa-church'] = ['top-15-church-games', 'icebreakers-sa-church', 'bible-games-para-sa-bata', 'bible-games-para-sa-youth-fellowship']
    RELATED['christmas-party-games-sa-church'] = ['top-15-games-christmas-break', 'group-games-sa-church', 'bible-family-feud-questions-na-may-sagot']
    RELATED['bible-quiz-bee-questions-na-may-sagot'] = ['bible-quiz-para-sa-adults', 'paano-gumawa-ng-bible-quiz-bee', 'bible-trivia-questions-tagalog']
    RELATED['bible-trivia-questions-tagalog'] = ['bible-quiz-para-sa-adults', 'bible-quiz-bee-questions-na-may-sagot', 'paano-laruin-ang-bible-climb']
    RELATED['bible-game-sa-vbs-at-sunday-school'] = ['bible-games-para-sa-bata', 'top-15-games-church-camp']
    RELATED['ligtas-na-online-games-para-sa-bata'] = ['bible-games-para-sa-bata']
    for k in ('bakbakan', 'quizbee', 'climb', 'henyo', 'sinoako'):
        GAME_FIRST[k] = GAME_FIRST[k][:2] + ['top-15-church-games', 'bible-games-para-sa-youth-fellowship']
    GAME_FIRST['squad'] = GAME_FIRST['squad'] + ['bible-games-para-sa-bata']
