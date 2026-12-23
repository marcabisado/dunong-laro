/* Bible Pa-Quiz maker (laro.dunong.org/pa-quiz/play/).
   Questions: read live from the other games' banks (Climb AK_BANK, Quiz Bee QB_BANK, Sino Ako SA_BANK, Henyo HY_BANK)
   plus Pa-Quiz's own PQ_BANK (bank.js). Posts are drawn on a <canvas> (1080×1350 or 1080×1080) with self-hosted fonts.
   Saved on the device: settings (dunongPaQuiz) and the questions already posted (dunongPaQuizUsed: id -> time). */
(function () {
  'use strict';
  var $ = function (s) { return document.querySelector(s); };
  var KEY = 'dunongPaQuiz', USED_KEY = 'dunongPaQuizUsed';
  function load(k, d) { try { var v = JSON.parse(localStorage.getItem(k)); return v == null ? d : v; } catch (e) { return d; } }
  function save(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function ui() { return document.documentElement.getAttribute('data-lang') === 'en' ? 'en' : 'tl'; }
  function TT(en, tl) { return ui() === 'en' ? en : tl; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---------- formats ---------- */
  var FMT = {
    paquiz: { icon: '🅰️', tag: 'PA-QUIZ', en: 'Pa-Quiz (A/B/C/D)', tl: 'Pa-Quiz (A/B/C/D)', den: 'Multiple choice', dtl: 'Pumili sa A, B, C o D', cta: 'I-comment ang letter ng sagot mo! 👇' },
    tama: { icon: '✅', tag: 'TAMA O MALI?', en: 'Tama o Mali?', tl: 'Tama o Mali?', den: 'True or false', dtl: 'Totoo ba o hindi?', cta: 'I-comment: TAMA o MALI? 👇' },
    sino: { icon: '🕵️', tag: 'SINO AKO?', en: 'Sino Ako?', tl: 'Sino Ako?', den: 'Guess the person from 3 clues', dtl: 'Hulaan ang tao mula sa 3 clue', cta: 'I-comment kung sino ako! 👇' },
    ano: { icon: '📦', tag: 'ANO AKO?', en: 'Ano Ako?', tl: 'Ano Ako?', den: 'Guess the thing, place or event', dtl: 'Hulaan ang bagay, lugar o pangyayari', cta: 'I-comment kung ano ako! 👇' },
    verse: { icon: '📖', tag: 'KUMPLETUHIN ANG VERSE', en: 'Kumpletuhin ang Verse', tl: 'Kumpletuhin ang Verse', den: 'Fill in the missing word', dtl: 'Ibigay ang nawawalang salita', cta: 'I-comment ang nawawalang salita! 👇' },
    ilan: { icon: '🔢', tag: 'ILAN?', en: 'Ilan?', tl: 'Ilan?', den: 'Answer with a number', dtl: 'Number ang sagot', cta: 'I-comment ang sagot mong number! 👇' },
    emoji: { icon: '😄', tag: 'EMOJI BIBLE', en: 'Emoji Bible', tl: 'Emoji Bible', den: 'A Bible story in emojis', dtl: 'Bible story sa emojis', cta: 'Anong Bible story ito? I-comment! 👇' },
    letra: { icon: '🔤', tag: 'AYUSIN ANG LETRA', en: 'Ayusin ang Letra', tl: 'Ayusin ang Letra', den: 'Unscramble a Bible word', dtl: 'Ayusin ang letra ng salita', cta: 'I-comment ang tamang salita! 👇' },
    book: { icon: '📚', tag: 'ANONG BOOK?', en: 'Anong Book?', tl: 'Anong Book?', den: 'Name the book of the Bible', dtl: 'Saang aklat ng Biblia?', cta: 'Saang book ito? I-comment! 👇' },
    kulang: { icon: '📊', tag: 'HULAAN ANG KULANG', en: 'Hulaan ang Kulang', tl: 'Hulaan ang Kulang', den: 'Family Feud style: guess the hidden answer', dtl: 'Family Feud style: hulaan ang nakatagong sagot', cta: 'Ano ang kulang na sagot? I-comment! 👇' },
    quick: { icon: '⚡', tag: 'QUICK TANONG', en: 'Quick Tanong', tl: 'Quick Tanong', den: 'A short-answer question', dtl: 'Maikling sagot lang', cta: 'I-comment ang sagot mo! 👇' }
  };
  var FORDER = ['paquiz', 'tama', 'sino', 'ano', 'verse', 'ilan', 'emoji', 'letra', 'book', 'kulang', 'quick'];
  var LET = ['A', 'B', 'C', 'D', 'E'];
  var KIND = { person: ['Bible person', 'Tao sa Biblia'], place: ['Place', 'Lugar'], thing: ['Thing', 'Bagay'], animal: ['Animal', 'Hayop'], event: ['Event', 'Pangyayari'] };
  var LEVELS = [['all', 'All', 'Lahat'], ['easy', 'Easy', 'Easy'], ['average', 'Average', 'Average'], ['difficult', 'Difficult', 'Difficult']];
  var CATS = [
    ['all', 'All categories', 'Lahat ng category'],
    ['ot', 'Old Testament (all)', 'Lumang Tipan (lahat)'],
    ['nt', 'New Testament (all)', 'Bagong Tipan (lahat)'],
    ['torah', 'Beginnings & Moses (Genesis–Deuteronomy)', 'Simula at si Moses (Genesis–Deuteronomy)'],
    ['history', "Israel's history (Joshua–Esther)", 'Kasaysayan ng Israel (Joshua–Esther)'],
    ['wisdom', 'Psalms & wisdom (Job–Song of Solomon)', 'Awit at Karunungan (Job–Song of Solomon)'],
    ['prophets', 'Prophets (Isaiah–Malachi)', 'Mga Propeta (Isaiah–Malachi)'],
    ['jesus', 'Life of Jesus (Matthew–John)', 'Buhay ni Jesus (Matthew–John)'],
    ['church', 'Early church (Acts)', 'Unang Iglesia (Acts)'],
    ['letters', 'Letters & Revelation (Romans–Revelation)', 'Mga Sulat at Revelation (Romans–Revelation)'],
    ['life', 'Church & family life', 'Buhay-church at pamilya'],
    ['general', 'The Bible in general', 'Biblia sa pangkalahatan']
  ];
  var OT = { torah: 1, history: 1, wisdom: 1, prophets: 1 }, NT = { jesus: 1, church: 1, letters: 1 };

  /* ---------- books ---------- */
  var BK = (window.QB_BOOKS || []).map(function (b) { return { en: b[0], tl: b[1] }; });
  var NAMES = BK.map(function (b, i) { return [b.en, i]; }).concat([['Psalm', 18], ['Song of Songs', 21]]);
  NAMES.sort(function (a, b) { return b[0].length - a[0].length; });
  function bookPrefix(r) {
    var s = String(r || '').trim();
    for (var k = 0; k < NAMES.length; k++) {
      var n = NAMES[k][0];
      if (s.indexOf(n) === 0) { var c = s.charAt(n.length); if (c === '' || c === ' ' || c === ',' || c === ';') return NAMES[k]; }
    }
    return null;
  }
  function bookOf(r) { var p = bookPrefix(r); return p ? p[1] : -1; }
  function catOf(bi) {
    if (bi < 0) return 'general';
    if (bi <= 4) return 'torah'; if (bi <= 16) return 'history'; if (bi <= 21) return 'wisdom'; if (bi <= 38) return 'prophets';
    if (bi <= 42) return 'jesus'; if (bi === 43) return 'church'; return 'letters';
  }
  function refIn(r, L) {
    if (!r || !L) return r || '';
    var p = bookPrefix(r); if (!p || !BK[p[1]]) return r;
    return BK[p[1]].tl + r.slice(p[0].length);
  }

  /* ---------- question list ---------- */
  function hash(s) { var h = 5381; for (var i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0; return (h >>> 0).toString(36); }
  var ITEMS = [], BYID = {};
  function add(f, src, key, lv, r, d) {
    var it = { id: f + '-' + hash(src + '|' + key), f: f, lv: lv, r: r || '', cat: catOf(bookOf(r)), d: d };
    if (BYID[it.id]) return;
    BYID[it.id] = it; ITEMS.push(it);
  }
  var PROPER = /^(God|Lord|Christ|Word|Jesus|Diyos|Panginoon|Cristo|Salita|Jesus)$/;
  function fillWord(a) { return String(a).replace(/\s*\(.*\)\s*$/, ''); }
  function fillVerse(q, a) {
    var w = fillWord(a);
    return q.replace(/(^|.)___/g, function (m, pre, off) {
      var start = off === 0 || /^[“"‘]?$/.test(q.slice(0, off + pre.length).replace(/^.*[.!?]\s*/, ''));
      var word = (start || PROPER.test(w)) ? w : w.charAt(0).toLowerCase() + w.slice(1);
      return pre + word;
    });
  }
  function stripV(s) { return s.replace(/^(Finish the verse|Tapusin ang talata)\s*:\s*/i, ''); }
  function addVerse(src, key, lv, r, q, a) {
    add('verse', src, key, lv, r, { q: q, a: a });
    var b = bookOf(r);
    if (b >= 0) add('book', src + 'v', key, lv, r, { q: [fillVerse(q[0], a[0]), fillVerse(q[1], a[1])], b: b, verse: 1 });
  }
  (window.AK_BANK || []).forEach(function (x) { add('paquiz', 'ak', x.q[0], x.t, x.r, { q: x.q, c: x.c, a: x.a }); });
  (window.QB_BANK || []).forEach(function (x) {
    if (x.t === 'mc') add('paquiz', 'qb', x.q[0], x.lv, x.r, { q: x.q, c: x.c, a: x.a });
    else if (x.t === 'tf') add('tama', 'qb', x.q[0], x.lv, x.r, { q: x.q, a: x.a });
    else if (x.t === 'id') {
      if (x.q[0].indexOf('___') >= 0) addVerse('qb', x.q[0], x.lv, x.r, [stripV(x.q[0]), stripV(x.q[1])], x.a);
      else if (/^(How (many|old)|For how many)\b/i.test(x.q[0])) add('ilan', 'qb', x.q[0], x.lv, x.r, { q: x.q, a: x.a });
      else add('quick', 'qb', x.q[0], x.lv, x.r, { q: x.q, a: x.a });
    }
  });
  (window.SA_BANK || []).forEach(function (x) { if (x.c && x.c.length >= 5) add(x.m === 'what' ? 'ano' : 'sino', 'sa', x.a[0], x.t, x.r, { a: x.a, c: x.c }); });
  var WORD = /^[A-Za-zÑñ]{4,10}$/;
  (window.HY_BANK || []).forEach(function (x) { if (WORD.test(x.w[0]) || WORD.test(x.w[1])) add('letra', 'hy', x.w[0], x.t, x.r, { w: x.w, k: x.k }); });
  var PQ = window.PQ_BANK || {};
  (PQ.emoji || []).forEach(function (x) { add('emoji', 'pq', x.a[0], x.t, x.r, { e: x.e, a: x.a }); });
  (PQ.ilan || []).forEach(function (x) { add('ilan', 'pq', x.q[0], x.t, x.r, { q: x.q, a: x.a }); });
  (PQ.verse || []).forEach(function (x) { addVerse('pq', x.q[0], x.t, x.r, x.q, x.a); });
  (PQ.tf || []).forEach(function (x) { add('tama', 'pq', x.q[0], x.t, x.r, { q: x.q, a: x.a, x: x.x }); });
  (PQ.book || []).forEach(function (x) { var b = bookOf(x.r); if (b >= 0) add('book', 'pq', x.q[0], x.t, x.r, { q: x.q, b: b }); });
  // Hulaan ang Kulang: Bible Bakbakan's Family Feud questions; all answers shown but one.
  // Two posts per question: Easy hides the #1 answer, Average hides one from the middle.
  var FEUD_CAT = [[/Moses|Noah|Abraham|Joseph|Adam|Eve|Jacob|Isaac|Egypt|Red Sea|Ten Commandments|creat/i, 'torah'], [/David|Goliath|Samson|Joshua|Jericho|Esther|Ruth|Elijah|Solomon|Gideon/i, 'history'], [/Psalm|Proverb/i, 'wisdom'], [/Daniel|Jonah|Isaiah|Jeremiah/i, 'prophets'], [/Paul|Pentecost|early church|Acts/i, 'church']];
  var FEUD_BIBLE_PACK = { bible: 1, ot: 1, nt: 1, christmas: 1, easter: 1 };
  var FEUD_BIBLE = /Bible|Jesus|God\b|Lord|church|Sunday School|pray|worship|pastor|disciple|apostle|psalm|sermon|Christmas|Easter|Noah|Moses|David|Goliath|Daniel|Jonah|Abraham|Paul|Peter|heaven|angel|verse|Christian|shepherd|parable|miracle|youth camp|VBS|obey|neighbor/i;
  var FEUD_PACK_CAT = { nt: 'jesus', easter: 'jesus', christmas: 'jesus', church: 'life', youth: 'life', family: 'life' };
  // Pa-Quiz's own Feud questions (PQ_BANK.feud) use the same ids, so after they move into Bakbakan nothing repeats or is lost
  function addFeud(x, cat) {
    var n = (x.a || []).length; if (n < 4) return;
    var mid = 1 + parseInt(hash(x.q[0]), 36) % (n - 2);
    [[0, 'easy'], [mid, 'average']].forEach(function (h) {
      var it = { id: 'kulang-' + hash('fd' + h[0] + '|' + x.q[0]), f: 'kulang', lv: h[1], r: x.r || '', cat: cat, d: { q: x.q, a: x.a, h: h[0] } };
      if (!BYID[it.id]) { BYID[it.id] = it; ITEMS.push(it); }
    });
  }
  (PQ.feud || []).forEach(function (x) { addFeud(x, catOf(bookOf(x.r))); });
  (window.FEUD_PACKS || []).forEach(function (p) {
    (p.items || []).forEach(function (x) {
      var n = (x.a || []).length; if (n < 4) return;
      // Bible Pa-Quiz: Bible questions, plus church-life ones; everyday-life questions (kitchen, phones...) stay in Bakbakan only
      if (!FEUD_BIBLE_PACK[p.id] && !FEUD_BIBLE.test(x.q[0])) return;
      var cat = 'general';
      FEUD_CAT.some(function (m) { if (m[0].test(x.q[0])) { cat = m[1]; return true; } });
      if (cat === 'general' && FEUD_PACK_CAT[p.id]) cat = FEUD_PACK_CAT[p.id];
      if (x.r) cat = catOf(bookOf(x.r));
      addFeud(x, cat);
    });
  });

  function okLang(it, L) { return it.f !== 'letra' || WORD.test(it.d.w[L]); }

  /* ---------- one question, ready to draw ---------- */
  function rng(seed) { var a = parseInt(hash(seed), 36) || 1; return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  function scramble(w, seed) {
    var a = w.split(''), r = rng(seed);
    for (var n = 0; n < 6; n++) {
      for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
      if (a.join('') !== w) break;
    }
    if (a.join('') === w) a.push(a.shift());
    return a.join('');
  }
  function view(it, L) {
    var d = it.d, V = { f: it.f, ref: refIn(it.r, L), note: '', items: null };
    switch (it.f) {
      case 'paquiz': V.kind = 'choices'; V.prompt = d.q[L]; V.items = d.c.map(function (c) { return c[L]; }); V.correct = d.a; V.answer = V.items[d.a]; break;
      case 'tama': V.kind = 'tf'; V.prompt = d.q[L]; V.correct = d.a ? 0 : 1; V.answer = d.a ? 'TAMA' : 'MALI'; V.note = d.x ? d.x[L] : ''; break;
      case 'sino': case 'ano':
        V.kind = 'clues'; V.prompt = it.f === 'sino' ? (L ? 'Sino ako?' : 'Who am I?') : (L ? 'Ano ako?' : 'What am I?');
        V.items = [d.c[1][L], d.c[2][L], d.c[3][L]]; V.answer = d.a[L]; V.note = (L ? 'Huling clue: ' : 'Last clue: ') + d.c[4][L]; break;
      case 'verse': V.kind = 'verse'; V.prompt = d.q[L]; V.answer = d.a[L]; break;
      case 'ilan': case 'quick': V.kind = 'plain'; V.prompt = d.q[L]; V.answer = d.a[L]; break;
      case 'emoji': V.kind = 'emoji'; V.prompt = L ? 'Anong Bible story ito?' : 'Which Bible story is this?'; V.big = d.e; V.answer = d.a[L]; break;
      case 'letra':
        var w = WORD.test(d.w[L]) ? d.w[L] : d.w[1 - L];
        V.kind = 'tiles'; V.word = w.toUpperCase(); V.big = scramble(V.word, it.id + L); V.answer = w;
        V.prompt = L ? 'Ayusin ang mga letra!' : 'Unscramble the letters!'; V.hint = (L ? 'Hint: ' : 'Hint: ') + KIND[d.k][L]; break;
      case 'kulang':
        V.kind = 'board'; V.prompt = d.q[L]; V.items = d.a.map(function (a) { return a[L]; }); V.pts = d.a.map(function (a) { return a[2]; }); V.hide = d.h; V.answer = V.items[d.h];
        V.note = d.h === 0 ? (L ? 'Ito ang #1 na sagot!' : 'This is the #1 answer!') : (L ? 'Ito ang sagot #' : 'This is answer #') + (d.h + 1) + '.'; break;
      case 'book': V.kind = 'quote'; V.prompt = L ? 'Saang book ng Biblia ito mababasa?' : 'In which book of the Bible is this?'; V.quote = d.q[L]; V.answer = L ? BK[d.b].tl : BK[d.b].en; break;
    }
    return V;
  }

  /* ---------- settings ---------- */
  var S = Object.assign({ fmt: 'all', cat: 'all', lv: 'all', ql: 'tl', tpl: 'neon', size: 'portrait', group: '', mode: 'q', cur: null, post: 'fb' }, load(KEY, {}));
  var USED = load(USED_KEY, {});
  var EDIT = {}, HIST = [], SHOWN = {};
  function persist() { save(KEY, S); }
  function L() { return S.ql === 'en' ? 0 : 1; }
  function inCat(it) { return S.cat === 'all' || it.cat === S.cat || (S.cat === 'ot' && OT[it.cat]) || (S.cat === 'nt' && NT[it.cat]); }
  function matches(it, f) { return (f ? it.f === f : (S.fmt === 'all' || it.f === S.fmt)) && inCat(it) && (S.lv === 'all' || it.lv === S.lv) && okLang(it, L()); }
  function pool(f) { return ITEMS.filter(function (it) { return matches(it, f); }); }
  function pickFrom(list) {
    // fresh first: never posted, then not shown this session, then the one posted longest ago
    var fresh = list.filter(function (it) { return !USED[it.id] && !SHOWN[it.id]; });
    if (!fresh.length) fresh = list.filter(function (it) { return !USED[it.id]; });
    if (!fresh.length) { var oldest = Math.min.apply(null, list.map(function (it) { return USED[it.id]; })); fresh = list.filter(function (it) { return USED[it.id] - oldest < 864e5 * 3; }); }
    return fresh[Math.floor(Math.random() * fresh.length)];
  }
  function roll() {
    var it;
    if (S.fmt === 'all') {
      var fs = FORDER.filter(function (f) { return pool(f).length; });
      if (!fs.length) return null;
      it = pickFrom(pool(fs[Math.floor(Math.random() * fs.length)]));
    } else { var p = pool(); if (!p.length) return null; it = pickFrom(p); }
    return it;
  }
  function setCur(it, noHist) {
    if (!it) return;
    if (!noHist && S.cur && S.cur !== it.id) HIST.push(S.cur);
    S.cur = it.id; SHOWN[it.id] = 1; persist(); refresh();
  }
  function cur() { return BYID[S.cur]; }
  function curView() {
    var it = cur(); if (!it) return null;
    var V = view(it, L()), e = EDIT[it.id + ':' + L()];
    if (e) { for (var k in e) V[k] = Array.isArray(e[k]) ? e[k].slice() : e[k]; }
    if (V.kind === 'board') V.answer = V.items[V.hide];
    return V;
  }

  /* ---------- drawing ---------- */
  var EMO = '"Apple Color Emoji","Segoe UI Emoji","Noto Color Emoji"';
  function F(w, s, fam, it) { return (it ? 'italic ' : '') + w + ' ' + Math.round(s) + 'px "' + fam + '",' + EMO + ',system-ui,sans-serif'; }
  function rr(c, x, y, w, h, r) { r = Math.max(0, Math.min(r, w / 2, h / 2)); c.beginPath(); c.moveTo(x + r, y); c.arcTo(x + w, y, x + w, y + h, r); c.arcTo(x + w, y + h, x, y + h, r); c.arcTo(x, y + h, x, y, r); c.arcTo(x, y, x + w, y, r); c.closePath(); }
  function blob(c, x, y, r, rgb, a) { var g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, 'rgba(' + rgb + ',' + a + ')'); g.addColorStop(1, 'rgba(' + rgb + ',0)'); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); }
  function lin(c, x0, y0, x1, y1, stops) { var g = c.createLinearGradient(x0, y0, x1, y1); stops.forEach(function (s) { g.addColorStop(s[0], s[1]); }); return g; }
  function segs(s) {
    if (window.Intl && Intl.Segmenter) { try { return Array.from(new Intl.Segmenter('en', { granularity: 'grapheme' }).segment(s), function (x) { return x.segment; }); } catch (e) {} }
    return Array.from(s);
  }
  function wrap(c, text, maxW) {
    var words = String(text).split(/\s+/).filter(Boolean), lines = [], cur = '';
    words.forEach(function (w) { var t = cur ? cur + ' ' + w : w; if (!cur || c.measureText(t).width <= maxW) cur = t; else { lines.push(cur); cur = w; } });
    if (cur) lines.push(cur);
    return lines;
  }
  function fit(c, text, o) {
    var s, lines, lh = o.lh || 1.2;
    for (s = o.max; s >= o.min; s -= 2) {
      c.font = F(o.w, s, o.fam, o.it); lines = wrap(c, text, o.maxW);
      var ok = lines.length * s * lh <= o.maxH && lines.every(function (l) { return c.measureText(l).width <= o.maxW + 1; });
      if (ok) return { s: s, lines: lines, h: lines.length * s * lh, lh: lh, o: o };
    }
    s = o.min; c.font = F(o.w, s, o.fam, o.it); lines = wrap(c, text, o.maxW);
    var max = Math.max(1, Math.floor(o.maxH / (s * lh)));
    if (lines.length > max) { lines = lines.slice(0, max); lines[max - 1] = lines[max - 1].replace(/\s*\S*$/, '') + '…'; }
    return { s: s, lines: lines, h: lines.length * s * lh, lh: lh, o: o };
  }
  function drawFit(c, R, x, y, color, align, w) {
    c.font = F(R.o.w, R.s, R.o.fam, R.o.it); c.fillStyle = color; c.textAlign = align || 'left';
    var ax = align === 'center' ? x + w / 2 : align === 'right' ? x + w : x;
    R.lines.forEach(function (l, i) { c.fillText(l, ax, y + i * R.s * R.lh + (R.lh - 1) * R.s / 2); });
    c.textAlign = 'left';
  }
  function fitOne(c, text, w, fam, max, min, maxW, it) { var s = max; c.font = F(w, s, fam, it); while (s > min && c.measureText(text).width > maxW) { s -= 2; c.font = F(w, s, fam, it); } return s; }
  function ell(c, text, maxW) { if (c.measureText(text).width <= maxW) return text; while (text.length > 1 && c.measureText(text + '…').width > maxW) text = text.slice(0, -1); return text + '…'; }

  // rich text (verses): words made of runs; a run is {s, hl}
  function richWords(text, blank) {
    return String(text).split(/\s+/).filter(Boolean).map(function (w) {
      var runs = [], parts = w.split('___');
      parts.forEach(function (p, i) { if (p) runs.push({ s: p }); if (i < parts.length - 1) runs.push({ s: blank, hl: 1 }); });
      return runs;
    });
  }
  function fillRich(q, a) {
    var w = fillWord(a), filled = fillVerse(q, a), out = [];
    // mark the filled words: compare against the blank positions
    var qw = q.split(/\s+/).filter(Boolean), fw = filled.split(/\s+/).filter(Boolean), extra = w.split(/\s+/).length - 1, j = 0;
    qw.forEach(function (word) {
      if (word.indexOf('___') < 0) { out.push([{ s: fw[j++] }]); return; }
      var joined = fw.slice(j, j + 1 + extra).join(' '); j += 1 + extra;
      var parts = word.split('___'), runs = [];
      if (parts[0]) runs.push({ s: parts[0] });
      var mid = joined.slice(parts[0].length, joined.length - (parts[parts.length - 1] || '').length);
      runs.push({ s: mid, hl: 1 });
      if (parts[parts.length - 1]) runs.push({ s: parts[parts.length - 1] });
      out.push(runs);
    });
    return out;
  }
  function fitRich(c, words, o) {
    var lh = o.lh || 1.3;
    function fs(r, s) { return r.hl ? F(o.hw, s, o.hfam || o.fam, o.hit) : F(o.w, s, o.fam, o.it); }
    function mw(word, s) { return word.reduce(function (t, r) { c.font = fs(r, s); return t + c.measureText(r.s).width; }, 0); }
    for (var s = o.max; s >= o.min; s -= 2) {
      c.font = F(o.w, s, o.fam, o.it); var sp = c.measureText(' ').width, lines = [], cur = [], cw = 0, ok = true;
      words.forEach(function (wd) { var w = mw(wd, s); if (w > o.maxW) ok = false; if (cur.length && cw + sp + w > o.maxW) { lines.push({ ws: cur, w: cw }); cur = []; cw = 0; } cw += (cur.length ? sp : 0) + w; cur.push(wd); });
      if (cur.length) lines.push({ ws: cur, w: cw });
      if ((ok || s === o.min) && (lines.length * s * lh <= o.maxH || s === o.min)) return { s: s, lines: lines, h: lines.length * s * lh, lh: lh, sp: sp, fs: fs };
    }
  }
  function drawRich(c, R, x, y, w, ink, hl, align) {
    R.lines.forEach(function (ln, i) {
      var cx = align === 'center' ? x + (w - ln.w) / 2 : x, cy = y + i * R.s * R.lh + (R.lh - 1) * R.s / 2;
      ln.ws.forEach(function (wd, k) {
        if (k) cx += R.sp;
        wd.forEach(function (r) { c.font = R.fs(r, R.s); c.fillStyle = r.hl ? hl : ink; c.fillText(r.s, cx, cy); cx += c.measureText(r.s).width; });
      });
    });
  }

  /* ---------- the 12 templates ---------- */
  function grid(c, W, H, step, col) { c.strokeStyle = col; c.lineWidth = 2; c.beginPath(); for (var x = step; x < W; x += step) { c.moveTo(x, 0); c.lineTo(x, H); } for (var y = step; y < H; y += step) { c.moveTo(0, y); c.lineTo(W, y); } c.stroke(); }
  var TPL = [
    { id: 'neon', sw: '#ff3d8b', swInk: '#ffffff', name: 'Neon Night', h: 'Unbounded', hw: 800, upper: 1, p: 'Space Grotesk', pw: 700, b: 'Space Grotesk', bw: 500, bb: 700,
      ink: '#ffffff', sub: '#b9b3dd', acc: '#c6ff3d', accInk: '#0d0b1e', card: 'rgba(255,255,255,0.07)', cardInk: '#ffffff', line: 'rgba(255,255,255,0.22)', lw: 2, r: 26,
      bg: function (c, W, H) { c.fillStyle = '#0d0b1e'; c.fillRect(0, 0, W, H); grid(c, W, H, 60, 'rgba(255,255,255,0.035)'); blob(c, W * 0.95, H * 0.05, W * 0.75, '255,61,139', 0.55); blob(c, W * 0.02, H * 0.98, W * 0.8, '0,214,255', 0.4); } },
    { id: 'sunset', sw: '#ffe14d', swInk: '#4a1442', name: 'Sunset Glow', h: 'Bricolage Grotesque', hw: 800, p: 'Bricolage Grotesque', pw: 800, b: 'Plus Jakarta Sans', bw: 500, bb: 800,
      ink: '#ffffff', sub: 'rgba(255,255,255,0.85)', acc: '#ffe14d', accInk: '#4a1442', card: 'rgba(255,255,255,0.17)', cardInk: '#ffffff', line: 'rgba(255,255,255,0.45)', lw: 2, r: 30,
      bg: function (c, W, H) { c.fillStyle = lin(c, 0, 0, W, H, [[0, '#ff8a3d'], [0.5, '#ff3d77'], [1, '#7b2ff7']]); c.fillRect(0, 0, W, H); blob(c, W * 0.85, H * 0.15, W * 0.5, '255,225,77', 0.35); blob(c, W * 0.1, H * 0.6, W * 0.45, '255,255,255', 0.14); } },
    { id: 'bubble', sw: '#2d1b4e', swInk: '#ffffff', name: 'Bubblegum', h: 'Bricolage Grotesque', hw: 800, p: 'Bricolage Grotesque', pw: 800, b: 'Sora', bw: 400, bb: 600,
      ink: '#2d1b4e', sub: '#6b4f8f', acc: '#ff4fa3', accInk: '#ffffff', card: '#ffffff', cardInk: '#2d1b4e', line: '#2d1b4e', lw: 4, r: 28, shadow: 'hard', sh: 8, shCol: '#2d1b4e', pill: '#2d1b4e', pillInk: '#ffffff',
      bg: function (c, W, H) { c.fillStyle = '#ffe3f1'; c.fillRect(0, 0, W, H); [[0.92, 0.1, 0.28, '#c9b8ff'], [0.05, 0.42, 0.18, '#ffc2e2'], [0.9, 0.78, 0.22, '#b8f0ff'], [0.15, 0.95, 0.2, '#fff0a8']].forEach(function (b) { c.fillStyle = b[3]; c.beginPath(); c.arc(W * b[0], H * b[1], W * b[2], 0, 7); c.fill(); }); c.fillStyle = '#ff4fa3'; ['✦', '✧', '✦'].forEach(function (s, i) { c.font = F(800, 46 - i * 8, 'Sora'); c.fillText(s, W * (0.78 - i * 0.3), H * (0.2 + i * 0.03)); }); } },
    { id: 'brutal', sw: '#ff5a36', swInk: '#111111', name: 'Bold Block', h: 'Archivo Black', hw: 400, upper: 1, p: 'Space Grotesk', pw: 700, b: 'Space Grotesk', bw: 500, bb: 700,
      ink: '#111111', sub: '#3d3d3d', acc: '#ffd400', accInk: '#111111', card: '#ffffff', cardInk: '#111111', line: '#111111', lw: 5, r: 6, shadow: 'hard', sh: 10, shCol: '#111111', pill: '#111111', pillInk: '#ffd400', chip: '#ff5a36', chipInk: '#111111',
      bg: function (c, W, H) { c.fillStyle = '#f4f1e8'; c.fillRect(0, 0, W, H); c.fillStyle = '#ffd400'; c.fillRect(W * 0.72, 0, W * 0.28, H * 0.11); c.fillStyle = '#111'; c.fillRect(0, H - 16, W, 16); c.fillRect(0, 0, 16, H); } },
    { id: 'glass', sw: '#fde047', swInk: '#1e3a8a', name: 'Frosted Glass', h: 'Sora', hw: 800, p: 'Sora', pw: 600, b: 'Sora', bw: 400, bb: 600,
      ink: '#ffffff', sub: 'rgba(255,255,255,0.82)', acc: '#fde047', accInk: '#1e3a8a', card: 'rgba(255,255,255,0.18)', cardInk: '#ffffff', line: 'rgba(255,255,255,0.5)', lw: 2, r: 34, shadow: 'soft', shCol: 'rgba(10,20,60,0.35)',
      bg: function (c, W, H) { c.fillStyle = lin(c, 0, 0, W * 0.4, H, [[0, '#1e3a8a'], [1, '#0ea5e9']]); c.fillRect(0, 0, W, H); blob(c, W * 0.1, H * 0.12, W * 0.55, '236,72,153', 0.7); blob(c, W * 0.95, H * 0.5, W * 0.5, '34,211,238', 0.6); blob(c, W * 0.35, H * 1.02, W * 0.6, '168,85,247', 0.6); } },
    { id: 'editorial', sw: '#1b1b1b', swInk: '#f6efe3', name: 'Editorial', h: 'Instrument Serif', hw: 400, hit: 1, p: 'Plus Jakarta Sans', pw: 800, b: 'Plus Jakarta Sans', bw: 500, bb: 800, q: 'Instrument Serif', qw: 400, qit: 1, hScale: 1.25, k: 'Plus Jakarta Sans', kw: 800,
      ink: '#1b1b1b', sub: '#5b5247', acc: '#e4572e', accInk: '#ffffff', card: '#fffaf2', cardInk: '#1b1b1b', line: 'rgba(27,27,27,0.25)', lw: 2, r: 4, pill: '#1b1b1b', pillInk: '#f6efe3',
      bg: function (c, W, H) { c.fillStyle = '#f6efe3'; c.fillRect(0, 0, W, H); c.strokeStyle = 'rgba(27,27,27,0.12)'; c.lineWidth = 2; c.beginPath(); c.moveTo(W * 0.07, H * 0.045); c.lineTo(W * 0.93, H * 0.045); c.moveTo(W * 0.07, H * 0.955); c.lineTo(W * 0.93, H * 0.955); c.stroke(); c.fillStyle = 'rgba(228,87,46,0.12)'; c.beginPath(); c.arc(W * 0.9, H * 0.2, W * 0.2, 0, 7); c.fill(); } },
    { id: 'matcha', sw: '#1f3a2b', swInk: '#ffffff', name: 'Matcha', h: 'Plus Jakarta Sans', hw: 800, p: 'Plus Jakarta Sans', pw: 800, b: 'Plus Jakarta Sans', bw: 500, bb: 800,
      ink: '#1f3a2b', sub: '#4f6b58', acc: '#2f7d4f', accInk: '#ffffff', card: '#ffffff', cardInk: '#1f3a2b', line: 'rgba(31,58,43,0.12)', lw: 2, r: 30, shadow: 'soft', shCol: 'rgba(31,58,43,0.18)',
      bg: function (c, W, H) { c.fillStyle = '#e8f0e3'; c.fillRect(0, 0, W, H); c.fillStyle = '#d3e4c8'; c.beginPath(); c.ellipse(W * 0.95, H * 0.08, W * 0.35, W * 0.2, -0.5, 0, 7); c.fill(); c.beginPath(); c.ellipse(W * 0.02, H * 0.9, W * 0.3, W * 0.17, 0.6, 0, 7); c.fill(); c.fillStyle = '#c2d9b4'; c.beginPath(); c.ellipse(W * 0.86, H * 0.14, W * 0.16, W * 0.07, -0.5, 0, 7); c.fill(); } },
    { id: 'ocean', sw: '#5eead4', swInk: '#03242f', name: 'Deep Ocean', h: 'Sora', hw: 800, p: 'Sora', pw: 600, b: 'Plus Jakarta Sans', bw: 500, bb: 800,
      ink: '#ecfeff', sub: '#9fd8e0', acc: '#5eead4', accInk: '#03242f', card: 'rgba(255,255,255,0.08)', cardInk: '#ecfeff', line: 'rgba(94,234,212,0.4)', lw: 2, r: 24,
      bg: function (c, W, H) { c.fillStyle = lin(c, 0, 0, 0, H, [[0, '#03242f'], [1, '#075a78']]); c.fillRect(0, 0, W, H); blob(c, W * 0.8, H * 0.1, W * 0.6, '94,234,212', 0.22); c.strokeStyle = 'rgba(94,234,212,0.18)'; c.lineWidth = 3; for (var k = 0; k < 5; k++) { c.beginPath(); for (var x = 0; x <= W; x += 20) { var y = H * (0.86 + k * 0.03) + Math.sin(x / 90 + k) * 14; if (x) c.lineTo(x, y); else c.moveTo(x, y); } c.stroke(); } } },
    { id: 'retro', sw: '#3b1f0e', swInk: '#fff1d6', name: 'Retro 70s', h: 'Bricolage Grotesque', hw: 800, p: 'Bricolage Grotesque', pw: 800, b: 'Space Grotesk', bw: 500, bb: 700,
      ink: '#3b1f0e', sub: '#7a4a2a', acc: '#f26b1d', accInk: '#fff6e5', card: '#fff8ea', cardInk: '#3b1f0e', line: '#3b1f0e', lw: 3, r: 22, pill: '#3b1f0e', pillInk: '#fff1d6',
      bg: function (c, W, H) { c.fillStyle = '#fff1d6'; c.fillRect(0, 0, W, H); ['#8c4a2f', '#f26b1d', '#f2b134', '#fff1d6'].forEach(function (col, i) { c.fillStyle = col; c.beginPath(); c.arc(W * 1.02, H * 1.02, W * (0.34 - i * 0.07), 0, 7); c.fill(); }); ['#f2b134', '#f26b1d'].forEach(function (col, i) { c.fillStyle = col; c.beginPath(); c.arc(-W * 0.02, -W * 0.02, W * (0.2 - i * 0.07), 0, 7); c.fill(); }); } },
    { id: 'gold', sw: '#f2b632', swInk: '#1f1300', name: 'Dunong Gold', h: 'Unbounded', hw: 800, p: 'Plus Jakarta Sans', pw: 800, b: 'Plus Jakarta Sans', bw: 500, bb: 800,
      ink: '#fff8e1', sub: '#cfe0c5', acc: '#f2b632', accInk: '#1f1300', card: 'rgba(255,255,255,0.06)', cardInk: '#fff8e1', line: 'rgba(242,182,50,0.55)', lw: 2, r: 22,
      bg: function (c, W, H) { c.fillStyle = lin(c, 0, 0, W, H, [[0, '#123d22'], [1, '#08200f']]); c.fillRect(0, 0, W, H); blob(c, W * 0.9, H * 0.08, W * 0.55, '242,182,50', 0.3); blob(c, W * 0.05, H * 0.95, W * 0.45, '143,207,106', 0.22); c.strokeStyle = 'rgba(242,182,50,0.35)'; c.lineWidth = 3; rr(c, 22, 22, W - 44, H - 44, 30); c.stroke(); } },
    { id: 'notebook', sw: '#ff4d6d', swInk: '#ffffff', name: 'Notebook', h: 'Space Grotesk', hw: 700, p: 'Space Grotesk', pw: 700, b: 'Space Grotesk', bw: 500, bb: 700, hl: '#fff176',
      ink: '#1a2340', sub: '#4a5578', acc: '#3b5bfd', accInk: '#ffffff', card: '#ffffff', cardInk: '#1a2340', line: '#1a2340', lw: 3, r: 16, shadow: 'hard', sh: 6, shCol: '#3b5bfd',
      bg: function (c, W, H) { c.fillStyle = '#fbfcff'; c.fillRect(0, 0, W, H); grid(c, W, H, 36, '#e3e9f7'); c.strokeStyle = '#ff8fa3'; c.lineWidth = 3; c.beginPath(); c.moveTo(48, 0); c.lineTo(48, H); c.stroke(); } },
    { id: 'pop', sw: '#ffe500', swInk: '#111111', name: 'Pop Halftone', h: 'Archivo Black', hw: 400, upper: 1, p: 'Space Grotesk', pw: 700, b: 'Space Grotesk', bw: 500, bb: 700,
      ink: '#ffffff', sub: '#dfe3ff', acc: '#ffe500', accInk: '#111111', card: '#ffffff', cardInk: '#111111', line: '#111111', lw: 4, r: 18, shadow: 'hard', sh: 9, shCol: '#111111', pill: '#ffe500', pillInk: '#111111',
      bg: function (c, W, H) { c.fillStyle = '#2b45ff'; c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,255,255,0.13)'; for (var y = 0; y < H; y += 26) for (var x = (y / 26 % 2) * 13; x < W; x += 26) { var r = 1 + 7 * Math.max(0, 1 - Math.hypot(x - W, y) / (W * 0.9)); c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); } } }
  ];
  var TBY = {}; TPL.forEach(function (t) { TBY[t.id] = t; });

  function card(c, T, x, y, w, h, fill, line) {
    if (T.shadow === 'hard') { c.fillStyle = T.shCol; rr(c, x + T.sh, y + T.sh, w, h, T.r); c.fill(); }
    c.save();
    if (T.shadow === 'soft') { c.shadowColor = T.shCol; c.shadowBlur = 40; c.shadowOffsetY = 14; }
    c.fillStyle = fill || T.card; rr(c, x, y, w, h, T.r); c.fill();
    c.restore();
    if (T.lw) { c.lineWidth = T.lw; c.strokeStyle = line || T.line; rr(c, x, y, w, h, T.r); c.stroke(); }
  }
  function pill(c, x, y, h, text, fill, ink, font, padX) {
    c.font = font; var w = c.measureText(text).width + padX * 2;
    c.fillStyle = fill; rr(c, x, y, w, h, h / 2); c.fill();
    c.fillStyle = ink; c.textBaseline = 'middle'; c.fillText(text, x + padX, y + h / 2 + 1); c.textBaseline = 'top';
    return w;
  }

  function draw(c, T, V, mode, W, H, group, style) {
    style = style || (S.post === 'ig' ? 'swipe' : 'later');
    var P = 76, big = H > 1200, L1 = S.ql === 'en' ? 0 : 1;
    c.save(); c.textBaseline = 'top'; c.textAlign = 'left'; c.globalAlpha = 1;
    T.bg(c, W, H);
    var pillFill = T.pill || T.acc, pillInk = T.pillInk || T.accInk;
    // header row
    var pw = pill(c, P, P, 56, '📖 BIBLE PA-QUIZ', pillFill, pillInk, F(T.bb, 25, T.b), 22);
    c.font = F(T.bb, 25, T.b); c.fillStyle = T.sub; c.textAlign = 'right'; c.textBaseline = 'middle';
    c.fillText(ell(c, group || '#TanongNgAraw', W - 2 * P - pw - 24), W - P, P + 29); c.textAlign = 'left'; c.textBaseline = 'top';
    var y = P + 56 + (big ? 46 : 30);
    // title
    var title = mode === 'q' ? 'Tanong ng Araw' : 'Ang Sagot ✅'; if (T.upper) title = title.toUpperCase();
    var ts = fitOne(c, title, T.hw, T.h, (big ? 96 : 80) * (T.hScale || 1), 40, W - 2 * P, T.hit);
    c.font = F(T.hw, ts, T.h, T.hit);
    if (T.hl) { c.fillStyle = T.hl; c.fillRect(P - 8, y + ts * 0.5, c.measureText(title).width + 16, ts * 0.5); }
    c.fillStyle = T.ink; c.fillText(title, P, y);
    y += ts * (T.hScale ? 0.98 : 1.1);
    var sub = mode === 'q' ? '— i-comment ang sagot mo!' : '— sa Tanong ng Araw';
    c.font = F(T.bb, big ? 36 : 32, T.b); c.fillStyle = T.acc2 || (T.shadow === 'hard' && !T.pill ? T.ink : T.acc);
    if (T.id === 'bubble' || T.id === 'notebook' || T.id === 'brutal' || T.id === 'editorial' || T.id === 'matcha' || T.id === 'retro') c.fillStyle = T.acc;
    if (T.id === 'brutal') c.fillStyle = T.ink;
    c.fillText(sub, P, y); y += (big ? 36 : 32) * 1.25 + (big ? 30 : 18);
    var fm = FMT[V.f];
    pill(c, P, y, 50, fm.icon + '  ' + fm.tag, T.chip || T.acc, T.chipInk || T.accInk, F(T.bb, 23, T.b), 20);
    y += 50 + (big ? 32 : 22);
    // footer
    var fy = H - P;
    c.font = F(T.bw, 22, T.b); c.fillStyle = T.sub; c.textBaseline = 'alphabetic';
    c.fillText('laro.dunong.org/pa-quiz', P, fy); c.textAlign = 'right'; c.fillText('#BiblePaQuiz', W - P, fy); c.textAlign = 'left';
    var cta = mode === 'q' ? fm.cta : 'Congrats sa mga nakatama! 🎉';
    var cs = fitOne(c, cta, T.bb, T.b, 34, 22, W - 2 * P), ctaY = fy - 40;
    if (mode === 'q') {
      // a loud strip: "answer first" (swipe = 2-photo post) or "answer comes later" (FB: question now, answer later)
      var sw = style === 'swipe', sh = big ? 108 : 88, sy = fy - 38 - sh;
      card(c, T, P, sy, W - 2 * P, sh, T.sw, T.sw);
      var right = sw ? '1/2 👉' : 'Sagot mamaya 👀';
      c.font = F(T.bb, big ? 34 : 30, T.b); var rw = c.measureText(right).width;
      if (!sw) { c.font = F(T.bb, big ? 30 : 26, T.b); rw = c.measureText(right).width; }
      var st = sw ? '✋ SAGUTIN MUNA BAGO MAG-SWIPE!' : '✋ I-COMMENT ANG SAGOT MO!', ss = fitOne(c, st, T.kw || T.hw, T.k || T.h, big ? 40 : 34, 18, W - 2 * P - rw - 80);
      c.font = F(T.kw || T.hw, ss, T.k || T.h); c.fillStyle = T.swInk; c.textBaseline = 'middle';
      c.fillText(st, P + 28, sy + sh / 2 + 1);
      c.textAlign = 'right'; c.font = F(T.bb, sw ? (big ? 40 : 34) : (big ? 30 : 26), T.b); c.fillText(right, W - P - 26, sy + sh / 2 + 1); c.textAlign = 'left';
      c.textBaseline = 'alphabetic'; ctaY = sy - 22;
    } else if (style === 'swipe') {
      c.textAlign = 'right'; c.font = F(T.bb, 30, T.b); c.fillStyle = T.ink; c.fillText('2/2', W - P, ctaY); c.textAlign = 'left';
    }
    c.font = F(T.bb, cs, T.b); c.fillStyle = T.ink; c.fillText(cta, P, ctaY);
    c.textBaseline = 'top';
    var bot = ctaY - cs - 30, x = P, w = W - 2 * P;
    body(c, T, V, mode, x, y, w, bot - y, big, L1);
    c.restore();
  }

  function refLine(c, T, V, x, y) { if (!V.ref) return; c.font = F(T.bb, 28, T.b); c.fillStyle = T.ink; c.fillText(ell(c, '📖 ' + V.ref, 900), x, y); }

  function body(c, T, V, mode, x, top, w, h, big, L1) {
    var gap = 18, rev = mode === 'a', refH = rev ? 52 : 0, pf = T.p, pwgt = T.pw;
    function promptBlock(text, maxH, max, min, color) {
      var R = fit(c, text, { w: pwgt, fam: pf, maxW: w, maxH: maxH, max: max, min: min, lh: 1.18 });
      return R;
    }
    if (V.kind === 'choices') {
      var n = V.items.length, cols = big ? 1 : 2, rows = Math.ceil(n / cols);
      var hh = h - refH, ch = Math.min(cols === 1 ? 128 : 150, ((hh * 0.62) - gap * (rows - 1)) / rows), CH = rows * ch + gap * (rows - 1);
      var R = promptBlock(V.prompt, hh - CH - 30, rev ? 52 : 64, 26);
      drawFit(c, R, x, top + Math.max(0, (hh - CH - 30 - R.h) / 2), T.ink);
      var cw = (w - gap * (cols - 1)) / cols, cy0 = top + hh - CH, br = Math.min(ch * 0.3, 32);
      var tw = cw - (22 + br * 2 + 20) - 22, ts = 40;
      V.items.forEach(function (t) { ts = Math.min(ts, fit(c, t, { w: T.bb, fam: T.b, maxW: tw, maxH: ch - 24, max: 42, min: 18, lh: 1.15 }).s); });
      V.items.forEach(function (t, i) {
        var cx = x + (i % cols) * (cw + gap), cy = cy0 + Math.floor(i / cols) * (ch + gap), win = rev && i === V.correct;
        c.globalAlpha = rev && !win ? 0.38 : 1;
        card(c, T, cx, cy, cw, ch, win ? T.acc : T.card, win ? T.acc : T.line);
        c.fillStyle = win ? T.accInk : (T.pill || T.acc); c.beginPath(); c.arc(cx + 22 + br, cy + ch / 2, br, 0, 7); c.fill();
        c.fillStyle = win ? T.acc : (T.pillInk || T.accInk); c.font = F(T.kw || T.hw, br * 1.05, T.k || T.h); c.textAlign = 'center'; c.textBaseline = 'middle';
        c.fillText(win ? '✓' : LET[i], cx + 22 + br, cy + ch / 2 + 2); c.textAlign = 'left'; c.textBaseline = 'top';
        var R2 = fit(c, t, { w: T.bb, fam: T.b, maxW: tw, maxH: ch - 24, max: ts, min: ts, lh: 1.15 });
        drawFit(c, R2, cx + 22 + br * 2 + 20, cy + (ch - R2.h) / 2, win ? T.accInk : T.cardInk);
        c.globalAlpha = 1;
      });
      if (rev) refLine(c, T, V, x, top + h - 34);
      return;
    }
    if (V.kind === 'tf') {
      var bh = Math.min(big ? 170 : 130, h * 0.3), noteH = rev && V.note ? 0 : 0;
      var ph = h - refH - bh - 28;
      card(c, T, x, top, w, ph);
      var inner = ph - 80, NR = null;
      if (rev && V.note) { NR = fit(c, '💡 ' + V.note, { w: T.bw, fam: T.b, maxW: w - 88, maxH: inner * 0.4, max: 32, min: 20, lh: 1.25 }); inner -= NR.h + 20; }
      var R = fit(c, V.prompt, { w: pwgt, fam: pf, maxW: w - 88, maxH: inner, max: 64, min: 26, lh: 1.18 });
      var ty = top + 40 + Math.max(0, (inner - R.h) / 2);
      drawFit(c, R, x + 44, ty, T.cardInk);
      if (NR) drawFit(c, NR, x + 44, top + ph - 40 - NR.h, T.cardInk);
      ['✅ TAMA', '❌ MALI'].forEach(function (t, i) {
        var bw = (w - gap) / 2, bx = x + i * (bw + gap), by = top + ph + 28, win = rev && i === V.correct;
        c.globalAlpha = rev && !win ? 0.38 : 1;
        card(c, T, bx, by, bw, bh, win ? T.acc : T.card, win ? T.acc : T.line);
        var s = fitOne(c, t, T.kw || T.hw, T.k || T.h, big ? 60 : 50, 26, bw - 40);
        c.font = F(T.kw || T.hw, s, T.k || T.h); c.fillStyle = win ? T.accInk : T.cardInk; c.textAlign = 'center'; c.textBaseline = 'middle';
        c.fillText(t, bx + bw / 2, by + bh / 2 + 2); c.textAlign = 'left'; c.textBaseline = 'top'; c.globalAlpha = 1;
      });
      if (rev) refLine(c, T, V, x, top + h - 34);
      return;
    }
    if (V.kind === 'clues' && !rev) {
      var hs = big ? 72 : 60; c.font = F(T.hw, hs, T.h, T.hit); c.fillStyle = T.ink; c.fillText(V.prompt, x, top - 4);
      var y2 = top + hs * 1.25, n2 = V.items.length, chh = (top + h - y2 - gap * (n2 - 1)) / n2, br2 = 26, tw2 = w - (22 + br2 * 2 + 20) - 26, ts2 = 40;
      V.items.forEach(function (t) { ts2 = Math.min(ts2, fit(c, t, { w: T.bw, fam: T.b, maxW: tw2, maxH: chh - 28, max: 38, min: 18, lh: 1.22 }).s); });
      V.items.forEach(function (t, i) {
        var cy = y2 + i * (chh + gap); card(c, T, x, cy, w, chh);
        c.fillStyle = T.pill || T.acc; c.beginPath(); c.arc(x + 22 + br2, cy + chh / 2, br2, 0, 7); c.fill();
        c.fillStyle = T.pillInk || T.accInk; c.font = F(T.bb, 26, T.b); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(String(i + 1), x + 22 + br2, cy + chh / 2 + 1); c.textAlign = 'left'; c.textBaseline = 'top';
        var R3 = fit(c, t, { w: T.bw, fam: T.b, maxW: tw2, maxH: chh - 28, max: ts2, min: ts2, lh: 1.22 });
        drawFit(c, R3, x + 22 + br2 * 2 + 20, cy + (chh - R3.h) / 2, T.cardInk);
      });
      return;
    }
    if (V.kind === 'verse') {
      var vh = h - refH;
      card(c, T, x, top, w, vh);
      var qf = T.q || T.p, qw = T.q ? T.qw : T.pw;
      c.font = F(T.hw, 150, T.h); c.fillStyle = T.acc; c.globalAlpha = 0.9; c.fillText('“', x + 30, top + 6); c.globalAlpha = 1;
      var words = rev ? fillRich(V.prompt, V.answer) : richWords(V.prompt, '_____');
      var R4 = fitRich(c, words, { w: qw, fam: qf, it: T.qit, hw: T.bb, hfam: T.b, maxW: w - 100, maxH: vh - 150, max: T.q ? 70 : 58, min: 24, lh: 1.32 });
      var hlCol = T.card.indexOf('rgba') === 0 || T.card === T.acc ? T.acc : (T.id === 'brutal' || T.id === 'pop' ? '#d81b60' : T.acc);
      drawRich(c, R4, x + 50, top + 110 + Math.max(0, (vh - 150 - R4.h) / 2), w - 100, T.cardInk, hlCol);
      if (rev) refLine(c, T, V, x, top + h - 34);
      return;
    }
    if (V.kind === 'board') { board(c, T, V, rev, x, top, w, h, big, refH, pf, pwgt); return; }
    if (V.kind === 'tiles' && !rev) {
      var R5 = promptBlock(V.prompt, 120, big ? 56 : 48, 28); drawFit(c, R5, x, top, T.ink);
      var hy = top + R5.h + 16; pill(c, x, hy, 48, V.hint, T.card === T.acc ? T.ink : T.acc, T.card === T.acc ? T.acc : T.accInk, F(T.bb, 24, T.b), 20);
      tiles(c, T, V.big.split(''), x, hy + 48 + 24, w, top + h - (hy + 72), null);
      return;
    }
    if (V.kind === 'tiles' && rev) {
      var R6 = promptBlock(V.prompt, 80, 40, 24); drawFit(c, R6, x, top, T.sub);
      tiles(c, T, V.word.split(''), x, top + R6.h + 20, w, h - refH - R6.h - 20, 1);
      refLine(c, T, V, x, top + h - 34);
      return;
    }
    if (!rev) {
      if (V.kind === 'plain') {
        card(c, T, x, top, w, h);
        c.font = F(T.hw, 260, T.h); c.fillStyle = T.acc; c.globalAlpha = 0.12; c.textAlign = 'right'; c.fillText('?', x + w - 30, top + h - 270); c.textAlign = 'left'; c.globalAlpha = 1;
        var R7 = fit(c, V.prompt, { w: pwgt, fam: pf, maxW: w - 100, maxH: h - 100, max: big ? 74 : 64, min: 28, lh: 1.2 });
        drawFit(c, R7, x + 50, top + (h - R7.h) / 2, T.cardInk, 'center', w - 100);
        return;
      }
      if (V.kind === 'emoji') {
        var R8 = promptBlock(V.prompt, 120, big ? 56 : 48, 28); drawFit(c, R8, x, top, T.ink);
        var ey = top + R8.h + 24; card(c, T, x, ey, w, top + h - ey);
        emojiLine(c, V.big, x + 40, ey + 30, w - 80, top + h - ey - 60);
        return;
      }
      if (V.kind === 'quote') {
        var R9 = promptBlock(V.prompt, 140, big ? 52 : 44, 26); drawFit(c, R9, x, top, T.ink);
        var qy = top + R9.h + 24, qh = top + h - qy; card(c, T, x, qy, w, qh);
        c.font = F(T.hw, 120, T.h); c.fillStyle = T.acc; c.fillText('“', x + 30, qy + 4);
        var R10 = fit(c, V.quote, { w: T.q ? T.qw : T.bb, fam: T.q || T.b, it: T.qit, maxW: w - 100, maxH: qh - 140, max: T.q ? 64 : 50, min: 22, lh: 1.3 });
        drawFit(c, R10, x + 50, qy + 90 + Math.max(0, (qh - 130 - R10.h) / 2), T.cardInk);
        return;
      }
    }
    // generic answer reveal (plain, emoji, clues, quote)
    var ctxH;
    if (V.kind === 'emoji') { ctxH = Math.min(150, h * 0.22); emojiLine(c, V.big, x, top, w, ctxH, 'left'); }
    else {
      var ctxText = V.kind === 'quote' ? V.quote : V.kind === 'clues' ? V.items.join(' · ') : V.prompt;
      var RC = fit(c, ctxText, { w: T.bw, fam: T.b, maxW: w, maxH: h * 0.26, max: 36, min: 20, lh: 1.25 });
      drawFit(c, RC, x, top, T.sub); ctxH = RC.h;
    }
    var ay = top + ctxH + 26, ah = top + h - refH - ay;
    card(c, T, x, ay, w, ah, T.acc, T.acc);
    c.font = F(T.bb, 26, T.b); c.fillStyle = T.accInk; c.globalAlpha = 0.85; c.fillText('SAGOT', x + 44, ay + 34); c.globalAlpha = 1;
    var NR2 = V.note ? fit(c, V.note, { w: T.bw, fam: T.b, maxW: w - 88, maxH: ah * 0.32, max: 30, min: 18, lh: 1.25 }) : null;
    var avail = ah - 90 - 40 - (NR2 ? NR2.h + 22 : 0);
    var RA = fit(c, V.answer, { w: T.kw || T.hw, fam: T.k || T.h, it: T.k ? 0 : T.hit, maxW: w - 88, maxH: avail, max: big ? 104 : 88, min: 30, lh: 1.08 });
    drawFit(c, RA, x + 44, ay + 80 + Math.max(0, (avail - RA.h) / 2), T.accInk);
    if (NR2) drawFit(c, NR2, x + 44, ay + ah - 40 - NR2.h, T.accInk);
    refLine(c, T, V, x, top + h - 34);
  }

  // Family Feud board: ranked answers with points, one hidden ("?") until the answer photo
  function board(c, T, V, rev, x, top, w, h, big, refH, pf, pwgt) {
    var n = V.items.length, gap = 14, cols = (!big && n > 4) ? 2 : 1, rows = Math.ceil(n / cols);
    var rh = Math.min(big ? 92 : 78, (h * 0.74 - gap * (rows - 1)) / rows), BH = rows * rh + gap * (rows - 1);
    var R = fit(c, V.prompt, { w: pwgt, fam: pf, maxW: w, maxH: h - BH - 28, max: big ? 58 : 48, min: 24, lh: 1.16 });
    drawFit(c, R, x, top + Math.max(0, (h - BH - 28 - R.h) / 2), T.ink);
    var cw = (w - gap * (cols - 1)) / cols, by = top + h - BH, br = rh * 0.32;
    var ts = 40, pw2 = 0;
    c.font = F(T.bb, rh * 0.36, T.b); V.pts.forEach(function (p) { pw2 = Math.max(pw2, c.measureText(String(p)).width); });
    var tw = cw - (18 + br * 2 + 16) - (pw2 + 40);
    V.items.forEach(function (t, i) { if (i !== V.hide || rev) ts = Math.min(ts, fit(c, t, { w: T.bb, fam: T.b, maxW: tw, maxH: rh - 16, max: big ? 34 : 30, min: 15, lh: 1.1 }).s); });
    V.items.forEach(function (t, i) {
      var col = Math.floor(i / rows), row = i % rows, cx = x + col * (cw + gap), cy = by + row * (rh + gap), hid = i === V.hide;
      var fill = hid ? (rev ? T.acc : T.sw) : T.card, ink = hid ? (rev ? T.accInk : T.swInk) : T.cardInk;
      card(c, T, cx, cy, cw, rh, fill, hid ? fill : T.line);
      c.fillStyle = hid ? ink : (T.pill || T.acc); c.beginPath(); c.arc(cx + 18 + br, cy + rh / 2, br, 0, 7); c.fill();
      c.fillStyle = hid ? fill : (T.pillInk || T.accInk); c.font = F(T.kw || T.hw, br * 1.05, T.k || T.h); c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillText(String(i + 1), cx + 18 + br, cy + rh / 2 + 2);
      var tx = cx + 18 + br * 2 + 16;
      if (hid && !rev) {
        c.font = F(T.kw || T.hw, rh * 0.42, T.k || T.h); c.fillStyle = ink; c.textAlign = 'left'; c.fillText('? ? ?', tx, cy + rh / 2 + 2);
        c.textAlign = 'right'; c.font = F(T.bb, rh * 0.36, T.b); c.fillText('??', cx + cw - 20, cy + rh / 2 + 2);
      } else {
        c.textAlign = 'left'; c.textBaseline = 'top';
        var R2 = fit(c, t, { w: T.bb, fam: T.b, maxW: tw, maxH: rh - 16, max: ts, min: ts, lh: 1.1 });
        drawFit(c, R2, tx, cy + (rh - R2.h) / 2, ink);
        c.textBaseline = 'middle'; c.textAlign = 'right'; c.font = F(T.bb, rh * 0.36, T.b); c.fillStyle = ink; c.globalAlpha = hid ? 1 : 0.75;
        c.fillText(String(V.pts[i]), cx + cw - 20, cy + rh / 2 + 2); c.globalAlpha = 1;
      }
      c.textAlign = 'left'; c.textBaseline = 'top';
    });
  }
  function tiles(c, T, letters, x, y, w, h, solved) {
    var n = letters.length, g = 14, s = Math.min(132, (w - g * (n - 1)) / n, h * 0.8), tw = n * s + (n - 1) * g, x0 = x + (w - tw) / 2, y0 = y + (h - s) / 2;
    letters.forEach(function (ch, i) {
      var tx = x0 + i * (s + g);
      card(c, T, tx, y0, s, s, solved ? T.acc : T.card, solved ? T.acc : T.line);
      c.font = F(T.kw || T.hw, s * 0.5, T.k || T.h); c.fillStyle = solved ? T.accInk : T.cardInk; c.textAlign = 'center'; c.textBaseline = 'middle';
      c.fillText(ch, tx + s / 2, y0 + s / 2 + 2); c.textAlign = 'left'; c.textBaseline = 'top';
    });
  }
  function emojiLine(c, e, x, y, w, h, align) {
    var g = segs(e);
    for (var s = 170; s >= 40; s -= 6) {
      c.font = F(400, s, 'Sora'); var lines = [], cur = '';
      g.forEach(function (ch) { if (cur && c.measureText(cur + ch).width > w) { lines.push(cur); cur = ch; } else cur += ch; });
      if (cur) lines.push(cur);
      if (lines.length * s * 1.2 <= h && lines.length <= 3) break;
    }
    var th = lines.length * s * 1.2, y0 = y + (h - th) / 2;
    c.textAlign = align === 'left' ? 'left' : 'center';
    lines.forEach(function (l, i) { c.fillText(l, align === 'left' ? x : x + w / 2, y0 + i * s * 1.2 + s * 0.1); });
    c.textAlign = 'left';
  }

  /* ---------- captions ---------- */
  function caption(V, mode, withLink, style) {
    var fm = FMT[V.f], out = [];
    if (mode === 'q') {
      out.push('📖 Tanong ng Araw — i-comment ang sagot mo!', '');
      out.push(fm.icon + ' ' + fm.tag);
      if (V.kind === 'choices') { out.push(V.prompt, ''); V.items.forEach(function (t, i) { out.push(LET[i] + '. ' + t); }); }
      else if (V.kind === 'tf') out.push(V.prompt);
      else if (V.kind === 'clues') { out.push(V.prompt); V.items.forEach(function (t, i) { out.push((i + 1) + '. ' + t); }); }
      else if (V.kind === 'verse') out.push('“' + V.prompt.replace(/___/g, '_____') + '”');
      else if (V.kind === 'emoji') out.push(V.prompt, V.big);
      else if (V.kind === 'tiles') out.push(V.prompt + ' ' + V.big.split('').join(' '), '(' + V.hint + ')');
      else if (V.kind === 'quote') out.push(V.prompt, '“' + V.quote + '”');
      else if (V.kind === 'board') { out.push(V.prompt, ''); V.items.forEach(function (t, i) { out.push((i + 1) + '. ' + (i === V.hide ? '❓ ______' : t)); }); }
      else out.push(V.prompt);
      out.push('', '👇 ' + fm.cta.replace(/\s*👇$/, ''), style === 'swipe' ? '✋ Sagutin muna bago mag-swipe! Nasa 2nd photo ang sagot 👉' : 'Abangan ang sagot mamaya! 👀');
    } else {
      out.push('✅ Ang Sagot sa Tanong ng Araw!', '');
      if (V.kind === 'emoji') out.push(V.big); else if (V.kind === 'quote') out.push('“' + V.quote + '”'); else if (V.kind === 'clues') out.push(V.prompt); else if (V.kind === 'verse') out.push('“' + fillVerse(V.prompt, V.answer) + '”'); else out.push(V.prompt);
      out.push('', '👉 Sagot: ' + (V.kind === 'choices' ? LET[V.correct] + '. ' + V.answer : V.kind === 'board' ? '#' + (V.hide + 1) + ' ' + V.answer : V.answer));
      if (V.ref) out.push('📖 ' + V.ref);
      if (V.note) out.push(V.note);
      out.push('', 'Congrats sa mga nakatama! 🎉 Abangan ang susunod na Tanong ng Araw.');
    }
    out.push('', '#BiblePaQuiz #TanongNgAraw');
    if (withLink) out.push('Gawa sa laro.dunong.org/pa-quiz');
    return out.join('\n');
  }

  /* ---------- page ---------- */
  var main = $('#main'), mc = main.getContext('2d'), thumbs = [];
  function dims() { return { W: 1080, H: S.size === 'square' ? 1080 : 1350 }; }
  function renderMain() {
    var V = curView(); if (!V) return;
    var d = dims(); if (main.height !== d.H) main.height = d.H;
    mc.clearRect(0, 0, d.W, d.H);
    draw(mc, TBY[S.tpl] || TPL[0], V, S.mode, d.W, d.H, S.group.trim());
    main.setAttribute('aria-label', (S.mode === 'q' ? 'Tanong: ' : 'Sagot: ') + (S.mode === 'q' ? (V.prompt || '') : V.answer));
  }
  var thumbTimer;
  function renderThumbs() {
    clearTimeout(thumbTimer);
    thumbTimer = setTimeout(function () {
      var V = curView(); if (!V) return; var d = dims(), k = 0.2;
      thumbs.forEach(function (t) {
        t.cv.width = d.W * k; t.cv.height = d.H * k;
        var c = t.cv.getContext('2d'); c.setTransform(k, 0, 0, k, 0, 0); draw(c, t.T, V, S.mode, d.W, d.H, S.group.trim());
      });
    }, 30);
  }
  function capKind() { return S.mode === 'a' ? (S.post === 'ig' ? 'both' : 'a') : (S.post === 'ig' ? 'both' : 'q'); }
  function capFor(which, V) { return caption(V || curView(), which === 'a' ? 'a' : 'q', true, which === 'both' ? 'swipe' : 'later'); }
  function setCaption() { var V = curView(); if (V) { $('#capTxt').value = capFor(capKind(), V); $('#capTxt').dataset.k = capKind(); } }
  function info() {
    var it = cur(); if (!it) { $('#curInfo').textContent = ''; return; }
    var u = USED[it.id], lvT = { easy: 'Easy', average: 'Average', difficult: 'Difficult' }[it.lv] || '';
    var cat = CATS.filter(function (c) { return c[0] === it.cat; })[0];
    $('#curInfo').innerHTML = esc(FMT[it.f].icon + ' ' + FMT[it.f][ui()] + ' · ' + lvT + ' · ' + (cat ? cat[ui() === 'en' ? 1 : 2] : '')) +
      (u ? ' <span class="used">✓ ' + esc(TT('Posted ', 'Nai-post ') + new Date(u).toLocaleDateString()) + '</span>' : '');
    var nP = pool().length, nU = pool().filter(function (x) { return USED[x.id]; }).length;
    $('#poolTxt').textContent = TT(nP + ' questions match · ' + nU + ' posted', nP + ' tanong ang tugma · ' + nU + ' nai-post na');
    $('#resetUsed').textContent = TT('Reset posted list', 'I-reset ang nai-post');
    $('#resetUsed').style.display = Object.keys(USED).length ? '' : 'none';
    $('#back').style.display = HIST.length ? '' : 'none';
    $('#tip').innerHTML = S.post === 'ig'
      ? TT('💡 <b>Instagram:</b> choose <b>Both</b> when you share. The 2 photos become a swipe post, so the answer stays hidden until people swipe.', '💡 <b>Instagram:</b> piliin ang <b>Pareho</b> kapag nag-share. Magiging swipe post ang 2 photo, kaya nakatago ang sagot hanggang mag-swipe.')
      : TT('💡 <b>Facebook:</b> share the <b>Question only</b> now. Pa-Quiz keeps the answer ready: come back in a few hours or tomorrow and tap <b>Share the Answer</b>.', '💡 <b>Facebook:</b> i-share muna ang <b>Tanong lang</b>. Nakahanda ang sagot dito: bumalik pagkalipas ng ilang oras o bukas at pindutin ang <b>I-share ang Sagot</b>.');
  }
  function refresh() { renderMain(); renderThumbs(); setCaption(); info(); buildEdit(); }

  // format buttons
  function buildFmts() {
    var box = $('#fmts'), h = '<button type="button" class="fmt all" data-f="all"><i>🎲</i><span>' + esc(TT('All formats (mixed)', 'Lahat ng format (halo-halo)')) + '</span></button>';
    FORDER.forEach(function (f) { var m = FMT[f]; h += '<button type="button" class="fmt" data-f="' + f + '"><i>' + m.icon + '</i><span>' + esc(m[ui()]) + '<small>' + esc(ui() === 'en' ? m.den : m.dtl) + ' · ' + pool(f).length + '</small></span></button>'; });
    box.innerHTML = h;
    box.querySelectorAll('.fmt').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.f === S.fmt); b.onclick = function () { S.fmt = b.dataset.f; persist(); buildFmts(); afterFilter(); }; });
    var fl = ''; FORDER.forEach(function (f) { var m = FMT[f]; fl += '<li><b>' + m.icon + ' ' + esc(m[ui()]) + '</b><span>' + esc(ui() === 'en' ? m.den : m.dtl) + ' — ' + esc(m.cta) + '</span></li>'; });
    $('#fl').innerHTML = fl;
  }
  function buildCats() {
    var sel = $('#cat'); sel.innerHTML = CATS.map(function (c) { return '<option value="' + c[0] + '">' + esc(c[ui() === 'en' ? 1 : 2]) + '</option>'; }).join('');
    sel.value = S.cat; sel.onchange = function () { S.cat = sel.value; persist(); buildFmts(); afterFilter(); };
  }
  function seg(id, key, opts, after) {
    var box = $(id);
    if (opts) box.innerHTML = opts.map(function (o) { return '<button type="button" data-v="' + o[0] + '">' + esc(ui() === 'en' ? o[1] : o[2]) + '</button>'; }).join('');
    box.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.v === S[key]); b.onclick = function () { S[key] = b.dataset.v; persist(); seg(id, key, null, after); after(); }; });
  }
  function afterFilter() { var it = cur(); if (!it || !matches(it)) setCur(roll()); else refresh(); }
  function buildTpls() {
    var box = $('#tpls'); box.innerHTML = ''; thumbs = [];
    TPL.forEach(function (T) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'tpl'; b.setAttribute('aria-label', 'Template: ' + T.name);
      var cv = document.createElement('canvas'); b.appendChild(cv); var s = document.createElement('span'); s.textContent = T.name; b.appendChild(s);
      b.setAttribute('aria-pressed', T.id === S.tpl);
      b.onclick = function () { S.tpl = T.id; persist(); box.querySelectorAll('.tpl').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); renderMain(); };
      box.appendChild(b); thumbs.push({ T: T, cv: cv });
    });
  }
  function buildEdit() {
    var it = cur(), V = curView(), box = $('#ef'); if (!it || !V) { box.innerHTML = ''; return; }
    var k = it.id + ':' + L(), f = [];
    function fld(name, label, val, area) { f.push('<label>' + esc(label) + (area ? '<textarea data-k="' + name + '">' + esc(val) + '</textarea>' : '<input type="text" data-k="' + name + '" value="' + esc(val) + '">') + '</label>'); }
    if (V.kind === 'quote') fld('quote', TT('Story / passage', 'Kuwento / talata'), V.quote, 1);
    else if (V.kind !== 'emoji' && V.kind !== 'tiles') fld('prompt', V.kind === 'verse' ? TT('Verse (use ___ for the blank)', 'Talata (gamitin ang ___ para sa blangko)') : TT('Question', 'Tanong'), V.prompt, 1);
    if (V.items) V.items.forEach(function (t, i) { fld('items.' + i, (V.kind === 'board' ? TT('Answer #', 'Sagot #') + (i + 1) + (i === V.hide ? TT(' (hidden)', ' (nakatago)') : '') : V.kind === 'choices' ? TT('Choice ', 'Pagpipilian ') + LET[i] : 'Clue ' + (i + 1)), t); });
    if (V.kind === 'emoji') fld('big', 'Emojis', V.big);
    if (V.kind === 'tiles') fld('big', TT('Scrambled letters', 'Ginulong letra'), V.big);
    if (V.kind !== 'choices' && V.kind !== 'tf' && V.kind !== 'board') fld('answer', TT('Answer', 'Sagot'), V.answer);
    fld('note', TT('Note on the answer post (optional)', 'Note sa answer post (optional)'), V.note || '');
    fld('ref', TT('Bible reference', 'Bible reference'), V.ref || '');
    f.push('<button type="button" class="rst">↺ ' + esc(TT('Back to the original text', 'Ibalik sa original')) + '</button>');
    box.innerHTML = f.join('');
    box.querySelectorAll('[data-k]').forEach(function (el) {
      el.oninput = function () {
        var e = EDIT[k] || (EDIT[k] = {}), name = el.dataset.k;
        if (name.indexOf('items.') === 0) { if (!e.items) e.items = V.items.slice(); e.items[+name.split('.')[1]] = el.value; }
        else { e[name] = el.value; if (name === 'big' && V.kind === 'tiles') e.word = (e.answer || V.answer).toUpperCase(); if (name === 'answer' && V.kind === 'tiles') e.word = el.value.toUpperCase(); }
        renderMain(); renderThumbs(); setCaption();
      };
    });
    box.querySelector('.rst').onclick = function () { delete EDIT[k]; refresh(); };
  }

  // actions
  function toast(m) { var t = $('#toast'); t.textContent = m; t.classList.add('on'); clearTimeout(toast.t); toast.t = setTimeout(function () { t.classList.remove('on'); }, 3800); }
  function fname(mode) { var it = cur(); return 'bible-pa-quiz-' + (it ? it.f : 'post') + (mode === 'q' ? '-1-tanong' : '-2-sagot') + '.png'; }
  // the photos to export, drawn off-screen. which: 'q' (question only), 'a' (answer only), 'both' (2-photo swipe post)
  function blobs(which) {
    var V = curView(), d = dims(), style = which === 'both' ? 'swipe' : 'later';
    return Promise.all((which === 'both' ? ['q', 'a'] : [which]).map(function (m) {
      var cv = document.createElement('canvas'); cv.width = d.W; cv.height = d.H;
      draw(cv.getContext('2d'), TBY[S.tpl] || TPL[0], V, m, d.W, d.H, S.group.trim(), style);
      return new Promise(function (res) { cv.toBlob(function (b) { res({ b: b, name: fname(m) }); }, 'image/png'); });
    }));
  }
  // answers still to post (after sharing a question only), kept on this device
  var PEND_KEY = 'dunongPaQuizPending', PEND = load(PEND_KEY, []);
  function savePend() { PEND = PEND.slice(0, 10); save(PEND_KEY, PEND); renderPend(); }
  function addPend() {
    var it = cur(); if (!it) return;
    PEND = PEND.filter(function (p) { return p.id !== it.id; });
    var V = curView();
    PEND.unshift({ id: it.id, ql: S.ql, tpl: S.tpl, size: S.size, group: S.group, edit: EDIT[it.id + ':' + L()] || null, q: (V.kind === 'emoji' ? V.big : V.kind === 'quote' ? V.quote : V.prompt) || '', t: Date.now() });
    savePend();
  }
  function dropPend(id) { PEND = PEND.filter(function (p) { return p.id !== id; }); savePend(); }
  function openPend(p) {
    if (!BYID[p.id]) { dropPend(p.id); return false; }
    S.ql = p.ql; S.tpl = p.tpl; S.size = p.size; S.group = p.group || ''; $('#group').value = S.group;
    if (p.edit) EDIT[p.id + ':' + (p.ql === 'en' ? 0 : 1)] = p.edit;
    S.mode = 'a'; buildAll(); document.querySelectorAll('.tpl').forEach(function (x, i) { x.setAttribute('aria-pressed', TPL[i].id === S.tpl); });
    setCur(BYID[p.id]); return true;
  }
  function ago(t) { var m = Math.round((Date.now() - t) / 60000); if (m < 60) return TT(m + ' min ago', m + ' min ang nakalipas'); var h = Math.round(m / 60); if (h < 48) return TT(h + ' h ago', h + ' oras ang nakalipas'); return new Date(t).toLocaleDateString(); }
  function renderPend() {
    var box = $('#pend'); if (!box) return;
    if (!PEND.length) { box.innerHTML = ''; box.hidden = true; return; }
    box.hidden = false;
    box.innerHTML = '<b>⏳ ' + esc(TT('Answers to post', 'Sagot na hindi pa nai-post')) + '</b>' + PEND.slice(0, 3).map(function (p, i) {
      var q = p.q.length > 70 ? p.q.slice(0, 68) + '…' : p.q;
      return '<div class="pr"><span>“' + esc(q) + '”<small>' + esc(TT('Question posted ', 'Nai-post ang Tanong ') + ago(p.t)) + '</small></span>' +
        '<button type="button" class="go" data-i="' + i + '">📤 ' + esc(TT('Share the Answer', 'I-share ang Sagot')) + '</button>' +
        (remindOn() ? '<button type="button" class="cal" data-i="' + i + '" aria-label="' + esc(TT('Remind me', 'Ipaalala')) + '">📅</button>' : '') +
        '<button type="button" class="see" data-i="' + i + '">' + esc(TT('Open', 'Buksan')) + '</button>' +
        '<button type="button" class="x" data-i="' + i + '" aria-label="' + esc(TT('Remove', 'Alisin')) + '">✕</button></div>';
    }).join('');
    box.querySelectorAll('.go').forEach(function (b) { b.onclick = function () { var p = PEND[+b.dataset.i]; if (openPend(p)) exportPost('a', 'share'); }; });
    box.querySelectorAll('.see').forEach(function (b) { b.onclick = function () { openPend(PEND[+b.dataset.i]); $('#main').scrollIntoView({ behavior: 'smooth', block: 'center' }); }; });
    box.querySelectorAll('.x').forEach(function (b) { b.onclick = function () { dropPend(PEND[+b.dataset.i].id); }; });
    box.querySelectorAll('.cal').forEach(function (b) { b.onclick = function () { showRemind(+b.dataset.i); }; });
    if (remindFor !== null && PEND[remindFor] && remindOn()) showRemind(remindFor);
  }

  /* ---------- optional calendar reminder for the answer ---------- */
  var NOREM_KEY = 'dunongPaQuizNoRemind', remindFor = null;
  function remindOn() { return !load(NOREM_KEY, false); }
  function setRemindOn(on) { save(NOREM_KEY, !on); var cb = $('#remOn'); if (cb) cb.checked = on; remindFor = null; renderPend(); }
  function remindTimes() {
    var now = new Date(), out = [], t;
    t = new Date(now); t.setHours(19, 0, 0, 0);
    if (t - now > 45 * 60000) out.push([t, TT('Tonight, 7 PM', 'Mamayang 7 PM')]);
    out.push([new Date(now.getTime() + 3 * 3600000), TT('In 3 hours', 'Sa loob ng 3 oras')]);
    t = new Date(now); t.setDate(t.getDate() + 1); t.setHours(7, 0, 0, 0); out.push([t, TT('Tomorrow, 7 AM', 'Bukas, 7 AM')]);
    return out;
  }
  function showRemind(i) {
    remindFor = i;
    var box = $('#pend'), rows = box.querySelectorAll('.pr'), row = rows[i]; if (!row) return;
    var old = box.querySelector('.rem'); if (old) old.remove();
    var d = document.createElement('div'); d.className = 'rem';
    d.innerHTML = '<b>📅 ' + esc(TT('Remind me to share the answer?', 'Ipaalala ang Sagot?')) + '</b><div class="rt">' +
      remindTimes().map(function (x, k) { return '<button type="button" data-k="' + k + '">' + esc(x[1]) + '</button>'; }).join('') + '</div>' +
      '<div class="rf"><button type="button" class="no">' + esc(TT('Not now', 'Huwag muna')) + '</button>' +
      '<label><input type="checkbox" class="never"> ' + esc(TT("Don't show this again", 'Huwag nang ipakita')) + '</label></div>';
    row.after(d);
    var times = remindTimes();
    d.querySelectorAll('[data-k]').forEach(function (b) { b.onclick = function () { addToCalendar(PEND[i], times[+b.dataset.k][0]); remindFor = null; d.remove(); }; });
    d.querySelector('.no').onclick = function () { remindFor = null; d.remove(); };
    d.querySelector('.never').onchange = function (e) { if (e.target.checked) { setRemindOn(false); toast(TT('OK. Turn it back on under "Where will you post?"', 'Sige. Puwedeng ibalik sa ilalim ng "Saan ipo-post?"')); } };
  }
  function icsDate(d) { return d.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''); }
  function addToCalendar(p, when) {
    if (!p) return;
    var end = new Date(when.getTime() + 15 * 60000), url = 'https://laro.dunong.org/pa-quiz/play/#sagot=' + p.id;
    var title = '📖 Bible Pa-Quiz: I-share ang Sagot', q = p.q.length > 90 ? p.q.slice(0, 88) + '…' : p.q;
    var details = 'Oras na para i-share ang sagot sa Tanong ng Araw:\n“' + q + '”\n\nBuksan: ' + url;
    var ios = /iPad|iPhone|iPod|Macintosh/.test(navigator.userAgent) && (navigator.maxTouchPoints > 1 || /iPad|iPhone|iPod/.test(navigator.userAgent));
    var android = /Android/i.test(navigator.userAgent);
    if (android || (!ios && !/Mac|Windows/i.test(navigator.platform || ''))) {
      window.open('https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(title) + '&dates=' + icsDate(when) + '/' + icsDate(end) + '&details=' + encodeURIComponent(details), '_blank', 'noopener');
    } else {
      var esc2 = function (t) { return t.replace(/\\/g, '\\\\').replace(/\n/g, '\\n').replace(/([,;])/g, '\\$1'); };
      var ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Dunong Laro//Bible Pa-Quiz//EN', 'BEGIN:VEVENT', 'UID:' + p.id + '-' + Date.now() + '@laro.dunong.org',
        'DTSTAMP:' + icsDate(new Date()), 'DTSTART:' + icsDate(when), 'DTEND:' + icsDate(end), 'SUMMARY:' + esc2(title), 'DESCRIPTION:' + esc2(details), 'URL:' + url,
        'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + esc2(title), 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n');
      var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar' })); a.download = 'paalala-sagot.ics';
      document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 2000);
    }
    toast(TT('Save the event in your calendar to get the reminder.', 'I-save ang event sa calendar mo para sa paalala.'));
  }
  function download(list) {
    list.forEach(function (x, i) {
      setTimeout(function () { var a = document.createElement('a'); a.href = URL.createObjectURL(x.b); a.download = x.name; document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 2000); }, i * 600);
    });
  }
  function copyText(t) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(t).then(function () { return true; }, function () { return legacy(); });
    return Promise.resolve(legacy());
    function legacy() { var ta = $('#capTxt'); ta.focus(); ta.select(); try { return document.execCommand('copy'); } catch (e) { return false; } }
  }
  function markUsed() { var it = cur(); if (!it) return; USED[it.id] = Date.now(); save(USED_KEY, USED); info(); }
  function afterExport(which) {
    var it = cur(); if (!it) return;
    markUsed();
    if (which === 'q') { addPend(); if (remindOn()) { remindFor = 0; renderPend(); } } else dropPend(it.id);
  }
  function exportPost(which, action) {
    var ta = $('#capTxt'), cap = ta.dataset.k === which ? ta.value : capFor(which);
    var n = which === 'both' ? 2 : 1;
    blobs(which).then(function (l) {
      afterExport(which);
      if (action === 'download') {
        download(l);
        copyText(cap).then(function () { toast(n === 2 ? TT('2 photos downloaded, caption copied.', 'Na-download ang 2 photo, na-copy ang caption.') : TT('Photo downloaded, caption copied.', 'Na-download ang photo, na-copy ang caption.')); });
        return;
      }
      var files = null; try { files = l.map(function (x) { return new File([x.b], x.name, { type: 'image/png' }); }); } catch (e) {}
      copyText(cap).then(function () {
        if (files && navigator.canShare && navigator.canShare({ files: files })) {
          navigator.share({ files: files, text: cap }).then(function () { toast(TT('Caption is copied too: paste it in your post.', 'Na-copy din ang caption: i-paste lang sa post mo.')); }, function (e) { if (e && e.name !== 'AbortError') { download(l); $('#dlg').showModal(); } });
        } else { download(l); if ($('#dlg').showModal) $('#dlg').showModal(); }
      });
    });
  }
  // chooser: Question only / Answer only / Both
  var pickAction = 'share';
  function openPick(action) {
    pickAction = action; var d = $('#pick');
    d.querySelectorAll('.ph').forEach(function (h) { h.hidden = h.dataset.a !== action; });
    var rec = S.post === 'ig' ? 'both' : (S.mode === 'a' ? 'a' : 'q');
    d.querySelectorAll('[data-w]').forEach(function (b) { b.classList.toggle('rec', b.dataset.w === rec); });
    if (d.showModal) d.showModal();
    var r = d.querySelector('[data-w="' + rec + '"]'); if (r) r.focus();
  }
  $('#pick').querySelectorAll('[data-w]').forEach(function (b) { b.onclick = function () { $('#pick').close(); exportPost(b.dataset.w, pickAction); }; });
  $('#pickX').onclick = function () { $('#pick').close(); };
  $('#dl').onclick = function () { openPick('download'); };
  $('#copy').onclick = function () { copyText($('#capTxt').value).then(function (ok) { toast(ok ? TT('Caption copied!', 'Na-copy ang caption!') : TT('Select the caption and copy it.', 'Piliin ang caption at i-copy.')); }); };
  $('#share').onclick = function () { openPick('share'); };
  $('#dlgX').onclick = function () { $('#dlg').close(); };
  $('#roll').onclick = function () { var it = roll(); if (it) setCur(it); else toast(TT('No questions match. Try "All".', 'Walang tugmang tanong. Subukan ang "Lahat".')); };
  $('#back').onclick = function () { var id = HIST.pop(); if (id && BYID[id]) setCur(BYID[id], true); };
  $('#resetUsed').onclick = function () { if (confirm(TT('Clear the list of posted questions on this device?', 'Burahin ang listahan ng nai-post na tanong sa device na ito?'))) { USED = {}; save(USED_KEY, USED); info(); } };
  document.querySelectorAll('.tabs button').forEach(function (b) { b.onclick = function () { S.mode = b.dataset.m; persist(); document.querySelectorAll('.tabs button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); refresh(); }; });
  var gi = $('#group'); gi.value = S.group; gi.oninput = function () { S.group = gi.value; persist(); renderMain(); renderThumbs(); };

  function buildAll() {
    buildFmts(); buildCats();
    seg('#lv', 'lv', LEVELS, function () { buildFmts(); afterFilter(); });
    seg('#ql', 'ql', null, function () { buildFmts(); afterFilter(); });
    seg('#size', 'size', null, function () { renderMain(); renderThumbs(); });
    seg('#post', 'post', null, function () { renderMain(); renderThumbs(); setCaption(); info(); });
    document.querySelectorAll('.tabs button').forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.m === S.mode); });
  }
  // site language switch (shared with the other Dunong Laro pages)
  function setLang(l) { document.documentElement.setAttribute('data-lang', l); try { localStorage.setItem('dunongLaroLang', l); } catch (e) {} document.querySelectorAll('.lang button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.lang === l); }); buildAll(); if (cur()) { info(); buildEdit(); } renderPend(); }
  document.querySelectorAll('.lang button').forEach(function (b) { b.onclick = function () { setLang(b.dataset.lang); }; });

  // fonts first, so the posts never draw with a fallback font
  var FONTS = [['Unbounded', 800], ['Unbounded', 600], ['Bricolage Grotesque', 800], ['Bricolage Grotesque', 500], ['Space Grotesk', 700], ['Space Grotesk', 500], ['Sora', 800], ['Sora', 600], ['Sora', 400], ['Plus Jakarta Sans', 800], ['Plus Jakarta Sans', 500], ['Archivo Black', 400], ['Instrument Serif', 400]];
  var ready = document.fonts && document.fonts.load ? Promise.all(FONTS.map(function (f) { return document.fonts.load(f[1] + ' 40px "' + f[0] + '"'); }).concat([document.fonts.load('italic 400 40px "Instrument Serif"')])).catch(function () {}) : Promise.resolve();
  setLang(ui()); buildTpls(); renderPend();
  ready.then(function () {
    var m = /#sagot=([\w-]+)/.exec(location.hash), id = m && m[1];
    if (id && BYID[id]) {
      var p = PEND.filter(function (x) { return x.id === id; })[0];
      if (p) openPend(p); else { S.mode = 'a'; buildAll(); setCur(BYID[id], true); }
      try { history.replaceState(null, '', location.pathname); } catch (e) {}
      toast(TT('Here is the answer. Tap Share, then Answer only.', 'Narito ang sagot. Pindutin ang I-share, tapos Sagot lang.'));
      return;
    }
    // a link from a guide page (e.g. the quiz bee questions) opens that question, ready to share
    var mq = /#tanong=([\w-]+)/.exec(location.hash), qid = mq && mq[1];
    if (qid && BYID[qid]) {
      S.mode = 'q'; buildAll(); setCur(BYID[qid], true);
      try { history.replaceState(null, '', location.pathname); } catch (e) {}
      var pv = document.getElementById('main'); if (pv && pv.scrollIntoView) setTimeout(function () { pv.scrollIntoView({ block: 'center' }); }, 60);
      toast(TT('Your question is ready. Pick a template, then tap Share.', 'Ready na ang tanong mo. Pumili ng template, tapos pindutin ang I-share.'));
      return;
    }
    if (!cur() || !matches(cur())) setCur(roll(), true); else refresh();
  });
  var rc = $('#remOn'); if (rc) { rc.checked = remindOn(); rc.onchange = function () { setRemindOn(rc.checked); }; }

  // for checks and title art: window.PaQuiz.draw(canvas, templateId, itemId, mode, size, lang)
  window.PaQuiz = {
    items: ITEMS, templates: TPL, ready: ready,
    draw: function (cv, tplId, id, mode, size, ql) { var old = S.ql; S.ql = ql || S.ql; var it = BYID[id] || ITEMS[0], W = 1080, H = size === 'square' ? 1080 : 1350; cv.width = W; cv.height = H; draw(cv.getContext('2d'), TBY[tplId] || TPL[0], view(it, S.ql === 'en' ? 0 : 1), mode || 'q', W, H, ''); S.ql = old; }
  };
})();
