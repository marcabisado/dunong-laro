"""Audience pages and Top 15 lists (added Dec 24, 2026). The games come from game_catalog.py.

search_guides.py calls build(sg) at its end and merges what it returns into its own GUIDES, PAGES,
CATEGORY, RELATED and LD_EXTRA, so build.py needs no change for a new list: add a spec to LISTS.
"""
from game_catalog import G, APPS, TOOLS

CHECKED = ('December 24, 2026', 'December 24, 2026')


def spec(slug, title, blurb, intro, games, table, tips, tools, verse, related, notes=None, buttons=None, list_h=None):
    return dict(slug=slug, title=title, blurb=blurb, intro=intro, games=games, table=table, tips=tips, tools=tools,
                verse=verse, related=related, notes=notes or {}, buttons=buttons, list_h=list_h)


LISTS = [
    # ------------------------------------------------------------------ audience pages
    spec('bible-games-para-sa-bata',
         ('Bible Games for Kids: 15 Games for Sunday School and Children’s Church', 'Bible Games para sa Bata: 15 Laro sa Sunday School at Children’s Church'),
         ('15 Bible games for kids ages 4 to 12, for Sunday School, children’s church and VBS: action games, review games and memory verse games with few props, plus free games for a phone or tablet.',
          '15 Bible games para sa batang 4 hanggang 12 taon, para sa Sunday School, children’s church at VBS: action games, review games at memory verse games na kaunti ang props, at libreng laro sa phone o tablet.'),
         ('<p>Here are <b>15 Bible games for kids</b> that Sunday School teachers already know and trust: Simon Says, Stop Dance, Hot Potato, Trip to Jerusalem and more, each with a small Bible twist and its Bible references. Most need no props. The list starts with moving games for the youngest and ends with review games for older kids and two free games for a phone or tablet.</p>',
          '<p>Narito ang <b>15 Bible games para sa bata</b> na kilala at subok na ng Sunday School teachers: Simon Says, Stop Dance, Hot Potato, Trip to Jerusalem at iba pa, bawat isa ay may kaunting Bible twist at Bible reference. Karamihan ay walang props. Nagsisimula ang listahan sa magagalaw na laro para sa pinakabata at nagtatapos sa review games para sa mas matanda at dalawang libreng laro sa phone o tablet.</p>'),
         ['leadersays', 'freeze', 'soundfx', 'arkpairs', 'hotpotato', 'jerusalem', 'bringme', 'tamaomali', 'fourcorners', 'tictactoe', 'cuptower', 'verseerase', 'pictionary', 'zion', 'camp'],
         (('A 45-minute Sunday School class', '45-minutong Sunday School class'), [
             ('0:00', 'Welcome and prayer; Simon Says, Bible Actions', 'Pagbati at panalangin; Simon Says, Bible Actions'),
             ('0:08', 'Bible story with Sound Effects', 'Bible story na may Sound Effects'),
             ('0:20', 'Memory verse with Disappearing Verse', 'Memory verse gamit ang Burahin ang Verse'),
             ('0:30', 'Review game: Tama o Mali Dash or Bible Tic-Tac-Toe', 'Review game: Tama o Mali Takbuhan o Bible Tic-Tac-Toe'),
             ('0:40', 'Closing prayer; a Training Camp worksheet to take home', 'Pangwakas na panalangin; Training Camp worksheet na iuuwi')]),
         [('Ages 4 to 6 do best with moving games of five minutes or less. Ages 7 to 12 enjoy team review games.', 'Pinakabagay sa edad 4 hanggang 6 ang magagalaw na laro na limang minuto o mas maikli. Gusto ng edad 7 hanggang 12 ang pa-team na review games.'),
          ('In knock-out games, let those who are “out” become judges or helpers, so no child just sits and watches.', 'Sa mga larong may na-a-out, gawing judge o helper ang na-out, para walang batang nakaupo lang at nanonood.'),
          ('Say the Bible reference each time, and let one child read the verse from a real Bible.', 'Banggitin ang Bible reference sa bawat pagkakataon, at ipabasa sa isang bata ang talata mula sa totoong Bible.'),
          ('For the screen games, use first names or nicknames only on the leaderboard.', 'Sa mga laro sa screen, first name o nickname lang ang gamitin sa leaderboard.')],
         ['bakbakan', 'camp', 'pictures', 'verse', 'id', 'cert'],
         ('“Train up a child in the way he should go: and when he is old, he will not depart from it.”', 'Proverbs 22:6'),
         ['bible-game-sa-vbs-at-sunday-school', 'group-games-sa-church', 'ligtas-na-online-games-para-sa-bata', 'top-15-games-family-day'],
         notes={'leadersays': ('Best for ages 4 to 7. Do every action with them.', 'Pinakabagay sa edad 4 hanggang 7. Sabayan sila sa bawat kilos.'),
                'fourcorners': ('Use the Easy questions on the trivia page.', 'Gamitin ang Easy na tanong sa trivia page.'),
                'verseerase': ('Memory Verse Maker gives the same steps as five ready images.', 'Ganito rin ang hakbang ng Memory Verse Maker, bilang limang ready na image.'),
                'zion': ('For a class contest, check the “Today” leaderboard at the end of the day.', 'Para sa contest ng klase, tingnan ang “Today” leaderboard sa dulo ng araw.')},
         buttons=[('/shepherd-squad/', '▶ Shepherd Squad games', '▶ Shepherd Squad games'), ('/training-camp/', 'Printable activities', 'Activities na puwedeng i-print')]),
    spec('icebreakers-sa-church',
         ('Church Icebreakers: 15 Games to Help a Group Get to Know Each Other', 'Icebreakers sa Church: 15 Laro para Magkakilala ang Grupo'),
         ('15 church icebreaker games for youth groups, cell groups, camps, retreats and fellowships, from big-room mixers to quiet circle games, with a guide to choosing by group size.',
          '15 icebreaker games sa church para sa youth group, cell group, camp, retreat at fellowship, mula pang-malaking grupo hanggang tahimik na laro sa bilog, may gabay sa pagpili ayon sa laki ng grupo.'),
         ('<p>A good icebreaker takes five to ten minutes, makes people say each other’s names, and puts no one on the spot. Here are <b>15 well-known icebreakers for church</b>, most with a small Bible twist. The first six get a big room moving; the rest work in a circle of chairs.</p>',
          '<p>Ang magandang icebreaker ay lima hanggang sampung minuto lang, napapabanggit sa mga tao ang pangalan ng isa’t isa, at walang napapahiya. Narito ang <b>15 kilalang icebreaker para sa church</b>, karamihan ay may kaunting Bible twist. Pampagalaw ng malaking grupo ang unang anim; pang-bilog na nakaupo ang iba.</p>'),
         ['biblepairs', 'arkpairs', 'humanbingo', 'boatsinking', 'lineup', 'blanket', 'initials', 'commonground', 'kumustahan', 'twotruths', 'categories', 'alphabet', 'guessleader', 'gratitude', 'favoriteverse'],
         (('Which icebreaker for which group', 'Aling icebreaker para sa aling grupo'), [
             ('30 or more people', 'Find Your Partner, Human Bingo, The Boat Is Sinking', 'Hanapin ang Kapareha, Human Bingo, The Boat Is Sinking'),
             ('10 to 30 people', 'Line Up Without Talking, Behind the Blanket, Speed Kumustahan', 'Pumila nang Walang Salita, Sino ang Nasa Likod ng Kumot, Speed Kumustahan'),
             ('5 to 15 people', 'Bible Initials, Two Truths and a Tale, Bible Categories', 'Bible Initials, Dalawang Totoo, Isang Kuwento, Bible Categories'),
             ('New people or visitors', 'What We Have in Common, Gratitude Round', 'Ano ang Pareho sa Atin, Pasasalamat Round'),
             ('Kids', 'Noah’s Ark Pairs, Guess the Leader', 'Noah’s Ark Pairs, Hulaan ang Leader')]),
         [('Stop while it is still fun. Ten minutes is enough.', 'Itigil habang masaya pa. Sapat na ang sampung minuto.'),
          ('Let people pass on a sharing question. Never force anyone to speak.', 'Hayaang mag-pass ang ayaw sumagot sa tanong na pang-share. Huwag pilitin ang sinuman na magsalita.'),
          ('Use name IDs on the first day, so the games can use names.', 'Gumamit ng name IDs sa unang araw, para magamit ang pangalan sa mga laro.'),
          ('Skip dares and games that pair boys and girls as couples.', 'Iwasan ang dares at ang laro na nagpapares sa lalaki at babae bilang couple.')],
         ['id', 'raffle', 'register'],
         ('“Wherefore receive ye one another, as Christ also received us to the glory of God.”', 'Romans 15:7'),
         ['group-games-sa-church', 'bible-games-para-sa-youth-fellowship', 'top-15-games-cell-group', 'top-15-games-church-camp']),
    spec('games-para-sa-ladies-fellowship',
         ('Games for Ladies’ Fellowship: 15 Games for Women’s Ministry', 'Games para sa Ladies’ Fellowship: 15 Laro para sa Women’s Ministry'),
         ('15 games for ladies’ fellowship and women’s ministry: Bible word games, song games, team games and quiet sharing games for all ages, with a 60-minute program.',
          '15 laro para sa ladies’ fellowship at women’s ministry: Bible word games, song games, team games at tahimik na sharing games para sa lahat ng edad, may 60-minutong program.'),
         ('<p>These <b>15 games for ladies’ fellowship</b> are ones women’s groups already use: listing the women of the Bible, song chains, verse puzzles and encouragement cards. Most can be played seated, so mothers with small children and older members can all join. Three of them are free games for the projector.</p>',
          '<p>Ang <b>15 larong ito para sa ladies’ fellowship</b> ay ginagamit na ng maraming women’s group: paglista ng mga babae sa Biblia, dugtungan ng kanta, verse puzzle at encouragement cards. Karamihan ay puwedeng laruin nang nakaupo, kaya kasali ang mga nanay na may maliit na anak at ang mas matatanda. Tatlo rito ay libreng laro sa projector.</p>'),
         ['womenofbible', 'biblepairs', 'songchain', 'booksbingo', 'buildverse', 'finishverse', 'whatsbook', 'bakbakan', 'sinoako', 'charades', 'puzzle', 'favoriteverse', 'gratitude', 'encourage', 'prayerpartner'],
         (('A 60-minute ladies’ fellowship', '60-minutong ladies’ fellowship'), [
             ('0:00', 'Welcome, prayer and Find Your Partner', 'Pagbati, panalangin at Hanapin ang Kapareha'),
             ('0:10', 'Name the Women in the Bible', 'Mga Babae sa Biblia'),
             ('0:20', 'Bible Bakbakan, 3 rounds', 'Bible Bakbakan, 3 round'),
             ('0:40', 'Short devotion, then Favorite Verse and Why', 'Maikling devotion, tapos Paboritong Verse at Bakit'),
             ('0:55', 'Encouragement Cards and closing prayer', 'Encouragement Cards at pangwakas na panalangin')]),
         [('Mix older and younger women in every team (Titus 2:3–5).', 'Paghaluin ang mas matanda at mas batang babae sa bawat team (Titus 2:3–5).'),
          ('Choose seated games when there are seniors, expectant mothers or mothers with babies.', 'Pumili ng larong nakaupo kapag may seniors, buntis o nanay na may baby.'),
          ('Keep sharing games kind: what is shared in the circle stays in the circle.', 'Panatilihing mabait ang sharing games: ang ibinahagi sa bilog ay mananatili sa bilog.'),
          ('End with prayer for one another, not only with prizes.', 'Tapusin sa panalangin para sa isa’t isa, hindi lang sa prizes.')],
         ['bakbakan', 'songs', 'verse', 'raffle', 'cert'],
         ('“Favour is deceitful, and beauty is vain: but a woman that feareth the LORD, she shall be praised.”', 'Proverbs 31:30'),
         ['icebreakers-sa-church', 'bible-quiz-para-sa-adults', 'group-games-sa-church', 'top-15-games-workers-retreat'],
         notes={'bakbakan': ('The ready-made questions include “Name a woman in the Bible.” Or survey the ladies during the week and play their own answers.', 'Kasama sa ready-made na tanong ang “Magbigay ng isang babae sa Biblia.” O i-survey ang ladies sa loob ng linggo at laruin ang sarili nilang sagot.'),
                'sinoako': ('Press Make your own to write clues about women of the Bible.', 'Pindutin ang Make your own para sumulat ng clues tungkol sa mga babae sa Biblia.'),
                'songchain': ('Hymns count. Let the older ladies lead the songs they know by heart.', 'Kasali ang hymns. Hayaang pangunahan ng mas matatanda ang mga kantang kabisado nila.')}),
    # ------------------------------------------------------------------ Top 15 by occasion
    spec('top-15-games-christmas-break',
         ('Top 15 Bible Games for Christmas Break', 'Top 15 Bible Games para sa Christmas Break'),
         ('15 Bible games for Christmas break: games for family nights at home, reunions and youth hangouts, and games the church can keep playing online while everyone is on vacation.',
          '15 Bible games para sa Christmas break: laro para sa family night sa bahay, reunion at youth hangout, at laro na tuloy na malalaro ng church online habang bakasyon ang lahat.'),
         ('<p>Christmas break means children at home, family reunions and a church family that is scattered for two weeks. These <b>15 Bible games for Christmas break</b> cover all three: five for the TV at home, five parlor games for the reunion, and five that each person can play on a phone, so the group stays connected until Sunday School starts again.</p>',
          '<p>Kapag Christmas break, nasa bahay ang mga bata, may family reunion, at hiwa-hiwalay ang church family nang dalawang linggo. Sakop ng <b>15 Bible games para sa Christmas break</b> ang tatlong iyon: lima para sa TV sa bahay, limang parlor game para sa reunion, at lima na malalaro ng bawat isa sa phone, para konektado pa rin ang grupo hanggang magbalik ang Sunday School.</p>'),
         ['bakbakan', 'henyo', 'sinoako', 'climb', 'emojibible', 'jerusalem', 'bringme', 'charades', 'songchain', 'sworddrill', 'paquiz', 'prayerpartner', 'zion', 'camp', 'tactics'],
         (('A plan for the two weeks', 'Plano para sa dalawang linggo'), [
             ('Every day', 'Tanong ng Araw in the group chat, answer at night', 'Tanong ng Araw sa group chat, sagot sa gabi'),
             ('Family night', 'Bible Bakbakan, then Bible Henyo', 'Bible Bakbakan, tapos Bible Henyo'),
             ('Reunion', 'Trip to Jerusalem, Bring Me and Bible Charades', 'Trip to Jerusalem, Bring Me at Bible Charades'),
             ('New Year’s Eve', 'Sword Drill and Sing a Song with the Word… before the Watch Night service', 'Sword Drill at Awit na may Salitang… bago ang Watch Night service'),
             ('Quiet afternoons', 'Road to Zion, Training Camp worksheets, Tactics', 'Road to Zion, Training Camp worksheets, Tactics')]),
         [('Read Luke 2:1–20 aloud at one of the family nights, before the games.', 'Basahin nang malakas ang Luke 2:1–20 sa isa sa mga family night, bago ang mga laro.'),
          ('Agree on screen time with the children before the break starts.', 'Pag-usapan ang screen time kasama ang mga bata bago magsimula ang break.'),
          ('For relatives who do not go to church, choose team games so no one is quizzed alone.', 'Para sa kamag-anak na hindi nagsisimba, pumili ng pa-team na laro para walang tinatanong nang mag-isa.')],
         ['paquiz', 'solo', 'camp', 'raffle', 'songs'],
         ('“Glory to God in the highest, and on earth peace, good will toward men.”', 'Luke 2:14'),
         ['christmas-party-games-sa-church', 'top-15-games-family-day', 'bible-quiz-sa-phone-para-sa-sarili', 'bible-games-para-sa-bata'],
         notes={'bakbakan': ('Tick the Christmas pack in Ready-made questions.', 'I-tick ang Christmas pack sa Ready-made questions.'),
                'songchain': ('Use Christmas words: joy, star, king, peace, born.', 'Gumamit ng Christmas words: joy, star, king, peace, born.'),
                'sworddrill': ('Christmas verses: Isaiah 9:6, Micah 5:2, Luke 2:10–11, John 1:14.', 'Christmas verses: Isaiah 9:6, Micah 5:2, Luke 2:10–11, John 1:14.'),
                'paquiz': ('Choose the Gospels category for questions about the life of Jesus.', 'Piliin ang Gospels category para sa tanong tungkol sa buhay ni Jesus.'),
                'zion': ('Run a break-long contest: the top score each week wins a small prize.', 'Gawing contest sa buong break: may maliit na prize ang top score bawat linggo.')}),
    spec('top-15-games-workers-retreat',
         ('Top 15 Games for a Church Workers’ Retreat', 'Top 15 Games para sa Workers’ Retreat ng Church'),
         ('15 games for a church workers’ retreat or leaders’ retreat: icebreakers, team-building games and Bible games that build unity among pastors, teachers, musicians and volunteers, with a one-day schedule.',
          '15 laro para sa workers’ retreat o leaders’ retreat ng church: icebreakers, team-building games at Bible games na nagpapatibay ng pagkakaisa ng pastors, teachers, musicians at volunteers, may one-day schedule.'),
         ('<p>A workers’ retreat is for rest, unity and a fresh heart for serving. Games help when they are short and end with a verse about serving together. Here are the <b>top 15 games for a church workers’ retreat</b>: four to open up the group, four that need teamwork, four Bible games, and three that end the day with encouragement and prayer.</p>',
          '<p>Ang workers’ retreat ay para sa pahinga, pagkakaisa at panibagong puso sa paglilingkod. Nakakatulong ang mga laro kapag maikli at nagtatapos sa talata tungkol sa sama-samang paglilingkod. Narito ang <b>top 15 games para sa workers’ retreat ng church</b>: apat na pampabukas ng grupo, apat na nangangailangan ng teamwork, apat na Bible game, at tatlong pangwakas ng araw na may encouragement at panalangin.</p>'),
         ['commonground', 'kumustahan', 'humanbingo', 'blanket', 'puzzle', 'guideme', 'buildverse', 'versematch', 'bakbakan', 'quizbee', 'sworddrill', 'songchain', 'testimony', 'encourage', 'prayerpartner'],
         (('A one-day retreat', 'One-day retreat'), [
             ('8:30', 'Arrival; draw Prayer Partner names; Human Bingo', 'Pagdating; bunutan ng Prayer Partner; Human Bingo'),
             ('9:00', 'Worship and first session', 'Worship at unang session'),
             ('10:30', 'One Body Puzzle, then talk about 1 Corinthians 12:12', 'One Body Puzzle, tapos pag-usapan ang 1 Corinthians 12:12'),
             ('1:00', 'Bible Bakbakan with the workers’ own survey answers', 'Bible Bakbakan gamit ang sagot ng workers sa survey'),
             ('3:00', 'Two-Minute Testimony in small groups', 'Two-Minute Testimony sa maliliit na grupo'),
             ('4:00', 'Encouragement Cards, Prayer Partner reveal and closing prayer', 'Encouragement Cards, pagpapakilala ng Prayer Partner at pangwakas na panalangin')]),
         [('Mix the ministries in every team, so musicians, teachers and ushers work together.', 'Paghaluin ang ministries sa bawat team, para magkakasama ang musicians, teachers at ushers.'),
          ('After each team game, ask one question: “What did this show us about serving together?”', 'Pagkatapos ng bawat team game, magtanong ng isa: “Ano ang ipinakita nito tungkol sa sama-sama nating paglilingkod?”'),
          ('Keep games to a small part of the day. Rest and prayer are the point.', 'Maliit na bahagi lang ng araw ang mga laro. Pahinga at panalangin ang punto.')],
         ['register', 'id', 'bakbakan', 'raffle', 'cert'],
         ('“For we are labourers together with God: ye are God’s husbandry, ye are God’s building.”', '1 Corinthians 3:9'),
         ['icebreakers-sa-church', 'top-15-games-church-camp', 'bible-quiz-para-sa-adults', 'games-para-sa-ladies-fellowship'],
         notes={'bakbakan': ('A week before, survey the workers on their phones with questions about church life, then play their own answers.', 'Isang linggo bago, i-survey ang workers sa phone nila gamit ang tanong tungkol sa buhay-church, tapos laruin ang sarili nilang sagot.'),
                'puzzle': ('Give each ministry one bag of pieces.', 'Bigyan ang bawat ministry ng isang supot ng piraso.'),
                'guideme': ('Pair a new worker with a long-time worker.', 'Ipares ang bagong worker sa matagal nang worker.')}),
    spec('top-15-games-church-camp',
         ('Top 15 Camp Games for Youth Camp and Church Camp', 'Top 15 Camp Games para sa Youth Camp at Church Camp'),
         ('15 camp games for youth camp, church camp and summer camp: big outdoor team games, relays, team-building games and Bible game nights for the projector, with a camp-day schedule.',
          '15 camp games para sa youth camp, church camp at summer camp: malalaking outdoor team games, relays, team-building games at Bible game night sa projector, may schedule ng isang araw sa camp.'),
         ('<p>Camp has room to run and whole days to fill. Here are the <b>top 15 camp games</b> for church: two big games for the afternoon, five relays and team-building games for the field, four Bible skill games, and three game-show games for the evening. Keep the same teams all camp and add up the points each night.</p>',
          '<p>Sa camp, may lugar para tumakbo at buong araw na pupunuin. Narito ang <b>top 15 camp games</b> para sa church: dalawang malaking laro sa hapon, limang relay at team-building game sa field, apat na Bible skill game, at tatlong game-show na laro sa gabi. Panatilihin ang parehong teams sa buong camp at pagsamahin ang points gabi-gabi.</p>'),
         ['amazingrace', 'scavenger', 'calamansi', 'longestline', 'boatsinking', 'guideme', 'humanknot', 'sworddrill', 'verserelay', 'booksrelay', 'cuptower', 'charades', 'bakbakan', 'henyo', 'quizbee'],
         (('One day at camp', 'Isang araw sa camp'), [
             ('6:30', 'Morning devotion, then The Boat Is Sinking as a wake-up game', 'Morning devotion, tapos The Boat Is Sinking bilang pampagising'),
             ('10:00', 'Session; Sword Drill on the session’s verses', 'Session; Sword Drill gamit ang verses ng session'),
             ('3:00', 'Amazing Race, Bible Stations', 'Amazing Race, Bible Stations'),
             ('4:30', 'Free time and wash-up', 'Free time at paliligo'),
             ('7:30', 'Game night: Bible Bakbakan, then Bible Henyo', 'Game night: Bible Bakbakan, tapos Bible Henyo'),
             ('9:00', 'Evening service', 'Evening service')]),
         [('Check the field first. Have water, shade and a first-aid kit ready, and stop running games in strong heat.', 'Suriin muna ang field. Maghanda ng tubig, lilim at first-aid kit, at itigil ang takbuhan kapag sobrang init.'),
          ('For games with holding hands or close contact, form separate groups for boys and girls.', 'Sa mga larong may hawakan ng kamay o dikitan, hiwalay ang grupo ng lalaki at babae.'),
          ('Give every camper a job in the team: runner, reader, writer, encourager.', 'Bigyan ng tungkulin sa team ang bawat camper: runner, reader, writer, encourager.'),
          ('Give points for teamwork and kindness too, not only for winning.', 'Magbigay rin ng points sa teamwork at kabaitan, hindi lang sa panalo.')],
         ['register', 'id', 'raffle', 'cert', 'verse'],
         ('“But they that wait upon the LORD shall renew their strength; they shall mount up with wings as eagles; they shall run, and not be weary; and they shall walk, and not faint.”', 'Isaiah 40:31'),
         ['bible-games-para-sa-youth-fellowship', 'icebreakers-sa-church', 'group-games-sa-church', 'top-15-games-workers-retreat'],
         notes={'amazingrace': ('Use five other games from this list as the stations.', 'Gamitin ang limang ibang laro sa listahang ito bilang stations.'),
                'sworddrill': ('Use the verses of the camp theme, so campers hear them again.', 'Gamitin ang verses ng camp theme, para marinig ulit ng campers.'),
                'bakbakan': ('Survey the campers on the first night about camp life and play their answers on the last night.', 'I-survey ang campers sa unang gabi tungkol sa buhay-camp at laruin ang sagot nila sa huling gabi.')}),
    spec('top-15-games-family-day',
         ('Top 15 Games for Church Family Day', 'Top 15 Games para sa Church Family Day'),
         ('15 games for a church family day or family reunion that kids, parents and grandparents can play together: Pinoy parlor games with Bible clues, relays and game-show games, with a two-hour program.',
          '15 laro para sa church family day o family reunion na malalaro nang magkakasama ng kids, magulang at lolo’t lola: Pinoy parlor games na may Bible clues, relays at game-show na laro, may two-hour na program.'),
         ('<p>On family day, the best games put a child, a parent and a grandparent on the same team. Here are the <b>top 15 games for a church family day</b>: five Pinoy parlor games everyone already knows, five relays and acting games, and five for the stage or projector.</p>',
          '<p>Sa family day, ang pinakamagandang laro ay ang nagsasama sa bata, magulang at lolo o lola sa iisang team. Narito ang <b>top 15 games para sa church family day</b>: limang Pinoy parlor game na kilala na ng lahat, limang relay at acting game, at lima para sa stage o projector.</p>'),
         ['bringme', 'boatsinking', 'jerusalem', 'arkpairs', 'hotpotato', 'calamansi', 'longestline', 'whisper', 'charades', 'pictionary', 'tamaomali', 'bakbakan', 'henyo', 'sinoako', 'songchain'],
         (('A two-hour family day program', 'Two-hour na program ng family day'), [
             ('0:00', 'Welcome and prayer; Noah’s Ark Pairs to form teams', 'Pagbati at panalangin; Noah’s Ark Pairs para mabuo ang teams'),
             ('0:15', 'Bring Me and The Boat Is Sinking', 'Bring Me at The Boat Is Sinking'),
             ('0:35', 'Calamansi Relay and Longest Line', 'Calamansi Relay at Longest Line'),
             ('1:00', 'Bible Bakbakan, family against family', 'Bible Bakbakan, pamilya laban sa pamilya'),
             ('1:30', 'Short message, prayer for families, prizes and food', 'Maikling mensahe, panalangin para sa mga pamilya, prizes at kainan')]),
         [('Build teams of whole families, or mix families so new ones meet others.', 'Gawing team ang buong pamilya, o paghaluin ang mga pamilya para makilala ng bago ang iba.'),
          ('Give lolo and lola a role: judge, timekeeper or team captain.', 'Bigyan ng papel sina lolo at lola: judge, timekeeper o team captain.'),
          ('Start with the games for the youngest children, while they still have energy.', 'Simulan sa laro ng pinakabata, habang may lakas pa sila.')],
         ['bakbakan', 'raffle', 'id', 'cert', 'pictures'],
         ('“As for me and my house, we will serve the LORD.”', 'Joshua 24:15'),
         ['group-games-sa-church', 'bible-games-para-sa-bata', 'top-15-games-christmas-break', 'top-15-games-church-anniversary'],
         notes={'bakbakan': ('Use the Kids filter so the children can answer too.', 'Gamitin ang Kids filter para makasagot din ang mga bata.'),
                'calamansi': ('Let small children carry the spoon by hand.', 'Hayaang hawakan ng maliliit na bata ang kutsara.')}),
    spec('top-15-games-church-anniversary',
         ('Top 15 Games for a Church Anniversary and Fellowship', 'Top 15 Games para sa Church Anniversary at Fellowship'),
         ('15 games for a church anniversary, thanksgiving or fellowship night: game-show Bible games for the projector, song games, mixers and Pinoy parlor games for all ages, with a 90-minute program.',
          '15 laro para sa church anniversary, thanksgiving o fellowship night: game-show na Bible games sa projector, song games, mixers at Pinoy parlor games para sa lahat ng edad, may 90-minutong program.'),
         ('<p>An anniversary fellowship brings together members of all ages, former members and guests. Here are the <b>top 15 games for a church anniversary</b>: four game-show games for the stage, three song and Bible games, four mixers so old and new members meet, and four parlor games to close.</p>',
          '<p>Sa anniversary fellowship, magkakasama ang members ng lahat ng edad, dating members at mga bisita. Narito ang <b>top 15 games para sa church anniversary</b>: apat na game-show na laro sa stage, tatlong song at Bible game, apat na mixer para magkakilala ang luma at bagong members, at apat na parlor game na pangwakas.</p>'),
         ['bakbakan', 'quizbee', 'climb', 'henyo', 'songchain', 'whatsbook', 'sworddrill', 'humanbingo', 'biblepairs', 'categories', 'alphabet', 'jerusalem', 'bringme', 'longestline', 'paquiz'],
         (('A 90-minute anniversary fellowship', '90-minutong anniversary fellowship'), [
             ('0:00', 'Welcome and prayer; Human Bingo while people arrive', 'Pagbati at panalangin; Human Bingo habang dumarating ang mga tao'),
             ('0:15', 'Bible Bakbakan with the church’s own survey answers', 'Bible Bakbakan gamit ang sagot ng church sa survey'),
             ('0:40', 'Sing a Song with the Word…, by age group', 'Awit na may Salitang…, ayon sa age group'),
             ('0:55', 'Bible Climb with one contestant from each ministry', 'Bible Climb na may isang contestant mula sa bawat ministry'),
             ('1:15', 'Thanksgiving testimonies, prayer, awards and food', 'Thanksgiving testimonies, panalangin, awards at kainan')]),
         [('Form teams by mixing ages and ministries, so the games bring the church together.', 'Bumuo ng teams na halo-halo ang edad at ministry, para mapagsama ng mga laro ang church.'),
          ('Seat guests and former members with a host family.', 'Paupuin ang mga bisita at dating members kasama ng isang host family.'),
          ('Give thanks first: read Psalm 126:3 before the games begin.', 'Magpasalamat muna: basahin ang Psalm 126:3 bago magsimula ang mga laro.')],
         ['bakbakan', 'paquiz', 'raffle', 'cert', 'songs'],
         ('“The LORD hath done great things for us; whereof we are glad.”', 'Psalm 126:3'),
         ['group-games-sa-church', 'top-15-games-family-day', 'bible-family-feud-questions-na-may-sagot', 'bible-quiz-para-sa-adults'],
         notes={'bakbakan': ('Two weeks before, survey the church about its own life, then play the church’s answers.', 'Dalawang linggo bago, i-survey ang church tungkol sa sarili nitong buhay, tapos laruin ang sagot ng church.'),
                'paquiz': ('Post a Bible question a day in the church FB group during the week before the anniversary.', 'Mag-post ng isang Bible question bawat araw sa church FB group sa linggo bago ang anniversary.'),
                'climb': ('Pick one contestant from each ministry or age group.', 'Pumili ng isang contestant mula sa bawat ministry o age group.')}),
    spec('top-15-games-cell-group',
         ('Top 15 Games for Cell Groups and Bible Study', 'Top 15 Games para sa Cell Group at Bible Study'),
         ('15 short games for cell groups, care groups and home Bible studies of 5 to 15 people: seated icebreakers, Bible review games and sharing games with no props, with a four-week plan.',
          '15 maiikling laro para sa cell group, care group at home Bible study na 5 hanggang 15 tao: icebreakers na nakaupo, Bible review games at sharing games na walang props, may four-week na plano.'),
         ('<p>A cell group meets in a living room, so the games must be short, seated and quiet enough for the neighbors. Here are the <b>top 15 games for cell groups and Bible study</b>: five openers, five Bible games that take five to ten minutes, and five that help the group share and pray.</p>',
          '<p>Sa sala nagkikita ang cell group, kaya dapat maikli, nakaupo at hindi maingay para sa kapitbahay ang mga laro. Narito ang <b>top 15 games para sa cell group at Bible study</b>: limang pambungad, limang Bible game na lima hanggang sampung minuto, at lima na tumutulong sa grupo na magbahagi at manalangin.</p>'),
         ['initials', 'twotruths', 'commonground', 'categories', 'alphabet', 'finishverse', 'whatsbook', 'sworddrill', 'whisper', 'sinoako', 'verseerase', 'gratitude', 'favoriteverse', 'encourage', 'paquiz'],
         (('A four-week plan', 'Four-week na plano'), [
             ('Week 1', 'Opener: Bible Initials. After the lesson: Gratitude Round', 'Pambungad: Bible Initials. Pagkatapos ng lesson: Pasasalamat Round'),
             ('Week 2', 'Opener: Bible Categories. After the lesson: Disappearing Verse', 'Pambungad: Bible Categories. Pagkatapos ng lesson: Burahin ang Verse'),
             ('Week 3', 'Opener: Finish the Verse. After the lesson: Favorite Verse and Why', 'Pambungad: Tapusin ang Verse. Pagkatapos ng lesson: Paboritong Verse at Bakit'),
             ('Week 4', 'Opener: Bible Sino Ako? on a phone. After the lesson: Encouragement Cards', 'Pambungad: Bible Sino Ako? sa phone. Pagkatapos ng lesson: Encouragement Cards')]),
         [('One game per meeting is enough. The lesson and prayer are the main part.', 'Sapat na ang isang laro bawat meeting. Ang lesson at panalangin ang pangunahing bahagi.'),
          ('Pick a game that points to the night’s passage.', 'Pumili ng larong tumuturo sa passage ng gabi.'),
          ('Between meetings, keep the group talking with a Bible question in the group chat.', 'Sa pagitan ng meetings, panatilihing nag-uusap ang grupo gamit ang Bible question sa group chat.')],
         ['paquiz', 'verse', 'solo'],
         ('“For where two or three are gathered together in my name, there am I in the midst of them.”', 'Matthew 18:20'),
         ['icebreakers-sa-church', 'bible-quiz-para-sa-adults', 'bible-quiz-sa-phone-para-sa-sarili', 'bible-tanong-ng-araw-posting-plan'],
         notes={'sinoako': ('A phone is enough for a small group: pass it around or cast it to the TV.', 'Sapat na ang phone sa maliit na grupo: ipasa-pasa o i-cast sa TV.'),
                'paquiz': ('Post the question two days before the meeting and talk about the answer when you meet.', 'I-post ang tanong dalawang araw bago ang meeting at pag-usapan ang sagot pagkikita.')}),
]

ADULT_GAMES = ['quizbee', 'climb', 'bakbakan', 'sworddrill', 'finishverse', 'whatsbook', 'versematch', 'categories', 'booksbingo', 'paquiz']
ADULT_SLUG = 'bible-quiz-para-sa-adults'
HUB_SLUG = 'top-15-church-games'
OCCASIONS = ['top-15-games-christmas-break', 'top-15-games-workers-retreat', 'top-15-games-church-camp', 'top-15-games-family-day', 'top-15-games-church-anniversary', 'top-15-games-cell-group']
GROUPS = ['bible-games-para-sa-bata', 'bible-games-para-sa-youth-fellowship', 'games-para-sa-ladies-fellowship', ADULT_SLUG, 'icebreakers-sa-church', 'group-games-sa-church', 'christmas-party-games-sa-church']


def build(sg):
    E, D = sg.E, sg.D
    SITE = 'https://laro.dunong.org'

    def last(L):
        return '<p><small>' + (f'Last checked: {CHECKED[0]}. Verses quoted from the King James Version.', f'Huling na-check: {CHECKED[1]}. Ang mga talata ay mula sa King James Version.')[L] + '</small></p>'

    def game(key, rank, L, note=None):
        x = G[key]
        h = f'<section class="gm" id="{key}"><h3><span class="rk">{rank}</span>{E(x["name"][L])}</h3>'
        h += f'<ul class="chips"><li>👥 {E(x["players"][L])}</li><li>⏱ {E(x["time"][L])}</li><li>🧰 {E(x["props"][L])}</li></ul>'
        h += f'<p>{E(x["how"][L])}</p>'
        if note:
            h += f'<p class="why">{E(note[L])}</p>'
        links = []
        if x['app']:
            u, en, tl = APPS[x['app']]
            links.append(f'<a href="{u}">{(en, tl)[L]} →</a>')
        if x['more']:
            links.append(f'<a href="/guides/{x["more"]}/">{("Questions and full rules", "Tanong at buong rules")[L]} →</a>')
        if links:
            h += '<p class="app">' + ' &nbsp;·&nbsp; '.join(links) + '</p>'
        if x['base']:
            h += f'<p><small>{("Based on", "Batay sa")[L]}: {E(x["base"][L])}.</small></p>'
        return h + '</section>'

    def toc(keys, L):
        return '<ol class="toc noprint">' + ''.join(f'<li><a href="#{k}">{E(G[k]["name"][L])}</a></li>' for k in keys) + '</ol>'

    def tools_box(keys, L):
        return (f'<h2>{("Dunong tools that help", "Dunong tools na makakatulong")[L]}</h2><ul>'
                + ''.join(f'<li><a href="{TOOLS[k][0]}"><b>{E(TOOLS[k][1])}</b></a>: {E(TOOLS[k][2 + L])}</li>' for k in keys) + '</ul>')

    def refs(keys, L):
        seen, out = set(), []
        for k in keys:
            for r in [r.strip() for r in G[k]['refs'].split(';') if r.strip()]:
                if r not in seen:
                    seen.add(r)
                    out.append(r)
        return f'<h2>Bible references</h2><p>{E("; ".join(out))}</p>' if out else ''

    def table(t, L):
        head, rows = t
        return (f'<h2>{E(head[L])}</h2><table><tbody>'
                + ''.join(f'<tr><td><b>{E(r[0])}</b></td><td>{E(r[1 + L])}</td></tr>' for r in rows) + '</tbody></table>')

    titles = {}

    def related(slugs, L):
        return (f'<h2>{("More lists and games", "Iba pang listahan at laro")[L]}</h2><ul>'
                + ''.join(f'<li><a href="/guides/{s}/">{E(titles[s][L])}</a></li>' for s in slugs if s in titles)
                + f'<li><a href="/guides/{HUB_SLUG}/">{("All Top 15 lists", "Lahat ng Top 15 list")[L]}</a></li></ul>')

    def list_page(p, L):
        btn = p['buttons'] or [('/#bible-games', '▶ Open the free Bible games', '▶ Buksan ang libreng Bible games'), (f'/guides/{HUB_SLUG}/', 'All Top 15 lists', 'Lahat ng Top 15 list')]
        h = p['intro'][L]
        h += f'<h2>{("The 15 games", "Ang 15 laro")[L]}</h2>' + toc(p['games'], L)
        h += '<p>' + ''.join(f'<a class="btn{" alt" if i else ""}" href="{b[0]}">{b[1 + L]}</a>' for i, b in enumerate(btn)) + '</p>'
        h += sg.print_tools(L, False)
        h += ''.join(game(k, i + 1, L, p['notes'].get(k)) for i, k in enumerate(p['games']))
        h += table(p['table'], L)
        h += f'<h2>{("Tips for the host", "Tips para sa host")[L]}</h2><ul>' + ''.join(f'<li>{E(t[L])}</li>' for t in p['tips']) + '</ul>'
        h += tools_box(p['tools'], L) + related(p['related'], L) + refs(p['games'], L) + last(L)
        return h + f'<div class="verse">{p["verse"][0]} ({p["verse"][1]})</div>'

    # ---- adults: quiz questions from the Quiz Bee bank, then ten games
    n_adult = sum(len(v) for v in D['adult'].values()) + len(D['finish'])

    def adult_page(L):
        t = lambda en, tl: (en, tl)[L]
        n1, n2 = len(D['adult']['average']), len(D['adult']['difficult'])
        h = t(f'<p>Adults enjoy a quiz that makes them think. Here are <b>{n_adult} Bible quiz questions for adults with answers and Bible references</b>: {n1} Average, {n2} Difficult and {len(D["finish"])} “finish the verse” items, followed by ten games that work well with adult classes, Bible studies and fellowships. Every answer has its verse, so the group can open the Bible and check.</p>',
              f'<p>Gusto ng adults ang quiz na pinag-iisipan. Narito ang <b>{n_adult} Bible quiz questions para sa adults na may sagot at Bible reference</b>: {n1} Average, {n2} Difficult at {len(D["finish"])} “tapusin ang verse”, kasunod ang sampung laro na bagay sa adult class, Bible study at fellowship. May talata ang bawat sagot, kaya mabubuksan ng grupo ang Bible para i-check.</p>')
        h += t('<p><a class="btn" href="/quizbee/">▶ Play on the projector</a><a class="btn alt" href="/guides/bible-quiz-bee-questions-na-may-sagot/">60 more questions</a></p>',
               '<p><a class="btn" href="/quizbee/">▶ Laruin sa projector</a><a class="btn alt" href="/guides/bible-quiz-bee-questions-na-may-sagot/">60 pang tanong</a></p>')
        h += sg.print_tools(L)
        h += t('<p class="noprint"><small>Tap <b>📲 Post this in your FB group</b> under a question to open it in Bible Pa-Quiz as a ready question photo, with the answer photo for later.</small></p>',
               '<p class="noprint"><small>I-tap ang <b>📲 I-post ito sa FB group</b> sa ilalim ng tanong para buksan ito sa Bible Pa-Quiz bilang ready na Tanong photo, may Sagot photo para mamaya.</small></p>')
        h += f'<h2>Average ({n1})</h2>' + sg.quiz_list(D['adult']['average'], L, 1)
        h += f'<h2>Difficult ({n2})</h2>' + sg.quiz_list(D['adult']['difficult'], L, n1 + 1)
        h += f'<h2>{t("Finish the verse", "Tapusin ang verse")} ({len(D["finish"])})</h2>' + sg.quiz_list(D['finish'], L, n1 + n2 + 1)
        h += f'<h2>{t("10 Bible games for adults", "10 Bible games para sa adults")}</h2>' + toc(ADULT_GAMES, L)
        h += ''.join(game(k, i + 1, L) for i, k in enumerate(ADULT_GAMES))
        h += t('<h2>Tips for an adult quiz</h2><ul><li>Play in teams of three or four, so no one is quizzed alone and newer believers can learn from the others.</li><li>Give thinking time: 30 seconds for Average and 60 seconds for Difficult.</li><li>After each answer, have someone read the verse aloud. The reading teaches more than the score.</li><li>Accept an answer as it is written in the team’s own Bible translation.</li></ul>',
               '<h2>Tips para sa quiz ng adults</h2><ul><li>Maglaro nang pa-team na tatlo o apat, para walang tinatanong nang mag-isa at matuto ang mas bagong mananampalataya sa iba.</li><li>Bigyan ng oras mag-isip: 30 segundo sa Average at 60 segundo sa Difficult.</li><li>Pagkatapos ng bawat sagot, ipabasa nang malakas ang talata. Mas nakakapagturo ang pagbasa kaysa sa score.</li><li>Tanggapin ang sagot ayon sa pagkakasulat nito sa Bible translation ng team.</li></ul>')
        h += tools_box(['paquiz', 'solo', 'bakbakan', 'verse', 'cert'], L)
        h += related(['bible-quiz-bee-questions-na-may-sagot', 'bible-trivia-questions-tagalog', 'games-para-sa-ladies-fellowship', 'top-15-games-cell-group'], L)
        h += last(L)
        return h + '<div class="verse">“These were more noble than those in Thessalonica, in that they received the word with all readiness of mind, and searched the scriptures daily, whether those things were so.” (Acts 17:11)</div>'

    guides = []
    for p in LISTS:
        titles[p['slug']] = p['title']
        guides.append((p['slug'], p['title'][0], p['title'][1], p['blurb'][0], p['blurb'][1]))
    adult_title = (f'Bible Quiz for Adults: {n_adult} Questions with Answers and 10 Games', f'Bible Quiz para sa Adults: {n_adult} Tanong na may Sagot at 10 Laro')
    titles[ADULT_SLUG] = adult_title
    guides.insert(3, (ADULT_SLUG, adult_title[0], adult_title[1],
                      f'{n_adult} Bible quiz questions for adults with answers and references (Average, Difficult and finish the verse), plus 10 Bible games for adult classes, Bible studies and fellowships.',
                      f'{n_adult} Bible quiz questions para sa adults na may sagot at reference (Average, Difficult at tapusin ang verse), at 10 Bible games para sa adult class, Bible study at fellowship.'))
    hub_title = ('Top 15 Church Games by Occasion and by Group', 'Top 15 Church Games ayon sa Okasyon at Grupo')
    titles[HUB_SLUG] = hub_title
    # titles of the older guides these pages link to
    for s, te, tt, _, _ in sg.GUIDES + getattr(sg, 'OLDER', []):
        titles.setdefault(s, (te, tt))

    def hub_page(L):
        t = lambda en, tl: (en, tl)[L]
        blurbs = {g[0]: (g[3], g[4]) for g in guides + sg.GUIDES}

        def cards(slugs):
            return '<ul>' + ''.join(f'<li><a href="/guides/{s}/"><b>{E(titles[s][L])}</b></a><br>{E(blurbs[s][L])}</li>' for s in slugs if s in titles and s in blurbs) + '</ul>'
        # every game, with the first list it is on
        where = {}
        for p in LISTS:
            for k in p['games']:
                where.setdefault(k, p['slug'])
        for k in ADULT_GAMES:
            where.setdefault(k, ADULT_SLUG)
        az = sorted(where, key=lambda k: G[k]['name'][L].lower())
        h = t(f'<p>Planning a church event and need games fast? Pick the occasion or the group below. Each list has <b>15 well-known games</b> with players, time, props, how to play and Bible references, plus a ready program. The games are classics that churches already play, with a small Bible twist, and our free Bible games for the projector where they fit.</p>',
              f'<p>Nagpaplano ng church event at kailangan agad ng laro? Piliin sa ibaba ang okasyon o ang grupo. May <b>15 kilalang laro</b> ang bawat listahan, kasama ang players, oras, props, paano laruin at Bible references, at may ready na program. Mga classic na laro ito na nilalaro na ng mga church, may kaunting Bible twist, at kasama ang libre naming Bible games sa projector kung saan bagay.</p>')
        h += t('<p><a class="btn" href="/#bible-games">▶ Open the free Bible games</a><a class="btn alt" href="/guides/">All guides</a></p>',
               '<p><a class="btn" href="/#bible-games">▶ Buksan ang libreng Bible games</a><a class="btn alt" href="/guides/">Lahat ng guides</a></p>')
        h += f'<h2>{t("Top 15 games by occasion", "Top 15 games ayon sa okasyon")}</h2>' + cards(OCCASIONS)
        h += f'<h2>{t("Games by group", "Laro ayon sa grupo")}</h2>' + cards(GROUPS)
        h += f'<h2>{t("All " + str(len(az)) + " games, A to Z", "Lahat ng " + str(len(az)) + " laro, A hanggang Z")}</h2><ol class="toc">' + ''.join(
            f'<li><a href="/guides/{where[k]}/#{k}">{E(G[k]["name"][L])}</a></li>' for k in az) + '</ol>'
        h += t('<h2>How these lists were made</h2><p>We did not invent new games. Each one is a game that churches, schools and Filipino families already play, such as Bring Me, The Boat Is Sinking, Trip to Jerusalem, Sword Drill and Charades. We added only a Bible example, a verse to read, or a link to a free tool, and we left out dares and games that pair boys and girls as couples. Every Bible item has its reference.</p>',
               '<h2>Paano ginawa ang mga listahang ito</h2><p>Hindi kami nag-imbento ng bagong laro. Bawat isa ay larong nilalaro na ng mga church, school at pamilyang Pinoy, gaya ng Bring Me, The Boat Is Sinking, Trip to Jerusalem, Sword Drill at Charades. Dinagdagan lang namin ng halimbawa mula sa Biblia, talatang babasahin, o link sa libreng tool, at inalis ang dares at ang laro na nagpapares sa lalaki at babae bilang couple. May reference ang bawat Bible item.</p>')
        h += last(L)
        return h + '<div class="verse">“Behold, how good and how pleasant it is for brethren to dwell together in unity!” (Psalm 133:1)</div>'

    guides.insert(0, (HUB_SLUG, hub_title[0], hub_title[1],
                      'Top 15 game lists for church events: Christmas break, workers’ retreat, camp, family day, anniversary and cell group, plus lists for kids, youth, ladies and adults.',
                      'Top 15 game lists para sa church events: Christmas break, workers’ retreat, camp, family day, anniversary at cell group, at listahan para sa kids, youth, ladies at adults.'))

    pages = {p['slug']: (list_page(p, 0), list_page(p, 1)) for p in LISTS}
    pages[ADULT_SLUG] = (adult_page(0), adult_page(1))
    pages[HUB_SLUG] = (hub_page(0), hub_page(1))

    category = {HUB_SLUG: 'top15', ADULT_SLUG: 'who'}
    for p in LISTS:
        category[p['slug']] = 'top15' if p['slug'].startswith('top-15') else 'who'
    rel = {p['slug']: p['related'] + [HUB_SLUG] for p in LISTS}
    rel[ADULT_SLUG] = ['bible-quiz-bee-questions-na-may-sagot', 'bible-trivia-questions-tagalog', 'games-para-sa-ladies-fellowship', HUB_SLUG]
    rel[HUB_SLUG] = OCCASIONS[:4]

    def item_list(name, keys, slug):
        return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "numberOfItems": len(keys),
                "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": G[k]['name'][0], "url": f'{SITE}/guides/{slug}/#{k}'} for i, k in enumerate(keys)]}
    ld = {p['slug']: [item_list(p['title'][0], p['games'], p['slug'])] for p in LISTS}
    ld[HUB_SLUG] = [{"@context": "https://schema.org", "@type": "ItemList", "name": hub_title[0], "numberOfItems": len(OCCASIONS + GROUPS),
                     "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": titles[s][0], "url": f'{SITE}/guides/{s}/'} for i, s in enumerate(OCCASIONS + GROUPS)]}]
    return guides, pages, category, rel, ld
