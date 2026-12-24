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

## Bible Sino Ako?: how hard each clue should be (Dec 24, 2026)
The owner found the early clues too easy, so clues were rewritten in all 200 questions. Follow this for every new question, at **every** level, Easy included:
- **Clue 1 (5 points):** true, but it could fit several Bible people or things ("I was from the tribe of Benjamin", "I was made of wood"). Nobody should be sure yet. No famous story, title, quote or closely linked name.
- **Clue 2 (4 points):** a lesser-known fact. Someone who knows the Bible well may guess it.
- **Clue 3 (3 points):** narrows it down for regular churchgoers.
- **Clue 4 (2 points):** a well-known fact.
- **Clue 5 (1 point):** the most famous fact, nearly a giveaway.
- Test: if a Sunday School child could name the answer from Clue 1 or 2, move that clue to 4 or 5. The level (Easy, Average, Difficult) comes from how well known the answer is, not from easier early clues.
- **Every clue needs its own Bible reference** in `v` (5 references, same order as `c`, full book names, e.g. `v: ['Genesis 9:20', ...]`). Pastors play this game. Open each verse in a Bible text and read it against the clue before adding it; do not rely on memory. All 1,000 clues were checked against the Berean Standard Bible on Dec 24, 2026. The verses show beside the clues when the answer is revealed, and in "See all questions".
- No clue that rests only on tradition, geography or the meaning of a name unless a verse says it.
- Clues may be edited; English answers may not (played memory and Pa-Quiz ids use them).

## Pages

`tools/build.py` writes the home page, `shepherd-squad/index.html`, `training-camp/index.html`, `tactics/index.html` (landing pages with the title art and a Play button), `guides/`, `privacy/`, `404.html`, `sitemap.xml` and `robots.txt`. After changing it, run `python3 tools/build.py` from this folder.

## Search pages (guides written for Google searches, Dec 23, 2026)

`tools/search_guides.py` holds eight guides aimed at what people type into Google, not at our game names: `bible-games-para-sa-youth-fellowship`, `group-games-sa-church`, `christmas-party-games-sa-church`, `bible-family-feud-questions-na-may-sagot`, `bible-quiz-bee-questions-na-may-sagot`, `bible-trivia-questions-tagalog`, `bible-sino-ako-questions-na-may-sagot` and `bible-henyo-words`. `build.py` imports it and puts these guides first.

- The five list pages and the Christmas page take their questions and words **from the games' own banks** when `build.py` runs (needs Node), so nothing is typed twice and every item has already passed the doctrine rule. What is picked is fixed by the numbers at the top of the file (first 50 Bakbakan questions in the pack order `FEUD_ORDER`, 20 Quiz Bee questions per level, 25 Bible Climb questions per level that are not in the Quiz Bee bank, 40 Sino Ako?, 120 Henyo words). The counts in the titles come from the lists. Because new bank items are added at the end, the monthly updates do not change these pages unless a pack in `FEUD_ORDER` grows.
- The picked items are saved in `tools/search_guides_data.json`. Without Node, `build.py` uses that saved copy.
- The Christmas page takes every bank item whose first reference is in Luke 1 to 2:38, Matthew 1:16 to 2, Isaiah 7:14, Isaiah 9:6 or Micah 5:2 (`_xmas`).
- The Guides page is in sections (`SECTIONS`, `CATEGORY`); a new guide goes under "How to play each Bible game" unless `CATEGORY` says otherwise. `RELATED` sets which guides come first under "More guides", and `GAME_FIRST` which come first on each game's own page.
- The home page title and main heading say "Bible games at group games para sa church, youth at kids". The games section is still "Bible Games" (now "Bible Games: pang-grupo at pang-solo"); its id is `bible-games`.

## Audience pages and Top 15 lists (Dec 24, 2026)

Eleven more guides, written by `tools/game_lists.py` from the game catalog in `tools/game_catalog.py`:
`top-15-church-games` (the hub: every list, and all games A to Z), `bible-games-para-sa-bata`, `icebreakers-sa-church`, `games-para-sa-ladies-fellowship`, `bible-quiz-para-sa-adults`, and the Top 15 lists `top-15-games-christmas-break`, `-workers-retreat`, `-church-camp`, `-family-day`, `-church-anniversary` and `-cell-group`.

- **Owner's rule: no games made up from scratch.** Every game in the catalog is a well-known game (a classic church game, a Pinoy parlor game, or one of our own Bible games) changed only a little: a Bible example, a verse, or a link to one of our apps. Each entry has `base`, the known game it comes from. Keep that when adding games. No dares, and no games that pair boys and girls as couples.
- A new list is one more `spec(...)` in `LISTS` (slug, titles, blurbs, intro, 15 game keys, a program table, tips, tools, verse, related guides, optional notes per game). A slug that starts with `top-15` goes under "Top 15 games by occasion" on the Guides page; others under "Games for each group". Add it to `OCCASIONS` or `GROUPS` so the hub lists it.
- A game links to our apps through `app` (key in `APPS`) and `more` (a guide slug). `TOOLS` are the Dunong tools in each page's "Dunong tools that help" box, including the Agapay tools (Raffle Draw Maker, ID Maker, Certificate Maker, Registration Form, Memory Verse Maker, Bible Illustrations, Awitan).
- The adults page takes its questions from the Quiz Bee bank: the next Average and Difficult questions after the ones on the quiz bee page (`ADULT_MIX`), and the "finish the verse" items.
- Each list page has ItemList data for Google (`LD_EXTRA`), a jump list, and a print button.

### Print buttons and "Post this in your FB group"

- Question pages have **Print with answers** and **Print without answers** (`print_tools()` in `search_guides.py`; script `PRINT_JS` and the `@media print` rules in `build.py`). Printing hides the menus and footers, opens the hidden answers, and prints only the language on screen. "Without answers" adds `html.noans`.
- Every quiz and Sino Ako? question on these pages has a link `/pa-quiz/play/#tanong=<id>` that opens that exact question in Bible Pa-Quiz, ready to share. The ids are worked out when `build.py` runs, with the same hash and rules as `pa-quiz/play/paquiz.js` (see `NODE` in `search_guides.py`). **If the way Pa-Quiz makes ids changes, change it in both places.** Pa-Quiz reads `#tanong=` next to `#sagot=`.

## Layout pass (Dec 24, 2026)

Done after comparing the site with Bibliaon, Ministry-To-Children and TeamBuilding.com on a phone. All of it is in `tools/build.py` (the hand-written play pages have their own headers and were not changed).

- **Home page, first screen:** a short line, two buttons (Maglaro ngayon, Top 15 games) and a grid of the nine games (`HOME_QUICK`, `.quick`). Each game folder has `thumb.jpg`, its title art at 256x144; make one for a new game and add it to `HOME_QUICK`.
- **Menu:** up to 820 px wide it is a ☰ button that opens a two-column list (`.menu-btn`, `.top.open`); from 821 to 1499 px the links sit on a second row; wider, one row. Without JavaScript the links simply show (`html.js` is set by the language script).
- **Guides (`slim` hero):** the breadcrumb, title and the guide's own "Last checked" date are in a shorter green block; on phones the blurb is hidden there because the article starts with the same idea.
- **Related guides:** a guide or a game page shows 6 cards (`guide_cards(..., limit=6)`: the related ones first, then the same section) and an "All guides" button. The home page shows up to 6 per section with a "see all" button.
- **Top 15 lists:** the jump list comes right after the intro.
- **Game cards on the home page** (`.grid.games`): compact. On phones each is one row, picture on the left with the name, two lines of text and Maglaro on the right.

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

## Shepherd Squad series (Road to Zion, Training Camp, Tactics)

The three games are one series, "one story, three ways to play" (owner's request, Dec 23, 2026). They share one shell, in `shepherd-squad/kit/`:

- `squad.css`: colours, fonts (Baloo 2 headings, Nunito text) and the shared parts: brown series bar (`.sqbar`), the three game tabs (`.sqtabs`), title card (`.sq-hero`), numbered steps (`.sq-h`), level chips (`.sq-chip`), mission-day cards (`.sq-day`), lesson box, buttons and the series strip (`.sq-foot`). Change the look here, not in each game.
- `squad.js` (`window.Squad`): builds those parts (`bar`, `tabs`, `hero`, `step`, `chips`, `days`, `lesson`, `foot`), and holds what must be the same everywhere:
  - `Squad.DAYS`: the four mission days (leader, title, places, colours, the Field Manual's Lesson and Big Idea in English and Tagalog, main memory verse). Road to Zion and Training Camp read these, so they cannot drift apart. `Squad.THEME` is the theme verse (John 10:27 NKJV), shown on all three home screens.
  - Language: the EN | TL switch (`dunongLaroLang`, shared with the site).
  - Sound: one switch for the three games (`localStorage` `shepherdSquadSound`, `0` = off). The old `ssq_mute` and Training Camp's `sound` are read once and then no longer used.
  - Stars: `Squad.progress()` adds up Road to Zion (`shepherdSquadSave.stars`, up to 3 a round), Training Camp (`dunongLaroCamp.stars`) and Tactics (`ssq_prog3`, best of Easy/Hard per level). The ⭐ in the bar is the total. Every level in every game gives up to 3 stars.
- Every home screen has the same order: series bar, game tabs, title card with the theme verse, **1 level**, **2 day / battle** (**3 activity** in Training Camp), how to play, series strip. The Dunong bar, follow strip and "Bahagi ng Dunong" strip show on the home screen and hide during play.
- Level names: Road to Zion has Little Lambs (easy), Sheep (normal), Shepherds (hard); Tactics uses Little Lambs (easy) and Shepherds (hard). Training Camp levels are the four age groups. The chips show the suggested ages.
- Bible translations: memory verses are quoted as in the Field Manual (ESV, NKJV, NLT; note that the manual's Psalm 25:9 begins "God leads the humble", where the ESV has "He"). Tactics quotes the KJV, and every quote there ends with "(KJV)".
- Landing pages (`build.py`): the three use `squad_art()` (title art, Play, How to play) and `squad_strip()` (the three games). None of them frames the game any more.
- Guides: `/guides/paano-gamitin-ang-shepherd-squad-training-camp/` and the series page `/guides/shepherd-squad-isang-kuwento-tatlong-laro/` (how the three fit together, ages for each level, a four-day plan).
- Squad Quiz choices (Dec 23, 2026): the wrong choices were rewritten so the right answer is no longer the longest one in most questions (it is now longest in 24, middle in 36 and shortest in 20 of 80). Keep that mix when adding questions.
- Tests: `tools/squad_tests/run_bot.js` plays every Road to Zion round at every level with computer players of different reaction speed (needs `playwright-core`, Chrome and `python3 -m http.server 8765` in the repo root). `tools/tactics_sim/` plays Tactics. The game exposes `window.__game` and `window.__botTick` for this.

## Shepherd Squad: Road to Zion

Home screen (Dec 23, 2026): the level, round and leaderboard choices are a normal page (`#map`, drawn by `renderMap()`), no longer a card inside the 960×540 stage, so they are readable on an upright phone. `showOnly()` adds `html.playing` while the stage is up. The result, game over, epilogue and pause cards and the leaderboard are also outside the scaled stage.

Bible order in Day 1 (fixed Dec 23, 2026): nobody chases Israel out of Egypt (Exodus 12:33), so the chariots start only after `chFrom` on the road to the sea (Exodus 14:5-9); the items in Egypt and in the sea are bread for the journey (Exodus 12:34, 39) and the high treasures are the gifts of silver and gold (Exodus 12:35-36); manna, the day's goal, is gathered only in the wilderness zone (Exodus 16). Stars: finish the round, reach the day's goal, finish with 2 or more hearts.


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
- Phone layout (Dec 23, 2026): at 760px and narrower the Level and Mission day pickers fold into one line (`.pickrow`, opened by `#pickBtn`); `route()` scrolls an activity to just under the brown bar. At 640px and narrower (`NARROW()`): the maze is taller than wide (`tall`), the crossword is built for a narrow screen and turned on its side if wider than tall (`buildCrossword(words, count, narrow)`), and its current clue and keyboard stay at the bottom of the screen (`.cwdock`, `#cwCur`). Word search and crossword cell sizes are the CSS variables `--n` and `--cell`, which the print styles override so worksheets fill an A4 page; coloring pages print landscape (`.stage.land`).
- Deep links: `#/<activity>/<day 1-4>/<P|M|J|T>`, e.g. `/training-camp/play/#/crossword/2/J`.
- Stars stay on the device (`localStorage` key `dunongLaroCamp`). The English | Tagalog choice is shared with the rest of the site.

## Shepherd Squad: Tactics

`tactics/play/index.html` is one hand-written page (no build step): a turn-based Bible strategy game, English only. Chapter 1 (Crossing the Red Sea) has four parts; Chapter 2 (The Battle with Amalek) has four battles and the Yahweh Nissi epilogue; Chapter 3 (Sihon and the Amorites, Numbers 21, Deuteronomy 2) and Chapter 4 (Og, Numbers 21, Deuteronomy 3) have four battles each (added Dec 22, 2026). Maps and units are in the `LEVELS` array, unit stats in `KINDS`, story text in `S`. Characters are drawn in code (`CH`), so there are no image files. Easy/Hard difficulty is chosen on the title card (`hard()`; Easy adds a turn before the chase, a second Cloud, weaker Amalekites and +6 HP for Joshua and Caleb). Mid-level surprises and character lines are in `EV` (per level: turn or condition, lines, spawns); goals, bonus objectives and verses are in `MIS`. Stars: win, turn limit (`par`), bonus. **Design rules for every chapter (owner, Dec 22, 2026; all 16 levels were rebuilt to them):** every battle lasts at least 12 turns; battles get more tactical and raise the stakes; each battle map adds one new feature that the strategy depends on; the last battle of a chapter uses all of that chapter's features. Keep these rules for any new chapter. How the 12 turns are guaranteed: timed waves in `EV` (`t:` + `spawn`) and `pending()`, which blocks a win until every timed wave has arrived (last wave or boss on turn 12); `hold:12`; in 3-4 only Caleb (move 3) can take the square, 36 steps away; Og arrives on turn 10 and can lose only `OGCAP` (40) of his 120 HP per turn. Chapter 1 (chase levels, no fighting): 1-1 marked doors (`doors:[x,y,turn,kinds,who]`, tile `D`; gifts `G`; Joseph's tomb `J`; `calm`, `limit`), 1-2 the pillar of cloud is a moving covering (Psalm 105:39): `cloudPath` gives its centre for each turn and `cloudR` its radius; Egyptians cannot enter the covered tiles (`covered()`) or catch anyone on them, and are pushed out when the cloud moves (`cloudPush`); anyone outside can be caught; the exit opens when the path ends on turn 12; `hunits` are extra units on Hard (the first version, where the cloud only led the way, had no danger and was replaced on Dec 22, 2026 at the owner's request), 1-3 the cloud comes down on turn `wall` along column `wallX` (Egyptians are driven back behind it; anyone of Israel still west of it loses the level; until then the Egyptians go anywhere), then Moses on the rock for `wind` turns, 1-4 rocky ground `u` plus groups arriving on turns 2/4/6, the Egyptians released on turn 8, the Cloud button, a safe far shore (`shore`) and the far-shore rock that works from morning, turn 12 (`close`, `morning`). Owner's rule (Dec 22, 2026): every level must have a real chance of losing; check each one with a computer player that makes small mistakes, not only a careful one. **Difficulty check (Dec 22–23, 2026):** `tools/tactics_sim/` runs the real page script in Node (`node tools/tactics_sim/sim.js tactics/play/index.html <player> <games> [levels 0-15] [army]`; players: `passive`, `random`, `turtle`, `builtin` = straight charge, `kid` = small mistakes, `steady`, `expert`; `solve` = Chapter 1 search with retries). Rules kept from that check: on Hard a straight charge must lose every battle and a careless player must lose most games, while a planning player can still win; on Easy, doing nothing or moving at random must lose. Changes made: escort levels have `need:[easy,hard]` and `total` (2-1 and 3-1: on Hard at least 3 of 6 must arrive, else `tooFew`); a unit flag `'raid'` (4th item of a unit or spawn) makes an enemy go for families and messengers first (used in 2-1, 3-1, 3-2); 3-2 has waves from the north and south edges and later waves start closer, so charging out leaves the camp open; more Hard-only waves (`hspawn`) in 2-1, 2-2, 3-1, 3-2, 4-1; 2-2 has two more enemies on both levels; 1-3 has `cloud:[1,0]` (one Cloud on Easy, none on Hard; `cloud` may be a number or `[easy,hard]`) and an Easy-only tip (`etip`); on Easy every leader (Aaron, Hur and Eleazar too) has +6 HP; the smallest army in Chapter 2 is 3; the battle is checked at the end of the enemy turn (a level could hang when the last family fell before a late wave). Chapter 2: 2-1 the spring (tile `S`, +3 HP), 2-2 hills, 2-3 guard posts (`hold`), 2-4 Moses' hill, the stone (tile `Q`, `stone`) and sunset (`goal:'sunset'`, `hold:12`) plus all three. Bible-consistency rules: story screens (`cine`) say only what the passage says and show its reference (`ref`); game inventions are spoken by characters or explained in tips; the sea bed is dry ground (no mud); nobody chases Israel in 1-1; Aaron and Hur start beside Moses. The final epilogue is `S.fin3` (`finale()`), opened after 4-4. Art (owner's Gemini images, Dec 22, 2026): `tactics/title.jpg` + `title-640.jpg` (chapter-screen banner), `og.jpg`, `card.jpg`, `card-640.jpg` are the title image; `tactics/play/faces.webp` is a sheet of 32 character portraits (192px cells, 4 across, 8 down) used in dialogue. `FACE` maps unit kinds to cells; `joshua2` and `caleb2` are the older Joshua and Caleb used in Chapters 3 and 4. A kind without a portrait falls back to the code-drawn sprite. The portrait pops in when the speaker changes (`setSpeaker(w,true)`). Board units are still drawn in code (`CH`). Features: 3-1 fords (tile `f`), 3-2 barricades (unit `barr`), 3-3 war tents (unit `tent`, `tents:[easy,hard]` turns between spawns), 3-4 walls `W` and `gate` units plus all three (20×11 map); 4-1 night + beacons (tile `B`, `G.beacons`), 4-2 oak woods (tile `F`), 4-3 banner posts (tile `A`, `G.banners`, `fear`), 4-4 boulders (`boulder`, `G.marks`) plus all three (20×11 map). Map size comes from each level's `map` (`W`, `H` are set in `setup`). Level goals (`goal`): `escape`, `rout`, `chief` (every boss), `hold` (protect the families for `hold` turns), `seize` (Caleb on tile `K`). `trumpet` levels: Eleazar's Trumpet uses the Cloud button; fighters next to Eleazar heal 3 HP a turn. `VET` gives Israel's fighters more stats in Chapters 3 and 4. `autoTurn()`/`aiAct()` can play the Israelites for tests. Story rules: Aaron and Hur do not appear after Chapter 2 (Aaron died at Mount Hor, Numbers 20), Og is the only giant (Deuteronomy 3:11), Sihon falls at Jahaz before Heshbon is taken, and only soldiers are fought. Bible quotes are KJV. Progress stays on the device (`localStorage` key `ssq_prog3`: `e`/`h` stars per level, `army` for Chapter 2, `army2` for Chapters 3 and 4; an old 8-level save is extended, not lost). Always add new levels at the end of `LEVELS`, `S.lv`, `EV` and `MIS`. The landing page `tactics/index.html` is written by `build.py`; 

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

## Bible Sabayan (live quiz on phones)

- `sabayan/play/index.html` is the host screen (setup, lobby with code and QR, question, answer, leaderboard, podium). `j/index.html` is the page players open on their phones (`laro.dunong.org/j`). `sabayan/index.html` (About page) and its two guides are written by `tools/build.py`.
- Live rooms run on the API (repo `dunong-basa`, `api/src/live.js`): one Cloudflare Durable Object per room, with one WebSocket per screen. The room keeps the clock and the scores, so phones cannot change them. A room is erased when the host ends it or after 3 hours with no activity.
- Scoring: right answer 500 to 1,000 points by speed, plus 50 for each right answer in a row after the first (up to 200). Team score = average of its members.
- Ready-made questions are read from `climb/play/bank.js` and the multiple-choice and true/false questions of `quizbee/play/bank.js`, so the monthly question updates of those games reach Sabayan too. Own questions are saved on the device and, with the shared account, online as game `sabayan`.
- `sabayan/title.jpg`, `title-640.jpg`, `thumb.jpg`, `og.jpg` are placeholder art made in code; replace them with real title art at the same sizes.
- Local test: site on port 8780, API with `wrangler dev --local --port 8787`; both pages use `127.0.0.1:8787` when opened from localhost.
