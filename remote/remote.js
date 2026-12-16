/* Dunong Laro · Phone remote for the Bible Games' Group Mode.
   The laptop shows the game on the TV or projector and a QR code. The host scans it with a phone,
   and the phone becomes the host screen: answers and host buttons show only there.
   It rides on each game's "Two screens" messages (state / hello / ping), sent over a WebRTC link
   made with PeerJS (free public server 0.peerjs.com, no account). Both devices need internet. */
(function () {
'use strict';
var GAMES = { bakbakan: 'B', quizbee: 'Q', climb: 'C', henyo: 'H', sinoako: 'S' };
var PRE = GAMES[(location.pathname.match(/\/(bakbakan|quizbee|climb|henyo|sinoako)\//) || [])[1]] || 'X';
var ABC = 'ACDEFHJKMNPRTUVWXY34679';
var PEERJS = '/marcabisado/dunong-laro/remote-test/remote/peerjs.min.js', QRJS = '/marcabisado/dunong-laro/remote-test/remote/qrcode.min.js';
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
function libs(qr) { try { if (parent !== window && parent.__fakePeer) window.Peer = parent.__fakePeer; } catch (e) {} return Promise.all([loadScript(PEERJS, function () { return !!window.Peer; }), qr ? loadScript(QRJS, function () { return !!window.qrcode; }) : null]); }

var W = null, H = null;            // the game's channel wrapper, the game's hooks
var role = PHONE ? 'phone' : null;  // 'laptop' (showing QR), 'tv' (laptop linked), 'phone'
var peer = null, conn = null, linked = false, code = '', tok = '', lastIn = 0, ended = false;
var pingT = 0, dogT = 0, dialT = 0, tries = 0, lostAt = 0;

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
      '<small>' + L('Tip: scan before you show this screen on the TV, so only your phone links. Only one phone can link. The phone and the laptop both need internet (Wi-Fi or mobile data).',
        'Tip: I-scan muna bago i-project sa TV, para phone mo lang ang maka-link. Isang phone lang ang puwedeng maka-link. Kailangan ng internet ang phone at laptop (Wi-Fi o mobile data).') + '</small>';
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
  stopLaptop(); role = 'laptop'; ended = false; tok = ''; code = '';
  laptopBox('wait');
  libs(true).then(function () { openLaptopPeer(PRE + rnd(5, ABC), 0); })
    .catch(function () { laptopBox('err', L('The phone remote could not load. Check the internet, then try again.', 'Hindi ma-load ang phone remote. Tingnan ang internet, tapos subukan ulit.')); });
}
function openLaptopPeer(c, n) {
  code = c;
  var p = new window.Peer(pid(c), { debug: 0 }); peer = p;
  p.on('open', function () { if (p !== peer) return; if (role === 'laptop') laptopBox('qr'); else chip(); });
  p.on('connection', onConn);
  p.on('error', function (e) {
    if (p !== peer) return;
    if (e.type === 'unavailable-id') { p.destroy(); if (role === 'tv' && n < 12) setTimeout(function () { openLaptopPeer(c, n + 1); }, 4000); else if (role === 'laptop') openLaptopPeer(PRE + rnd(5, ABC), n + 1); return; }
    if (e.type === 'peer-unavailable') return;
    if (role === 'laptop') laptopBox('err', L('Could not reach the phone remote service. Check the internet, then try again.', 'Hindi maabot ang serbisyo ng phone remote. Tingnan ang internet, tapos subukan ulit.'));
  });
  p.on('disconnected', function () { if (p === peer && !p.destroyed) setTimeout(function () { if (p === peer && p.disconnected && !p.destroyed) try { p.reconnect(); } catch (e) {} }, 2000); });
}
function onConn(c) {
  c.on('data', function (d) {
    var o = parse(d); if (!o) return;
    if (o.t === 'hi') {
      if (tok && o.tok !== tok) { try { c.send(JSON.stringify({ t: 'busy' })); } catch (e) {} setTimeout(function () { try { c.close(); } catch (e) {} }, 1000); return; }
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
  var p = peer, c = conn; peer = null; conn = null;
  setTimeout(function () { try { c && c.close(); } catch (e) {} try { p && p.destroy(); } catch (e) {} }, 600);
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
  libs(false).then(function () { openLaptopPeer(code, 0); becomeTV(); }).catch(function () { tvLost(false); });
}

/* ---------- phone: link to the laptop and host the game ---------- */
function phoneKey(k) { return 'dr-' + k + ':' + CODE; }
function cover(html, btns) {
  overlay('<h2>📱 Phone remote</h2>' + html + (btns || ''));
}
function phoneWait() { cover('<div class="dr-spin"></div><p>' + L('Linking to the laptop…', 'Kumokonekta sa laptop…') + '</p><small>' + L('Code', 'Code') + ' <b>' + CODE + '</b></small>', '<div class="dr-btns"><button class="dr-btn" id="drQuit">' + L('Cancel', 'Kanselahin') + '</button></div>'); q('drQuit').onclick = phoneLeave; }
function phoneErr(msg) {
  cover('<p class="dr-st bad">' + msg + '</p>', '<div class="dr-btns"><button class="dr-btn go" id="drAgain">' + L('Try again', 'Subukan ulit') + '</button><button class="dr-btn" id="drQuit">' + L('Leave', 'Umalis') + '</button></div>');
  q('drAgain').onclick = function () { tries = 0; lostAt = 0; phoneWait(); redial(0); }; q('drQuit').onclick = phoneLeave;
}
function phoneLeave() { ended = true; ssSet(phoneKey('have'), null); ssSet(phoneKey('tok'), null); try { peer && peer.destroy(); } catch (e) {} location.replace(location.pathname + '#home'); }
function startPhone() {
  css(); document.body.classList.add('dr-phone');
  tok = ssGet(phoneKey('tok')) || rnd(16, 'abcdefghijkmnpqrstuvwxyz23456789'); ssSet(phoneKey('tok'), tok);
  phoneWait();
  libs(false).then(phonePeer).catch(function () { phoneErr(L('The phone remote could not load. Check your internet, then try again.', 'Hindi ma-load ang phone remote. Tingnan ang internet mo, tapos subukan ulit.')); });
  setInterval(function () {
    if (ended) return;
    if (linked) { send({ t: 'hb' }); if (realNow() - lastIn > 9000) { linked = false; try { conn && conn.close(); } catch (e) {} pill(); redial(500); } }
  }, 3000);
  document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible' && !ended) { wakeLock(); if (!linked) redial(0); } });
}
function phonePeer() {
  if (!window.Peer) { phoneErr(L('The phone remote could not load.', 'Hindi ma-load ang phone remote.')); return; }
  var p = new window.Peer({ debug: 0 }); peer = p;
  p.on('open', function () { if (p === peer) dial(); });
  p.on('error', function (e) {
    if (p !== peer || ended) return;
    if (e.type === 'peer-unavailable') fail('gone'); else fail('net');
  });
  p.on('disconnected', function () { if (p === peer && !ended) setTimeout(function () { if (p === peer && p.disconnected && !p.destroyed && !ended) try { p.reconnect(); } catch (e) {} }, 1500); });
}
var redialT = 0;
function redial(ms) {
  clearTimeout(redialT);
  redialT = setTimeout(function () {
    if (ended || linked) return;
    if (!peer || peer.destroyed) { phonePeer(); return; }
    if (peer.disconnected) { try { peer.reconnect(); } catch (e) { phonePeer(); } return; }
    dial();
  }, ms);
}
function dial() {
  if (ended || !peer) return;
  clearTimeout(dialT);
  var c = peer.connect(pid(CODE), { reliable: true }); conn = c;
  dialT = setTimeout(function () { if (c === conn && !linked) { try { c.close(); } catch (e) {} fail('slow'); } }, 15000);
  c.on('open', function () { if (c !== conn) return; send({ t: 'hi', tok: tok, have: ssGet(phoneKey('have')) === '1' }); });
  c.on('data', function (d) {
    if (c !== conn) return; var o = parse(d); if (!o) return;
    if (o.t === 'welcome') {
      clearTimeout(dialT); linked = true; lastIn = realNow(); tries = 0; lostAt = 0;
      if (ssGet(phoneKey('have')) !== '1' && o.state) { H.set(o.state); ssSet(phoneKey('have'), '1'); }
      closeOverlay(); H.host(); pill(); wakeLock(); return;
    }
    if (o.t === 'busy') { ended = true; try { peer.destroy(); } catch (e) {} cover('<p class="dr-st bad">' + L('Another phone is already linked to this laptop. To use this phone, press "Back to laptop" on the laptop, then make a new code.', 'May ibang phone nang naka-link sa laptop na ito. Para itong phone ang gamitin, pindutin ang "Ibalik sa laptop" sa laptop, tapos gumawa ng bagong code.') + '</p>', '<div class="dr-btns"><button class="dr-btn" id="drQuit">' + L('OK', 'OK') + '</button></div>'); q('drQuit').onclick = phoneLeave; return; }
    inbound(o);
  });
  c.on('close', function () { if (c !== conn) return; clearTimeout(dialT); if (linked) { linked = false; pill(); } if (!ended) fail('drop'); });
  c.on('error', function () { if (c === conn && !linked && !ended) fail('drop'); });
}
function fail(kind) {
  if (ended) return;
  var had = ssGet(phoneKey('have')) === '1';
  tries++; if (!lostAt) lostAt = realNow();
  if (!had && kind === 'gone') { phoneErr(L('This laptop code was not found. Make sure the QR code is still open on the laptop, then try again.', 'Hindi makita ang laptop na may ganitong code. Siguraduhing bukas pa ang QR code sa laptop, tapos subukan ulit.')); return; }
  if (!had && tries >= 3) { phoneErr(L('Could not link to the laptop. Check that both have internet, then try again.', 'Hindi maka-link sa laptop. Tingnan kung may internet ang dalawa, tapos subukan ulit.')); return; }
  if (had && realNow() - lostAt > 90000) { phoneErr(L('The laptop can no longer be reached. It may have been closed or lost its internet. Make a new QR code on the laptop and scan it again.', 'Hindi na maabot ang laptop. Baka nasara o nawalan ng internet. Gumawa ulit ng QR code sa laptop at i-scan ulit.')); return; }
  if (had) pill(); redial(Math.min(1000 * tries, 5000));
}
function phoneEnded() {
  ended = true; linked = false; ssSet(phoneKey('have'), null); ssSet(phoneKey('tok'), null);
  try { peer && peer.destroy(); } catch (e) {}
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
