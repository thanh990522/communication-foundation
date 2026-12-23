"""Lesson S17 — Advice, Rules & Obligation.
Language limited to the S17 syllabus (+ simple A1 words and earlier sessions):
  words        : rest · avoid · treatment · prescription · necessary · habit · appointment · recover
  collocations : get enough rest · avoid heavy exercise · receive treatment · follow a prescription ·
                 be medically necessary · develop a healthy habit · make an appointment · recover quickly
  frames       : You should probably ___. · You mustn't ___. · You don't have to ___. · If I were you, I'd ___.
  grammar      : should / shouldn't · must / mustn't · have to / don't have to
  linkers      : because · however · unless · so · in addition
  pronunciation: reduced have to /hæftə/ · stress contrast in mustn't vs don't have to
  real-life    : give one helpful English suggestion to a classmate
  output       : an advice conversation with all four modal meanings
"""

# ---------------------------------------------------------------- warm-up: good advice or bad advice?
ADVICE = [('🤧', 'When you have a cold, you should drink lots of water.', 1),
          ('🏋', 'When you have a fever, you should go to the gym.', 0),
          ('📱', "You shouldn't use your phone in bed late at night.", 1),
          ('☕', 'When you can’t sleep, you should drink coffee.', 0),
          ('🥗', 'You should eat fruit and vegetables every day.', 1),
          ('💊', 'You should take more tablets than the doctor says.', 0)]

# ---------------------------------------------------------------- input: four meanings (sort)
USES = [('💡', 'Good idea', 'should / shouldn’t'), ('✅', 'Necessary', 'must / have to'),
        ('⛔', 'Not allowed', 'mustn’t'), ('🆗', 'Not necessary', 'don’t have to')]
SORT = [  # sentence, meaning index
    ('You look tired. You should go to bed early.', 0), ('You have to show your card at reception.', 1),
    ('You mustn’t use your phone in the hospital.', 2), ('It’s free. You don’t have to pay.', 3),
    ("You shouldn't eat so much sugar.", 0), ('Patients must arrive ten minutes early.', 1),
    ('You mustn’t eat anything before the blood test.', 2), ('You don’t have to wait. The nurse is free now.', 3)]

# ---------------------------------------------------------------- core words -> collocations
VOCAB = [
    dict(k='rest', w='rest', pos='noun / verb', ipa='/rest/', vi='sự nghỉ ngơi; nghỉ ngơi',
         col='get enough rest', kw='rest', col_vi='nghỉ ngơi đủ', ex='You need to get enough rest before the big race.'),
    dict(k='avoid', w='avoid', pos='verb', ipa='/əˈvɔɪd/', vi='tránh',
         col='avoid heavy exercise', kw='avoid', col_vi='tránh tập thể dục nặng', ex='After the operation, she has to avoid heavy exercise for a month.'),
    dict(k='treatment', w='treatment', pos='noun', ipa='/ˈtriːtmənt/', vi='sự điều trị',
         col='receive treatment', kw='treatment', col_vi='được điều trị', ex='He received treatment for his back at the local hospital.'),
    dict(k='prescription', w='prescription', pos='noun', ipa='/prɪˈskrɪpʃn/', vi='đơn thuốc',
         col='follow a prescription', kw='prescription', col_vi='làm theo đơn thuốc', ex='Follow the prescription carefully and finish all the tablets.'),
    dict(k='necessary', w='necessary', pos='adjective', ipa='/ˈnesəsəri/', vi='cần thiết',
         col='be medically necessary', kw='necessary', col_vi='cần thiết về mặt y tế', ex="An X-ray isn't medically necessary for a small cut."),
    dict(k='habit', w='habit', pos='noun', ipa='/ˈhæbɪt/', vi='thói quen',
         col='develop a healthy habit', kw='habit', col_vi='tạo một thói quen lành mạnh', ex='Walking to work is an easy way to develop a healthy habit.'),
    dict(k='appointment', w='appointment', pos='noun', ipa='/əˈpɔɪntmənt/', vi='cuộc hẹn',
         col='make an appointment', kw='appointment', col_vi='đặt lịch hẹn', ex='I called the clinic to make an appointment for Friday.'),
    dict(k='recover', w='recover', pos='verb', ipa='/rɪˈkʌvə(r)/', vi='hồi phục',
         col='recover quickly', kw='recover', col_vi='hồi phục nhanh', ex='Young people usually recover quickly from a cold.'),
]

# ---------------------------------------------------------------- pronunciation: mustn't or don't have to? + reduced have to
HEAR = [("You mustn't drive today.", "You don't have to drive today."),
        ("You mustn't eat this.", "You don't have to eat this."),
        ("You mustn't stay in bed.", "You don't have to stay in bed."),
        ("You mustn't pay now.", "You don't have to pay now."),
        ("You mustn't come back tomorrow.", "You don't have to come back tomorrow."),
        ("You mustn't take these tablets.", "You don't have to take these tablets.")]
HAVETO = [('I have to rest.', '/aɪ ˈhæftə rest/'), ('She has to stay at home.', '/ʃi ˈhæstə steɪ/'), ('Do I have to come back?', '/du aɪ ˈhæftə kʌm bæk/')]
STRESS = ["You MUSTN'T run.", "You DON'T have to run.", "You SHOULD probably REST."]

# ---------------------------------------------------------------- listening (real recording, played from the source)
LISTEN = {
    'slide': 'First aid at home',
    'title': 'You’re bleeding!',
    'source': 'Oxford Online English · “Injuries and First Aid” listening lesson (B1)',
    'url': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/05/First-aid-full.mp3',
    'url_slow': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/05/First-aid-25pc-slower.mp3',
    'dur': 62,
    'gloss': [('bleeding', '= đang chảy máu'), ('nasty', '= (vết thương) nặng, xấu'), ('A&E', '= khoa cấp cứu'),
              ('a dressing', '= miếng băng gạc'), ('keep pressure on it', '= ấn giữ chặt'), ('disinfectant', '= thuốc sát trùng'),
              ('stitches', '= mũi khâu'), ('heal', '= lành lại'), ('a scar', '= vết sẹo'), ('infected', '= bị nhiễm trùng')],
    'names': {'W': 'Woman', 'M': 'Man'},
    'script': [  # transcript from the source page, word for word
        ('W', 'You’re bleeding! What did you do to yourself?'),
        ('M', 'I just [[1|slipped and fell against the door]]. I think the door handle must have cut me.'),
        ('W', '[[2|It looks pretty nasty]]. Do you think you should go to A&E?'),
        ('M', 'No, I don’t think so. [[3|I’ll just clean it up, put a dressing on it]], and it’ll be fine.'),
        ('W', 'Alright, let’s see… Take this towel and make sure you [[4|keep pressure on it]].'),
        ('M', 'OK. Do you have any disinfectant?'),
        ('W', 'Yeah, somewhere. I’ll look for it in a minute. Are you sure you don’t want to go to hospital? It’s quite a big cut. '
              'I think [[5|it might need stitches]].'),
        ('M', 'Well, let’s stop the bleeding and get it clean, and then we can have a proper look.'),
        ('W', 'Something like that won’t heal well if you don’t get stitches. [[6|You’ll have a bad scar]].'),
        ('M', 'Yeah, but you know what it’s like in A&E. [[7|We’ll have to wait for hours]].'),
        ('W', 'At least we need to check that it’s clean and there’s no dirt or anything inside it. If it gets infected, you’ll have a serious problem.'),
        ('M', 'Hmm, I suppose you’re right. OK, [[8|let’s put a dressing on it, then we can go]].'),
    ],
    'qs': [  # script order · one point each · no question gives away another
        ('mc', 'What happened to the man?', ['He slipped and fell against a door.', 'He cut himself with a knife.', 'He fell down the stairs.'],
         'He slipped and fell against a door.'),
        ('mc', 'What does the woman think of the cut at first?', ['It looks quite bad.', 'It looks very small.', 'It has stopped bleeding.'], 'It looks quite bad.'),
        ('mc', 'What does the man want to do?', ['clean it and cover it himself', 'ask a neighbour for help', 'wait until tomorrow'], 'clean it and cover it himself'),
        ('mc', 'What does the woman tell him to do with the towel?', ['press it on the cut', 'wash the cut with it', 'put ice in it'], 'press it on the cut'),
        ('mc', 'What does she think the cut might need?', ['stitches', 'an X-ray', 'some cream'], 'stitches'),
        ('mc', 'What will happen if it doesn’t heal well?', ['He’ll have a bad scar.', 'It’ll start bleeding again.', 'He won’t be able to move his arm.'],
         'He’ll have a bad scar.'),
        ('mc', 'Why doesn’t the man want to go to A&E?', ['They’ll have to wait a long time.', 'It’s too expensive.', 'It’s too far away.'],
         'They’ll have to wait a long time.'),
        ('mc', 'What do they decide in the end?', ['to go to hospital', 'to stay at home and rest', 'to call a doctor tomorrow'],
         'to go to hospital'),
    ],
}

# ---------------------------------------------------------------- model dialogue: a friend with a painful ankle
DIALOGUE = [
    ('T', 'Hi Mai. Why are you walking like that?'),
    ('M', "I hurt my ankle on Sunday. It's really painful."),
    ('T', 'Oh no! Have you seen a doctor?'),
    ('M', "Yes. She says I mustn't run for two weeks because it needs time to heal."),
    ('T', 'What else did she say?'),
    ('M', "I have to put ice on it twice a day. However, I don't have to stay at home."),
    ('T', "You should probably sit down, then. If I were you, I'd take the lift today."),
    ('M', 'Good idea. In addition, I have to avoid heavy exercise, so no gym this week.'),
    ('T', "You'll recover quickly if you follow her advice."),
    ('M', "I hope so. I'll see her again on Monday unless it gets better."),
]
DLG_NAMES = {'T': 'Tuan', 'M': 'Mai'}
DLG_Q = [
    ('When did Mai hurt her ankle?', ['on Sunday', 'on Saturday'], 'on Sunday'),
    ('When will Mai see the doctor again (if it doesn’t get better)?', ['on Monday', 'on Friday'], 'on Monday'),
]
CARD = [('⛔ Mustn’t…', 'run for two weeks', ['runfortwoweeks', 'run2weeks', 'runfor2weeks', 'run', 'running', 'runtwoweeks', 'runningfortwoweeks', 'gorunning']),
        ('✅ Has to…', 'put ice on it twice a day', ['puticeonittwiceaday', 'puticeontwiceaday', 'iceittwiceaday', 'puticeonit', 'putice', 'ice', 'puticeonherankle',
                                                    'puticeonherankletwiceaday', 'puticeonit2timesaday', 'puticeitwiceaday']),
        ('🆗 Doesn’t have to…', 'stay at home', ['stayathome', 'stayhome', 'stayinghome', 'stayingathome']),
        ('💡 Tuan’s advice', 'sit down + take the lift', ['sitdowntakethelift', 'sitdownandtakethelift', 'sitdown+takethelift', 'takethelift', 'sitdown',
                                                          'sitdownandtakealift', 'takealift', 'usethelift', 'sitdownusethelift', 'sitdownandusethelift'])]

# ---------------------------------------------------------------- speaking: advice cards (problem → advice)
PROBLEMS = [('🤧', "I've had a cough for two weeks.", "You should probably see a doctor. If I were you, I'd make an appointment today."),
            ('😴', "I can't sleep at night.", "If I were you, I'd stop drinking coffee after lunch. You shouldn't use your phone in bed."),
            ('🦵', 'I hurt my knee playing football.', "You mustn't play for a few weeks. You should probably get enough rest."),
            ('😩', 'I always feel exhausted at work.', "You should probably go to bed earlier. If I were you, I'd take a short walk at lunchtime."),
            ('🍔', 'I eat fast food every day.', "If I were you, I'd cook at home more. You don't have to stop completely, but you should eat more vegetables."),
            ('🔙', 'My back hurts after work.', "You should probably take a break every hour. If I were you, I'd avoid heavy bags."),
            ('🏃', 'I want to get fit quickly.', "You don't have to go to the gym every day. If I were you, I'd start with short walks."),
            ('🤒', "I've got a fever, but I've got an exam tomorrow.", "You should probably call your teacher. If I were you, I'd get enough rest tonight.")]
AD_FRAME = [('A', "I've got / I've had {a problem}."), ('B', 'You should probably {see a doctor}.'), ('B', "If I were you, I'd {make an appointment}."),
            ('B', "You mustn't {…} / You don't have to {…}."), ('A', "That's a good idea. Thanks!")]

# ---------------------------------------------------------------- speaking: the doctor's orders (four situations → four meanings)
ORDERS = [('🤒', 'After the flu', ['take the tablets twice a day', 'go back to work this week', 'stay in bed all day', 'drink lots of water'],
           "I have to take the tablets twice a day. I mustn't go back to work this week. I don't have to stay in bed all day, but I should drink lots of water."),
          ('🦷', 'After a tooth operation', ['brush very gently', 'eat anything for two hours', 'come back next week', 'eat soft food for a few days'],
           "I have to brush very gently. I mustn't eat anything for two hours. I don't have to come back next week. I should eat soft food for a few days."),
          ('💪', 'A broken arm', ['wear the cast for six weeks', 'get the cast wet', 'stay in hospital', 'move my fingers every day'],
           "I have to wear the cast for six weeks. I mustn't get the cast wet. I don't have to stay in hospital. I should move my fingers every day."),
          ('😩', 'A bad back', ['take a break every hour', 'lift heavy things', 'stop walking', 'do some gentle exercise'],
           "I have to take a break every hour. I mustn't lift heavy things. I don't have to stop walking. I should do some gentle exercise.")]
ORDER_TAGS = [('✅', 'have to'), ('⛔', "mustn't"), ('🆗', "don't have to"), ('💡', 'should')]

# ---------------------------------------------------------------- output: advice conversation (all four meanings)
TALK_CHECK = [('💡', 'good idea', 'You should probably… / If I were you, I’d…'), ('✅', 'necessary', 'You have to… / You must…'),
              ('⛔', 'not allowed', 'You mustn’t…'), ('🆗', 'not necessary', 'You don’t have to…'),
              ('🔗', 'reason', 'because… / so…'), ('➕', 'more ideas', 'however · unless · in addition')]
TALK_PROBS = [('🏋', 'I want to run a 5 km race next month.'), ('🤧', "I've got a bad cold, and I have a trip on Friday."),
              ('📚', "I've got exams next week, and I feel exhausted."), ('🦵', 'I hurt my ankle, but I want to play football on Sunday.')]

# ---------------------------------------------------------------- real-life task: one helpful suggestion for a classmate
SUG_CARD = [('👤', "Classmate's name:", 'Nam'), ('😟', 'Their problem:', "can't sleep well"),
            ('💡', "If I were you, I'd…", 'turn off your phone at 10 p.m.'), ('🔗', 'because…', 'the light keeps you awake'),
            ('➕', 'In addition, you should…', 'avoid coffee after lunch')]

# ---------------------------------------------------------------- game: sign race (sign → rule)
SIGNS = [('🚭', 'NO SMOKING', "You mustn't smoke here."), ('🧼', 'PLEASE WASH YOUR HANDS', 'You have to wash your hands.'),
         ('🅿️', 'FREE PARKING', "You don't have to pay for parking."), ('📵', 'PHONES OFF', "You mustn't use your phone."),
         ('🎫', 'NO APPOINTMENT NEEDED', "You don't have to make an appointment."), ('🪪', 'BRING YOUR ID CARD', 'You have to bring your ID card.'),
         ('🍫', 'NO FOOD OR DRINK', "You mustn't eat or drink here."), ('🆓', 'FREE ENTRY', "You don't have to pay."),
         ('😷', 'MASKS REQUIRED', 'You have to wear a mask.'), ('🤫', 'QUIET PLEASE', "You mustn't talk loudly.")]

# ---------------------------------------------------------------- main structures (step-by-step slides)
STRUCTS = [
    dict(name='You should probably…', q='You should probably ___.', vi_q='Có lẽ bạn nên ___.',
         a="That's a good idea. Thanks!", vi_a='Ý hay đấy. Cảm ơn nhé!',
         model="I've had a headache for three days.",
         answers=[('You should probably see a doctor.', 'Có lẽ bạn nên đi khám bác sĩ.'),
                  ('You should probably drink more water.', 'Có lẽ bạn nên uống nhiều nước hơn.'),
                  ("You should probably take a break from your computer.", 'Có lẽ bạn nên nghỉ ngơi, rời khỏi máy tính.')],
         tr=[('Có lẽ bạn nên nghỉ ngơi đủ.', 'You should probably get enough rest.'),
             ('Có lẽ bạn nên đặt lịch hẹn.', 'You should probably make an appointment.'),
             ('Bạn không nên ăn quá nhiều đường.', "You shouldn't eat so much sugar.")]),
    dict(name="You mustn't…", q="You mustn't ___.", vi_q='Bạn không được ___.',
         a='OK. For how long?', vi_a='Vâng. Trong bao lâu ạ?',
         model='Can I play football this weekend?',
         answers=[("No, you mustn't play football for two weeks.", 'Không, bạn không được chơi bóng đá trong hai tuần.'),
                  ("You mustn't run or jump.", 'Bạn không được chạy hay nhảy.'),
                  ("Sorry, you mustn't. Your knee needs rest.", 'Xin lỗi, không được. Đầu gối bạn cần nghỉ.')],
         tr=[('Bạn không được lái xe sau khi uống thuốc này.', "You mustn't drive after you take this medicine."),
             ('Bạn không được mang vật nặng.', "You mustn't carry heavy things."),
             ('Bạn không được ăn gì trước khi xét nghiệm.', "You mustn't eat anything before the test.")]),
    dict(name="You don't have to…", q="You don't have to ___.", vi_q='Bạn không cần phải ___.',
         a='Oh, good. Thank you.', vi_a='Ồ, tốt quá. Cảm ơn.',
         model='Do I have to stay in bed?',
         answers=[("No, you don't have to stay in bed, but you should rest.", 'Không, bạn không cần nằm trên giường, nhưng nên nghỉ ngơi.'),
                  ("You don't have to stay at home. You can go to work.", 'Bạn không cần ở nhà. Bạn có thể đi làm.'),
                  ("You don't have to come back unless it gets worse.", 'Bạn không cần quay lại trừ khi nó nặng hơn.')],
         tr=[('Bạn không cần phải đặt lịch hẹn.', "You don't have to make an appointment."),
             ('Bạn không cần phải trả tiền.', "You don't have to pay."),
             ('Cô ấy không cần phải ở lại bệnh viện.', "She doesn't have to stay in hospital.")]),
    dict(name="If I were you, I'd…", q="If I were you, I'd ___.", vi_q='Nếu tôi là bạn, tôi sẽ ___.',
         a="You're right. I'll do that.", vi_a='Bạn nói đúng. Tôi sẽ làm vậy.',
         model='I feel exhausted all the time.',
         answers=[("If I were you, I'd go to bed earlier.", 'Nếu tôi là bạn, tôi sẽ đi ngủ sớm hơn.'),
                  ("If I were you, I'd take a few days off.", 'Nếu tôi là bạn, tôi sẽ nghỉ vài ngày.'),
                  ("If I were you, I'd make an appointment with a doctor.", 'Nếu tôi là bạn, tôi sẽ đặt lịch khám bác sĩ.')],
         tr=[('Nếu tôi là bạn, tôi sẽ đi bộ đến chỗ làm.', "If I were you, I'd walk to work."),
             ('Nếu tôi là bạn, tôi sẽ uống nhiều nước hơn.', "If I were you, I'd drink more water."),
             ('Nếu tôi là bạn, tôi sẽ tránh tập thể dục nặng.', "If I were you, I'd avoid heavy exercise.")]),
]
