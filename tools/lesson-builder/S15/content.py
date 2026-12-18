"""Lesson S15 — Predictions, Decisions & Offers.
Language limited to the S15 syllabus (+ simple A1 words and earlier sessions):
  words        : probably · perhaps · decision · option · promise · expect · worry · solution
  collocations : (syllabus pairs were mis-aligned → re-paired) will probably rain · perhaps next time · make a decision ·
                 a good option · keep a promise · expect a good result · worry about · find a solution
  frames       : I think it'll ___. · I'll ___. · Shall I ___? · Don't worry. I'll ___.
  grammar      : will for predictions, instant decisions, offers and promises
  linkers      : probably · perhaps · because · so · in that case
  pronunciation: contractions I'll / it'll / we'll · reassurance stress
"""

# ---------------------------------------------------------------- warm-up: crystal ball (make a prediction)
CRYSTAL = [('🌦', 'the weather tomorrow', "I think it'll be sunny."), ('⚽', 'the next Vietnam football match', "I think Vietnam will win."),
           ('📱', 'phones in 10 years', "I think they'll be very small."), ('☕', 'the price of coffee next year', "I think it'll probably go up."),
           ('🏠', 'your weekend', "I think I'll probably stay at home."), ('🎓', 'this English class in a month', "I think we'll speak better."),
           ('🚗', 'cars in 2040', "I think they'll drive themselves."), ('🌏', 'your next holiday', "Perhaps I'll go to Phu Quoc.")]

# ---------------------------------------------------------------- input: 4 uses of will (sort)
USES = [('🔮', 'Prediction', 'I think…'), ('⚡', 'Quick decision', 'right now'), ('🤝', 'Offer', 'help'), ('🤞', 'Promise', 'I promise')]
SORT = [  # sentence, use index
    ("Look at those clouds. I think it'll rain.", 0), ("The phone's ringing. I'll answer it!", 1), ('Your bags look heavy. Shall I carry one?', 2),
    ("I'll call you every day. I promise!", 3), ("Lan will probably pass the exam — she's very good.", 0), ("I'm hungry. I'll have a sandwich.", 1),
    ("You look tired. I'll make you a coffee.", 2), ("Don't worry. I won't tell anyone.", 3),
]

# ---------------------------------------------------------------- core words -> collocations
VOCAB = [
    dict(k='probably', w='probably', pos='adverb', ipa='/ˈprɒbəbli/', vi='có lẽ (khả năng cao)',
         col='will probably rain', kw='probably', col_vi='có lẽ sẽ mưa', ex='Take an umbrella. It will probably rain.'),
    dict(k='perhaps', w='perhaps', pos='adverb', ipa='/pəˈhæps/', vi='có lẽ, có thể',
         col='perhaps next time', kw='perhaps', col_vi='có lẽ lần sau', ex="I can't come today. Perhaps next time!"),
    dict(k='decision', w='decision', pos='noun', ipa='/dɪˈsɪʒn/', vi='quyết định',
         col='make a decision', kw='decision', col_vi='đưa ra quyết định', ex='I need to make a decision about my new job.'),
    dict(k='option', w='option', pos='noun', ipa='/ˈɒpʃn/', vi='lựa chọn',
         col='a good option', kw='option', col_vi='một lựa chọn tốt', ex="The bus is a good option — it's cheap."),
    dict(k='promise', w='promise', pos='noun / verb', ipa='/ˈprɒmɪs/', vi='lời hứa; hứa',
         col='keep a promise', kw='promise', col_vi='giữ lời hứa', ex='He always keeps his promises.'),
    dict(k='expect', w='expect', pos='verb', ipa='/ɪkˈspekt/', vi='mong đợi, dự đoán',
         col='expect a good result', kw='expect', col_vi='mong đợi kết quả tốt', ex='We expect a good result this year.'),
    dict(k='worry', w='worry', pos='verb', ipa='/ˈwʌri/', vi='lo lắng',
         col='worry about', kw='worry', col_vi='lo lắng về', ex="Don't worry about the test. You'll be fine."),
    dict(k='solution', w='solution', pos='noun', ipa='/səˈluːʃn/', vi='giải pháp',
         col='find a solution', kw='solution', col_vi='tìm ra giải pháp', ex="Let's find a solution together."),
]

# ---------------------------------------------------------------- pronunciation: hear the 'll  +  contractions & reassurance
HEAR = [("I'll walk to school.", 'I walk to school.'), ("We'll eat at home.", 'We eat at home.'), ("They'll help us.", 'They help us.'),
        ("I'll call you.", 'I call you.'), ("You'll love it.", 'You love it.'), ("We'll watch a film.", 'We watch a film.')]
CONTR = [("I will → I'll", '/aɪl/'), ("it will → it'll", '/ˈɪtl/'), ("we will → we'll", '/wiːl/')]
REASSURE = ["Don't WORRY. I'll HELP you.", "It'll be FINE.", "I'll CALL you TONIGHT.", "I WON’T FORGET. I PROMISE."]

# ---------------------------------------------------------------- listening (real recording, played from the source)
LISTEN = {
    'slide': 'A guest at home',
    'title': 'Can I get you anything?',
    'source': 'Oxford Online English · “Having a Guest in Your Home” (A2)',
    'url': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/09/Host-dialogue-full.mp3',
    'url_slow': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/09/Host-25pc-slower.mp3',
    'dur': 43,
    'gloss': [('Have a seat.', '= Mời ngồi.'), ('I just ate.', '= Tôi vừa ăn xong.'), ('biscuit', '= bánh quy (Anh-Anh)'),
              ('chocolate chip', '= (bánh) có hạt sô-cô-la'), ('tasty', '= ngon'), ('host', '= chủ nhà'), ('flat', '= căn hộ (Anh-Anh)')],
    'names': {'W': 'Woman', 'M': 'Man'},
    'script': [  # transcript from the source page, word for word
        ('W', 'Hi! Come in, come in, [[1|have a seat]].'),
        ('M', 'Thanks.'),
        ('W', 'Can I get you anything to eat?'),
        ('M', 'Er… No, thanks. [[2|I just ate]].'),
        ('W', 'How about [[3|a pear]]? They’re really good right now.'),
        ('M', 'I’m sure they are, but [[4|I don’t eat much fruit]]…'),
        ('W', 'Or would you like a biscuit? [[5|Chocolate chip]]—they’re really tasty!'),
        ('M', 'You’re very kind, but I’m really not hungry, thank you.'),
        ('W', 'Tea or coffee?'),
        ('M', 'What?'),
        ('W', 'Do you want a cup of tea or coffee?'),
        ('M', 'Erm… Well…'),
        ('W', 'Or, what about just [[6|a glass of water]]? You can’t say no to that!'),
        ('M', 'Okay, sure, I can have a glass of water.'),
        ('W', 'Here you go.'),
        ('M', 'Thanks. [[7|You’re a very good host]].'),
        ('W', 'Oh, thanks. [[8|Nobody’s ever come up to my flat before]] …'),
        ('M', 'Really?'),
    ],
    'qs': [  # script order · one point each · no question gives away another
        ('mc', 'After “Come in”, what does the woman ask him to do?', ['sit down', 'close the door', 'take off his shoes'], 'sit down'),
        ('mc', "Why doesn't he want anything to eat?", ['He just ate.', "He's in a hurry.", "He's on a diet."], 'He just ate.'),
        ('mc', 'Which fruit does she offer?', ['a pear', 'an apple', 'a banana'], 'a pear'),
        ('mc', 'Why does he say no to the fruit?', ["He doesn't eat much fruit.", "It isn't fresh.", "He doesn't like pears."], "He doesn't eat much fruit."),
        ('mc', 'What kind of biscuit is it?', ['chocolate chip', 'lemon', 'coconut'], 'chocolate chip'),
        ('mc', 'What does he say yes to in the end?', ['a glass of water', 'a cup of tea', 'a cup of coffee'], 'a glass of water'),
        ('mc', 'What does he say about her?', ["She's a very good host.", "She's a very good cook.", 'Her flat is very nice.'], "She's a very good host."),
        ('mc', 'What surprising thing does she tell him?', ['Nobody has visited her flat before.', 'She made the biscuits herself.', 'She lives alone.'], 'Nobody has visited her flat before.'),
    ],
}

# ---------------------------------------------------------------- model dialogue: a friend's problem → offers & promises
DIALOGUE = [
    ('N', "Hi Khang. You look worried. What's wrong?"),
    ('K', "I'm moving to a new flat on Saturday, and I have lots of boxes."),
    ('N', "Don't worry. I'll help you!"),
    ('K', "Really? Thanks! But I think it'll rain on Saturday."),
    ('N', "Perhaps it won't. Shall I ask my brother? He has a big car."),
    ('K', "That's a great solution! In that case, we won't need a taxi."),
    ('N', "OK. I'll call him tonight."),
    ('K', 'What time shall we start?'),
    ('N', "How about eight? I'll bring some food and drinks."),
    ('K', "Thank you so much. I'll cook dinner for you next week. I promise!"),
    ('N', "Great! Don't forget your promise!"),
    ('K', "I won't!"),
]
DLG_NAMES = {'N': 'Nga', 'K': 'Khang'}
DLG_Q = [
    ('Why is Khang worried?', ["He's moving to a new flat.", "He's lost his job."], "He's moving to a new flat."),
    ("Who has a big car?", ["Nga's brother", "Khang's father"], "Nga's brother"),
]
CARD = [('Problem', 'moving flat on Saturday', ['moving', 'movingflat', 'movingtoanewflat', 'movingtoanewflatonsaturday', 'movingflatonsaturday', 'movingonsaturday', 'lotsofboxes', 'movinghouse', 'newflat']),
        ("Nga's offer", "ask her brother (big car)", ['askherbrother', 'askmybrother', 'herbrother', 'brother', 'herbrotherscar', 'abigcar', 'bigcar', 'askherbrotherbigcar', 'help', 'helphim']),
        ('Start time', '8 o\'clock', ['8', 'eight', '8oclock', 'eightoclock', 'at8', 'ateight', '800']),
        ("Khang's promise", 'cook dinner next week', ['cookdinner', 'cookdinnerforher', 'cookdinnernextweek', 'cookdinnerforhernextweek', 'dinner', 'cookdinnerforyounextweek'])]

# ---------------------------------------------------------------- speaking: problem cards → offer help
PROBLEMS = [('🔋', 'My phone is dead.', "Shall I lend you my charger?"), ('🛍', 'These bags are so heavy!', "I'll carry one for you."),
            ('📘', "I don't understand the homework.", "Don't worry. I'll explain it."), ('😋', "I'm so hungry.", "Shall I make you a sandwich?"),
            ('🥵', "It's really hot in here.", "I'll open the window."), ('🚌', 'I missed the bus!', "Don't worry. I'll drive you."),
            ('🗺', "I'm lost. Where's the station?", "I'll show you. It's near here."), ('🎂', "I forgot Mum's birthday!", "Shall I help you buy a present?"),
            ('💻', "My laptop isn't working.", "Shall I have a look at it?"), ('☔', "It's raining and I haven't got an umbrella.", "Don't worry. I'll share my umbrella with you.")]

# ---------------------------------------------------------------- output: respond to 4 future situations
SITU = [('🔮', 'Prediction', 'Your friend has a job interview tomorrow and feels nervous.', "Don't worry. I think it'll go well. You'll probably get the job!"),
        ('⚡', 'Quick decision', "You're in a café. The waiter asks: “What would you like?”", "Hmm… I'll have an iced coffee, please."),
        ('🤝', 'Offer', 'An old man is trying to carry a heavy box up the stairs.', 'Excuse me, shall I help you? I’ll carry it for you.'),
        ('🤞', 'Promise', 'You forgot to call your mum last week. She is a bit sad.', "I'm sorry, Mum. I'll call you every Sunday. I promise!")]

# ---------------------------------------------------------------- real-life task: one spontaneous offer
OFFER_CARD = [('👤', 'Who needs help?', 'my neighbour'), ('🧩', 'What is the problem?', 'her bags are heavy'), ('🤝', 'My offer:', "Shall I carry them?")]

# ---------------------------------------------------------------- game: will tic-tac-toe
TTT = [('🌦', 'tomorrow’s weather', 'prediction'), ('📞', 'the phone is ringing', 'decision'), ('🧳', 'a heavy suitcase', 'offer'),
       ('🎂', "a friend's birthday", 'promise'), ('⭐', 'free choice', 'any will sentence'), ('🍜', 'the menu in a restaurant', 'decision'),
       ('📚', 'the test next week', 'prediction'), ('🪟', 'a hot classroom', 'offer'), ('🤫', 'a secret', 'promise')]

# ---------------------------------------------------------------- main structures (step-by-step slides)
STRUCTS = [
    dict(name="I think it'll…", q="I think it'll ___.", vi_q='Tôi nghĩ nó / trời sẽ ___.',
         a='Really? Why do you think so?', vi_a='Thật à? Sao bạn nghĩ vậy?',
         model='What will the weather be like tomorrow?',
         answers=[("I think it'll rain in the afternoon.", 'Tôi nghĩ chiều mai trời sẽ mưa.'),
                  ("I think it'll be very hot.", 'Tôi nghĩ trời sẽ rất nóng.'),
                  ("I think it'll probably be cloudy.", 'Tôi nghĩ có lẽ trời sẽ nhiều mây.')],
         tr=[('Tôi nghĩ bộ phim sẽ rất hay.', "I think the film will be great."),
             ('Tôi nghĩ có lẽ bài kiểm tra sẽ dễ.', "I think the test will probably be easy."),
             ('Tôi nghĩ ngày mai trời sẽ lạnh.', "I think it'll be cold tomorrow.")]),
    dict(name="I'll…", q="I'll ___.", vi_q='Tôi sẽ ___ (quyết định ngay).',
         a='Good idea!', vi_a='Ý hay đấy!',
         model="We haven't got any milk.",
         answers=[("I'll go to the shop.", 'Tôi sẽ đi ra cửa hàng.'),
                  ("I'll buy some on the way home.", 'Tôi sẽ mua trên đường về.'),
                  ("OK. I'll have tea without milk.", 'OK. Tôi sẽ uống trà không sữa.')],
         tr=[('Có người gõ cửa. Tôi sẽ ra mở!', "Someone's at the door. I'll get it!"),
             ('Tôi sẽ lấy món cơm gà.', "I'll have the chicken rice."),
             ('Lạnh quá. Tôi sẽ đóng cửa sổ.', "It's cold. I'll close the window.")]),
    dict(name='Shall I…?', q='Shall I ___?', vi_q='Để tôi ___ nhé?',
         a="Yes, please! / No, thanks. I'm OK.", vi_a='Vâng, cảm ơn! / Không cần đâu, tôi ổn.',
         model='This box is so heavy!',
         answers=[('Shall I carry it for you?', 'Để tôi mang giúp bạn nhé?'),
                  ('Shall I help you?', 'Để tôi giúp bạn nhé?'),
                  ('Shall I get a trolley?', 'Để tôi lấy xe đẩy nhé?')],
         tr=[('Để tôi mở cửa sổ nhé?', 'Shall I open the window?'),
             ('Để tôi gọi taxi cho bạn nhé?', 'Shall I call a taxi for you?'),
             ('Để tôi giải thích lại nhé?', 'Shall I explain it again?')]),
    dict(name="Don't worry. I'll…", q="Don't worry. I'll ___.", vi_q='Đừng lo. Tôi sẽ ___.',
         a='Thank you so much!', vi_a='Cảm ơn bạn nhiều!',
         model="Oh no! I can't find my keys!",
         answers=[("Don't worry. I'll help you look for them.", 'Đừng lo. Tôi sẽ giúp bạn tìm.'),
                  ("Don't worry. I'll call the landlord.", 'Đừng lo. Tôi sẽ gọi chủ nhà.'),
                  ("Don't worry. I'll find a solution.", 'Đừng lo. Tôi sẽ tìm ra cách.')],
         tr=[('Đừng lo. Tôi sẽ không đến muộn đâu.', "Don't worry. I won't be late."),
             ('Đừng lo. Tôi sẽ gọi cho bạn tối nay.', "Don't worry. I'll call you tonight."),
             ('Đừng lo. Tôi sẽ đưa bạn đến bệnh viện.', "Don't worry. I'll take you to the hospital.")]),
]
