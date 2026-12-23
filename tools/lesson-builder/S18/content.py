"""Lesson S18 — At the Clinic & Pharmacy.
From the syllabus (Week 06, S18):
  goal         : make an appointment, understand medicine instructions, check important information again
  words        : dose · tablet · twice a day · side effect · prescription · pharmacist · appointment · emergency
  collocations : the correct dose · take a tablet · twice a day · a possible side effect · fill a prescription ·
                 ask the pharmacist · make an appointment · a medical emergency
  frames       : How often should I take ___? · How long should I ___? · Are there any side effects? · Could you write that down?
NOT in the available copy of the syllabus (the page is cut after the frames) — chosen to match the goal and the frames:
  grammar      : questions with should (How often / How long / How many / When should I…?) · instructions (Take… / Don't…) ·
                 once / twice / three times a day · every … hours · for … days · before / after meals
  linkers      : before · after · then · if · even if
  pronunciation: checking intonation (Twice a day? ↗) · -teen vs -ty (fifteen / fifty)
  real-life    : make my medicine card in English
  output       : a pharmacy role-play: ask the four questions, check the information, repeat the instructions back
"""

# ---------------------------------------------------------------- warm-up: where should you go?
PLACES = [('🏥', 'clinic', 'make an appointment'), ('💊', 'pharmacy', 'ask the pharmacist'), ('🚑', 'emergency', 'call 115')]
WHERE = [('🤕', 'You have a small headache and need some painkillers.', 1),
         ('🤧', "You've had a bad cough for three weeks.", 0),
         ('😰', "An old man in the street can't breathe.", 2),
         ('📄', 'The doctor gave you a prescription this morning.', 1),
         ('🩺', 'You want a health check-up next month.', 0),
         ('🚗', 'There is a bad car accident, and a woman is bleeding a lot.', 2)]

# ---------------------------------------------------------------- input: read the medicine label (fictional product)
LABEL = {'name': 'COLDEX', 'sub': 'Cold & flu tablets · 16 tablets',
         'lines': [('dose', 'Adults: take 2 tablets every 6 hours.'), ('max', 'Do not take more than 8 tablets in 24 hours.'),
                   ('food', 'Take after meals, with a glass of water.'), ('side', 'May make you sleepy. Do not drive.'),
                   ('long', 'Do not use for more than 5 days. If you do not feel better, see a doctor.')]}
LABEL_Q = [('💊', 'How many tablets should I take?', 'Two tablets.', 'dose'),
           ('⏰', 'How often should I take them?', 'Every six hours.', 'dose'),
           ('🔢', 'How many can I take in one day?', 'Eight tablets — not more.', 'max'),
           ('🍽', 'When should I take them?', 'After meals, with a glass of water.', 'food'),
           ('⚠️', 'Are there any side effects?', 'They may make you sleepy, so you mustn’t drive.', 'side'),
           ('📅', 'How long can I take them for?', 'Five days. If I don’t feel better, I should see a doctor.', 'long')]

# ---------------------------------------------------------------- core words -> collocations
VOCAB = [
    dict(k='dose', w='dose', pos='noun', ipa='/dəʊs/', vi='liều dùng',
         col='the correct dose', kw='dose', col_vi='đúng liều', ex='Check the box to find the correct dose for children.'),
    dict(k='tablet', w='tablet', pos='noun', ipa='/ˈtæblət/', vi='viên thuốc',
         col='take a tablet', kw='tablet', col_vi='uống một viên thuốc', ex='I take a tablet every morning with breakfast.'),
    dict(k='twice', w='twice a day', pos='phrase', ipa='/ˌtwaɪs ə ˈdeɪ/', vi='hai lần mỗi ngày',
         col='twice a day', kw='twice', col_vi='hai lần một ngày', ex='Use these eye drops twice a day, morning and evening.'),
    dict(k='side', w='side effect', pos='noun', ipa='/ˈsaɪd ɪfekt/', vi='tác dụng phụ',
         col='a possible side effect', kw='side effect', col_vi='một tác dụng phụ có thể xảy ra', ex='Feeling sleepy is a possible side effect of this medicine.'),
    dict(k='prescription', w='prescription', pos='noun', ipa='/prɪˈskrɪpʃn/', vi='đơn thuốc',
         col='fill a prescription', kw='prescription', col_vi='mua thuốc theo đơn', ex='You can fill your prescription at the pharmacy next to the clinic.'),
    dict(k='pharmacist', w='pharmacist', pos='noun', ipa='/ˈfɑːməsɪst/', vi='dược sĩ',
         col='ask the pharmacist', kw='pharmacist', col_vi='hỏi dược sĩ', ex="If you aren't sure about the dose, ask the pharmacist."),
    dict(k='appointment', w='appointment', pos='noun', ipa='/əˈpɔɪntmənt/', vi='cuộc hẹn',
         col='make an appointment', kw='appointment', col_vi='đặt lịch hẹn', ex='My mother made an appointment with the eye doctor for Tuesday.'),
    dict(k='emergency', w='emergency', pos='noun', ipa='/iˈmɜːdʒənsi/', vi='trường hợp khẩn cấp',
         col='a medical emergency', kw='emergency', col_vi='một ca cấp cứu y tế', ex='In a medical emergency in Vietnam, call 115.'),
]

# ---------------------------------------------------------------- pronunciation: -teen or -ty? + checking intonation
HEAR = [("It's fifteen thousand dong.", "It's fifty thousand dong."),
        ('Come back in thirteen days.', 'Come back in thirty days.'),
        ('The clinic opens at two fifteen.', 'The clinic opens at two fifty.'),
        ('Go to room fourteen, please.', 'Go to room forty, please.'),
        ("It's sixteen thousand dong.", "It's sixty thousand dong."),
        ('Your appointment is on the thirteenth.', 'Your appointment is on the thirtieth.')]
CHECK = ['Twice a day?', 'After meals?', 'For five days?', 'Sorry, how many tablets?']
STRESS = ['fifTEEN · FIFty', 'thirTEEN · THIRty']

# ---------------------------------------------------------------- listening: dialogue written for this lesson (text-to-speech)
LISTEN = {
    'slide': 'At the pharmacy',
    'title': 'I’d like to fill this prescription',
    'source': 'a dialogue written for this lesson · voices: text-to-speech (not a real recording)',
    'url': '', 'url_slow': '', 'local': True, 'tag': 'a lesson dialogue',
    'dur': 0,
    'gloss': [('fill a prescription', '= mua thuốc theo đơn'), ('allergic to', '= dị ứng với'), ('after meals', '= sau bữa ăn'),
              ('even if', '= ngay cả khi'), ('a rash', '= phát ban'), ('Got it.', '= Tôi hiểu rồi.')],
    'names': {'P': 'Pharmacist', 'C': 'Customer'},
    'script': [
        ('P', 'Good afternoon. How can I help you?'),
        ('C', 'Hi. I’d like to [[1|fill this prescription]], please.'),
        ('P', 'Of course. Are you allergic to any medicines?'),
        ('C', '[[2|No, I’m not]].'),
        ('P', 'OK. Here you are. These are your tablets.'),
        ('C', 'Thanks. How often should I take them?'),
        ('P', 'Take one tablet [[3|three times a day]], [[4|after meals]].'),
        ('C', 'Sorry, twice a day?'),
        ('P', 'No, three times a day: in the morning, at lunchtime and in the evening.'),
        ('C', 'Got it. And how long should I take them for?'),
        ('P', '[[5|For seven days]]. [[6|Finish all the tablets]], even if you feel better.'),
        ('C', 'Are there any side effects?'),
        ('P', 'Some people get [[7|a stomach ache]]. If you get a rash, stop taking them and call your doctor.'),
        ('C', '[[8|Could you write that down for me]], please?'),
        ('P', 'Sure. I’ll write it on the box for you.'),
        ('C', 'That’s great. Thank you very much.'),
    ],
    'qs': [  # script order · one point each · no question gives away another
        ('mc', 'Why is the woman at the pharmacy?', ['to fill a prescription', 'to buy some cough medicine', 'to make an appointment'], 'to fill a prescription'),
        ('mc', 'Is she allergic to any medicines?', ['No, she isn’t.', 'Yes, to one medicine.', 'She doesn’t know.'], 'No, she isn’t.'),
        ('mc', 'How often should she take the tablets?', ['three times a day', 'twice a day', 'once a day'], 'three times a day'),
        ('mc', 'When should she take them?', ['after meals', 'before meals', 'before bed'], 'after meals'),
        ('mc', 'How long should she take them for?', ['seven days', 'five days', 'ten days'], 'seven days'),
        ('mc', 'What should she do if she feels better before the end?', ['finish all the tablets', 'stop taking them', 'take one a day'], 'finish all the tablets'),
        ('mc', 'What is a possible side effect?', ['a stomach ache', 'a headache', 'feeling dizzy'], 'a stomach ache'),
        ('mc', 'What does the woman ask the pharmacist to do?', ['write the information down', 'call her doctor', 'give her a bag'], 'write the information down'),
    ],
}
LISTEN_VOICES = {'P': 'GUY', 'C': 'SONIA'}

# ---------------------------------------------------------------- model dialogue: phoning the clinic
DIALOGUE = [
    ('R', 'Good morning, City Clinic. How can I help you?'),
    ('N', "Hi. I'd like to make an appointment with a doctor, please."),
    ('R', "Of course. What's the problem?"),
    ('N', "I've had a bad cough for two weeks, and it's getting worse."),
    ('R', 'Is it a medical emergency? Can you breathe OK?'),
    ('N', "Yes, I can. It isn't an emergency."),
    ('R', 'OK. We have tomorrow at 9:30 or Friday at 2:15.'),
    ('N', 'Tomorrow at 9:30, please. Should I bring anything?'),
    ('R', 'Please bring your ID card and arrive ten minutes early.'),
    ('N', 'Sorry, could you write that down? Maybe in a text message?'),
    ('R', "Of course. I'll send you a text now. See you tomorrow!"),
]
DLG_NAMES = {'R': 'Receptionist', 'N': 'Nam'}
DLG_Q = [
    ('Is it an emergency?', ['No, it isn’t.', 'Yes, it is.'], 'No, it isn’t.'),
    ('What other time does the clinic offer?', ['Friday at 2:15', 'Friday at 2:50'], 'Friday at 2:15'),
]
CARD = [('📅 Day & time', 'tomorrow at 9:30', ['tomorrowat930', 'tomorrow930', 'tomorrowat9:30', 'tomorrow9:30', 'tomorrowatninethirty', 'tomorrowninethirty',
                                              'tomorrowmorningat930', 'at930tomorrow', '930tomorrow']),
        ('🤧 Problem', 'a bad cough for two weeks', ['abadcoughfortwoweeks', 'badcoughfortwoweeks', 'abadcoughfor2weeks', 'badcoughfor2weeks', 'acoughfortwoweeks',
                                                    'coughfortwoweeks', 'coughfor2weeks', 'badcough', 'abadcough', 'cough', 'acough']),
        ('🪪 Bring', 'his ID card', ['hisidcard', 'idcard', 'anidcard', 'yourid card', 'youridcard', 'id', 'hisid', 'identitycard', 'hisidentitycard']),
        ('⏰ Arrive', 'ten minutes early', ['tenminutesearly', '10minutesearly', '10minsearly', 'tenminsearly', 'tenminutesbefore', '10minutesbefore'])]

# ---------------------------------------------------------------- speaking: pharmacy role-play cards (fictional products)
MEDS = [('🍯', 'Cough syrup', '10 ml', 'three times a day', 'for five days', 'It can make you sleepy.',
         "So I take 10 ml three times a day for five days. And it can make me sleepy. Right?"),
        ('💊', 'Painkillers', '2 tablets', 'every six hours', 'for three days', 'Take them after food, or you may get a stomach ache.',
         "So I take two tablets every six hours for three days, after food. Right?"),
        ('🤧', 'Allergy tablets', '1 tablet', 'once a day', 'for two weeks', 'They can make you a little sleepy.',
         "So I take one tablet once a day for two weeks. They can make me a little sleepy. Right?"),
        ('👁', 'Eye drops', '2 drops in each eye', 'four times a day', 'for one week', 'They may sting a little.',
         "So I use two drops in each eye four times a day for one week. Right?"),
        ('🩹', 'Skin cream', 'a thin layer', 'twice a day', 'for ten days', 'Your skin may go a little red.',
         "So I put on a thin layer twice a day for ten days. My skin may go red. Right?"),
        ('🍬', 'Throat sweets', '1 sweet', 'every three hours', 'for up to five days', 'No common side effects.',
         "So I have one sweet every three hours, for up to five days. Right?")]
PH_FRAME = [('C', 'How often should I take {it / them}?'), ('P', 'Take {two tablets} {twice a day}.'), ('C', 'How long should I {take them for}?'),
            ('P', 'For {five days}.'), ('C', 'Are there any side effects?'), ('C', 'Sorry, {twice a day}? Could you write that down?')]

# ---------------------------------------------------------------- speaking: phone the clinic (four situations)
CALLS = [('🦷', 'Dentist', "toothache · 3 days · Saturday morning?",
          "Hi. I'd like to make an appointment with the dentist, please. I've had a toothache for three days. Do you have anything on Saturday morning?"),
         ('🤒', 'Family doctor', 'your son · fever since last night · today?',
          "Hello. I'd like to make an appointment for my son, please. He's had a fever since last night. Can he see a doctor today?"),
         ('🦵', 'Sports clinic', 'painful knee · football · after 5 p.m.?',
          "Hi. I'd like to make an appointment, please. I've got a painful knee from football. Do you have anything after 5 p.m.?"),
         ('👁', 'Eye clinic', 'dizzy + headaches · 2 weeks · next week?',
          "Hello. I'd like to make an appointment with the eye doctor. I've had headaches and I've felt dizzy for two weeks. Is next week OK?")]

# ---------------------------------------------------------------- output: pharmacy role-play checklist
TALK_CHECK = [('⏰', 'how often', 'How often should I take…?'), ('📅', 'how long', 'How long should I…?'),
              ('⚠️', 'side effects', 'Are there any side effects?'), ('🔁', 'check', 'Sorry, twice a day?'),
              ('✍️', 'write it down', 'Could you write that down?'), ('✅', 'repeat it back', 'So I take… Right?')]

# ---------------------------------------------------------------- real-life task: my medicine card
MED_CARD = [('💊', 'Medicine:', 'vitamin C'), ('🔢', 'Dose:', '1 tablet'), ('⏰', 'How often:', 'once a day'),
            ('🍽', 'When:', 'after breakfast'), ('📅', 'How long:', 'for one month'), ('⚠️', 'Side effects:', 'none')]

# ---------------------------------------------------------------- game: label race (label line + question → full answer)
LRACE = [('💊', 'Take 1 tablet 3 times a day.', 'How often?', 'You should take one tablet three times a day.'),
         ('🍯', '10 ml before bed.', 'When?', 'You should take ten millilitres before bed.'),
         ('📅', 'Use for 7 days.', 'How long?', 'You should use it for seven days.'),
         ('⏰', '2 tablets every 4 hours.', 'How many? How often?', 'You should take two tablets every four hours.'),
         ('⚠️', 'May cause a headache.', 'Side effects?', 'It may give you a headache.'),
         ('🍽', 'Take with food.', 'When?', 'You should take it with food.'),
         ('🚫', 'Max. 6 tablets in 24 hours.', 'How many in a day?', "You mustn't take more than six tablets a day."),
         ('👁', '1 drop in each eye, twice a day.', 'How often?', 'You should use one drop in each eye twice a day.'),
         ('🚗', 'May make you sleepy. Do not drive.', 'Side effects?', "It may make you sleepy, so you mustn't drive."),
         ('🩺', 'If no better after 3 days, see a doctor.', 'What if it doesn’t work?', 'If you don’t feel better after three days, you should see a doctor.')]

# ---------------------------------------------------------------- main structures (step-by-step slides)
STRUCTS = [
    dict(name='How often should I take…?', q='How often should I take ___?', vi_q='Tôi nên uống ___ bao lâu một lần?',
         a='Take one tablet twice a day.', vi_a='Uống một viên, hai lần một ngày.',
         model='Here are your tablets.',
         answers=[('How often should I take them?', 'Tôi nên uống chúng bao lâu một lần?'),
                  ('How often should I take this cough syrup?', 'Tôi nên uống siro ho này bao lâu một lần?'),
                  ('How often should I take the painkillers?', 'Tôi nên uống thuốc giảm đau bao lâu một lần?')],
         tr=[('Tôi nên uống những viên thuốc này bao lâu một lần?', 'How often should I take these tablets?'),
             ('Tôi nên uống thuốc này bao lâu một lần?', 'How often should I take this medicine?'),
             ('Con tôi nên uống siro bao lâu một lần?', 'How often should my son take the syrup?')]),
    dict(name='How long should I…?', q='How long should I ___?', vi_q='Tôi nên ___ trong bao lâu?',
         a='For five days.', vi_a='Trong năm ngày.',
         model='Take two tablets after meals.',
         answers=[('How long should I take them for?', 'Tôi nên uống chúng trong bao lâu?'),
                  ('How long should I use the cream?', 'Tôi nên dùng kem trong bao lâu?'),
                  ('How long should I stay at home?', 'Tôi nên ở nhà trong bao lâu?')],
         tr=[('Tôi nên dùng thuốc nhỏ mắt này trong bao lâu?', 'How long should I use these eye drops?'),
             ('Tôi nên nghỉ ngơi trong bao lâu?', 'How long should I rest?'),
             ('Tôi nên đợi bao lâu?', 'How long should I wait?')]),
    dict(name='Are there any side effects?', q='Are there any side effects?', vi_q='Có tác dụng phụ nào không?',
         a='Some people feel sleepy.', vi_a='Một số người thấy buồn ngủ.',
         model='This medicine is for your cough.',
         answers=[('Are there any side effects?', 'Có tác dụng phụ nào không?'),
                  ('Are there any side effects? Can I drive?', 'Có tác dụng phụ nào không? Tôi có lái xe được không?'),
                  ('Are there any side effects for children?', 'Có tác dụng phụ nào cho trẻ em không?')],
         tr=[('Thuốc này có tác dụng phụ nào không?', 'Are there any side effects with this medicine?'),
             ('Tác dụng phụ có thể xảy ra là gì?', 'What are the possible side effects?'),
             ('Nó có làm tôi buồn ngủ không?', 'Will it make me sleepy?')]),
    dict(name='Could you write that down?', q='Could you write that down?', vi_q='Bạn có thể viết điều đó ra giúp tôi không?',
         a="Sure. I'll write it on the box.", vi_a='Chắc chắn rồi. Tôi sẽ viết lên hộp.',
         model='Take two tablets every six hours, after meals, for five days.',
         answers=[('Sorry, could you write that down, please?', 'Xin lỗi, bạn có thể viết ra giúp tôi được không?'),
                  ('Could you write the dose down for me?', 'Bạn có thể viết liều dùng ra giúp tôi không?'),
                  ('Could you write down the time of my appointment?', 'Bạn có thể viết giờ hẹn của tôi ra không?')],
         tr=[('Bạn có thể nói lại được không?', 'Could you say that again?'),
             ('Bạn có thể viết liều dùng ra giúp tôi không?', 'Could you write down the dose for me?'),
             ('Bạn có thể nói chậm hơn được không?', 'Could you speak more slowly?')]),
]
