# Dunong Laro

Free Bible games for children and youth, live at https://laro.dunong.org. Served by GitHub Pages from the `main` branch (`CNAME` = laro.dunong.org).

## Doctrine rule for all Bible games (owner's standing rule, Dec 2026)

Every Bible game here, now and in the future (questions, answers, words, stories, verses, guide pages), follows and affirms **Protestant, Evangelical and Full Gospel (Born Again)** teaching, not Catholic traditions, unless Born Again churches also hold them. In practice:

- The Bible is the 66-book Protestant canon (39 OT + 27 NT). No apocryphal/deuterocanonical books (Tobit, Judith, Maccabees, Sirach, Wisdom, Baruch) or additions.
- Ten Commandments use Protestant numbering ("Do not make idols" is the 2nd; "Do not covet" is one commandment).
- No Catholic-only doctrines or practices presented as true or as normal church life: praying to or through saints or Mary, Marian doctrines (immaculate conception, perpetual virginity, assumption, Queen of Heaven), the Mass or Simbang Gabi, rosary, novena, purgatory, confession to a priest, holy water, images/statues in worship, saints' feasts and fiestas, Peter as the first pope.
- Mary is presented as the Bible presents her (the mother of Jesus, a godly believer), nothing more.
- Salvation is by grace through faith in Jesus Christ alone; baptism is by immersion of believers; the Holy Spirit, His gifts and Spirit baptism are presented in line with Full Gospel teaching.
- Plain Bible events (Christmas, Holy Week, Easter, Pentecost) are fine.

## Bible names in English (owner's standing rule, Dec 19, 2026)

In every Bible game (Bakbakan, Quiz Bee, Climb, Henyo, Sino Ako?, Pa-Quiz and any new one), **proper names stay in English in both the English and the Tagalog text**, because most Filipino churches know them by their English names. For example, Zacchaeus stays "Zacchaeus" in Tagalog mode, not "Zaqueo".
- This covers people (Moses, Peter, Mary, Joseph, John the Baptist), places (Egypt, Bethlehem, Red Sea, Mount of Olives), Bible books (Exodus, Psalms, Acts, Revelation, Romans) and named feasts (Passover, Pentecost, Feast of Tabernacles, Day of Atonement).
- The rest of the sentence stays in natural Tagalog ("Sino ang umakyat sa puno para makita si Jesus?" → "… si Zacchaeus"). Titles and words for God stay Tagalog (Diyos, Panginoon, Banal na Espiritu, Cristo), as do the words for peoples (Judio, Israelita, Filisteo, Samaritano, Romano) and for "Old/New Testament" (Lumang/Bagong Tipan).
- When a Tagalog line adds a book name the English line does not have, use the English book name too ("Psalm 23", not "Awit 23").
- Typed answers in Solo Mode still accept the old Tagalog spellings (e.g. "Moises", "Pedro", "Zaqueo"): `bible-names.js` holds the Tagalog forms and `laroNameAliases()` adds them to the accepted answers in Climb, Quiz Bee, Henyo, Sino Ako? and Bakbakan. Add a new Tagalog spelling there if you meet one.

## Pages

`tools/build.py` writes the home page, `shepherd-squad/index.html`, `tactics/index.html` (game landing page with the game in a frame), `guides/`, `privacy/`, `404.html`, `sitemap.xml` and `robots.txt`. After changing it, run `python3 tools/build.py` from this folder.

## English and Tagalog

Every page and the game have an English | Tagalog switch. Pages hold both texts (`class="l-en"` / `class="l-tl"`; in `build.py`, `T()` for inline text and `B()` for blocks) and CSS shows one. The choice is kept in `localStorage` as `dunongLaroLang` (default Tagalog) and shared between the pages and the game, even inside the frame. In the game, `TX(en, tl)` picks the text for instructions, buttons and messages; the story, lessons and Bible verses stay in English.

## Bible Games: Group Mode and Solo Mode

The five Bible games (Bible Bakbakan, Bible Quiz Bee, Bible Climb, Bible Henyo, Bible Sino Ako?) are listed on the home page as **Bible Games** (Bible Pa-Quiz, the FB post maker, has a card there too but no Group/Solo Mode) (renamed from "Bible Group Games", Dec 2026; URLs unchanged). Each game page (`<game>/play/index.html`) opens with a mode picker:

- **👥 Group Mode** (`#home`, then `#play`): the original game for a projector, TV or one shared screen, with teams and scores. Unchanged.
- **🙋 Solo Mode** (`#solo`): one person plays on their own phone, tablet or laptop and types the answers. Each game uses its own ready-made questions and played list, so fresh questions come first. Best score and last game are kept on the device as `localStorage` `dunongSolo:<game>` (Bakbakan and Quiz Bee also keep the player's name as `dunongSoloName`; Henyo keeps its solo settings as `dunongHenyoSolo`).
  - Bakbakan: guess the board answers for each question; 3 wrong guesses end a question; Sumuko shows the rest. Typed guesses are matched loosely (`soloFind`): English or Tagalog, small typos, Tagalog verb forms (`soloRoot`: "natutulog" finds "Matulog"), and one key word that only one answer on the board has ("donkey" finds "Jesus rode a donkey").
  - Quiz Bee: Easy 1 pt, Average 3, Difficult 5; tap or type the answer (the letter works for multiple choice).
  - Climb: 15 steps (Easy, Average, Difficult); tap A–D or type the letter or the answer; a wrong answer (or time's up with the timer on) ends the climb, keeping the points of the last safe step (5 or 10).
  - Henyo: the word is shown as blanks with its category, and letters show up as time runs; type guesses in English or Tagalog; fewer hints, more points.
  - Sino Ako?: clues come one at a time; an earlier correct guess scores more.

### Phones, tablets and laptops

Each play page has a "phone fit" CSS block just before the Solo Mode CSS, under `@media(max-width:760px),(max-height:520px),(max-aspect-ratio:1/1)` (phones in either direction and tablets held upright). It lets the board scroll, keeps the button bar fixed at the bottom and lets it wrap to a second line, sizes text with `clamp()`, and wraps the setup lists. Laptops and wider screens keep the original layout.

On phones the less-used buttons (Undo, Scores, Two screens, Sound, Fullscreen and similar) are tagged `sec` and hide behind a "⋯ More / Iba pa" button; the small script before `</body>` sets this up and keeps `--ctrlh` (the bar's height) up to date so the board never sits under the bar. Add new extra buttons to that script's list. `TOUCH` (no hover, coarse pointer) switches hints like "press Space" or "press any key" to "tap" wording on phones and tablets. Check new layout changes at about 375×667, 667×375, 768×1024 and 1366×768.

### Phone remote (all 5 Bible games)

Guide page: `/guides/paano-gamitin-ang-phone-remote-sa-bible-games/` (linked from the 5 game pages, the guides list, the QR box and `/r/`).

Group Mode has a **📱 Phone remote** button next to Two screens. The laptop shows a QR code and a 6-character code (first letter = game: B Bakbakan, Q Quiz Bee, C Climb, H Henyo, S Sino Ako). The host scans it, or opens `laro.dunong.org/r` and types the code; the phone becomes the host screen (answers and buttons) and the laptop becomes the TV view (no answers, no controls, a small "Naka-link ang phone / Ibalik sa laptop" chip). Without a phone, Group Mode works exactly as before.

- Code: `remote/remote.js` (`window.DunongRemote`), with vendored `remote/peerjs.min.js` (PeerJS 1.5.5, MIT) and `remote/qrcode.min.js`. Each play page wraps its BroadcastChannel in `DunongRemote.chan(name)` and calls `DunongRemote.attach({get,set,tv,host})`, so the existing Two screens messages travel over the network instead.
- Link: WebRTC data channel via the free public PeerJS signalling server (`0.peerjs.com`, peer id `dunong-laro-<code>`) and PeerJS's free STUN/TURN servers. No account, no paid service; works on mobile data. Both devices need internet.
- One phone only: the laptop keeps the first phone's token and answers others with "busy". The phone reconnects by itself; the laptop resumes after a reload (sessionStorage, 6 hours). The phone keeps its own copy of the game under `KEY + 'Remote'`.
- Ending: "Ibalik sa laptop" on the laptop, or ✕ on the phone. Either way the laptop gets its controls back with the game as it was.

Link: the phone and laptop start two links at once. A direct WebRTC link through PeerJS (0.peerjs.com), and a relay over free public MQTT brokers on secure WebSockets (broker.emqx.io:8084, broker.hivemq.com:8884, public.cloud.shiftr.io:443), topic `dunong-laro/r1/<code>/l` (to the laptop) and `/p` (to the phone). Every message goes through every connected broker and the receiver drops repeats by sequence number. The first link to answer is used; a direct link that opens later takes over. Add `?drdebug=1` on the laptop page to see which brokers connected.

## Shepherd Squad: Road to Zion

`shepherd-squad/play/index.html` is the whole game, one hand-written page (canvas game, no build step). Progress and best scores stay on the device (`localStorage`). Its title page links back to Dunong Laro.

Shared leaderboard: the game calls `https://api.dunong.org/v1/laro` (the Cloudflare Worker in the `dunong-basa` repo, table `game_scores`):

- `GET /scores?game=shepherd-squad&since=<ms>&stage=<0-3|all>`: top 400 scores. The game keeps one line per player (best score) and shows the top 10 for Today, This Week (from Monday), This Month and All-Time.
- `POST /scores`: saves a score (name, group, round, level, score). Limited to 60 saves an hour from one internet address.
- `POST /delete` with the Dunong admin key: removes an entry.

To remove entries, open https://laro.dunong.org/shepherd-squad/play/#admin once and type the Dunong admin key (the same `DUNONG_ADMIN_KEY` used for Dunong Basa). A ✕ then shows beside each leaderboard line on that device. Open `#admin` again and leave it empty to sign out.

If the API can't be reached, scores are saved on the device and the board shows that device's scores.

## Shepherd Squad: Training Camp

`training-camp/play/index.html` is one hand-written page (no build step) with eight activities based on *Shepherd Squad Field Manual* (v2026.11.27): Verse Builder, Squad Quiz, Wilderness Maze, Coloring Pages, Memory Match, Spot the Difference, Word Search and Crossword. Each has four levels (Primary 4–6, Middlers 7–9, Juniors 10–12, Teens 13–16) and four mission days (Moses, Joshua, David, Jesus). The landing page `training-camp/index.html` is written by `build.py`.

- Content (verses, vocabulary with clues, quiz questions per day and group) is in the `DAYS` array near the top of the script. Edit it there to change words or questions.
- Coloring pages and spot-the-difference pictures are drawn in code (`COLORING` and `SCENES`), so they need no image files.
- Deep links: `#/<activity>/<day 1-4>/<P|M|J|T>`, e.g. `/training-camp/play/#/crossword/2/J`.
- Stars stay on the device (`localStorage` key `dunongLaroCamp`). The English | Tagalog choice is shared with the rest of the site.

## Shepherd Squad: Tactics

`tactics/play/index.html` is one hand-written page (no build step): a turn-based Bible strategy game, English only. Chapter 1 (Crossing the Red Sea) has four parts; Chapter 2 (The Battle with Amalek) has four battles and the Yahweh Nissi epilogue. Maps and units are in the `LEVELS` array, unit stats in `KINDS`, story text in `S`. Characters are drawn in code (`CH`), so there are no image files. Easy/Hard difficulty is chosen on the title card (`hard()`; Easy adds a turn before the chase, a second Cloud, weaker Amalekites and +6 HP for Joshua and Caleb). Mid-level surprises and character lines are in `EV` (per level: turn or condition, lines, spawns); goals, bonus objectives and verses are in `MIS`. Stars: win, turn limit (`par`), bonus. Chapters 3 (Sihon) and 4 (Og) are teased as coming soon. Progress stays on the device (`localStorage` key `ssq_prog3`, stars per difficulty). The landing page `tactics/index.html` is written by `build.py`; `tactics/og.png` is a screenshot of the game.

## Bible Pa-Quiz (FB post maker)

`pa-quiz/play/index.html` (page) + `pa-quiz/play/paquiz.js` (engine) make "Tanong ng Araw — i-comment ang sagot mo!" image posts for church FB groups. Hand-written, no build step; the landing page `pa-quiz/index.html` and the three guides (`paano-gamitin-ang-bible-pa-quiz`, `paano-dumami-ang-comments-sa-church-fb-group`, `bible-tanong-ng-araw-posting-plan`) are written by `build.py`.

- **Questions** are read live from the other games' banks, so their monthly updates reach Pa-Quiz too: Bible Climb `AK_BANK` and Quiz Bee `QB_BANK` multiple choice → Pa-Quiz (A/B/C/D); Quiz Bee true/false → Tama o Mali?; Quiz Bee identification → Kumpletuhin ang Verse (has `___`), Ilan? ("How many/How old") or Quick Tanong; Sino Ako? `SA_BANK` → Sino Ako? / Ano Ako? (clues 2–4 on the post, clue 5 on the answer post); Henyo `HY_BANK` one-word answers (4–10 letters) → Ayusin ang Letra. Pa-Quiz's own `PQ_BANK.feud` (50 Family Feud questions written for Pa-Quiz, Dec 20, 2026; same format as Bakbakan, with `r`) and Bible Bakbakan `FEUD_PACKS` → Hulaan ang Kulang (Family Feud board with every answer shown but one; two posts per question: Easy hides the #1 answer, Average hides one from the middle; only the Bible packs plus questions that match `FEUD_BIBLE`, so everyday-life questions stay in Bakbakan; category guessed from names in the question, else by pack; no Bible reference). **Planned move:** on March 1, 2027 a scheduled task ("Move Pa-Quiz Feud questions into Bible Bakbakan") adds the 50 `PQ_BANK.feud` questions to `bakbakan/play/packs.js` with their English text unchanged and removes `feud` from `pa-quiz/play/bank.js`. Hulaan ang Kulang ids come from the English question text, so the posted history carries over and nothing appears twice. Pa-Quiz's own `pa-quiz/play/bank.js` (`PQ_BANK`) adds Emoji Bible, more Ilan?, verses, Tama o Mali and Anong Book? items. Every verse item also becomes an Anong Book? question. Same doctrine rule as above; every item has a Bible reference.
- **Category** comes from the reference's book (`catOf`): Genesis–Deuteronomy, Joshua–Esther, Job–Song of Solomon, Isaiah–Malachi, Gospels, Acts, Romans–Revelation, or "Bible in general". Book names in Tagalog come from `QB_BOOKS`.
- **Randomizer**: "All formats" picks a format first, then a question, so the big banks don't crowd out the small ones. Never-posted questions come first. A question is marked posted when it is downloaded, shared or its caption copied (`localStorage` `dunongPaQuizUsed`, id → time). Settings: `dunongPaQuiz`.
- **Templates**: 12 in `TPL` (colors, fonts, background painter). Posts are drawn on a canvas at 1080×1350 (4:5) or 1080×1080 with a question post and an answer reveal post (`draw(..., mode 'q'|'a')`). Fonts are self-hosted in `pa-quiz/fonts/` (SIL Open Font License: Unbounded, Bricolage Grotesque, Space Grotesk, Sora, Plus Jakarta Sans, Archivo Black, Instrument Serif) so downloads never fall back to a system font.
- **Question photo + Answer photo.** Share and Download open a chooser: Question only / Answer only / Both. "Where will you post?" (`S.post`: `fb` default, `ig`) sets the preview and the recommended choice. Question only (Facebook): the photo's strip says "✋ I-COMMENT ANG SAGOT MO! Sagot mamaya 👀", and the question goes to the **Answers to post** list (`localStorage` `dunongPaQuizPending`, newest first, up to 10, with template, size, language, group name and any text edits) so the answer can be shared later in one tap. Both (Instagram swipe post): strip "✋ SAGUTIN MUNA BAGO MAG-SWIPE! 1/2 👉" and "2/2" on the answer (strip colors per template: `sw`/`swInk`). Facebook shows a 2-photo post side by side, which is why Facebook defaults to question first, answer later. Captions never contain the answer except the answer-only one.
- **Optional calendar reminder** for a pending answer: right after a Question-only share, and via the 📅 button in the Answers to post bar. Times: tonight 7 PM (if at least 45 min away), in 3 hours, tomorrow 7 AM. Android and other non-Apple devices get a Google Calendar "add event" link; iPhone, iPad and Mac get a `.ics` file with an alarm at the event time. The event links to `/pa-quiz/play/#sagot=<question id>`, which opens that question on the answer tab (with its saved template etc. if it's in this device's pending list). Turned off with "Huwag nang ipakita" or the checkbox under "Saan ipo-post?" (`localStorage` `dunongPaQuizNoRemind`).
- **Share to FB** uses the Web Share API with both image files (phones); otherwise it downloads the image and shows posting steps. The caption is copied either way. FB doesn't let a site pre-fill a post, so the caption is pasted by hand.
- No "Ikaw Kaya?" (opinion) questions: every post has one right answer.
- `window.PaQuiz.draw(canvas, templateId, itemId, mode, size, lang)` renders any post (used for checks and the title art `pa-quiz/title.jpg`, `title-640.jpg`, `og.jpg`).

## Bible Bakbakan (Family Feud-style survey game)

`bakbakan/play/index.html` is the host app, one hand-written page (no build step). `bakbakan/play/packs.js` holds the ready-made questions (English and Tagalog; the points are sample answers, not a real survey). `bakbakan/s/index.html` is the phone page where people answer a survey (`/bakbakan/s/#CODE`). `bakbakan/qrcode.min.js` is qrcode-generator by Kazuhiko Arase (MIT). The landing page `bakbakan/index.html` is written by `build.py`.

- The game (teams, rounds, scores) stays on the device (`localStorage` key `dunongFeudGame`). **Two screens**: the host window opens `?view=audience#play` for the TV; both windows stay in step with `BroadcastChannel('dunong-feud')`, and the host window shows the hidden answers faintly.
- Keys: 1–8 reveal (Shift: no points), X strike, A/B give the round's points, R show the rest, ←/→ rounds, U undo, F full screen, H hide buttons; buzzer mode uses Z and M, Space resets.
- Surveys use `https://api.dunong.org/v1/laro/feud` (Worker in the `dunong-basa` repo, tables `feud_surveys` and `feud_answers`):
  - `POST /new` {title, questions[≤20]} → {code, key}. The key is the host's secret; it is kept on the device (`dunongFeudSurveys`) and in the host link `/bakbakan/play/#survey/CODE~KEY`.
  - `GET /survey?code=` → questions. `POST /answer` {code, rid, answers[]}: one set per device (`rid`), sending again replaces it.
  - `GET /results?code=` and `POST /set` {code, open | action:'delete'} need `Authorization: Bearer <key>`.
  - Surveys and answers are erased after 90 days.
- Church accounts (same API): `POST /church/new` {name, pin 4–8 digits} → {code, token}; `POST /church/login` {code, pin} → {token}; `GET /church` → the church's sets; `POST /church` {action: save | delete | pin | logout | delete-account (needs the PIN; deletes the church and all its sets)}. The sign-in is kept on the device (`dunongFeudChurch`). Tables `feud_churches`, `feud_sessions`, `feud_sets`.
- Library: `GET /library?q=&lang=&sort=top|new&offset=` lists shared sets; `POST /library` {id, action: use | report}. Three reports hide a set. Admin: open `/bakbakan/play/#admin` and type the Dunong admin key (stored as `dunongLaroAdmin`, same as Shepherd Squad); the Library then shows hidden/reported sets with Unhide and Remove, and a Hide button on each set. Forgotten PIN: the sign-in page has **Forgot the PIN? Ask for a reset**, which calls `POST /pin-request`; the API saves it (table `feud_pin_requests`) and emails it to balitangpanalo@gmail.com through the Worker's `MAIL` send_email binding (dunong.org must be set up for Cloudflare Email Sending and the address verified). The admin panel lists the requests with Use code and Done. The admin panel also has church tools by code: Find, Reset PIN (`POST /admin` {action:'pin', code, pin}) and Delete church (`{action:'delete-church', code}`, press twice).
- `bakbakan/play/suggest.js` holds the question ideas by topic (prompts only, no answers).
- Ready-made packs (`packs.js`): every question has English and Tagalog; the Ready-made page has its own **Question language** switch (kept as `dunongFeudPackLang`), separate from the page language. `tools/bakbakan_library_seed.js` turns the packs into one English-only and one Tagalog-only library set per pack, owned by the account `dunong-official` (code DUNONG, no usable PIN; shown with a “Ready-made by Dunong” badge, and reports don't auto-hide it). After changing the packs, run `node tools/bakbakan_library_seed.js > ../dunong-basa/api/migrations/00NN_….sql` with a new number and change the set ids or use `INSERT OR REPLACE` so the new text replaces the old.
- Fast Money (bonus round): set up at `#fast` (5 questions from your rounds or the packs, target points, seconds for each player). State is `G.fm` in the shared game state, so the TV window follows. Host keys: 1–8 record the matching answer, 0 or X no match, T start/pause the clock, Space or R reveal next, ←/→ question, P hide/show Player 1, U undo. A repeat of Player 1's answer by Player 2 buzzes and is not recorded. The host answer sheet includes the Fast Money answers. Randomizer: **Pick 5 at random**, a 🎲 on each slot to re-roll one, **Fill empty slots only**, and a source choice (Quick Questions by default, all ready-made, one pack, your rounds, or your rounds + all; kept as `dunongFeudFmSrc`). Starting Fast Money with empty slots fills them at random.
- Grouping similar answers is done in the host page (`norm`, `alike`); the host's merges, renames and hidden answers stay on the device (`dunongFeudEdits`). Points on the board = percent of people who answered that question.
- On `localhost`/`127.0.0.1` the pages call a local Worker at `http://127.0.0.1:8787` (`wrangler dev`).

## Dunong sites strip

The "Bahagi ng Dunong" block before `</body>` links all six Dunong sites: Balitang Panalo, Dunong Basa, Dunong Agapay, Dunong Laro, Dunong Bantay and Dunong Asenso. The same block is on every Dunong site; change it in all six repos together.

## Accounts and played questions (Bible Bakbakan, Bible Quiz Bee)

An account is a church/group or an individual (`kind` church | person, chosen on the sign-up form; table `feud_churches`). Bible Bakbakan remembers which questions were shown on the board (regular rounds and Fast Money) in `feud_played` (per account and game; key `p:<pack>:<n>` for ready-made questions, so English and Tagalog count as one, or `t:<normalized text>`). API: `GET /church?played=bakbakan` returns `played: [{k, at}]`; `POST /church` {action: 'played-add', game, keys[≤60]} and {action: 'played-reset', game}. Signed out, the list stays on the device (`dunongFeudPlayed`) and is added to the account at the next sign-in on that device. The Fast Money randomizer picks never-played questions first, then those played longest ago; the setup and Ready-made pages show “n of N already played” and a **Reset played list** button.

### Bible Quiz Bee: random questions and played list
- `quizbee/play/index.html` remembers every question and Sword Drill item shown on the board as played (`localStorage` `dunongQuizPlayed`, or `dunongQuizPlayed:<code>` when signed in; synced with the account through `POST /church` {action: played-add | played-reset, game: 'quizbee'} and `GET /church?played=quizbee`). English and Tagalog versions of a bank question share one key (`qkey`), and so do "John 3:16" and "Juan 3:16" (`dkey`).
- Random pickers prefer questions never played, then the ones played longest ago, and skip questions already in the quiz: 🎲 +5 per round, 🎲 per question (re-roll), the Random questions bar in the question bank, and Sword Drill "Add 5 random". The Clincher draws from Average and Difficult.
- Bible Bakbakan's ready-made questions page also has a **Random rounds** bar (3–10 rounds, from all packs or one pack), using the same fresh-first order.
