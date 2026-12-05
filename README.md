# Dunong Laro

Free Bible games for children and youth, live at https://laro.dunong.org. Served by GitHub Pages from the `main` branch (`CNAME` = laro.dunong.org).

## Pages

`tools/build.py` writes the home page, `shepherd-squad/index.html` (game landing page with the game in a frame), `guides/`, `privacy/`, `404.html`, `sitemap.xml` and `robots.txt`. After changing it, run `python3 tools/build.py` from this folder.

## English and Tagalog

Every page and the game have an English | Tagalog switch. Pages hold both texts (`class="l-en"` / `class="l-tl"`; in `build.py`, `T()` for inline text and `B()` for blocks) and CSS shows one. The choice is kept in `localStorage` as `dunongLaroLang` (default Tagalog) and shared between the pages and the game, even inside the frame. In the game, `TX(en, tl)` picks the text for instructions, buttons and messages; the story, lessons and Bible verses stay in English.

## The Shepherd Squad: Road to Zion

`shepherd-squad/play/index.html` is the whole game, one hand-written page (canvas game, no build step). Progress and best scores stay on the device (`localStorage`). Its title page links back to Dunong Laro.

Shared leaderboard: the game calls `https://api.dunong.org/v1/laro` (the Cloudflare Worker in the `dunong-basa` repo, table `game_scores`):

- `GET /scores?game=shepherd-squad&since=<ms>&stage=<0-3|all>`: top 400 scores. The game keeps one line per player (best score) and shows the top 10 for Today, This Week (from Monday), This Month and All-Time.
- `POST /scores`: saves a score (name, group, round, level, score). Limited to 60 saves an hour from one internet address.
- `POST /delete` with the Dunong admin key: removes an entry.

To remove entries, open https://laro.dunong.org/shepherd-squad/play/#admin once and type the Dunong admin key (the same `DUNONG_ADMIN_KEY` used for Dunong Basa). A ✕ then shows beside each leaderboard line on that device. Open `#admin` again and leave it empty to sign out.

If the API can't be reached, scores are saved on the device and the board shows that device's scores.

## Dunong sites strip

The "Bahagi ng Dunong" block before `</body>` links Balitang Panalo, Dunong Basa, Dunong Agapay and Dunong Laro. The same block is on all four sites; change it in all four repos together.
