"""Lesson S16 — Symptoms & Describing Health Problems.
Language limited to the S16 syllabus (+ simple A1 words and earlier sessions):
  words        : headache · sore throat · fever · cough · dizzy · exhausted · painful · symptom
  collocations : have a headache · have a sore throat · have a fever · develop a cough · feel dizzy · feel exhausted ·
                 a painful injury · describe a symptom
  frames       : I've got ___. · I've been feeling ___. · It started ___ ago. · It gets worse when ___.
  grammar      : have / feel + symptom · for / since / ago for duration (A2)
  linkers      : at first · for · since · and · but · especially
  pronunciation: consonant clusters in throat / cough · sentence stress on the symptom and the duration
  real-life    : a short English health note on your phone for emergencies
  output       : a clear 60-second health description + four answers to doctor questions
"""

# ---------------------------------------------------------------- warm-up: how are you feeling today?
MOOD = [('😄', 'great', ["I feel great today.", "I slept really well last night."]),
        ('🙂', 'fine', ["I feel fine, thanks.", "I'm a bit busy, but I'm OK."]),
        ('🥱', 'tired', ["I feel a bit tired today.", "I went to bed very late."]),
        ('😩', 'exhausted', ["I feel exhausted.", "I worked for ten hours today."]),
        ('🤒', 'ill', ["I don't feel very well.", "I think I've got a cold."])]

# ---------------------------------------------------------------- input: body map (where does it hurt?)
# (key, emoji, x%, y%, phrase) — positions on the body picture
BODY = [('head', '🤕', 50, 8, "I've got a headache."),
        ('tooth', '🦷', 66, 15, "I've got a toothache."),
        ('throat', '😷', 50, 21, "I've got a sore throat."),
        ('chest', '🤧', 41, 32, "I've got a cough."),
        ('stomach', '🤢', 56, 48, "I've got a stomach ache."),
        ('back', '🔙', 76, 40, "I've got a backache."),
        ('knee', '🦵', 41, 82, "My knee hurts."),
        ('hot', '🌡', 21, 14, "I've got a fever. I feel very hot.")]

# ---------------------------------------------------------------- core words -> collocations
VOCAB = [
    dict(k='headache', w='headache', pos='noun', ipa='/ˈhedeɪk/', vi='đau đầu',
         col='have a headache', kw='headache', col_vi='bị đau đầu', ex="I have a headache, so I'm going to bed early."),
    dict(k='throat', w='sore throat', pos='noun', ipa='/ˌsɔː ˈθrəʊt/', vi='đau họng',
         col='have a sore throat', kw='sore throat', col_vi='bị đau họng', ex="She has a sore throat and can't sing today."),
    dict(k='fever', w='fever', pos='noun', ipa='/ˈfiːvə(r)/', vi='sốt',
         col='have a fever', kw='fever', col_vi='bị sốt', ex='My daughter has a fever, so she is staying at home.'),
    dict(k='cough', w='cough', pos='noun / verb', ipa='/kɒf/', vi='cơn ho; ho',
         col='develop a cough', kw='cough', col_vi='bắt đầu bị ho', ex='He developed a cough after his trip to the mountains.'),
    dict(k='dizzy', w='dizzy', pos='adjective', ipa='/ˈdɪzi/', vi='chóng mặt',
         col='feel dizzy', kw='dizzy', col_vi='cảm thấy chóng mặt', ex='I feel dizzy when I stand up too fast.'),
    dict(k='exhausted', w='exhausted', pos='adjective', ipa='/ɪɡˈzɔːstɪd/', vi='kiệt sức',
         col='feel exhausted', kw='exhausted', col_vi='cảm thấy kiệt sức', ex='After the long night shift, I feel exhausted.'),
    dict(k='painful', w='painful', pos='adjective', ipa='/ˈpeɪnfl/', vi='đau, gây đau',
         col='a painful injury', kw='painful', col_vi='một chấn thương gây đau', ex='He has a painful injury from the football match.'),
    dict(k='symptom', w='symptom', pos='noun', ipa='/ˈsɪmptəm/', vi='triệu chứng',
         col='describe a symptom', kw='symptom', col_vi='mô tả triệu chứng', ex='The doctor asked me to describe my symptoms.'),
]

# ---------------------------------------------------------------- pronunciation: for or since? + clusters & stress
HEAR = [("I've had a cough for two days.", "I've had a cough since Tuesday."),
        ("She's felt dizzy for an hour.", "She's felt dizzy since lunch."),
        ("I've had a fever for three days.", "I've had a fever since Friday."),
        ("He's been ill for a week.", "He's been ill since Monday."),
        ("I've felt tired for a month.", "I've felt tired since March."),
        ("My back has hurt for two weeks.", "My back has hurt since the match.")]
CLUSTER = [('throat · a sore throat', '/θrəʊt/'), ('three · three days', '/θriː/'), ('cough · a bad cough', '/kɒf/')]
STRESS = ["I've got a SORE THROAT.", "It started THREE DAYS ago.", "I've had a COUGH for a WEEK.", "It gets WORSE at NIGHT."]

# ---------------------------------------------------------------- listening (real recording, played from the source)
LISTEN = {
    'slide': 'At the doctor’s',
    'title': 'What can I do for you today?',
    'source': 'Oxford Online English · “Going to the Doctor” listening lesson (B1)',
    'url': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/02/Going-to-the-doctor-normal-speed.mp3',
    'url_slow': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/03/Going-to-the-doctor-25pc-slower.mp3',
    'dur': 53,
    'gloss': [('prescription', '= đơn thuốc'), ('painkillers', '= thuốc giảm đau'), ('allergies', '= dị ứng'),
              ('not that I know of', '= theo tôi biết thì không'), ('refer you to', '= chuyển bạn đến'),
              ('specialist', '= bác sĩ chuyên khoa'), ("don't overexert yourself", '= đừng làm quá sức')],
    'names': {'W': 'Doctor', 'M': 'Man'},
    'script': [  # transcript from the source page, word for word
        ('W', 'So what can I do for you today?'),
        ('M', 'Well, I’ve been having [[1|really bad headaches]], and sometimes [[2|I feel dizzy]].'),
        ('W', 'How long have you been feeling like this?'),
        ('M', 'I think… [[3|About a week]], maybe.'),
        ('W', 'And did it start suddenly? Did anything happen which might have caused it?'),
        ('M', 'I don’t know. [[4|I’ve never felt like this before]].'),
        ('W', 'Okay, for today, I’ll give you a prescription for some [[5|painkillers]]. Do you have any allergies?'),
        ('M', '[[6|No, not that I know of]].'),
        ('W', 'It’s just paracetamol. It’ll help you with the headaches. I’m also going to refer you to [[7|a specialist at the hospital]]. '
              'They’ll call you up to arrange an appointment.'),
        ('M', 'Do you think it’s something serious?'),
        ('W', 'It could be a lot of things. If I were you, I’d just [[8|get plenty of rest]]; don’t overexert yourself, '
              'and wait for the appointment with the specialist next week.'),
        ('M', 'Okay, thank you, doctor.'),
        ('W', 'Don’t forget your prescription!'),
        ('M', 'Oh, yes, thanks.'),
    ],
    'qs': [  # script order · one point each · no question gives away another
        ('mc', "What is the man's main problem?", ['bad headaches', 'a sore throat', 'a bad cough'], 'bad headaches'),
        ('mc', 'What other problem does he sometimes have?', ['He feels dizzy.', 'He feels sick.', "He can't sleep."], 'He feels dizzy.'),
        ('mc', 'How long has he felt like this?', ['about a week', 'about a month', 'two or three days'], 'about a week'),
        ('mc', 'What does he say about the problem?', ["He has never felt like this before.", 'It started after an accident.', 'He often feels like this.'],
         "He has never felt like this before."),
        ('mc', 'What medicine will the doctor give him?', ['painkillers', 'cough medicine', 'sleeping tablets'], 'painkillers'),
        ('mc', 'Does he have any allergies?', ['No, not that he knows of.', 'Yes, to some medicines.', 'Yes, to some foods.'], 'No, not that he knows of.'),
        ('mc', 'Who is he going to see next?', ['a specialist at the hospital', 'a nurse at the clinic', 'the same doctor tomorrow'], 'a specialist at the hospital'),
        ('mc', 'What does the doctor tell him to do until then?', ['get plenty of rest', 'do more exercise', 'go back to work'], 'get plenty of rest'),
    ],
}

# ---------------------------------------------------------------- model dialogue: a colleague who looks ill
DIALOGUE = [
    ('V', 'Morning, Bao. Are you OK? You look tired.'),
    ('B', "Not really. I've got a terrible headache, and I've been feeling dizzy."),
    ('V', 'Oh no! When did it start?'),
    ('B', "It started two days ago. At first, it was just a headache, but now I've got a sore throat too."),
    ('V', 'Have you got a fever?'),
    ('B', "I think so. I've felt hot since last night."),
    ('V', 'Does anything make it worse?'),
    ('B', 'Yes. It gets worse when I look at my screen, especially in the afternoon.'),
    ('V', 'You poor thing. Have you seen a doctor?'),
    ('B', "Not yet. I've had it for two days, so I'm going to call the clinic today."),
    ('V', 'Good idea. I hope you feel better soon!'),
]
DLG_NAMES = {'V': 'Vy', 'B': 'Bao'}
DLG_Q = [
    ('Since when has Bao felt hot?', ['since last night', 'since this morning'], 'since last night'),
    ('What is Bao going to do today?', ['call the clinic', 'go home early'], 'call the clinic'),
]
CARD = [('Two problems (first)', 'headache + feeling dizzy', ['headachedizzy', 'headacheanddizzy', 'headachefeelingdizzy', 'aheadacheandfeelingdizzy', 'headacheandfeelingdizzy',
                                                               'terribleheadachedizzy', 'aterribleheadacheandfeelingdizzy', 'headachedizziness', 'headacheanddizziness']),
        ('It started…', 'two days ago', ['twodaysago', '2daysago', 'twodays', '2days']),
        ('New symptom', 'a sore throat', ['sorethroat', 'asorethroat']),
        ('Worse when…', 'he looks at his screen', ['helooksathisscreen', 'helooksatthescreen', 'helooksatascreen', 'lookingathisscreen', 'lookingatthescreen',
                                                    'lookingatascreen', 'hisscreen', 'thescreen', 'screen', 'ilookatmyscreen', 'helooksathiscomputerscreen',
                                                    'lookingatthecomputer', 'computerscreen'])]

# ---------------------------------------------------------------- speaking: patient cards (doctor ↔ patient)
PATIENTS = [('🤕', "I've got a headache.", 'six hours ago', 'I hear loud music',
             "I've got a headache. It started six hours ago. It gets worse when I hear loud music."),
            ('😷', "I've got a sore throat.", 'three days ago', 'I talk on the phone',
             "I've got a sore throat. It started three days ago. It gets worse when I talk on the phone."),
            ('🤒', "I've got a fever.", 'a day ago', 'I walk around',
             "I've got a fever. It started a day ago. It gets worse when I walk around."),
            ('🤧', "I've got a bad cough.", 'a week ago', 'I lie down at night',
             "I've got a bad cough. It started a week ago. It gets worse when I lie down at night."),
            ('😵', "I've been feeling dizzy.", 'four days ago', 'I climb the stairs',
             "I've been feeling dizzy. It started four days ago. It gets worse when I climb the stairs."),
            ('😩', "I've been feeling exhausted.", 'a month ago', 'I work late',
             "I've been feeling exhausted. It started a month ago. It gets worse when I work late."),
            ('🦵', "I've got a painful knee.", 'five days ago', 'I go down the stairs',
             "I've got a painful knee. It started five days ago. It gets worse when I go down the stairs."),
            ('🤢', "I've got a stomach ache.", 'two hours ago', 'I eat',
             "I've got a stomach ache. It started two hours ago. It gets worse when I eat.")]

# ---------------------------------------------------------------- output: four doctor questions (model answers use the four frames)
DOCQ = [('🩺', "What's the matter?", "I've got ___. / I've been feeling ___.", "I've got a sore throat and a cough."),
        ('📅', 'When did it start?', 'It started ___ ago.', 'It started three days ago, on Monday.'),
        ('⏱', 'How long have you felt like this?', "I've felt like this for ___ / since ___.", "I've felt like this since Monday. At first, it wasn't bad."),
        ('📈', 'Does anything make it worse?', 'It gets worse when ___, especially ___.', 'Yes. It gets worse when I talk, especially in the morning.')]
TALK_CHECK = [('🤒', 'symptom', "I've got… / I've been feeling…"), ('📅', 'start', 'It started … ago.'),
              ('⏱', 'how long', 'for … / since …'), ('📈', 'worse when', 'It gets worse when…'),
              ('😩', 'effect on life', "I can't… / I feel…"), ('🔗', 'linkers', 'at first · but · especially')]

# ---------------------------------------------------------------- real-life task: health note for emergencies
NOTE_CARD = [('👤', 'My name:', 'Nam Nguyen'), ('🤒', 'A health problem I have:', 'bad headaches'),
             ('📈', 'It gets worse when:', "I don't sleep enough"), ('💊', 'Medicine I take:', 'paracetamol'),
             ('📞', 'In an emergency, call:', 'my sister Lan · 0901 234 567')]

# ---------------------------------------------------------------- game: duration race (symptom + time → one sentence)
DRACE = [('🤒', 'fever', 'since Monday', "I've had a fever since Monday."),
        ('🤕', 'headache', 'for two hours', "I've had a headache for two hours."),
        ('🤧', 'cough · started', 'three days ago', 'My cough started three days ago.'),
        ('😵', 'dizzy', 'since this morning', "I've felt dizzy since this morning."),
        ('😷', 'sore throat', 'for a week', "I've had a sore throat for a week."),
        ('😩', 'exhausted', 'since last month', "I've felt exhausted since last month."),
        ('🤢', 'stomach ache · started', 'an hour ago', 'My stomach ache started an hour ago.'),
        ('🦵', 'painful knee', 'since the match', "I've had a painful knee since the match."),
        ('🦷', 'toothache · started', 'yesterday', 'My toothache started yesterday.'),
        ('🔙', 'backache', 'for ten days', "I've had a backache for ten days.")]

# ---------------------------------------------------------------- main structures (step-by-step slides)
STRUCTS = [
    dict(name="I've got…", q="I've got ___.", vi_q='Tôi bị ___.',
         a='Oh no! When did it start?', vi_a='Ôi! Nó bắt đầu khi nào?',
         model="What's the matter?",
         answers=[("I've got a headache.", 'Tôi bị đau đầu.'),
                  ("I've got a sore throat and a cough.", 'Tôi bị đau họng và ho.'),
                  ("I've got a fever. I feel really hot.", 'Tôi bị sốt. Tôi thấy rất nóng.')],
         tr=[('Tôi bị đau bụng.', "I've got a stomach ache."),
             ('Con trai tôi bị sốt cao.', "My son has got a high fever."),
             ('Tôi bị ho nặng.', "I've got a bad cough.")]),
    dict(name="I've been feeling…", q="I've been feeling ___.", vi_q='Dạo này tôi (vẫn) cảm thấy ___.',
         a='How long have you felt like that?', vi_a='Bạn thấy như vậy bao lâu rồi?',
         model='How have you been feeling?',
         answers=[("I've been feeling exhausted.", 'Dạo này tôi thấy kiệt sức.'),
                  ("I've been feeling dizzy since Monday.", 'Tôi thấy chóng mặt từ thứ Hai đến giờ.'),
                  ("I've been feeling much better, thanks.", 'Dạo này tôi thấy khỏe hơn nhiều, cảm ơn.')],
         tr=[('Dạo này tôi thấy rất mệt.', "I've been feeling very tired."),
             ('Dạo này mẹ tôi thấy chóng mặt.', 'My mum has been feeling dizzy.'),
             ('Tôi thấy không khỏe từ hôm qua.', "I've been feeling ill since yesterday.")]),
    dict(name='It started… ago.', q='It started ___ ago.', vi_q='Nó bắt đầu cách đây ___.',
         a='Has it got worse?', vi_a='Nó có nặng hơn không?',
         model='When did the pain start?',
         answers=[('It started two days ago.', 'Nó bắt đầu cách đây hai ngày.'),
                  ('It started about a week ago.', 'Nó bắt đầu khoảng một tuần trước.'),
                  ('It started a few hours ago, after lunch.', 'Nó bắt đầu vài tiếng trước, sau bữa trưa.')],
         tr=[('Cơn ho bắt đầu cách đây ba ngày.', 'The cough started three days ago.'),
             ('Cơn đau đầu bắt đầu cách đây một tiếng.', 'The headache started an hour ago.'),
             ('Cơn sốt bắt đầu cách đây hai ngày.', 'The fever started two days ago.')]),
    dict(name='It gets worse when…', q='It gets worse when ___.', vi_q='Nó nặng hơn khi ___.',
         a='I see. Does anything help?', vi_a='Tôi hiểu. Có gì làm đỡ hơn không?',
         model='Does anything make it worse?',
         answers=[('It gets worse when I walk.', 'Nó đau hơn khi tôi đi bộ.'),
                  ('It gets worse when I lie down at night.', 'Nó nặng hơn khi tôi nằm xuống vào buổi tối.'),
                  ('It gets worse when I eat, especially spicy food.', 'Nó nặng hơn khi tôi ăn, đặc biệt là đồ cay.')],
         tr=[('Cơn ho nặng hơn khi tôi nói nhiều.', 'The cough gets worse when I talk a lot.'),
             ('Cơn đau đầu nặng hơn khi tôi nhìn điện thoại.', 'The headache gets worse when I look at my phone.'),
             ('Cơn đau họng nặng hơn khi tôi uống nước lạnh.', 'My sore throat gets worse when I drink cold water.')]),
]
