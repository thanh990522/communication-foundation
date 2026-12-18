"""Lesson S14 — Invitations & Social Arrangements.
Language limited to the S14 syllabus (+ simple A1 words and earlier sessions):
  collocations : send an invitation · be available · arrange a meeting · cancel a plan · accept an invitation ·
                 decline politely · join the group · a convenient time
  frames       : Would you like to ___? · I'd love to, but ___. · How about ___ instead? · That sounds like a plan.
  grammar      : would like to · How about + V-ing · present continuous for arrangements
  linkers      : unfortunately · but · instead · if · so
  pronunciation: friendly invitation intonation · contractions I'd / we're
"""

# ---------------------------------------------------------------- warm-up: event posters (accept or decline?)
POSTERS = [  # emoji, event, when, accept, decline
    ('🎬', 'Movie night', 'Friday · 7 pm', "I'd love to! What film?", "I'd love to, but I'm working on Friday."),
    ('🎂', "Lan's birthday party", 'Saturday · 6 pm', "Sure! I'd love to come.", "Unfortunately, I'm visiting my parents."),
    ('⚽', 'Football in the park', 'Sunday · 4 pm', "Great! Can I bring a friend?", "Sorry, I'm playing badminton on Sunday."),
    ('🎤', 'Karaoke', 'Thursday · 8 pm', "Yes, please! I love karaoke.", "I'd love to, but I have an exam on Friday."),
    ('🧺', 'Picnic by the river', 'Sunday · 10 am', "That sounds lovely! I'm in.", "Sorry, I'm having lunch with my aunt."),
    ('🍳', 'Cooking class', 'Wednesday · 6:30 pm', "I'd love to join!", "Unfortunately, I'm busy on Wednesday."),
]

# ---------------------------------------------------------------- input: a chat thread (step reveal)
CHAT_NAMES = {'V': 'Vy', 'M': 'Minh'}
CHAT = [  # who, message, vi
    ('V', "Hi Minh! I'm sending invitations for my birthday dinner on Saturday. Would you like to join us?", 'Chào Minh! Mình đang gửi lời mời cho bữa tối sinh nhật vào thứ Bảy. Bạn có muốn tham gia không?'),
    ('M', "Happy birthday! I'd love to, but unfortunately I'm working on Saturday evening. 😞", 'Chúc mừng sinh nhật! Mình rất muốn, nhưng tiếc là tối thứ Bảy mình phải làm.'),
    ('V', 'Oh no! Are you available on Sunday? How about having a birthday lunch instead?', 'Ôi không! Chủ nhật bạn có rảnh không? Thay vào đó mình ăn trưa mừng sinh nhật nhé?'),
    ('M', 'Yes! Sunday is a more convenient time for me.', 'Có! Chủ nhật là thời gian thuận tiện hơn cho mình.'),
    ('V', "Great. We're meeting at Pho Hoa at 12. I'm booking a table for five.", 'Tuyệt. Tụi mình gặp ở Phở Hòa lúc 12 giờ. Mình đang đặt bàn cho năm người.'),
    ('M', 'That sounds like a plan! 🎉 Is Lan coming?', 'Nghe được đấy! Lan có đến không?'),
    ('V', "No, she declined politely — she's visiting her grandma. But Tuan can join.", 'Không, bạn ấy từ chối khéo — bạn ấy đi thăm bà. Nhưng Tuấn tham gia được.'),
    ('M', "OK! If it rains, let's take a taxi together. See you on Sunday!", 'OK! Nếu trời mưa thì tụi mình đi taxi chung nhé. Hẹn gặp Chủ nhật!'),
]

# ---------------------------------------------------------------- core words -> collocations
VOCAB = [
    dict(k='invitation', w='invitation', pos='noun', ipa='/ˌɪnvɪˈteɪʃn/', vi='lời mời',
         col='send an invitation', kw='invitation', col_vi='gửi lời mời', ex='I sent an invitation to all my classmates.'),
    dict(k='available', w='available', pos='adjective', ipa='/əˈveɪləbl/', vi='rảnh, có thể tham gia',
         col='be available', kw='available', col_vi='rảnh (vào lúc nào đó)', ex='Are you available on Friday evening?'),
    dict(k='arrange', w='arrange', pos='verb', ipa='/əˈreɪndʒ/', vi='sắp xếp',
         col='arrange a meeting', kw='arrange', col_vi='sắp xếp một buổi gặp', ex='Can we arrange a meeting for next week?'),
    dict(k='cancel', w='cancel', pos='verb', ipa='/ˈkænsl/', vi='hủy',
         col='cancel a plan', kw='cancel', col_vi='hủy kế hoạch', ex='We cancelled our plan because of the rain.'),
    dict(k='accept', w='accept', pos='verb', ipa='/əkˈsept/', vi='nhận lời, chấp nhận',
         col='accept an invitation', kw='accept', col_vi='nhận lời mời', ex='She was happy to accept the invitation.'),
    dict(k='decline', w='decline', pos='verb', ipa='/dɪˈklaɪn/', vi='từ chối',
         col='decline politely', kw='decline', col_vi='từ chối lịch sự', ex="If you can't go, decline politely."),
    dict(k='join', w='join', pos='verb', ipa='/dʒɔɪn/', vi='tham gia cùng',
         col='join the group', kw='join', col_vi='tham gia cùng nhóm', ex='Would you like to join the group for coffee?'),
    dict(k='convenient', w='convenient', pos='adjective', ipa='/kənˈviːniənt/', vi='thuận tiện',
         col='a convenient time', kw='convenient', col_vi='một thời gian thuận tiện', ex='Is ten o’clock a convenient time for you?'),
]

# ---------------------------------------------------------------- pronunciation: contractions + friendly intonation
CONTR = [("I would → I'd", '/aɪd/'), ("we are → we're", '/wɪə/'), ("it would → it'd", '/ˈɪtəd/'), ("that is → that's", '/ðæts/')]
INTON = [  # text, arrow
    ('Would you like to come?', '↗'), ("I'd love to!", '↘'), ('How about Sunday?', '↗'),
    ("We're meeting at six.", '↘'), ("I'd love to, but I'm busy.", '↘'), ('That sounds like a plan!', '↘'),
]

# ---------------------------------------------------------------- listening (real recording, played from the source)
LISTEN = {
    'slide': 'Social life',
    'title': 'Do you wanna tag along?',
    'source': 'Oxford Online English · “Social Life” listening lesson (A1–A2)',
    'url': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2025/08/social_life_3a_full.mp3',
    'url_slow': '',
    'dur': 42,
    'gloss': [('wanna', '= want to (văn nói)'), ('tag along', '= đi cùng'), ('catch up', '= hàn huyên, cập nhật tin nhau'),
              ('gonna', '= going to (văn nói)'), ('a bite to eat', '= ăn chút gì đó'), ('canal', '= kênh đào'),
              ('fit in with', '= theo (ý ai)'), ('head over', '= đi tới đó'), ('car park', '= bãi đỗ xe')],
    'names': {'A': 'A', 'B': 'B'},
    'script': [  # transcript from the source page, word for word
        ('A', 'I’m meeting up with Stephanie [[1|after work]]. Do you wanna tag along?'),
        ('B', 'Oh yes … it would be good to catch up. I don’t think I’ve seen her [[2|since she left]]. You know what! [[3|She was the first person I met here]] when I started! Where are you going?'),
        ('A', 'Not sure yet. We’re gonna meet [[4|outside the library]], but don’t know after that. We might just get a few drinks. Maybe [[5|a bite to eat]] and a walk along the canal [[6|if it stays nice]]. Would you be up for a walk or just drinks?'),
        ('B', 'Don’t mind. [[7|I’ll fit in with whatever you decide]].'),
        ('A', 'OK. Shall we head over together when work finishes?'),
        ('B', 'Yeah, let’s do that.'),
        ('A', 'Great! See you [[8|in the car park at 5]].'),
        ('B', 'Sure thing!'),
    ],
    'qs': [  # script order · one point each · no question gives away another
        ('mc', 'When is A meeting Stephanie?', ['after work', 'at lunchtime', 'at the weekend'], 'after work'),
        ('mc', 'B hasn’t seen Stephanie since…', ['she left', 'last summer', 'her birthday'], 'she left'),
        ('mc', 'What does B remember about Stephanie?', ['She was the first person B met there.', 'She was B’s first teacher.', 'She was B’s neighbour.'], 'She was the first person B met there.'),
        ('mc', 'Where are they going to meet Stephanie?', ['outside the library', 'outside the cinema', 'by the canal'], 'outside the library'),
        ('mc', 'They might get a few drinks and…', ['a bite to eat', 'some tickets', 'a taxi'], 'a bite to eat'),
        ('mc', 'When might they go for a walk along the canal?', ['if the weather stays nice', 'if they finish work early', 'if Stephanie wants to'], 'if the weather stays nice'),
        ('mc', 'A walk or just drinks — what does B want?', ['B is happy with either.', 'B only wants drinks.', 'B only wants a walk.'], 'B is happy with either.'),
        ('mc', 'Where and when are A and B meeting?', ['in the car park at 5', 'at the bus stop at 5', 'in the car park at 6'], 'in the car park at 5'),
    ],
}

# ---------------------------------------------------------------- model dialogue: an invitation + an alternative
DIALOGUE = [
    ('H', 'Hi Ben! Are you free on Saturday?'),
    ('B', "Why? What's happening?"),
    ('H', "There's a jazz concert in the park. Would you like to come with me?"),
    ('B', "I'd love to, but I'm visiting my grandparents on Saturday."),
    ('H', "Oh, that's a shame. Are you available on Sunday?"),
    ('B', 'Yes, Sunday is more convenient for me.'),
    ('H', 'How about going to the art market on Sunday morning instead?'),
    ('B', 'Great idea! What time?'),
    ('H', "Let's meet at nine at the main gate."),
    ('B', 'That sounds like a plan. Can my sister join us?'),
    ('H', 'Of course! The more, the better.'),
    ('B', 'Perfect. See you on Sunday!'),
]
DLG_NAMES = {'H': 'Hoa', 'B': 'Ben'}
DLG_Q = [
    ("Why can't Ben go on Saturday?", ["He's visiting his grandparents.", "He's working."], "He's visiting his grandparents."),
    ('Who else is coming on Sunday?', ["Ben's sister", "Hoa's brother"], "Ben's sister"),
]
CARD = [('First invitation', 'a jazz concert', ['jazzconcert', 'ajazzconcert', 'concert', 'aconcert', 'jazz', 'jazzconcertinthepark']),
        ('New plan', 'the art market', ['artmarket', 'theartmarket', 'anartmarket', 'goingtotheartmarket', 'market']),
        ('Day', 'Sunday morning', ['sunday', 'sundaymorning', 'onsundaymorning', 'onsunday']),
        ('Time &amp; place', '9 · the main gate', ['9maingate', '9atthemaingate', 'nineatthemaingate', 'ninemaingate', '9themaingate', 'atnineatthemaingate', 'at9atthemaingate', 'ninethemaingate', '9oclockatthemaingate'])]

# ---------------------------------------------------------------- speaking: diary clash (find a common free evening)
DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
DIARY_EVENTS = ["I'm working late", "I'm meeting my cousin", "I'm playing badminton", "I'm having dinner with my parents",
                "I'm going to the dentist", "I'm studying for a test", "I'm visiting my grandma", "I'm going to a concert", "I'm helping a friend move"]
DIARY_FRAME = [('A', 'Would you like to {go for coffee} on {Tuesday}?'), ('B', "I'd love to, but {I'm working late} on Tuesday."),
               ('B', 'How about {Thursday} instead?'), ('A', 'Thursday is good for me. That sounds like a plan!')]

# ---------------------------------------------------------------- real-life task: invitation message composer
COMPOSE = {
    'events': ['go for coffee', 'see a film', 'play badminton', 'have dinner', 'go to the night market', 'study together'],
    'days': ['on Friday evening', 'on Saturday afternoon', 'on Sunday morning', 'next Monday'],
    'places': ['at the café near school', 'at the cinema', 'at the sports centre', 'at my house'],
    'times': ['at 7', 'at 3', 'at 9:30', 'at 6'],
}

# ---------------------------------------------------------------- game: reply roulette
ROULETTE = {
    'invites': ['Would you like to go to the beach on Saturday?', 'Would you like to have lunch with us tomorrow?',
                'Would you like to join our study group on Thursday?', 'Would you like to come to my party on Friday?',
                'Would you like to play football this evening?', 'Would you like to see the new film tonight?',
                'Would you like to go shopping on Sunday?', 'Would you like to try the new pizza place on Friday?'],
    'types': [('😀', 'Accept', "I'd love to! What time?"),
              ('🙏', 'Decline politely', "I'd love to, but unfortunately I'm busy."),
              ('🔁', 'Suggest another time', "I'm busy then. How about next weekend instead?"),
              ('❓', 'Ask a question first', 'Sounds fun! Who else is coming?')],
}

# ---------------------------------------------------------------- main structures (step-by-step slides)
STRUCTS = [
    dict(name='Would you like to…?', q='Would you like to ___?', vi_q='Bạn có muốn ___ không?',
         a="Yes, I'd love to! / I'd love to, but…", vi_a='Có, mình rất muốn! / Mình rất muốn, nhưng…',
         model='Would you like to go to the cinema on Friday?',
         answers=[('Would you like to have dinner with us on Saturday?', 'Bạn có muốn ăn tối với tụi mình vào thứ Bảy không?'),
                  ('Would you like to join our study group?', 'Bạn có muốn tham gia nhóm học của tụi mình không?'),
                  ('Would you like to come to my birthday party?', 'Bạn có muốn đến dự tiệc sinh nhật của mình không?')],
         tr=[('Bạn có muốn đi uống cà phê sau giờ làm không?', 'Would you like to go for coffee after work?'),
             ('Bạn có muốn chơi cầu lông vào Chủ nhật không?', 'Would you like to play badminton on Sunday?'),
             ('Bạn có muốn tham gia cùng nhóm không?', 'Would you like to join the group?')]),
    dict(name="I'd love to, but…", q="I'd love to, but ___.", vi_q='Mình rất muốn, nhưng ___.',
         a="That's OK. Maybe next time!", vi_a='Không sao. Lần sau nhé!',
         model='Would you like to come to the concert tonight?',
         answers=[("I'd love to, but I'm working tonight.", 'Mình rất muốn, nhưng tối nay mình phải làm.'),
                  ("I'd love to, but I'm visiting my parents.", 'Mình rất muốn, nhưng mình đi thăm bố mẹ.'),
                  ("I'd love to, but unfortunately I have an exam tomorrow.", 'Mình rất muốn, nhưng tiếc là mai mình có bài thi.')],
         tr=[('Mình rất muốn, nhưng tối thứ Sáu mình bận.', "I'd love to, but I'm busy on Friday evening."),
             ('Mình rất muốn, nhưng hôm đó mình đi chơi với gia đình.', "I'd love to, but I'm going out with my family."),
             ('Mình rất muốn, nhưng tiếc là Chủ nhật mình phải làm.', "I'd love to, but unfortunately I'm working on Sunday.")]),
    dict(name='How about… instead?', q='How about ___ instead?', vi_q='Thay vào đó ___ thì sao?',
         a='Sure, that works for me.', vi_a='Được, vậy hợp với mình.',
         model="I'm busy on Saturday.",
         answers=[('How about Sunday instead?', 'Thay vào đó Chủ nhật thì sao?'),
                  ('How about meeting next week instead?', 'Thay vào đó gặp nhau tuần sau thì sao?'),
                  ('How about having lunch instead?', 'Thay vào đó mình ăn trưa thì sao?')],
         tr=[('Thay vào đó tối thứ Năm thì sao?', 'How about Thursday evening instead?'),
             ('Thay vào đó đi xem phim thì sao?', 'How about going to the cinema instead?'),
             ('Thay vào đó gặp nhau ở thư viện thì sao?', 'How about meeting at the library instead?')]),
    dict(name='That sounds like a plan.', q='That sounds like a plan.', vi_q='Nghe được đấy. / Chốt vậy nhé.',
         a='Great! See you then.', vi_a='Tuyệt! Hẹn gặp nhé.',
         model="Let's meet at the café at six.",
         answers=[('That sounds like a plan. See you at six!', 'Chốt vậy nhé. Hẹn gặp lúc sáu giờ!'),
                  ('That sounds like a plan. Can I bring some snacks?', 'Nghe được đấy. Mình mang đồ ăn vặt theo được không?'),
                  ('That sounds like a plan. Is that a convenient time for Nam?', 'Chốt vậy nhé. Giờ đó có tiện cho Nam không?')],
         tr=[('Chốt vậy nhé. Hẹn gặp ở cổng chính!', 'That sounds like a plan. See you at the main gate!'),
             ('Chốt vậy nhé. Hẹn gặp bạn vào thứ Bảy!', 'That sounds like a plan. See you on Saturday!'),
             ('Chốt vậy nhé. Mấy giờ tụi mình gặp nhau?', 'That sounds like a plan. What time are we meeting?')]),
]
