"""The game catalog behind the audience pages and the Top 15 lists (added Dec 24, 2026).

Owner's rule for these pages: no games made up from scratch. Every game here is a well-known game
(a classic church game, a Pinoy parlor game, or one of our own Bible games), changed only a little:
a Bible example, a verse, or a link to one of our apps. "base" says which known game it is.

Each game: name, players, time, props, how (all as (English, Tagalog)), refs (the Bible references it uses),
and optional app (key in APPS) and more (a guide slug with questions or full rules).
Follow README: doctrine rule, every Bible item has a reference, Bible names in English, no "mga" before an English plural.
"""

AG = 'https://agapay.dunong.org'
# Our apps and tools that a game or a page can point to: key -> (url, English label, Tagalog label)
APPS = {
    'bakbakan': ('/bakbakan/', 'Play it free in Bible Bakbakan', 'Laruin nang libre sa Bible Bakbakan'),
    'quizbee': ('/quizbee/', 'Play it free in Bible Quiz Bee', 'Laruin nang libre sa Bible Quiz Bee'),
    'climb': ('/climb/', 'Play it free in Bible Climb', 'Laruin nang libre sa Bible Climb'),
    'henyo': ('/henyo/', 'Play it free in Bible Henyo', 'Laruin nang libre sa Bible Henyo'),
    'sinoako': ('/sinoako/', 'Play it free in Bible Sino Ako?', 'Laruin nang libre sa Bible Sino Ako?'),
    'paquiz': ('/pa-quiz/', 'Make the post in Bible Pa-Quiz', 'Gawin ang post sa Bible Pa-Quiz'),
    'zion': ('/shepherd-squad/', 'Play Shepherd Squad: Road to Zion', 'Laruin ang Shepherd Squad: Road to Zion'),
    'camp': ('/training-camp/', 'Open Shepherd Squad: Training Camp', 'Buksan ang Shepherd Squad: Training Camp'),
    'tactics': ('/tactics/', 'Play Shepherd Squad: Tactics', 'Laruin ang Shepherd Squad: Tactics'),
    'sworddrill': ('/quizbee/', 'Use the Sword Drill round in Bible Quiz Bee', 'Gamitin ang Sword Drill round ng Bible Quiz Bee'),
    'verse': (AG + '/memory-verse/', 'Make the verse images in Memory Verse Maker', 'Gawin ang verse images sa Memory Verse Maker'),
    'songs': (AG + '/songs/', 'Find song lyrics in Awitan', 'Hanapin ang lyrics sa Awitan'),
    'pictures': (AG + '/bible-illustrations/', 'Show the story with Bible Illustrations for Kids', 'Ipakita ang kuwento gamit ang Bible Illustrations for Kids'),
}
# Tools listed in a page's "Dunong tools that help" box: key -> (url, name, English line, Tagalog line)
TOOLS = {
    'raffle': (AG + '/raffle/', 'Raffle Draw Maker', 'Draw names for teams, turns and prizes on the TV.', 'Bunutin sa TV ang pangalan para sa teams, turn at prizes.'),
    'id': (AG + '/id/', 'ID Maker', 'Print name IDs so everyone can call each other by name.', 'Mag-print ng name IDs para matawag ng lahat ang isa’t isa sa pangalan.'),
    'cert': (AG + '/certificate/', 'Certificate Maker', 'Print certificates for the winning teams and helpers.', 'Mag-print ng certificates para sa nanalong teams at helpers.'),
    'register': (AG + '/register/', 'Registration Form with QR Code', 'Take sign-ups for the event and see the list in a Google Sheet.', 'Tumanggap ng sign-up para sa event at makita ang listahan sa Google Sheet.'),
    'verse': (AG + '/memory-verse/', 'Memory Verse Maker', 'Make the week’s memory verse images, from the full verse down to the reference only.', 'Gumawa ng memory verse images ng linggo, mula buong talata hanggang reference na lang.'),
    'pictures': (AG + '/bible-illustrations/', 'Bible Illustrations for Kids', 'Bible story pictures to show on the TV or print.', 'Bible story pictures na puwedeng ipakita sa TV o i-print.'),
    'songs': (AG + '/songs/', 'Awitan', 'Lyrics and chords for the songs in your games and worship.', 'Lyrics at chords ng mga kanta sa laro at worship ninyo.'),
    'paquiz': ('/pa-quiz/', 'Bible Pa-Quiz', 'Post a Bible question a day in your FB group or group chat.', 'Mag-post ng isang Bible question bawat araw sa FB group o group chat ninyo.'),
    'bakbakan': ('/bakbakan/', 'Bible Bakbakan', 'Survey your own group on their phones, then play their answers.', 'I-survey ang sarili ninyong grupo sa phone nila, tapos laruin ang sagot nila.'),
    'camp': ('/training-camp/', 'Shepherd Squad: Training Camp', 'Crossword, word search, maze and coloring pages to print, in four age levels.', 'Crossword, word search, maze at coloring pages na puwedeng i-print, may apat na age level.'),
    'solo': ('/guides/paano-maglaro-ng-bible-games-solo-mode/', 'Solo Mode', 'Each person plays the Bible games alone on a phone.', 'Mag-isang maglalaro ng Bible games ang bawat isa sa phone.'),
}

ANY = ('Any number', 'Kahit ilan')
T2 = ('2 teams', '2 team')
TM = ('2 or more teams', '2 o higit pang team')
SMALL = ('5 to 15 people', '5 hanggang 15 tao')
CIRCLE = ('8 to 30 people', '8 hanggang 30 tao')
NONE = ('Nothing', 'Wala')
SCREEN = ('Projector or TV', 'Projector o TV')
BIBLES = ('A Bible each', 'Bible ng bawat isa')
PAPER = ('Paper and pens', 'Papel at ballpen')


def M(n):
    return (f'{n} min', f'{n} minuto')


G = {}


def g(key, name, players, time, props, how, refs='', app=None, more=None, base=None):
    G[key] = dict(key=key, name=name, players=players, time=time, props=props, how=how, refs=refs, app=app, more=more, base=base)


# ---------- our own Bible games ----------
g('bakbakan', ('Bible Bakbakan (Family Feud-style)', 'Bible Bakbakan (Family Feud-style)'), T2, M('20–30'), SCREEN,
  ('Two teams guess the most popular answers to a question like “Name a miracle of Jesus.” Three strikes and the other team may steal. Use the ready-made questions with the Kids, Youth and Adults filter, or survey your own group on their phones and play their answers.',
   'Huhulaan ng dalawang team ang pinakasikat na sagot sa tanong na gaya ng “Magbigay ng isang himala ni Jesus.” Tatlong strike, puwedeng agawin ng kabilang team. Gamitin ang ready-made na tanong na may Kids, Youth at Adults filter, o i-survey ang sarili ninyong grupo sa phone nila at laruin ang sagot nila.'),
  app='bakbakan', more='bible-family-feud-questions-na-may-sagot', base=('The TV survey game', 'Ang survey game sa TV'))
g('quizbee', ('Bible Quiz Bee', 'Bible Quiz Bee'), TM, M('20–30'), SCREEN,
  ('All teams answer at the same time through Easy, Average and Difficult rounds. The board runs the timer and the scores, and a Clincher round breaks a tie.',
   'Sabay-sabay na sasagot ang lahat ng team sa Easy, Average at Difficult rounds. Ang board ang bahala sa timer at scores, at may Clincher round kapag tabla.'),
  app='quizbee', more='bible-quiz-bee-questions-na-may-sagot', base=('The school quiz bee', 'Ang quiz bee sa school'))
g('climb', ('Bible Climb (Millionaire-style)', 'Bible Climb (Millionaire-style)'), ('One contestant at a time', 'Isa-isang contestant'), ('10 min each', '10 minuto bawat isa'), SCREEN,
  ('One contestant climbs 15 steps of harder and harder multiple-choice questions, with lifelines and safe steps, while the whole group cheers. Pick one contestant from each team or family.',
   'Isang contestant ang aakyat sa 15 hakbang ng pahirap nang pahirap na multiple-choice na tanong, may lifelines at safe steps, habang nagche-cheer ang lahat. Pumili ng isang contestant mula sa bawat team o pamilya.'),
  app='climb', more='bible-trivia-questions-tagalog', base=('The TV ladder quiz', 'Ang ladder quiz sa TV'))
g('henyo', ('Bible Henyo (Pinoy Henyo-style)', 'Bible Henyo (Pinoy Henyo-style)'), ('Pairs from each team', 'Magka-partner mula sa bawat team'), M('15–20'), ('Projector, TV or a phone', 'Projector, TV o phone'),
  ('One player guesses a hidden Bible word by asking questions. The partner may only answer Oo, Hindi or Pwede. The fastest pair wins.',
   'Huhulaan ng isang player ang nakatagong salita mula sa Biblia sa pagtatanong. Oo, Hindi o Pwede lang ang puwedeng isagot ng partner. Panalo ang pinakamabilis na magka-partner.'),
  app='henyo', more='bible-henyo-words', base=('Pinoy Henyo', 'Pinoy Henyo'))
g('sinoako', ('Bible Sino Ako? (Who Am I?)', 'Bible Sino Ako?'), TM, M('15–20'), SCREEN,
  ('Teams guess a hidden Bible person, place or thing from up to five clues, from hardest to easiest. A guess on an earlier clue scores more: 5, 4, 3, 2, then 1 point.',
   'Huhulaan ng teams ang nakatagong tao, lugar o bagay sa Biblia mula sa hanggang limang clue, mula mahirap hanggang madali. Mas malaki ang points ng mas maagang hula: 5, 4, 3, 2, tapos 1.'),
  app='sinoako', more='bible-sino-ako-questions-na-may-sagot', base=('The “Who Am I?” riddle game', 'Ang “Sino Ako?” na bugtungan'))
g('paquiz', ('Tanong ng Araw (Bible Pa-Quiz)', 'Tanong ng Araw (Bible Pa-Quiz)'), ANY, ('5 min a day', '5 minuto bawat araw'), ('A phone', 'Phone'),
  ('Post one Bible question a day in your group chat or church FB group and ask members to comment their answer. Post the answer photo that night. It keeps the group playing even when everyone is at home.',
   'Mag-post ng isang Bible question bawat araw sa group chat o church FB group ninyo at pa-comment-in ang members ng sagot. I-post ang Sagot photo sa gabi. Tuloy ang laro ng grupo kahit nasa kani-kaniyang bahay ang lahat.'),
  app='paquiz', more='bible-tanong-ng-araw-posting-plan', base=('The “question of the day” post', 'Ang “tanong ng araw” na post'))
g('zion', ('Shepherd Squad: Road to Zion', 'Shepherd Squad: Road to Zion'), ('One player per phone', 'Isang player bawat phone'), M('5–10'), ('A phone, tablet or computer', 'Phone, tablet o computer'),
  ('A Bible running game from Egypt to Zion with Moses, Joshua, David and Jesus. Everyone plays on their own device, and the shared leaderboard shows the top scores of the day, so the highest score wins the prize.',
   'Bible running game mula Egypt hanggang Zion kasama sina Moses, Joshua, David at Jesus. Maglalaro ang bawat isa sa sariling device, at makikita sa shared leaderboard ang top scores ng araw, kaya ang pinakamataas ang may prize.'),
  app='zion', more='paano-laruin-ang-shepherd-squad', base=('A running game', 'Running game'))
g('camp', ('Shepherd Squad: Training Camp', 'Shepherd Squad: Training Camp'), ('One child per device or worksheet', 'Isang bata bawat device o worksheet'), M('10–20'), ('A device, or printed worksheets', 'Device, o naka-print na worksheets'),
  ('Eight Bible activities in four age levels: crossword, word search, maze, coloring pages, memory match, spot the difference, verse builder and a quiz. The crossword, word search and coloring pages can be printed for class.',
   'Walong Bible activities na may apat na age level: crossword, word search, maze, coloring pages, memory match, spot the difference, verse builder at quiz. Puwedeng i-print ang crossword, word search at coloring pages para sa klase.'),
  app='camp', more='paano-gamitin-ang-shepherd-squad-training-camp', base=('Activity sheets', 'Activity sheets'))
g('tactics', ('Shepherd Squad: Tactics', 'Shepherd Squad: Tactics'), ('One player per device', 'Isang player bawat device'), M('15–30'), ('A phone, tablet or computer', 'Phone, tablet o computer'),
  ('A turn-based Bible strategy game for older kids and teens: cross the Red Sea, then stand with Joshua and Caleb against Amalek, King Sihon and Og. Good for quiet hours at home.',
   'Turn-based Bible strategy game para sa mas matandang kids at teens: tumawid sa Red Sea, tapos tumayo kasama sina Joshua at Caleb laban kay Amalek, King Sihon at Og. Bagay sa tahimik na oras sa bahay.'),
  app='tactics', more='paano-laruin-ang-shepherd-squad-tactics', base=('A turn-based strategy game', 'Turn-based strategy game'))

# ---------- Bible skill games ----------
g('sworddrill', ('Sword Drill', 'Sword Drill'), ANY, M('10–15'), BIBLES,
  ('Everyone holds a closed Bible. The leader says “Attention!”, “Draw swords!”, gives a reference, then “Charge!” The first to find the verse stands and reads it.',
   'Hawak ng lahat ang nakasarang Bible. Sasabihin ng leader ang “Attention!”, “Draw swords!”, ang reference, tapos “Charge!” Ang unang makahanap ng talata ang tatayo at babasa.'),
  refs='Hebrews 4:12; Psalm 119:105', app='sworddrill', more='sword-drill-sa-church', base=('The classic Bible drill', 'Ang kilalang Bible drill'))
g('finishverse', ('Finish the Verse', 'Tapusin ang Verse'), ANY, M(10), NONE,
  ('The leader reads the start of a well-known verse and stops. The first team to finish it correctly scores. Give the reference as a hint if no one knows.',
   'Babasahin ng leader ang simula ng isang kilalang talata at hihinto. May point ang unang team na makatapos nito nang tama. Ibigay ang reference bilang hint kapag walang nakakaalam.'),
  refs='John 3:16; Psalm 23:1; Proverbs 3:5; Philippians 4:13', app='paquiz', more='bible-quiz-para-sa-adults', base=('The classic verse game', 'Ang kilalang verse game'))
g('whatsbook', ('What’s the Book?', 'Anong Book?'), TM, M(10), ('A Bible', 'Isang Bible'),
  ('Read a well-known verse aloud; teams name the book it comes from. Examples: “In the beginning God created the heaven and the earth” (Genesis 1:1), “The LORD is my shepherd” (Psalm 23:1), “For God so loved the world” (John 3:16).',
   'Basahin nang malakas ang isang kilalang talata; sasabihin ng teams kung saang book ito galing. Halimbawa: “In the beginning God created the heaven and the earth” (Genesis 1:1), “The LORD is my shepherd” (Psalm 23:1), “For God so loved the world” (John 3:16).'),
  refs='Genesis 1:1; Psalm 23:1; John 3:16', app='paquiz', base=('The “which book?” quiz', 'Ang “anong book?” na quiz'))
g('versematch', ('Verse and Reference Match', 'Hanapin ang Reference'), TM, M('10–15'), ('Cards or paper', 'Cards o papel'),
  ('Write verses on some cards and their references on others, and post them around the room. Teams race to pair each verse with its reference, then read them aloud.',
   'Isulat ang mga talata sa ilang card at ang reference nila sa iba, at idikit sa paligid ng kuwarto. Mag-uunahan ang teams sa pagpapares ng bawat talata sa reference nito, tapos babasahin nang malakas.'),
  refs='Joshua 1:9; Psalm 46:1; Proverbs 3:5–6; Matthew 6:33; Romans 8:28', base=('The matching game', 'Ang matching game'))
g('verseerase', ('Disappearing Verse', 'Burahin ang Verse'), ANY, M(10), ('A board, or a projector', 'Board, o projector'),
  ('Write the memory verse on the board and read it together. Erase one or two words each round and read it again, until the group can say the whole verse from memory.',
   'Isulat ang memory verse sa board at basahin nang sabay-sabay. Burahin ang isa o dalawang salita bawat round at basahin ulit, hanggang masabi ng grupo ang buong talata nang kabisado.'),
  refs='Psalm 119:11', app='verse', base=('The classic memory verse game', 'Ang kilalang memory verse game'))
g('verserelay', ('Memory Verse Relay', 'Memory Verse Relay'), ('2 to 4 teams', '2 hanggang 4 na team'), M(10), NONE,
  ('Teams stand in a line. The first player says the first word of the verse, the next player the second word, and so on to the reference. A wrong word sends the team back to the start.',
   'Nakapila ang bawat team. Sasabihin ng unang player ang unang salita ng talata, ng kasunod ang pangalawa, hanggang sa reference. Kapag may nagkamali, babalik sa simula ang team.'),
  refs='John 3:16; Psalm 119:105; Philippians 4:13', base=('The relay race', 'Ang relay'))
g('buildverse', ('Build the Verse (Verse Scramble)', 'Buuin ang Verse'), TM, M(10), ('Paper and scissors', 'Papel at gunting'),
  ('Write a verse on paper and cut it into single words. Give each team a shuffled set; the first to put the verse in order wins.',
   'Isulat ang isang talata sa papel at gupitin nang paisa-isang salita. Bigyan ang bawat team ng magkakahalong piraso; panalo ang unang makabuo ng talata.'),
  refs='Joshua 1:9; Psalm 119:105; John 14:6', base=('The verse scramble', 'Ang verse scramble'))
g('booksrelay', ('Books of the Bible Relay', 'Books of the Bible Relay'), ('2 to 4 teams', '2 hanggang 4 na team'), M(10), ('Cards with book names', 'Cards na may pangalan ng books'),
  ('Give each team shuffled cards with Bible book names. One runner at a time places a card until the books are in the right order. Start with Genesis to Deuteronomy or the four Gospels.',
   'Bigyan ang bawat team ng magkakahalong cards na may pangalan ng books. Isa-isang tatakbo ang players para maglapag ng card hanggang tama ang pagkakasunod-sunod. Simulan sa Genesis hanggang Deuteronomy o sa apat na Gospel.'),
  base=('The relay race', 'Ang relay'))
g('booksbingo', ('Bible Books Bingo', 'Bible Books Bingo'), ANY, M(15), PAPER,
  ('Everyone draws a 3 by 3 grid and writes any nine books of the Bible. The leader calls books one by one, and players mark the ones they have. The first with three in a row calls “Bingo!” and reads a verse from one of the marked books.',
   'Gagawa ang bawat isa ng 3 by 3 na grid at isusulat ang kahit anong siyam na book ng Biblia. Isa-isang tatawag ng book ang leader, at mamarkahan ng players ang mayroon sila. Ang unang makatatlong sunod-sunod ang sisigaw ng “Bingo!” at babasa ng talata mula sa isa sa minarkahang book.'),
  base=('Bingo', 'Bingo'))
g('fourcorners', ('Four Corners Bible Review', 'Four Corners Bible Review'), ANY, M(10), ('Signs A, B, C and D', 'Signs na A, B, C at D'),
  ('Label the four corners A, B, C and D. Read a multiple-choice question; everyone walks to the corner of their answer. Those in the wrong corner sit down. The last ones standing win.',
   'Lagyan ng A, B, C at D ang apat na sulok. Basahin ang multiple-choice na tanong; lalakad ang lahat sa sulok ng sagot nila. Uupo ang nasa maling sulok. Panalo ang huling nakatayo.'),
  more='bible-trivia-questions-tagalog', base=('Four Corners', 'Four Corners'))
g('tamaomali', ('Tama o Mali Dash', 'Tama o Mali Takbuhan'), ANY, M(10), NONE,
  ('One side of the room is Tama, the other is Mali. Read a statement, such as “Noah built the ark” (Tama, Genesis 6:14) or “Jesus was born in Nazareth” (Mali, Matthew 2:1). Players on the wrong side sit down.',
   'Tama ang isang gilid ng kuwarto, Mali ang kabila. Basahin ang pangungusap, gaya ng “Si Noah ang gumawa ng arko” (Tama, Genesis 6:14) o “Ipinanganak si Jesus sa Nazareth” (Mali, Matthew 2:1). Uupo ang nasa maling gilid.'),
  refs='Genesis 6:14; Matthew 2:1', more='bible-quiz-bee-questions-na-may-sagot', base=('True or False', 'True or False'))
g('tictactoe', ('Bible Tic-Tac-Toe', 'Bible Tic-Tac-Toe'), T2, M(10), ('A board or paper', 'Board o papel'),
  ('Draw a tic-tac-toe grid. A team that answers a Bible question correctly places its X or O. Three in a row wins the round.',
   'Gumuhit ng tic-tac-toe grid. Ang team na makasagot nang tama sa Bible question ang maglalagay ng X o O nila. Panalo sa round ang makatatlong sunod-sunod.'),
  more='bible-quiz-bee-questions-na-may-sagot', base=('Tic-tac-toe', 'Tic-tac-toe'))
g('cuptower', ('Strong Tower', 'Strong Tower'), TM, M(10), ('15 to 20 plastic cups per team', '15 hanggang 20 plastic cups bawat team'),
  ('Each correct answer lets a team add one cup to its tower. The tallest tower still standing at the end wins. Close with Proverbs 18:10.',
   'Sa bawat tamang sagot, makakapagdagdag ang team ng isang cup sa tower nila. Panalo ang pinakamataas na tower na nakatayo pa sa dulo. Tapusin sa Proverbs 18:10.'),
  refs='Proverbs 18:10', more='bible-quiz-bee-questions-na-may-sagot', base=('The cup-stacking tower', 'Ang cup tower'))
g('emojibible', ('Emoji Bible', 'Emoji Bible'), ANY, M(10), ('A phone or projector', 'Phone o projector'),
  ('Show a row of emoji that stands for a Bible story and let teams guess it, for example 🌊🚶 for Jesus walking on the water (Matthew 14:25). Bible Pa-Quiz has ready Emoji Bible posts with the answer and reference.',
   'Magpakita ng hilera ng emoji na tumutukoy sa isang kuwento sa Biblia at pahulaan sa teams, halimbawa 🌊🚶 para kay Jesus na lumakad sa tubig (Matthew 14:25). May ready na Emoji Bible posts ang Bible Pa-Quiz, kasama ang sagot at reference.'),
  refs='Matthew 14:25', app='paquiz', base=('The emoji guessing quiz', 'Ang emoji na hulaan'))

# ---------- acting, drawing and moving ----------
g('charades', ('Bible Charades', 'Bible Charades'), T2, M(15), ('Slips of paper', 'Maliliit na papel'),
  ('A player acts out a Bible story without speaking while the team guesses within one minute. Try David and Goliath (1 Samuel 17), the walls of Jericho (Joshua 6), Jonah (Jonah 1–2), Daniel in the lions’ den (Daniel 6) and Zacchaeus (Luke 19:1–10).',
   'Iaarte ng isang player ang isang kuwento sa Biblia nang hindi nagsasalita habang hinuhulaan ng team niya sa loob ng isang minuto. Subukan si David at si Goliath (1 Samuel 17), ang pader ng Jericho (Joshua 6), si Jonah (Jonah 1–2), si Daniel sa yungib ng mga leon (Daniel 6) at si Zacchaeus (Luke 19:1–10).'),
  refs='1 Samuel 17; Joshua 6; Jonah 1–2; Daniel 6; Luke 19:1–10', base=('Charades', 'Charades'))
g('pictionary', ('Bible Pictionary', 'Bible Pictionary'), T2, M(15), ('A board or paper, and a marker', 'Board o papel, at marker'),
  ('A player draws while the team guesses. No letters or numbers. Words to draw: Noah’s ark (Genesis 6:14), rainbow (Genesis 9:13), burning bush (Exodus 3:2), lions’ den (Daniel 6:16), manger (Luke 2:7), empty tomb (Luke 24:2–3).',
   'Magdo-drawing ang isang player habang hinuhulaan ng team niya. Bawal ang letra at numero. Mga puwedeng i-drawing: arko ni Noah (Genesis 6:14), bahaghari (Genesis 9:13), nagliliyab na puno (Exodus 3:2), yungib ng mga leon (Daniel 6:16), sabsaban (Luke 2:7), libingang walang laman (Luke 24:2–3).'),
  refs='Genesis 6:14; 9:13; Exodus 3:2; Daniel 6:16; Luke 2:7; 24:2–3', base=('The drawing game', 'Ang drawing game'))
g('leadersays', ('Simon Says, Bible Actions', 'Simon Says, Bible Actions'), ANY, M('5–10'), NONE,
  ('Play Simon Says with actions from Bible stories: build the ark (Genesis 6:14), march around Jericho (Joshua 6:3–4), sling the stone (1 Samuel 17:49), cast the net (Luke 5:4–6), climb the tree (Luke 19:4). Those who move without “Simon says” sit down.',
   'Laruin ang Simon Says gamit ang kilos mula sa mga kuwento sa Biblia: gumawa ng arko (Genesis 6:14), magmartsa sa paligid ng Jericho (Joshua 6:3–4), ihagis ang bato gamit ang tirador (1 Samuel 17:49), ihulog ang lambat (Luke 5:4–6), umakyat sa puno (Luke 19:4). Uupo ang gumalaw nang walang “Simon says”.'),
  refs='Genesis 6:14; Joshua 6:3–4; 1 Samuel 17:49; Luke 5:4–6; Luke 19:4', base=('Simon Says', 'Simon Says'))
g('freeze', ('Stop Dance, Bible Poses', 'Stop Dance, Bible Poses'), ANY, M('5–10'), ('Music', 'Music'),
  ('Play a children’s praise song. When the music stops, call a Bible scene and everyone freezes in that pose: Daniel praying (Daniel 6:10), David with his sling (1 Samuel 17:49), Moses stretching his hand over the sea (Exodus 14:21), the shepherds looking up at the angel (Luke 2:9). Those who move are out.',
   'Magpatugtog ng praise song na pambata. Paghinto ng music, banggitin ang isang eksena sa Biblia at magpo-pose ang lahat nang hindi gumagalaw: si Daniel na nananalangin (Daniel 6:10), si David na may tirador (1 Samuel 17:49), si Moses na iniunat ang kamay sa dagat (Exodus 14:21), ang mga pastol na nakatingala sa anghel (Luke 2:9). Out ang gumalaw.'),
  refs='Daniel 6:10; 1 Samuel 17:49; Exodus 14:21; Luke 2:9', base=('Stop Dance (musical statues)', 'Stop Dance'))
g('soundfx', ('Bible Story Sound Effects', 'Bible Story Sound Effects'), ANY, M(10), ('A Bible', 'Isang Bible'),
  ('Give each group a sound, then read the story slowly. For Jesus calming the storm (Mark 4:35–41): one group is the wind, one the waves, one the frightened disciples, and all say softly, “Peace, be still.” For Jericho (Joshua 6:20): trumpets, then a great shout.',
   'Bigyan ng tunog ang bawat grupo, tapos basahin nang dahan-dahan ang kuwento. Sa pagpapatigil ni Jesus sa bagyo (Mark 4:35–41): hangin ang isang grupo, alon ang isa, takot na mga alagad ang isa, at sabay-sabay na sasabihin nang mahina, “Peace, be still.” Sa Jericho (Joshua 6:20): trumpeta, tapos malakas na sigaw.'),
  refs='Mark 4:35–41; Joshua 6:20', app='pictures', base=('The sound-effects story', 'Ang kuwentong may sound effects'))
g('hotpotato', ('Hot Potato, Bible Lists', 'Hot Potato, Bible Lists'), CIRCLE, M('5–10'), ('A soft ball and music', 'Malambot na bola at music'),
  ('Pass the ball around the circle while the music plays. When it stops, the one holding the ball names the next item on a list: a book of the Bible, one of the twelve disciples (Matthew 10:2–4) or one fruit of the Spirit (Galatians 5:22–23).',
   'Ipasa ang bola paikot habang may music. Paghinto nito, ang may hawak ng bola ang magsasabi ng kasunod sa listahan: isang book ng Biblia, isa sa labindalawang alagad (Matthew 10:2–4) o isang bunga ng Espiritu (Galatians 5:22–23).'),
  refs='Matthew 10:2–4; Galatians 5:22–23', base=('Hot Potato', 'Hot Potato'))
g('jerusalem', ('Trip to Jerusalem, Bible Questions', 'Trip to Jerusalem, may Bible Question'), ('8 to 20 people', '8 hanggang 20 tao'), M('10–15'), ('Chairs and music', 'Mga upuan at music'),
  ('Play Trip to Jerusalem as usual, with one chair fewer than the players. The one left standing gets one Bible question: a right answer keeps them in for another round. Open with Psalm 122:1.',
   'Laruin ang Trip to Jerusalem gaya ng dati, kulang ng isa ang upuan kaysa sa players. Bibigyan ng isang Bible question ang naiwang nakatayo: kapag tama ang sagot, kasali pa siya sa susunod na round. Simulan sa Psalm 122:1.'),
  refs='Psalm 122:1; Luke 2:41–42', more='bible-quiz-bee-questions-na-may-sagot', base=('Trip to Jerusalem (musical chairs)', 'Trip to Jerusalem'))
g('whisper', ('Pass the Message', 'Pasa-Mensahe'), TM, M(10), NONE,
  ('Teams sit in a line. Whisper a short verse to the first player, who whispers it to the next, down to the last player, who says it aloud. The closest team wins. Try Psalm 23:1, Proverbs 3:5 or Philippians 4:13.',
   'Nakapila at nakaupo ang teams. Ibulong ang isang maikling talata sa unang player, ibubulong niya sa kasunod, hanggang sa huli na magsasabi nito nang malakas. Panalo ang pinakamalapit. Subukan ang Psalm 23:1, Proverbs 3:5 o Philippians 4:13.'),
  refs='Psalm 23:1; Proverbs 3:5; Philippians 4:13', base=('Message relay (Telephone)', 'Message relay'))
g('guideme', ('Listen to the Voice', 'Makinig sa Boses'), ('Pairs', 'Magka-partner'), M(10), ('A blindfold and a few chairs', 'Piring at ilang upuan'),
  ('One partner is blindfolded and must walk around a few chairs to the finish, guided only by the other partner’s voice while other voices call out too. Talk about John 10:27 afterwards.',
   'Nakapiring ang isang partner at kailangang makalampas sa ilang upuan hanggang finish, sa gabay lang ng boses ng partner niya habang may ibang boses na sumisigaw din. Pag-usapan ang John 10:27 pagkatapos.'),
  refs='John 10:27', base=('The blindfold guide game', 'Ang larong may piring at gabay'))
g('guessleader', ('Guess the Leader', 'Hulaan ang Leader'), CIRCLE, M('5–10'), NONE,
  ('One person steps out. The circle picks a leader who starts simple motions that everyone copies. The guesser returns and has three tries to find the leader. Close with 1 Corinthians 11:1.',
   'Lalabas ang isang tao. Pipili ang bilog ng leader na magsisimula ng simpleng kilos na gagayahin ng lahat. Babalik ang manghuhula at may tatlong hula para mahanap ang leader. Tapusin sa 1 Corinthians 11:1.'),
  refs='1 Corinthians 11:1', base=('Follow the Leader', 'Follow the Leader'))

# ---------- Pinoy parlor games ----------
g('boatsinking', ('The Boat Is Sinking, Bible Numbers', 'The Boat Is Sinking, Bible Numbers'), ANY, M(10), NONE,
  ('The leader says, “The boat is sinking! Group yourselves into the number of…” and names a Bible number: Gospels (4), stones David picked (5, 1 Samuel 17:40), days and nights Jonah was in the fish (3, Jonah 1:17), disciples (12, Matthew 10:1–4). Those left out sit down.',
   'Sasabihin ng leader, “The boat is sinking! Group yourselves into the number of…” at babanggit ng bilang mula sa Biblia: Gospels (4), batong pinulot ni David (5, 1 Samuel 17:40), araw at gabi ni Jonah sa isda (3, Jonah 1:17), alagad (12, Matthew 10:1–4). Uupo ang hindi nakasama sa grupo.'),
  refs='1 Samuel 17:40; Jonah 1:17; Matthew 10:1–4', base=('The Boat Is Sinking', 'The Boat Is Sinking'))
g('bringme', ('Bring Me, Bible Clues', 'Bring Me, Bible Clues'), TM, M(10), NONE,
  ('The leader asks for an everyday thing with a Bible clue: what Moses took off at the burning bush (a sandal, Exodus 3:5), what the woman lost and found (a coin, Luke 15:8–9), what Jesus asked for at the well (water, John 4:7). The first team to bring it scores.',
   'Hihingi ang leader ng pang-araw-araw na bagay gamit ang clue mula sa Biblia: hinubad ni Moses sa nagliliyab na puno (sandalyas, Exodus 3:5), nawala at nahanap ng babae (barya, Luke 15:8–9), hiningi ni Jesus sa balon (tubig, John 4:7). May point ang unang team na makapagdala.'),
  refs='Exodus 3:5; Luke 15:8–9; John 4:7', base=('Bring Me', 'Bring Me'))
g('calamansi', ('Calamansi Relay', 'Calamansi Relay'), TM, M(10), ('Spoons and calamansi', 'Kutsara at calamansi'),
  ('The classic relay: carry a calamansi on a spoon held in the mouth, go around the post and pass it on without using hands. Before starting, each team says a verse together, such as 1 Corinthians 9:24.',
   'Ang kilalang relay: dalhin ang calamansi sa kutsarang kagat-kagat, umikot sa poste at ipasa nang hindi ginagamit ang kamay. Bago magsimula, sabay-sabay na sasabihin ng bawat team ang isang talata, gaya ng 1 Corinthians 9:24.'),
  refs='1 Corinthians 9:24', base=('Calamansi relay', 'Calamansi relay'))
g('longestline', ('Longest Line', 'Longest Line'), TM, M(10), NONE,
  ('Teams make the longest line on the floor using only things they carry or wear on the outside: belts, shoes, bags, handkerchiefs, lanyards. Clothes stay on. Talk about Ecclesiastes 4:9 afterwards.',
   'Gagawa ang teams ng pinakamahabang linya sa sahig gamit lang ang dala o suot sa labas: belt, sapatos, bag, panyo, lanyard. Hindi huhubarin ang damit. Pag-usapan ang Ecclesiastes 4:9 pagkatapos.'),
  refs='Ecclesiastes 4:9', base=('Longest Line', 'Longest Line'))
g('songchain', ('Sing a Song with the Word…', 'Awit na may Salitang…'), TM, M('10–15'), NONE,
  ('The leader gives a word such as love, grace, holy, joy or Jesus. Teams take turns singing one line of a hymn or worship song that has the word. No repeats; a team that cannot sing within ten seconds loses the round.',
   'Magbibigay ang leader ng salita gaya ng love, grace, holy, joy o Jesus. Magsasalitan ang teams sa pagkanta ng isang linya ng hymn o worship song na may salitang iyon. Bawal umulit; talo sa round ang team na hindi makakanta sa loob ng sampung segundo.'),
  refs='Colossians 3:16', app='songs', base=('The song-chain game', 'Ang dugtungan ng kanta'))
g('prayerpartner', ('Prayer Partner Exchange', 'Prayer Partner Exchange'), ANY, ('The whole week or retreat', 'Buong linggo o retreat'), ('Slips of paper', 'Maliliit na papel'),
  ('Like Monito Monita: everyone secretly draws a name. Pray for that person every day, and on the last day give a short note with a Bible verse, or a small gift, and reveal yourself.',
   'Gaya ng Monito Monita: palihim na bubunot ng pangalan ang bawat isa. Ipanalangin ang taong iyon araw-araw, at sa huling araw ay magbigay ng maikling sulat na may Bible verse, o maliit na regalo, at magpakilala.'),
  refs='James 5:16', base=('Monito Monita', 'Monito Monita'))

# ---------- getting to know each other ----------
g('biblepairs', ('Find Your Partner (Bible Pairs)', 'Hanapin ang Kapareha (Bible Pairs)'), ANY, M(5), ('Slips of paper', 'Maliliit na papel'),
  ('Hand out slips with one name each. Everyone finds the person with the partner’s name: Abraham and Sarah (Genesis 17:15), Moses and Aaron (Exodus 4:14–16), Ruth and Naomi (Ruth 1:16), David and Jonathan (1 Samuel 18:1), Paul and Silas (Acts 16:25), Priscilla and Aquila (Acts 18:2).',
   'Mamigay ng papel na may tig-isang pangalan. Hahanapin ng bawat isa ang may hawak ng pangalan ng kapareha niya: Abraham at Sarah (Genesis 17:15), Moses at Aaron (Exodus 4:14–16), Ruth at Naomi (Ruth 1:16), David at Jonathan (1 Samuel 18:1), Paul at Silas (Acts 16:25), Priscilla at Aquila (Acts 18:2).'),
  refs='Genesis 17:15; Exodus 4:14–16; Ruth 1:16; 1 Samuel 18:1; Acts 16:25; Acts 18:2', base=('The famous-pairs mixer', 'Ang hanapan ng kapareha'))
g('arkpairs', ('Noah’s Ark Pairs', 'Noah’s Ark Pairs'), ANY, M(5), ('Slips of paper', 'Maliliit na papel'),
  ('Write each animal on two slips. Without talking, players make the animal’s sound or movement until they find their pair, then line up two by two (Genesis 7:8–9).',
   'Isulat ang bawat hayop sa dalawang papel. Nang hindi nagsasalita, gagayahin ng players ang tunog o galaw ng hayop hanggang mahanap ang kapareha, tapos pipila nang dala-dalawa (Genesis 7:8–9).'),
  refs='Genesis 7:8–9', base=('The animal-sounds mixer', 'Ang hanapan gamit ang tunog ng hayop'))
g('initials', ('Bible Initials', 'Bible Initials'), CIRCLE, M(5), NONE,
  ('In a circle, each person says their name and a Bible person or place that starts with the same letter: “I am Dan, like Daniel.” The next person repeats the ones before, then adds their own.',
   'Nakabilog ang lahat. Sasabihin ng bawat isa ang pangalan niya at isang tao o lugar sa Biblia na pareho ang unang letra: “Ako si Dan, gaya ni Daniel.” Uulitin ng kasunod ang mga nauna, tapos idadagdag ang sa kanya.'),
  base=('The name game', 'Ang name game'))
g('humanbingo', ('Find Someone Who… (Human Bingo)', 'Hanapin ang Taong… (Human Bingo)'), ('10 to 50 people', '10 hanggang 50 tao'), M(10), ('A card and pen each', 'Card at ballpen ng bawat isa'),
  ('Each card has squares such as “has the same birth month as you”, “can name the four Gospels”, “has a favorite psalm”, “can say John 3:16”, “serves in a ministry”. Players collect a different name for each square. The first full row wins.',
   'May mga square ang bawat card gaya ng “kapareho mo ng birth month”, “kayang banggitin ang apat na Gospel”, “may paboritong psalm”, “kabisado ang John 3:16”, “naglilingkod sa isang ministry”. Mangongolekta ang players ng ibang pangalan sa bawat square. Panalo ang unang makabuo ng isang hilera.'),
  refs='John 3:16', base=('Human Bingo', 'Human Bingo'))
g('lineup', ('Line Up Without Talking', 'Pumila nang Walang Salita'), ANY, M(5), NONE,
  ('Without speaking, the group lines up by birthday from January to December, then by first name from A to Z. For a Bible round, give each person a book card and line up in Bible order. Close with 1 Corinthians 14:40.',
   'Nang hindi nagsasalita, pipila ang grupo ayon sa birthday mula January hanggang December, tapos ayon sa first name mula A hanggang Z. Para sa Bible round, bigyan ang bawat isa ng book card at pumila ayon sa pagkakasunod sa Biblia. Tapusin sa 1 Corinthians 14:40.'),
  refs='1 Corinthians 14:40', base=('The silent line-up', 'Ang tahimik na pila'))
g('commonground', ('What We Have in Common', 'Ano ang Pareho sa Atin'), ('Groups of 3 to 5', 'Grupo ng 3 hanggang 5'), M('5–10'), PAPER,
  ('In three minutes, each group lists as many things as it can that every member shares, not counting what can be seen. The longest list wins. Read Romans 12:5 at the end.',
   'Sa loob ng tatlong minuto, ililista ng bawat grupo ang pinakamaraming bagay na pareho sa lahat ng miyembro, hindi kasama ang nakikita. Panalo ang pinakamahabang listahan. Basahin ang Romans 12:5 sa dulo.'),
  refs='Romans 12:5', base=('The “things in common” icebreaker', 'Ang “ano ang pareho” na icebreaker'))
g('twotruths', ('Two Truths and a Tale', 'Dalawang Totoo, Isang Kuwento'), SMALL, M('10–15'), NONE,
  ('Each person says three things about themselves: two are true and one is made up. The group votes on which one is the tale.',
   'Magsasabi ang bawat isa ng tatlong bagay tungkol sa sarili: dalawa ang totoo at isa ang gawa-gawa. Boboto ang grupo kung alin ang kuwento lang.'),
  base=('Two Truths and a Lie', 'Two Truths and a Lie'))
g('kumustahan', ('Speed Kumustahan', 'Speed Kumustahan'), ANY, M(10), ('A list of questions', 'Listahan ng tanong'),
  ('Form an inner and an outer circle facing each other. Each pair talks about one question for one minute, then the outer circle moves one step. Questions: “What are you thankful for this week?”, “Who first invited you to church?”, “Which Bible story did you love as a child?”',
   'Bumuo ng bilog sa loob at bilog sa labas na magkaharap. Isang minutong mag-uusap ang bawat magkaharap tungkol sa isang tanong, tapos uusad nang isang hakbang ang nasa labas. Mga tanong: “Ano ang ipinagpapasalamat mo ngayong linggo?”, “Sino ang unang nag-imbita sa iyo sa church?”, “Anong kuwento sa Biblia ang paborito mo noong bata ka?”'),
  base=('Speed Chat', 'Speed Chat'))
g('categories', ('Bible Categories', 'Bible Categories'), CIRCLE, M('5–10'), NONE,
  ('The leader names a category: books of the New Testament, miracles of Jesus, parables, kings, women in the Bible. Going around the circle, each person names one with no repeats. Whoever cannot answer in five seconds steps out.',
   'Magbibigay ang leader ng category: books ng Bagong Tipan, himala ni Jesus, talinghaga, hari, babae sa Biblia. Paikot, magsasabi ang bawat isa ng isa at bawal umulit. Lalabas sa bilog ang hindi makasagot sa loob ng limang segundo.'),
  base=('Categories', 'Categories'))
g('alphabet', ('Bible Alphabet', 'Bible Alphabet'), TM, M(5), PAPER,
  ('In three minutes, each team lists Bible people and places from A to Z: Abraham (Genesis 12:1), Bethlehem (Micah 5:2), Caleb (Numbers 13:30), Daniel (Daniel 6:10), Esther (Esther 2:17) and so on. One point for each letter filled.',
   'Sa loob ng tatlong minuto, ililista ng bawat team ang mga tao at lugar sa Biblia mula A hanggang Z: Abraham (Genesis 12:1), Bethlehem (Micah 5:2), Caleb (Numbers 13:30), Daniel (Daniel 6:10), Esther (Esther 2:17) at iba pa. Isang point sa bawat letrang may sagot.'),
  refs='Genesis 12:1; Micah 5:2; Numbers 13:30; Daniel 6:10; Esther 2:17', base=('The alphabet game', 'Ang alphabet game'))
g('blanket', ('Behind the Blanket', 'Sino ang Nasa Likod ng Kumot'), T2, M(10), ('A blanket', 'Isang kumot'),
  ('Two people hold up a blanket between the teams. Each team quietly sends one person to sit facing it. Drop the blanket: the first to say the other person’s name wins that person for their team.',
   'Dalawang tao ang hahawak ng kumot sa pagitan ng teams. Tahimik na magpapaupo ang bawat team ng isang tao sa harap nito. Ibaba ang kumot: ang unang makapagsabi ng pangalan ng kaharap ang makakakuha sa taong iyon para sa team niya.'),
  base=('The blanket name game', 'Ang name game na may kumot'))
g('favoriteverse', ('Favorite Verse and Why', 'Paboritong Verse at Bakit'), SMALL, M('10–15'), BIBLES,
  ('Each person reads a favorite verse and says in one or two sentences why it matters to them. No one comments or corrects; the group simply says, “Salamat.”',
   'Babasahin ng bawat isa ang paborito niyang talata at sasabihin sa isa o dalawang pangungusap kung bakit ito mahalaga sa kanya. Walang magko-comment o magtatama; “Salamat” lang ang sagot ng grupo.'),
  refs='Psalm 119:105', base=('The verse-sharing round', 'Ang bahaginan ng talata'))
g('gratitude', ('Gratitude Round', 'Pasasalamat Round'), SMALL, M('5–10'), NONE,
  ('Going around the circle, each person names one thing they thank God for this week, in one sentence. Close by reading 1 Thessalonians 5:18 and a short prayer of thanks.',
   'Paikot, magsasabi ang bawat isa ng isang bagay na ipinagpapasalamat niya sa Diyos ngayong linggo, sa isang pangungusap. Tapusin sa pagbasa ng 1 Thessalonians 5:18 at maikling panalangin ng pasasalamat.'),
  refs='1 Thessalonians 5:18', base=('The gratitude round', 'Ang gratitude round'))
g('testimony', ('Two-Minute Testimony', 'Two-Minute Testimony'), SMALL, M('15–20'), ('A timer', 'Timer'),
  ('Each person has two minutes to tell one thing God has done for them: how they came to Christ, or an answered prayer. A timekeeper raises a hand at two minutes. Open with Psalm 107:2.',
   'May dalawang minuto ang bawat isa para ikuwento ang isang ginawa ng Diyos sa kanya: paano siya nakakilala kay Cristo, o isang sinagot na panalangin. Magtataas ng kamay ang timekeeper pagdating ng dalawang minuto. Simulan sa Psalm 107:2.'),
  refs='Psalm 107:2', base=('The short testimony round', 'Ang maikling testimony round'))
g('encourage', ('Encouragement Cards', 'Encouragement Cards'), ANY, M(15), ('Cards and pens', 'Cards at ballpen'),
  ('Everyone writes their name on a card and passes it around. Each person adds one kind and true sentence, or a verse, for the owner. Cards go home with their owners. Read 1 Thessalonians 5:11 first.',
   'Isusulat ng bawat isa ang pangalan niya sa card at ipapasa paikot. Magdadagdag ang bawat isa ng isang mabuti at totoong pangungusap, o talata, para sa may-ari. Iuuwi ng may-ari ang card niya. Basahin muna ang 1 Thessalonians 5:11.'),
  refs='1 Thessalonians 5:11', base=('The encouragement cards', 'Ang encouragement cards'))
g('womenofbible', ('Name the Women in the Bible', 'Mga Babae sa Biblia'), TM, M('5–10'), PAPER,
  ('In five minutes, teams list as many women in the Bible as they can: Sarah (Genesis 17:15), Deborah (Judges 4:4), Ruth (Ruth 1:16), Hannah (1 Samuel 1:20), Esther (Esther 2:17), Mary (Luke 1:30–31), Lydia (Acts 16:14), Dorcas (Acts 9:36). One point each, two if no other team has her.',
   'Sa loob ng limang minuto, ililista ng teams ang pinakamaraming babae sa Biblia: Sarah (Genesis 17:15), Deborah (Judges 4:4), Ruth (Ruth 1:16), Hannah (1 Samuel 1:20), Esther (Esther 2:17), Mary (Luke 1:30–31), Lydia (Acts 16:14), Dorcas (Acts 9:36). Tig-isang point, dalawa kapag walang ibang team na nakasulat sa kanya.'),
  refs='Genesis 17:15; Judges 4:4; Ruth 1:16; 1 Samuel 1:20; Esther 2:17; Luke 1:30–31; Acts 16:14; Acts 9:36', base=('The list race', 'Ang paramihan ng lista'))
g('puzzle', ('One Body Puzzle', 'One Body Puzzle'), TM, M(15), ('A jigsaw puzzle split into bags', 'Jigsaw puzzle na hinati sa mga supot'),
  ('Split one jigsaw puzzle into a bag for each team. Each team builds its part, then all teams join the parts into one picture. Read 1 Corinthians 12:12 when it is done.',
   'Hatiin ang isang jigsaw puzzle sa tig-isang supot bawat team. Bubuuin ng bawat team ang bahagi niya, tapos pagdudugtungin ng lahat ng team para maging isang larawan. Basahin ang 1 Corinthians 12:12 pagkatapos.'),
  refs='1 Corinthians 12:12', base=('The shared jigsaw puzzle', 'Ang hati-hating jigsaw puzzle'))
g('humanknot', ('Human Knot', 'Human Knot'), ('Groups of 6 to 10', 'Grupo ng 6 hanggang 10'), M(10), NONE,
  ('Standing in a circle, each person takes the hands of two different people across the circle. Without letting go, the group untangles into one circle. Form separate groups for boys and girls. Read Ephesians 4:3 afterwards.',
   'Nakabilog at nakatayo, hahawakan ng bawat isa ang kamay ng dalawang magkaibang tao sa tapat. Nang hindi bumibitaw, kakalasin ng grupo ang buhol hanggang maging isang bilog. Hiwalay ang grupo ng lalaki at babae. Basahin ang Ephesians 4:3 pagkatapos.'),
  refs='Ephesians 4:3', base=('Human Knot', 'Human Knot'))

# ---------- big camp games ----------
g('scavenger', ('Bible Scavenger Hunt', 'Bible Scavenger Hunt'), TM, M('20–30'), ('A list for each team', 'Listahan ng bawat team'),
  ('Teams find, or take a photo of, things that match Bible clues: a smooth stone (1 Samuel 17:40), a green leaf (Genesis 8:11), something that gives light (Psalm 119:105), water (John 4:14), bread (John 6:35), salt (Matthew 5:13), a coin (Luke 15:8–9), a seed (Luke 8:11).',
   'Hahanapin ng teams, o kukunan ng photo, ang mga bagay na tugma sa clue mula sa Biblia: makinis na bato (1 Samuel 17:40), berdeng dahon (Genesis 8:11), bagay na nagbibigay-liwanag (Psalm 119:105), tubig (John 4:14), tinapay (John 6:35), asin (Matthew 5:13), barya (Luke 15:8–9), buto ng halaman (Luke 8:11).'),
  refs='1 Samuel 17:40; Genesis 8:11; Psalm 119:105; John 4:14; John 6:35; Matthew 5:13; Luke 15:8–9; Luke 8:11', base=('The scavenger hunt', 'Ang scavenger hunt'))
g('amazingrace', ('Amazing Race, Bible Stations', 'Amazing Race, Bible Stations'), TM, M('45–60'), ('5 or 6 stations and a card for each team', '5 o 6 na station at card ng bawat team'),
  ('Set up stations around the camp, each with one task from this list: a Sword Drill verse, Build the Verse, Bible Pictionary, a memory verse, a Tama o Mali round. A marshal signs the team’s card at each station. The first team to finish all stations wins. Open with Hebrews 12:1.',
   'Maglagay ng stations sa paligid ng camp, bawat isa ay may isang task mula sa listahang ito: Sword Drill verse, Buuin ang Verse, Bible Pictionary, memory verse, Tama o Mali round. Pipirmahan ng marshal ang card ng team sa bawat station. Panalo ang unang team na makatapos ng lahat. Simulan sa Hebrews 12:1.'),
  refs='Hebrews 12:1', base=('The station race', 'Ang karera ng stations'))
