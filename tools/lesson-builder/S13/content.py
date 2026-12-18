"""Lesson S13 — Plans, Goals & Intentions.
Language limited to the S13 syllabus (+ simple A1 words and earlier sessions):
  collocations : have a clear intention · set a realistic goal · take a course · save up money · improve a skill ·
                 apply for a job · move to a new city · do volunteer work
  frames       : I'm planning to ___. · My main goal is to ___. · The first step is to ___. · I haven't decided ___ yet.
  grammar      : be going to + plan / intention · plan / hope / want + to-infinitive
  linkers      : first · because · in order to · after that · finally
  pronunciation: going to in careful speech · sentence stress on the goal and the action
"""

# ---------------------------------------------------------------- warm-up: vision board (pick 3 goals for next year)
BOARD = [('🎓', 'take a course'), ('💰', 'save up money'), ('🚚', 'move to a new city'), ('💼', 'apply for a new job'),
         ('🤝', 'do volunteer work'), ('🗣', 'improve my English'), ('🏃', 'get fit'), ('✈️', 'travel abroad'),
         ('🎸', 'learn an instrument'), ('📚', 'read more books')]

# ---------------------------------------------------------------- input: a 12-month plan on a timeline
TIMELINE = [  # when, line (going to / want to), vi
    ('Now', "My main goal is to get a job in a hotel in Da Nang. I'm going to improve my English first.", 'Mục tiêu chính của tôi là làm việc ở một khách sạn tại Đà Nẵng. Tôi sẽ cải thiện tiếng Anh trước.'),
    ('Month 1', "First, I'm going to take an English course at a language centre near my house.", 'Trước tiên, tôi sẽ học một khóa tiếng Anh ở trung tâm gần nhà.'),
    ('Month 3', "I'm also going to save up money, because moving is expensive.", 'Tôi cũng sẽ tiết kiệm tiền, vì chuyển nhà rất tốn kém.'),
    ('Month 6', 'After that, I want to do volunteer work at a tourist information centre in order to practise speaking.', 'Sau đó, tôi muốn làm tình nguyện ở trung tâm thông tin du lịch để luyện nói.'),
    ('Month 9', "I'm planning to apply for jobs in three hotels.", 'Tôi dự định nộp đơn xin việc ở ba khách sạn.'),
    ('Month 12', "Finally, I hope to move to Da Nang. I haven't decided where to live yet.", 'Cuối cùng, tôi hy vọng chuyển đến Đà Nẵng. Tôi chưa quyết định sẽ sống ở đâu.'),
]

# ---------------------------------------------------------------- core words -> collocations
VOCAB = [
    dict(k='intention', w='intention', pos='noun', ipa='/ɪnˈtenʃn/', vi='ý định',
         col='have a clear intention', kw='intention', col_vi='có ý định rõ ràng', ex='She has a clear intention: she wants to work abroad.'),
    dict(k='goal', w='goal', pos='noun', ipa='/ɡəʊl/', vi='mục tiêu',
         col='set a realistic goal', kw='goal', col_vi='đặt một mục tiêu thực tế', ex='Learn ten new words a week — that is a realistic goal.'),
    dict(k='course', w='course', pos='noun', ipa='/kɔːs/', vi='khóa học',
         col='take a course', kw='course', col_vi='tham gia một khóa học', ex="I'm going to take a cooking course in June."),
    dict(k='save up', w='save up', pos='phrasal verb', ipa='/seɪv ˈʌp/', vi='tiết kiệm (cho một mục đích)',
         col='save up money', kw='save up', col_vi='để dành tiền', ex='He is saving up money for a new laptop.'),
    dict(k='improve', w='improve', pos='verb', ipa='/ɪmˈpruːv/', vi='cải thiện',
         col='improve a skill', kw='improve', col_vi='cải thiện một kỹ năng', ex='Practising every day helps you improve a skill.'),
    dict(k='apply', w='apply', pos='verb', ipa='/əˈplaɪ/', vi='nộp đơn',
         col='apply for a job', kw='apply', col_vi='nộp đơn xin việc', ex='My sister wants to apply for a job in a bank.'),
    dict(k='move', w='move', pos='verb', ipa='/muːv/', vi='chuyển (nơi ở)',
         col='move to a new city', kw='move', col_vi='chuyển đến một thành phố mới', ex='They are going to move to a new city next year.'),
    dict(k='volunteer', w='volunteer', pos='noun / verb', ipa='/ˌvɒlənˈtɪə(r)/', vi='tình nguyện (viên)',
         col='do volunteer work', kw='volunteer', col_vi='làm công việc tình nguyện', ex='Students can do volunteer work at the hospital on Sundays.'),
]

# ---------------------------------------------------------------- pronunciation: going to + sentence stress
GOING = [('going to', '/ˈɡəʊɪŋ tə/'), ("I'm going to", '/aɪm ˈɡəʊɪŋ tə/'), ("We're going to", '/wɪə ˈɡəʊɪŋ tə/'), ('Are you going to…?', '/ə ju ˈɡəʊɪŋ tə/')]
STRESS = [  # stressed words in CAPS: the goal and the action
    "I'm going to TAKE a COURSE.",
    'My main GOAL is to IMPROVE my ENGLISH.',
    "She's going to SAVE UP for a LAPTOP.",
    "We're planning to MOVE to DA NANG.",
    'The first STEP is to FIND a TEACHER.',
    "I haven't DECIDED WHERE yet.",
]

# ---------------------------------------------------------------- listening (real recording, played from the source)
LISTEN = {
    'slide': 'Language learning',
    'title': 'How many languages can you speak?',
    'source': 'Oxford Online English · “Language Learning” listening lesson (A2)',
    'url': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/05/Language-Learning-full.mp3',
    'url_slow': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/05/Language-Learning-25pc-slower.mp3',
    'dur': 54,
    'gloss': [('native language', '= tiếng mẹ đẻ'), ('rusty', '= bị “lụt”, quên bớt vì lâu không dùng'), ('getting anywhere', '= có tiến bộ'),
              ('the other way round', '= ngược lại'), ('a natural', '= người có năng khiếu'), ('it all comes down to', '= rốt cuộc là nhờ')],
    'names': {'M': 'Man', 'W': 'Woman'},
    'script': [  # transcript from the source page, word for word
        ('M', 'So how many languages can you speak?'),
        ('W', 'I guess [[1|four, five if you count my native language]].'),
        ('M', 'Wow! That’s amazing! How do you keep it all in your head?'),
        ('W', 'Well, it’s not like I speak them perfectly. [[2|My French is really rusty]]. It just depends [[3|how much you practise]].'),
        ('M', 'I wish I could speak as many languages as you.'),
        ('W', 'Are you studying anything at the moment?'),
        ('M', 'I’m trying to study [[4|Italian]], but [[5|I don’t feel like I’m getting anywhere]].'),
        ('W', 'I used to study Italian. It’s a nice language.'),
        ('M', 'I find it really difficult, actually – [[6|much more difficult than French]].'),
        ('W', 'Really? I would say it’s the other way round.'),
        ('M', 'To be honest, I’m not a natural when it comes to language learning.'),
        ('W', 'People like to say that, but really [[7|it all comes down to hard work]].'),
        ('M', 'Maybe. I guess [[8|I should go do some homework]]!'),
        ('W', 'Alright, study hard!'),
    ],
    'qs': [  # script order · one point each · no question gives away another
        ('mc', 'How many languages can the woman speak, with her native language?', ['five', 'four', 'three'], 'five'),
        ('mc', 'Which of her languages is “rusty”?', ['French', 'Italian', 'English'], 'French'),
        ('mc', 'What does speaking a language well depend on, she says?', ['how much you practise', 'your native language', 'your teacher'], 'how much you practise'),
        ('mc', 'Which language is the man studying now?', ['Italian', 'French', 'Spanish'], 'Italian'),
        ('mc', 'How does he feel about his progress?', ["He isn't getting anywhere.", "He's making good progress.", "He's nearly finished."], "He isn't getting anywhere."),
        ('mc', 'What does the man say about the language he is studying?', ['It is much more difficult than French.', 'It is much easier than French.', 'It is like French.'], 'It is much more difficult than French.'),
        ('mc', 'What really helps you learn a language, she says?', ['hard work', 'being a natural', 'living abroad'], 'hard work'),
        ('mc', 'What is the man going to do now?', ['do some homework', 'watch a film', 'go to class'], 'do some homework'),
    ],
}

# ---------------------------------------------------------------- model dialogue: plans for next year
DIALOGUE = [
    ('N', 'Hi Mai! What are your plans for next year?'),
    ('M', "I'm planning to apply for a job in an international hotel."),
    ('N', 'Great! Why a hotel?'),
    ('M', 'Because I love meeting people. My main goal is to work at the front desk.'),
    ('N', "So what's the first step?"),
    ('M', 'The first step is to improve my English. I\'m going to take a course at the language centre.'),
    ('N', 'Good idea. Are you going to study at the weekend?'),
    ('M', "No, on weekday evenings. I'm also going to save up money in order to buy some smart clothes for interviews."),
    ('N', 'And what are you going to do after the course?'),
    ('M', 'After that, I want to do volunteer work at the city museum in order to talk to tourists. Finally, I hope to start work at a hotel by December.'),
    ('N', 'Are you going to move to Ho Chi Minh City for the job?'),
    ('M', "Maybe. I haven't decided yet."),
    ('N', 'Well, that sounds like a realistic goal. Good luck, Mai!'),
]
DLG_NAMES = {'N': 'Nam', 'M': 'Mai'}
DLG_Q = [
    ('Why does Mai want to work in a hotel?', ['She loves meeting people.', 'The money is very good.'], 'She loves meeting people.'),
    ('When is she going to study?', ['on weekday evenings', 'at the weekend'], 'on weekday evenings'),
]
CARD = [('Main goal', 'work at the front desk', ['workatthefrontdesk', 'thefrontdesk', 'frontdesk', 'ahoteljob', 'workinahotel']),
        ('First step', 'take an English course', ['takeacourse', 'takeanenglishcourse', 'improveherenglish', 'improvemyenglish', 'acourse', 'englishcourse']),
        ('Saving up for', 'smart clothes', ['smartclothes', 'clothes', 'clothesforinterviews', 'smartclothesforinterviews']),
        ('Not decided yet', 'moving to HCMC', ['move', 'moving', 'movingtohochiminhcity', 'movetohochiminhcity', 'hochiminhcity', 'hcmc', 'movingtohcmc', 'whethertomove'])]

# ---------------------------------------------------------------- speaking: find someone who… (Are you going to…?)
FIND = ['take a course this year', 'save up money for something', 'move to a new city', 'apply for a new job',
        'do volunteer work', 'improve a skill this month', 'travel abroad next year', 'learn an instrument']

# ---------------------------------------------------------------- speaking: plan builder (goal → reason → steps → time)
PLAN_GOALS = ['get a job in a hotel', 'move to a new city', 'pass an English exam', 'start my own small business', 'get fit']
PLAN_REASONS = ['I love meeting people', 'I want a better salary', 'I need English for my job', "it's good for my health", 'I want a new experience']
PLAN_STEPS = ['take a course', 'save up money', 'improve my speaking', 'apply for jobs', 'do volunteer work', 'find a teacher']
PLAN_TIMES = ['by June', 'in six months', 'by the end of the year', 'next summer']
PLAN_UNDECIDED = ['where', 'which course', 'which job', 'when to start', 'which teacher']
PLAN_FRAME = [('', 'My main goal is to {goal}, because {reason}.'),
              ('', "First, I'm going to {step 1}. After that, I'm planning to {step 2}."),
              ('', "Finally, I hope to {goal} {time}. I haven't decided {which course} yet.")]

# ---------------------------------------------------------------- 90-second plan: checklist
TALK_CHECK = [('🎯', 'goal', 'My main goal is to…'), ('💡', 'reason', 'because… / in order to…'),
              ('1️⃣', 'first step', 'The first step is to…'), ('2️⃣', 'next steps', "After that, I'm going to…"),
              ('📅', 'time', 'by June / in six months'), ('🤔', 'not decided', "I haven't decided… yet.")]

# ---------------------------------------------------------------- game: fix it! (wrong → choose the correct sentence)
FIXIT = [
    ('I going to take a course.', ["I'm going to take a course.", 'I going take a course.', 'I goes to take a course.'], "I'm going to take a course."),
    ('She is going to saves up money.', ['She is going to save up money.', 'She is going save up money.', 'She going to save up money.'], 'She is going to save up money.'),
    ('I want improve my English.', ['I want to improve my English.', 'I want improving my English.', 'I wants to improve my English.'], 'I want to improve my English.'),
    ('We are planning move to Hue.', ['We are planning to move to Hue.', 'We are plan to move to Hue.', 'We planning to move to Hue.'], 'We are planning to move to Hue.'),
    ('Are you going apply for the job?', ['Are you going to apply for the job?', 'Do you going to apply for the job?', 'You are going to apply for the job?'], 'Are you going to apply for the job?'),
    ("I haven't decided yet where.", ["I haven't decided where yet.", "I don't decided where yet.", "I haven't decide where yet."], "I haven't decided where yet."),
    ('He hopes find a new job.', ['He hopes to find a new job.', 'He hope to find a new job.', 'He hopes finding a new job.'], 'He hopes to find a new job.'),
    ('My main goal is improve my skills.', ['My main goal is to improve my skills.', 'My main goal improve my skills.', 'My main goal is improving to my skills.'], 'My main goal is to improve my skills.'),
]

# ---------------------------------------------------------------- real-life task: goal card
GOAL_CARD = [('🎯', 'My English goal:', 'speak English for two minutes'), ('1️⃣', 'My first action:', 'watch an English video every day'),
             ('📅', 'Start date:', 'this Monday'), ('👥', "Friend's name:", 'Lan')]

# ---------------------------------------------------------------- main structures (step-by-step slides)
STRUCTS = [
    dict(name="I'm planning to…", q="I'm planning to ___.", vi_q='Tôi đang dự định ___.',
         a='That sounds great! When?', vi_a='Nghe hay đấy! Khi nào?',
         model='What are your plans for next year?',
         answers=[("I'm planning to take a course in graphic design.", 'Tôi dự định học một khóa thiết kế đồ họa.'),
                  ("I'm planning to move to a new city.", 'Tôi dự định chuyển đến một thành phố mới.'),
                  ("I'm planning to apply for a job in a bank.", 'Tôi dự định nộp đơn xin việc ở một ngân hàng.')],
         tr=[('Tôi đang dự định đi du lịch nước ngoài vào mùa hè.', "I'm planning to travel abroad in the summer."),
             ('Chị tôi dự định học một khóa nấu ăn.', 'My sister is planning to take a cooking course.'),
             ('Chúng tôi dự định tiết kiệm tiền để mua xe.', "We're planning to save up money for a car.")]),
    dict(name='My main goal is to…', q='My main goal is to ___.', vi_q='Mục tiêu chính của tôi là ___.',
         a='Why is that important to you?', vi_a='Tại sao điều đó quan trọng với bạn?',
         model='What do you want to do this year?',
         answers=[('My main goal is to improve my speaking.', 'Mục tiêu chính của tôi là cải thiện kỹ năng nói.'),
                  ('My main goal is to save up money for a trip.', 'Mục tiêu chính của tôi là để dành tiền cho một chuyến đi.'),
                  ('My main goal is to get fit.', 'Mục tiêu chính của tôi là có sức khỏe tốt.')],
         tr=[('Mục tiêu chính của tôi là tìm một công việc mới.', 'My main goal is to find a new job.'),
             ('Mục tiêu chính của anh ấy là đậu kỳ thi.', 'His main goal is to pass the exam.'),
             ('Mục tiêu chính của chúng tôi là chuyển đến một thành phố mới.', 'Our main goal is to move to a new city.')]),
    dict(name='The first step is to…', q='The first step is to ___.', vi_q='Bước đầu tiên là ___.',
         a='Good idea! And after that?', vi_a='Ý hay đấy! Còn sau đó?',
         model='How are you going to do it?',
         answers=[('The first step is to find a good teacher.', 'Bước đầu tiên là tìm một giáo viên giỏi.'),
                  ('The first step is to write a CV.', 'Bước đầu tiên là viết CV.'),
                  ('The first step is to make a budget.', 'Bước đầu tiên là lập ngân sách.')],
         tr=[('Bước đầu tiên là đăng ký một khóa học.', 'The first step is to sign up for a course.'),
             ('Bước đầu tiên là nói chuyện với gia đình tôi.', 'The first step is to talk to my family.'),
             ('Bước đầu tiên là viết một kế hoạch đơn giản.', 'The first step is to write a simple plan.')]),
    dict(name="I haven't decided… yet.", q="I haven't decided ___ yet.", vi_q='Tôi vẫn chưa quyết định ___.',
         a="That's OK. You have time.", vi_a='Không sao. Bạn còn thời gian mà.',
         model='Where are you going to live?',
         answers=[("I haven't decided where yet.", 'Tôi chưa quyết định sẽ sống ở đâu.'),
                  ("I haven't decided which course yet.", 'Tôi chưa quyết định học khóa nào.'),
                  ("I haven't decided when to start yet.", 'Tôi chưa quyết định khi nào bắt đầu.')],
         tr=[('Tôi chưa quyết định sẽ học trường nào.', "I haven't decided which school yet."),
             ('Chúng tôi chưa quyết định khi nào chuyển nhà.', "We haven't decided when to move yet."),
             ('Cô ấy chưa quyết định chọn công việc nào.', "She hasn't decided which job yet.")]),
]
