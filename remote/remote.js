/* Dunong Laro · Phone remote for the Bible Games' Group Mode.
   The laptop shows the game on the TV or projector and a QR code. The host scans it with a phone,
   and the phone becomes the host screen: answers and host buttons show only there.
   It rides on each game's "Two screens" messages (state / hello / ping). Two free links, no account:
   a direct WebRTC link made with PeerJS (public server 0.peerjs.com), and a relay through free public
   MQTT servers over secure WebSockets, for networks where a direct link can't be made (mobile data,
   school or church Wi-Fi). Both start at once; the first to answer is used, and a direct link that
   opens later takes over. Both devices need internet. */
(function () {
'use strict';
var GAMES = { bakbakan: 'B', quizbee: 'Q', climb: 'C', henyo: 'H', sinoako: 'S' };
var PRE = GAMES[(location.pathname.match(/\/(bakbakan|quizbee|climb|henyo|sinoako)\//) || [])[1]] || 'X';
var ABC = 'ACDEFHJKMNPRTUVWXY34679';
var BASE = ((document.currentScript && document.currentScript.src) || '').replace(/remote\.js(\?.*)?$/, '') || '/remote/';
var PEERJS = BASE + 'peerjs.min.js', QRJS = BASE + 'qrcode.min.js';
var DEBUG = /[?&]drdebug=1/.test(location.search);
var BROKERS = [
  { url: 'wss://broker.emqx.io:8084/mqtt' },
  { url: 'wss://broker.hivemq.com:8884/mqtt' },
  { url: 'wss://public.cloud.shiftr.io', user: 'public', pass: 'public' }
];
var qs = new URLSearchParams(location.search);
var CODE = (qs.get('remote') || '').toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 8);
var PHONE = !!CODE && qs.get('view') !== 'audience';
var R = document.documentElement;
var realNow = Date.now.bind(Date);
var SS = (function () { try { return window.sessionStorage; } catch (e) { return null; } })();
function ssGet(k) { try { return SS ? SS.getItem(k) : null; } catch (e) { return null; } }
function ssSet(k, v) { try { if (SS) { if (v == null) SS.removeItem(k); else SS.setItem(k, v); } } catch (e) {} }
function L(en, tl) { return R.getAttribute('data-lang') === 'en' ? en : tl; }
function pid(c) { return 'dunong-laro-' + c; }
function rnd(n, abc) { var a = new Uint32Array(n), s = ''; (window.crypto || window.msCrypto).getRandomValues(a); for (var i = 0; i < n; i++) s += abc[a[i] % abc.length]; return s; }
function parse(d) { if (typeof d !== 'string') return d && typeof d === 'object' ? d : null; try { return JSON.parse(d); } catch (e) { return null; } }
function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
function ready(fn) { if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn); else fn(); }
function loadScript(src, have) { return new Promise(function (ok, no) { if (have()) return ok(); var s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); }); }
function libs(qr) { return Promise.all([loadScript(PEERJS, function () { return !!window.Peer; }), qr ? loadScript(QRJS, function () { return !!window.qrcode; }) : null]); }

/* ---------- a tiny MQTT 3.1.1 client over WebSocket (QoS 0 only) ---------- */
var ENC = window.TextEncoder ? new TextEncoder() : null, DEC = window.TextDecoder ? new TextDecoder() : null;
function mqtt(b, sub, cb) {
  var ws, up = false, dead = false, buf = new Uint8Array(0), kT = 0;
  function vlen(n) { var o = []; do { var x = n % 128; n = Math.floor(n / 128); if (n > 0) x |= 128; o.push(x); } while (n > 0); return o; }
  function ustr(t) { var a = ENC.encode(t); return [a.length >> 8, a.length & 255].concat(Array.prototype.slice.call(a)); }
  function pkt(h, body) { var l = vlen(body.length), a = new Uint8Array(1 + l.length + body.length); a[0] = h; a.set(l, 1); a.set(body, 1 + l.length); return a; }
  function out(a) { try { if (ws && ws.readyState === 1) ws.send(a); } catch (e) {} }
  function die() { if (dead) return; dead = true; clearInterval(kT); try { ws.close(); } catch (e) {} cb.close(up); }
  try { ws = new WebSocket(b.url, ['mqtt']); } catch (e) { setTimeout(function () { cb.close(false); }, 0); return null; }
  ws.binaryType = 'arraybuffer';
  var cT = setTimeout(function () { if (!up) die(); }, 9000);
  ws.onopen = function () {
    var body = ustr('MQTT').concat([4, 0x02 | (b.user ? 0xC0 : 0), 0, 60]).concat(ustr('dlr' + rnd(14, 'abcdefghijkmnpqrstuvwxyz23456789')));
    if (b.user) body = body.concat(ustr(b.user)).concat(ustr(b.pass || ''));
    out(pkt(0x10, body));
  };
  ws.onmessage = function (ev) {
    var d = new Uint8Array(ev.data), nb = new Uint8Array(buf.length + d.length); nb.set(buf); nb.set(d, buf.length); buf = nb;
    for (;;) {
      if (buf.length < 2) break;
      var rl = 0, m = 1, i = 1, x;
      do { if (i >= buf.length) return; x = buf[i++]; rl += (x & 127) * m; m *= 128; } while (x & 128);
      if (buf.length < i + rl) break;
      var h = buf[0], body = buf.subarray(i, i + rl); buf = buf.slice(i + rl);
      var type = h >> 4;
      if (type === 2) {
        if (body[1] !== 0) { die(); return; }
        up = true; clearTimeout(cT);
        out(pkt(0x82, [0, 1].concat(ustr(sub)).concat([0])));
        kT = setInterval(function () { out(new Uint8Array([0xC0, 0])); }, 25000);
        cb.open();
      } else if (type === 3) {
        var tl = (body[0] << 8) | body[1], p = 2 + tl; if ((h >> 1) & 3) p += 2;
        try { cb.msg(DEC.decode(body.subarray(2, 2 + tl)), DEC.decode(body.subarray(p))); } catch (e) {}
      }
    }
  };
  ws.onclose = die; ws.onerror = die;
  return {
    pub: function (topic, text) { if (up) out(pkt(0x30, ustr(topic).concat(Array.prototype.slice.call(ENC.encode(text))))); },
    end: function () { out(new Uint8Array([0xE0, 0])); dead = true; clearInterval(kT); clearTimeout(cT); try { ws.close(); } catch (e) {} }
  };
}
/* every broker at once; each message goes through all of them, and the receiver drops repeats */
function hub(sub, onmsg, onchange) {
  var h = { n: 0, live: [], stop: false, ok: [] };
  BROKERS.forEach(function (b, i) {
    var wait = 0;
    (function go() {
      setTimeout(function () {
        if (h.stop) return;
        var m = mqtt(b, sub, {
          open: function () { if (h.stop) { m && m.end(); return; } h.live[i] = m; h.ok[i] = 1; h.n++; wait = 0; onchange(); },
          msg: onmsg,
          close: function (was) { if (was && h.live[i]) { h.live[i] = null; h.n--; onchange(); } h.ok[i] = 0; if (!h.stop) { wait = was ? 1000 : Math.min(30000, (wait || 1500) * 2); go(); } }
        });
      }, wait);
    })();
  });
  h.pub = function (topic, text) { h.live.forEach(function (m) { if (m) m.pub(topic, text); }); };
  h.end = function () { h.stop = true; h.live.forEach(function (m) { if (m) m.end(); }); h.live = []; h.n = 0; };
  return h;
}
function relayOK() { return !!(window.WebSocket && ENC && DEC); }
function topic(c) { return 'dunong-laro/r1/' + c; }
/* a link that looks like a PeerJS DataConnection: open, send, close, on('open'|'data'|'close') */
function mkLink(kind) {
  var L = { kind: kind, open: false, closed: false, _h: {} };
  L.on = function (ev, fn) { (L._h[ev] = L._h[ev] || []).push(fn); };
  L._emit = function (ev, a) { (L._h[ev] || []).slice().forEach(function (fn) { try { fn(a); } catch (e) {} }); };
  L.close = function () { if (L.closed) return; L.closed = true; L.open = false; L._emit('close'); if (L._end) L._end(); };
  return L;
}

var W = null, H = null;            // the game's channel wrapper, the game's hooks
var role = PHONE ? 'phone' : null;  // 'laptop' (showing QR), 'tv' (laptop linked), 'phone'
var peer = null, conn = null, linked = false, code = '', tok = '', lastIn = 0, ended = false;
var pingT = 0, dogT = 0, dialT = 0, tries = 0, lostAt = 0;
var rhub = null, rlinks = {}, attempt = 0, rl = null, p2pGone = false, slowT = 0;

function send(o) { if (conn && conn.open) { try { conn.send(JSON.stringify(o)); return true; } catch (e) {} } return false; }

/* ---------- the game's channel: same as BroadcastChannel, plus the phone link ---------- */
function chan(name) {
  var bc = !PHONE && 'BroadcastChannel' in window ? new BroadcastChannel(name) : null; // the phone talks only to its laptop
  var w = { onmessage: null, postMessage: function (m) { if (bc) bc.postMessage(m); if (linked) send({ t: 'm', m: m }); } };
  if (bc) bc.onmessage = function (e) { if (w.onmessage) w.onmessage(e); };
  W = w; return w;
}
function deliver(m) { if (W && W.onmessage) W.onmessage({ data: m }); }
function inbound(o) {
  lastIn = realNow();
  if (o.t === 'm' && o.m) deliver(o.m);
  else if (o.t === 'tp') send({ t: 'tq', a: o.a, b: Date.now() });
  else if (o.t === 'tq') clock(o);
  else if (o.t === 'bye') { if (role === 'phone') phoneEnded(); else tvLost(true); }
}

/* ---------- the TV keeps its timers in step with the phone's clock ---------- */
var OFF = 0, bestRtt = 1e9, patched = false;
function clock(o) {
  var now = realNow(), rtt = now - o.a; if (!(rtt >= 0 && rtt < 4000)) return;
  if (rtt > bestRtt + 40) return; bestRtt = Math.min(bestRtt, rtt);
  var off = o.b + rtt / 2 - now; OFF = Math.abs(off) > 250 ? Math.round(off) : 0;
  if (!patched) { Date.now = function () { return realNow() + OFF; }; patched = true; }
}
function unclock() { if (patched) Date.now = realNow; patched = false; OFF = 0; bestRtt = 1e9; }

/* ---------- styles ---------- */
var cssDone = false;
function css() {
  if (cssDone) return; cssDone = true;
  var s = el('style');
  s.textContent =
    '.dr-ov{position:fixed;inset:0;z-index:9990;background:rgba(5,12,30,.72);display:flex;align-items:center;justify-content:center;padding:14px;font-family:inherit}' +
    '.dr-box{background:#fff;color:#14203a;border-radius:18px;padding:20px 20px 16px;max-width:430px;width:100%;max-height:94vh;overflow:auto;box-shadow:0 20px 60px rgba(0,0,0,.4);text-align:center;line-height:1.4}' +
    '.dr-box h2{margin:0 0 6px;font-size:22px}.dr-box p{margin:8px 0;font-size:15px}.dr-box small{display:block;color:#4a5670;font-size:13px;margin-top:8px}' +
    '.dr-qr{width:min(250px,70vw);margin:10px auto 4px;aspect-ratio:1;background:#fff;display:flex;align-items:center;justify-content:center}.dr-qr svg{width:100%;height:100%}' +
    '.dr-code{font:700 26px/1.2 ui-monospace,Menlo,Consolas,monospace;letter-spacing:.12em;color:#0b1f4d}' +
    '.dr-st{font-weight:700;margin-top:10px!important}.dr-st.ok{color:#1d7a3a}.dr-st.bad{color:#b3261e}' +
    '.dr-btns{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:14px}' +
    '.dr-btn{font:inherit;font-weight:700;font-size:15px;border:0;border-radius:999px;padding:10px 18px;min-height:44px;cursor:pointer;background:#e7ebf3;color:#14203a}.dr-btn.go{background:#0b1f4d;color:#fff}' +
    '.dr-spin{width:34px;height:34px;border:4px solid #d6dcea;border-top-color:#0b1f4d;border-radius:50%;margin:12px auto;animation:drs 1s linear infinite}@keyframes drs{to{transform:rotate(360deg)}}' +
    '.dr-chip{position:fixed;left:10px;bottom:10px;z-index:9980;display:flex;align-items:center;gap:8px;background:rgba(0,0,0,.55);color:#fff;border-radius:999px;padding:5px 6px 5px 12px;font:600 13px/1.2 system-ui,sans-serif;transition:opacity .6s;opacity:1}' +
    '.dr-chip.dim{opacity:.18}.dr-chip button{font:inherit;font-size:12px;border:0;border-radius:999px;padding:6px 10px;background:rgba(255,255,255,.18);color:#fff;cursor:pointer}' +
    '.dr-pill{position:fixed;top:6px;right:6px;z-index:9980;display:flex;align-items:center;gap:4px;background:rgba(0,0,0,.6);color:#fff;border-radius:999px;padding:3px 4px 3px 10px;font:600 12px/1.2 system-ui,sans-serif}' +
    '.dr-pill i{width:8px;height:8px;border-radius:50%;background:#3ccf6a;display:inline-block;margin-right:4px}.dr-pill.lost i{background:#f2a33a}.dr-pill b{font-weight:600}.dr-pill.mini b{display:none}.dr-pill span{cursor:pointer}.dr-phone #hostTag{display:none!important}' +
    '.dr-pill button{font:inherit;border:0;background:transparent;color:#fff;font-size:15px;line-height:1;padding:4px 7px;cursor:pointer;opacity:.85}' +
    '.dr-phone #cTwo,.dr-phone #cPhone,.dr-phone #fmTwo{display:none!important}' +
    '.dr-toast{position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:9995;background:#14203a;color:#fff;padding:10px 16px;border-radius:12px;font:600 14px/1.35 system-ui,sans-serif;max-width:90vw;text-align:center}';
  document.head.appendChild(s);
}
var ov = null;
function overlay(html) { css(); if (!ov) { ov = el('div', 'dr-ov'); ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true'); document.body.appendChild(ov); } ov.innerHTML = '<div class="dr-box">' + html + '</div>'; return ov; }
function closeOverlay() { if (ov) { ov.remove(); ov = null; } }
function q(id) { return document.getElementById(id); }
var toastT;
function toast(msg) { css(); var t = q('drToast'); if (!t) { t = el('div', 'dr-toast'); t.id = 'drToast'; t.setAttribute('role', 'status'); document.body.appendChild(t); } t.textContent = msg; t.style.display = ''; clearTimeout(toastT); toastT = setTimeout(function () { t.style.display = 'none'; }, 4500); }

/* ---------- laptop: show the QR code, wait for the phone ---------- */
function qrSvg(text) {
  var g = window.qrcode(0, 'M'); g.addData(text); g.make(); var n = g.getModuleCount(), d = '';
  for (var y = 0; y < n; y++) for (var x = 0; x < n; x++) if (g.isDark(y, x)) d += 'M' + x + ' ' + y + 'h1v1h-1z';
  return '<svg viewBox="-3 -3 ' + (n + 6) + ' ' + (n + 6) + '" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="QR code"><rect x="-3" y="-3" width="' + (n + 6) + '" height="' + (n + 6) + '" fill="#fff"/><path d="' + d + '" fill="#000"/></svg>';
}
function phoneUrl() { return location.origin + location.pathname + '?remote=' + code; }
function laptopBox(state, err) {
  var h = '<h2>📱 Phone remote</h2>';
  if (state === 'qr') {
    h += '<p>' + L('Scan this with your phone\'s camera. The answers and the host buttons will show on your phone. This laptop will show only what the players should see.',
      'I-scan ito gamit ang camera ng phone mo. Sa phone lalabas ang sagot at ang host buttons. Dito sa laptop, ang makikita lang ay ang para sa players.') + '</p>' +
      '<div class="dr-qr">' + qrSvg(phoneUrl()) + '</div>' +
      '<p>' + L('No QR scanner? On your phone, open <b>laro.dunong.org/r</b> and type this code:', 'Walang QR scanner? Sa phone, buksan ang <b>laro.dunong.org/r</b> at i-type ang code na ito:') + '</p>' +
      '<div class="dr-code">' + code + '</div>' +
      '<p class="dr-st" id="drSt">⏳ ' + L('Waiting for your phone…', 'Hinihintay ang phone mo…') + '</p>' +
      dbg() + '<small>' + L('Tip: scan before you show this screen on the TV, so only your phone links. Only one phone can link. The phone and the laptop both need internet (Wi-Fi or mobile data).',
        'Tip: I-scan muna bago i-project sa TV, para phone mo lang ang maka-link. Isang phone lang ang puwedeng maka-link. Kailangan ng internet ang phone at laptop (Wi-Fi o mobile data).') + ' <a href="/guides/paano-gamitin-ang-phone-remote-sa-bible-games/" target="_blank" rel="noopener">' + L('Read the guide', 'Basahin ang gabay') + '</a></small>';
  } else if (state === 'wait') {
    h += '<div class="dr-spin"></div><p>' + L('Making your code…', 'Ginagawa ang code mo…') + '</p>';
  } else {
    h += '<p class="dr-st bad">' + err + '</p>';
  }
  h += '<div class="dr-btns">' + (state === 'err' ? '<button class="dr-btn go" id="drAgain">' + L('Try again', 'Subukan ulit') + '</button>' : '') + '<button class="dr-btn" id="drClose">' + L('Close', 'Isara') + '</button></div>';
  overlay(h);
  q('drClose').onclick = function () { closeOverlay(); if (!linked) stopLaptop(); };
  if (q('drAgain')) q('drAgain').onclick = startLaptop;
}
function startLaptop() {
  if (role === 'tv') return;
  stopLaptop(); role = 'laptop'; ended = false; tok = ''; code = ''; shown = false;
  laptopBox('wait');
  var c = PRE + rnd(5, ABC);
  libs(true).then(function () {
    if (role !== 'laptop') return;
    code = c; openRelay(c); openLaptopPeer(c, 0);
    clearTimeout(dogT);
    dogT = setTimeout(function () { if (role === 'laptop' && !shown) laptopBox('err', L('Could not reach the phone remote service. Check the internet, then try again.', 'Hindi maabot ang serbisyo ng phone remote. Tingnan ang internet, tapos subukan ulit.')); }, 15000);
  }).catch(function () { laptopBox('err', L('The phone remote could not load. Check the internet, then try again.', 'Hindi ma-load ang phone remote. Tingnan ang internet, tapos subukan ulit.')); });
}
var shown = false;
function showQR() { if (role === 'laptop' && !shown) { shown = true; clearTimeout(dogT); laptopBox('qr'); } else if (role === 'laptop' && DEBUG) laptopBox('qr'); }
function dbg() { return DEBUG ? '<small>relay ' + (rhub ? rhub.ok.join('') + ' (' + rhub.n + ')' : '-') + ' · direct ' + (peer && peer.open ? 'on' : 'off') + '</small>' : ''; }
/* the laptop listens on the relay for any phone; each phone gets its own link */
function openRelay(c) {
  if (rhub) rhub.end(); rlinks = {};
  if (!relayOK()) return;
  var base = topic(c), seq = 0, last = {}, me = rhub = hub(base + '/l', function (t, text) {
    if (me !== rhub) return;
    var e = parse(text); if (!e || !e.f || typeof e.d !== 'string' || !(e.n > (last[e.f] || 0))) return;
    last[e.f] = e.n;
    var lk = rlinks[e.f];
    if (!lk) {
      lk = rlinks[e.f] = mkLink('relay'); lk.open = true;
      (function (f, lk) { lk.send = function (d) { if (!lk.closed && me === rhub) me.pub(base + '/p', JSON.stringify({ f: 'L', to: f, n: ++seq, d: d })); }; })(e.f, lk);
      onConn(lk);
    }
    if (!lk.closed) lk._emit('data', e.d);
  }, function () { if (me !== rhub) return; if (me.n > 0) showQR(); else if (DEBUG && role === 'laptop') laptopBox('qr'); });
}
function openLaptopPeer(c, n) {
  code = c;
  var p = new window.Peer(pid(c), { debug: 0 }); peer = p;
  p.on('open', function () { if (p !== peer) return; if (role === 'laptop') showQR(); else chip(); });
  p.on('connection', onConn);
  p.on('error', function (e) {
    if (p !== peer) return;
    if (e.type === 'unavailable-id') { p.destroy(); if (n < 12) setTimeout(function () { if (p === peer && (role === 'tv' || role === 'laptop')) openLaptopPeer(c, n + 1); }, 4000); return; }
    /* other errors: the relay may still work, so keep waiting; the 15-second check shows an error if nothing works */
  });
  p.on('disconnected', function () { if (p === peer && !p.destroyed) setTimeout(function () { if (p === peer && p.disconnected && !p.destroyed) try { p.reconnect(); } catch (e) {} }, 2000); });
}
function onConn(c) {
  if (!c.kind) c.kind = 'p2p';
  c.on('data', function (d) {
    var o = parse(d); if (!o) return;
    if (o.t === 'hi') {
      if (tok && o.tok !== tok) { try { c.send(JSON.stringify({ t: 'busy' })); } catch (e) {} setTimeout(function () { try { c.close(); } catch (e) {} }, 1000); return; }
      if (linked && conn && conn !== c && conn.open && conn.kind === 'p2p' && c.kind === 'relay') return; // keep the direct link while it works
      if (conn && conn !== c) try { conn.close(); } catch (e) {}
      conn = c; tok = String(o.tok || ''); linked = true; lastIn = realNow(); lostAt = 0;
      if (role === 'tv') ssSet(tvKey(), JSON.stringify({ code: code, tok: tok, at: realNow() }));
      send({ t: 'welcome', state: H.get() });
      if (role !== 'tv') becomeTV();
      send({ t: 'm', m: { type: 'hello' } }); send({ t: 'tp', a: realNow() });
      chip(); return;
    }
    if (c === conn) inbound(o);
  });
  c.on('close', function () { if (c === conn) { linked = false; conn = null; chip(); } });
  c.on('error', function () { if (c === conn) { linked = false; chip(); } });
}
function tvKey() { return 'dr-tv:' + location.pathname; }
function becomeTV() {
  role = 'tv'; closeOverlay();
  ssSet(tvKey(), JSON.stringify({ code: code, tok: tok, at: realNow() }));
  H.tv(true); chip();
  clearInterval(pingT); var k = 0;
  pingT = setInterval(function () {
    if (!linked) return; send({ t: 'm', m: { type: 'ping' } }); if (++k % 4 === 0) send({ t: 'tp', a: realNow() });
    if (realNow() - lastIn > 9000) { linked = false; try { conn && conn.close(); } catch (e) {} conn = null; chip(); }
  }, 2000);
}
function stopLaptop() {
  clearInterval(pingT); unclock(); linked = false;
  var p = peer, c = conn, h = rhub; peer = null; conn = null; rhub = null; rlinks = {}; clearTimeout(dogT);
  setTimeout(function () { try { c && c.close(); } catch (e) {} try { p && p.destroy(); } catch (e) {} try { h && h.end(); } catch (e) {} }, 600);
  if (role !== 'phone') role = null;
  var ch = q('drChip'); if (ch) ch.remove();
}
function takeBack() {
  send({ t: 'bye' }); ssSet(tvKey(), null); stopLaptop(); H.tv(false);
  toast(L('The laptop has the controls again.', 'Balik sa laptop ang kontrol.'));
}
function tvLost(byPhone) {
  ssSet(tvKey(), null); stopLaptop(); H.tv(false);
  toast(byPhone ? L('The phone ended the phone remote. The laptop has the controls again.', 'Tinapos ng phone ang phone remote. Balik sa laptop ang kontrol.') : L('The laptop has the controls again.', 'Balik sa laptop ang kontrol.'));
}
var chipT;
function chip() {
  if (role !== 'tv') return; css();
  var c = q('drChip');
  if (!c) {
    c = el('div', 'dr-chip'); c.id = 'drChip'; document.body.appendChild(c);
    var wake = function () { c.classList.remove('dim'); clearTimeout(chipT); chipT = setTimeout(function () { if (linked) c.classList.add('dim'); }, 4000); };
    document.addEventListener('mousemove', wake); c.addEventListener('focusin', wake); c._wake = wake;
  }
  c.innerHTML = '<span>📱 ' + (linked ? L('Phone remote on', 'Naka-link ang phone') : L('Waiting for the phone… code ', 'Hinihintay ang phone… code ') + code) + '</span><button type="button" id="drBack">' + L('Back to laptop', 'Ibalik sa laptop') + '</button>';
  q('drBack').onclick = function () { if (confirm(L('Stop the phone remote and run the game from this laptop again?', 'Itigil ang phone remote at dito na ulit sa laptop patakbuhin ang laro?'))) takeBack(); };
  c._wake();
}
function resumeLaptop() {
  var s = parse(ssGet(tvKey())); if (!s || !s.code || !s.tok || realNow() - (s.at || 0) > 6 * 3600e3) { ssSet(tvKey(), null); return; }
  role = 'tv'; code = s.code; tok = s.tok; lastIn = realNow();
  H.tv(true); chip();
  openRelay(code); becomeTV();
  libs(false).then(function () { if (role === 'tv') openLaptopPeer(code, 0); }).catch(function () {});
}

/* ---------- phone: link to the laptop and host the game ---------- */
function phoneKey(k) { return 'dr-' + k + ':' + CODE; }
function cover(html, btns) {
  overlay('<h2>📱 Phone remote</h2>' + html + (btns || ''));
}
function phoneWait() {
  cover('<div class="dr-spin"></div><p id="drMsg">' + L('Linking to the laptop…', 'Kumokonekta sa laptop…') + '</p><small>' + L('Code', 'Code') + ' <b>' + CODE + '</b></small>',
    '<div class="dr-btns"><button class="dr-btn go" id="drRe" hidden>' + L('Try again', 'Subukan ulit') + '</button><button class="dr-btn" id="drQuit">' + L('Cancel', 'Kanselahin') + '</button></div>');
  q('drQuit').onclick = phoneLeave;
  q('drRe').onclick = function () { tries = 0; lostAt = 0; phoneWait(); redial(0); };
  clearTimeout(slowT);
  slowT = setTimeout(function () {
    var m = q('drMsg'), b = q('drRe'); if (!m || linked) return;
    m.innerHTML = L('Still linking… This can take a few seconds on mobile data. Keep the QR code open on the laptop.', 'Kumokonekta pa rin… Puwedeng umabot ng ilang segundo sa mobile data. Panatilihing bukas ang QR code sa laptop.');
    if (b) b.hidden = false;
  }, 7000);
}
function phoneErr(msg) {
  cover('<p class="dr-st bad">' + msg + '</p>', '<div class="dr-btns"><button class="dr-btn go" id="drAgain">' + L('Try again', 'Subukan ulit') + '</button><button class="dr-btn" id="drQuit">' + L('Leave', 'Umalis') + '</button></div>');
  q('drAgain').onclick = function () { tries = 0; lostAt = 0; phoneWait(); redial(0); }; q('drQuit').onclick = phoneLeave;
}
function phoneLeave() { ended = true; ssSet(phoneKey('have'), null); ssSet(phoneKey('tok'), null); try { peer && peer.destroy(); } catch (e) {} try { rl && rl.close(); } catch (e) {} location.replace(location.pathname + '#home'); }
function startPhone() {
  css(); document.body.classList.add('dr-phone');
  tok = ssGet(phoneKey('tok')) || rnd(16, 'abcdefghijkmnpqrstuvwxyz23456789'); ssSet(phoneKey('tok'), tok);
  phoneWait();
  dial(); // the relay starts right away
  libs(false).then(phonePeer).catch(function () {}); // the direct link joins when PeerJS is ready
  setInterval(function () {
    if (ended) return;
    if (linked) { send({ t: 'hb' }); if (realNow() - lastIn > 9000) { linked = false; try { conn && conn.close(); } catch (e) {} pill(); redial(500); } }
  }, 3000);
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible' && !ended) { wakeLock(); if (!linked) redial(0); } });
}
function phonePeer() {
  if (!window.Peer || ended) return;
  var p = new window.Peer({ debug: 0 }); peer = p;
  p.on('open', function () { if (p === peer && !ended && (!linked || (conn && conn.kind === 'relay'))) dialP2P(attempt); });
  p.on('error', function (e) { if (p !== peer || ended) return; if (e.type === 'peer-unavailable') p2pGone = true; });
  p.on('disconnected', function () { if (p === peer && !ended) setTimeout(function () { if (p === peer && p.disconnected && !p.destroyed && !ended) try { p.reconnect(); } catch (e) {} }, 1500); });
}
var redialT = 0;
function redial(ms) {
  clearTimeout(redialT);
  redialT = setTimeout(function () {
    if (ended || linked) return;
    if (window.Peer && (!peer || peer.destroyed)) phonePeer();
    else if (peer && peer.disconnected) { try { peer.reconnect(); } catch (e) { phonePeer(); } }
    dial();
  }, ms);
}
/* the phone's relay link: it hears only messages addressed to it */
function phoneRelay() {
  var lk = mkLink('relay'); if (!relayOK()) return lk;
  var base = topic(CODE), me = tok.slice(0, 6) + rnd(6, ABC), seq = 0, lastN = 0;
  var h = hub(base + '/p', function (t, text) {
    var e = parse(text); if (!e || e.to !== me || !(e.n > lastN) || typeof e.d !== 'string') return;
    lastN = e.n; if (!lk.closed) lk._emit('data', e.d);
  }, function () { var was = lk.open; lk.open = h.n > 0 && !lk.closed; if (lk.open && !was) lk._emit('open'); });
  lk.send = function (d) { if (!lk.closed) h.pub(base + '/l', JSON.stringify({ f: me, n: ++seq, d: d })); };
  lk._end = function () { h.end(); };
  return lk;
}
function dial() {
  if (ended) return;
  clearTimeout(dialT); var a = ++attempt;
  var old = rl; rl = null; if (old) try { old.close(); } catch (e) {}
  if (conn) { try { conn.close(); } catch (e) {} conn = null; }
  rl = phoneRelay(); wire(rl, a);
  dialP2P(a);
  dialT = setTimeout(function () { if (a === attempt && !linked) fail(p2pGone ? 'gone' : 'slow'); }, 15000);
}
function dialP2P(a) {
  if (ended || !peer || !peer.open || a !== attempt) return;
  var c; try { c = peer.connect(pid(CODE), { reliable: true }); } catch (e) { return; }
  if (!c) return; c.kind = 'p2p'; wire(c, a);
}
function wire(c, a) {
  var hiT = 0;
  function hi() { try { c.send(JSON.stringify({ t: 'hi', tok: tok, have: ssGet(phoneKey('have')) === '1' })); } catch (e) {} }
  c.on('open', function () {
    if (a !== attempt || ended) return; hi();
    if (c.kind === 'relay') { clearInterval(hiT); hiT = setInterval(function () { if (a !== attempt || c.closed || linked || ended) { clearInterval(hiT); return; } hi(); }, 2000); }
  });
  c.on('data', function (d) {
    if (a !== attempt || ended) return; var o = parse(d); if (!o) return;
    if (o.t === 'welcome') {
      if (linked && conn && conn !== c && !(conn.kind === 'relay' && c.kind === 'p2p')) return; // keep the link in use
      var old = conn; conn = c; clearTimeout(dialT); clearTimeout(slowT); linked = true; lastIn = realNow(); tries = 0; lostAt = 0; p2pGone = false;
      if (c.kind === 'p2p' && rl && rl !== c) { var r = rl; rl = null; setTimeout(function () { try { r.close(); } catch (e) {} }, 3000); } // the direct link took over
      else if (old && old !== c) try { old.close(); } catch (e) {}
      if (ssGet(phoneKey('have')) !== '1' && o.state) { H.set(o.state); ssSet(phoneKey('have'), '1'); }
      closeOverlay(); H.host(); pill(); wakeLock(); return;
    }
    if (o.t === 'busy') { ended = true; try { peer.destroy(); } catch (e) {} try { rl && rl.close(); } catch (e) {} cover('<p class="dr-st bad">' + L('Another phone is already linked to this laptop. To use this phone, press "Back to laptop" on the laptop, then make a new code.', 'May ibang phone nang naka-link sa laptop na ito. Para itong phone ang gamitin, pindutin ang "Ibalik sa laptop" sa laptop, tapos gumawa ng bagong code.') + '</p>', '<div class="dr-btns"><button class="dr-btn" id="drQuit">' + L('OK', 'OK') + '</button></div>'); q('drQuit').onclick = phoneLeave; return; }
    if (c === conn) inbound(o);
  });
  c.on('close', function () { clearInterval(hiT); if (c !== conn) return; conn = null; if (linked) { linked = false; pill(); } if (!ended) fail('drop'); });
  c.on('error', function () { if (c === conn && linked && !ended) { conn = null; linked = false; pill(); fail('drop'); } });
}
function fail(kind) {
  if (ended) return;
  var had = ssGet(phoneKey('have')) === '1';
  tries++; if (!lostAt) lostAt = realNow();
  if (!had && kind === 'gone') { phoneErr(L('This laptop code was not found. Make sure the QR code is still open on the laptop, then try again.', 'Hindi makita ang laptop na may ganitong code. Siguraduhing bukas pa ang QR code sa laptop, tapos subukan ulit.')); return; }
  if (!had && tries >= 2) { phoneErr(L('Could not link to the laptop. Check that both have internet, then try again.', 'Hindi maka-link sa laptop. Tingnan kung may internet ang dalawa, tapos subukan ulit.')); return; }
  if (had && realNow() - lostAt > 90000) { phoneErr(L('The laptop can no longer be reached. It may have been closed or lost its internet. Make a new QR code on the laptop and scan it again.', 'Hindi na maabot ang laptop. Baka nasara o nawalan ng internet. Gumawa ulit ng QR code sa laptop at i-scan ulit.')); return; }
  if (had) pill(); else phoneWait(); redial(Math.min(1000 * tries, 5000));
}
function phoneEnded() {
  ended = true; linked = false; ssSet(phoneKey('have'), null); ssSet(phoneKey('tok'), null);
  try { peer && peer.destroy(); } catch (e) {} try { rl && rl.close(); } catch (e) {}
  var p = q('drPill'); if (p) p.remove();
  cover('<p>' + L('The laptop took back the controls. The phone remote has ended.', 'Kinuha ulit ng laptop ang kontrol. Tapos na ang phone remote.') + '</p>', '<div class="dr-btns"><button class="dr-btn go" id="drQuit">OK</button></div>');
  q('drQuit').onclick = phoneLeave;
}
var pillT = 0;
function pill() {
  if (role !== 'phone' || ended) return; css();
  var p = q('drPill');
  if (!p) { p = el('div', 'dr-pill'); p.id = 'drPill'; document.body.appendChild(p); }
  p.classList.toggle('lost', !linked); p.classList.remove('mini'); clearTimeout(pillT);
  if (linked) pillT = setTimeout(function () { p.classList.add('mini'); }, 5000); // shrink to a dot so it does not cover the scores
  p.innerHTML = '<span><i></i><b>' + (linked ? L('Linked to TV · only you see the answers', 'Naka-link sa TV · ikaw lang ang may sagot') : L('Reconnecting…', 'Kumokonekta ulit…')) + '</b></span><button type="button" id="drEnd" aria-label="' + L('End phone remote', 'Tapusin ang phone remote') + '">✕</button>';
  p.firstChild.onclick = function () { pill(); };
  q('drEnd').onclick = function () {
    if (!confirm(L('End the phone remote? The laptop will get the controls back.', 'Tapusin ang phone remote? Babalik sa laptop ang kontrol.'))) return;
    send({ t: 'bye' }); setTimeout(phoneLeave, 500);
  };
}
var wl = null;
function wakeLock() { try { if (navigator.wakeLock && !wl) navigator.wakeLock.request('screen').then(function (l) { wl = l; l.addEventListener('release', function () { wl = null; }); }).catch(function () {}); } catch (e) {} }

/* ---------- hooks from each game ---------- */
function attach(h) {
  H = h;
  if (h.btn) h.btn.onclick = startLaptop;
  ready(function () { if (PHONE) startPhone(); else resumeLaptop(); });
}
window.DunongRemote = { phone: PHONE, chan: chan, attach: attach };
})();
