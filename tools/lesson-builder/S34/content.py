"""Lesson S34 — Personal Story & Short Presentation.
From the syllabus (Week 12, S34 — page 14, complete):
  goal         : give a 2–3 minute talk with an introduction, a clear order, a highlight and a conclusion
  words        : introduction · highlight · turning point · lesson · achievement · conclusion · audience · message
  collocations : give an introduction · highlight an event · a turning point · learn a lesson · a proud achievement ·
                 give a conclusion · engage the audience · share a message
  frames       : I'd like to tell you about ___. · The turning point came when ___. · What I learned was ___. · To sum up, ___.
  grammar      : narrative tense review (past simple · past continuous, from S10–S11) + cohesive sequencing and signposting
  linkers      : at first → then → the turning point → as a result → to sum up
  pronunciation: pausing, key-word stress, pace and final-sound clarity (-ed endings)
  real-life    : tell the same story once without notes to a real listener
  output       : a structured 2–3 minute presentation that meets A2 delivery criteria
"""

# ---------------------------------------------------------------- warm-up: good or bad speaking habit?
HABITS = [('👀', 'Look at your audience.', True, 'Eye contact helps you engage the audience.'),
          ('📄', 'Read every word from your notes.', False, 'Write key words only — and look up.'),
          ('🏎', 'Speak very fast to finish quickly.', False, 'Slow down. A good pace helps people follow you.'),
          ('⏸', 'Pause after important words.', True, 'A pause gives people time to think.'),
          ('🎤', 'Start with: “I’d like to tell you about…”', True, 'A clear introduction tells people your topic.'),
          ('🔀', 'Tell the events in any order.', False, 'Use: at first → then → the turning point → as a result.'),
          ('🔊', 'Say the end of words clearly: worked, moved, wanted.', True, 'Clear endings make the past tense easy to hear.'),
          ('👋', 'Finish with: “That’s all. Bye!”', False, 'Give a conclusion — “To sum up, …” — then say thank you.')]

# ---------------------------------------------------------------- input: put the talk in order (shown jumbled)
PARTS = [('🎤', 'Introduction'), ('1️⃣', 'At first'), ('2️⃣', 'Then'), ('⭐', 'The turning point'), ('➡️', 'As a result'), ('💡', 'Lesson & conclusion')]
ORDER = ["Hi, everyone. I’d like to tell you about the day I learned to swim — at the age of thirty!",
         "At first, I was really scared of the water. I always stayed at the side of the pool.",
         "Then my friend Lan gave me a swimming lesson every Sunday morning, but I still couldn’t swim.",
         "The turning point came when Lan’s six-year-old son swam past me and laughed.",
         "As a result, I practised every day for a month, and finally I swam twenty-five metres!",
         "What I learned was that it’s never too late. To sum up, it was a small step, but a proud achievement."]
JUMBLE = [3, 0, 5, 2, 4, 1]   # display order on the slide

# ---------------------------------------------------------------- core words -> collocations
VOCAB = [
    dict(k='intro', w='introduction', pos='noun', ipa='/ˌɪntrəˈdʌkʃn/', vi='phần mở đầu',
         col='give an introduction', kw='introduction', col_vi='mở đầu bài nói', ex='Give a short introduction: say who you are and what your talk is about.'),
    dict(k='highlight', w='highlight', pos='noun · verb', ipa='/ˈhaɪlaɪt/', vi='điểm nổi bật · làm nổi bật',
         col='highlight an event', kw='highlight', col_vi='làm nổi bật một sự kiện', ex='Slow down and pause to highlight the most important event.'),
    dict(k='turning', w='turning point', pos='noun', ipa='/ˈtɜːnɪŋ pɔɪnt/', vi='bước ngoặt',
         col='a turning point', kw='turning point', col_vi='một bước ngoặt', ex='Getting my first job in Da Nang was a turning point in my life.'),
    dict(k='lesson', w='lesson', pos='noun', ipa='/ˈlesn/', vi='bài học',
         col='learn a lesson', kw='lesson', col_vi='rút ra một bài học', ex='I missed my flight, and I learned a lesson: always leave home early.'),
    dict(k='achievement', w='achievement', pos='noun', ipa='/əˈtʃiːvmənt/', vi='thành tựu',
         col='a proud achievement', kw='achievement', col_vi='một thành tựu đáng tự hào', ex='Finishing my first 10 km race was a proud achievement.'),
    dict(k='conclusion', w='conclusion', pos='noun', ipa='/kənˈkluːʒn/', vi='phần kết luận',
         col='give a conclusion', kw='conclusion', col_vi='kết luận bài nói', ex='Give a short conclusion, and then thank the audience.'),
    dict(k='audience', w='audience', pos='noun', ipa='/ˈɔːdiəns/', vi='khán giả, người nghe',
         col='engage the audience', kw='audience', col_vi='thu hút người nghe', ex='Start with a question to engage the audience.'),
    dict(k='message', w='message', pos='noun', ipa='/ˈmesɪdʒ/', vi='thông điệp',
         col='share a message', kw='message', col_vi='chia sẻ một thông điệp', ex='At the end of the story, share a simple message: never give up.'),
]

# ---------------------------------------------------------------- pronunciation: pausing + key-word stress · -ed endings
PAUSE = ['Today, | I’d like to tell you about my FIRST JOB.',
         'At FIRST, | I was really NERVOUS.',
         'The TURNING point came | when my BOSS SMILED at me.',
         'As a RESULT, | I started to ENJOY my work.',
         'To sum UP, | it was a GREAT START.']
ED = [('worked', 't'), ('helped', 't'), ('finished', 't'), ('laughed', 't'), ('stopped', 't'), ('watched', 't'),
      ('moved', 'd'), ('lived', 'd'), ('called', 'd'), ('travelled', 'd'), ('opened', 'd'), ('changed', 'd'),
      ('wanted', 'id'), ('started', 'id'), ('decided', 'id'), ('needed', 'id'), ('waited', 'id'), ('visited', 'id')]

# ---------------------------------------------------------------- model talk (written for this lesson): Linh — a proud achievement
TALK = [('intro', "Hi, everyone. I'd like to tell you about a proud achievement: passing my driving test."),
        ('first', 'At first, I was terrible. I failed the test twice because I was so nervous.'),
        ('then', 'Then I found a new teacher, Mr Tuan. He was very calm and patient.'),
        ('turn', "The turning point came when he said, “Don't drive for the test. Drive for yourself.”"),
        ('result', 'As a result, I stopped worrying. Three weeks later, I took the test again — and I passed!'),
        ('lesson', 'What I learned was that a calm mind is more important than a perfect plan.'),
        ('sum', 'To sum up, it took a long time, but now I drive my parents to the market every weekend. Thank you!')]
TALK_PARTS = {'intro': 'Intro', 'first': 'At first', 'then': 'Then', 'turn': 'Turning point', 'result': 'As a result', 'lesson': 'Lesson', 'sum': 'To sum up'}
DLG_Q = [('Why did Linh fail at first?', ['She was too nervous.', 'She drove too fast.', 'She didn’t practise.'], 'She was too nervous.'),
         ('Who does Linh drive every weekend?', ['her parents', 'her children', 'her friends'], 'her parents')]
CARD = [('🏆 Her achievement', 'passing her driving test', ['passingherdrivingtest', 'herdrivingtest', 'drivingtest', 'passingthedrivingtest', 'passingadrivingtest',
                                                  'passingmydrivingtest', 'passinghertest', 'thedrivingtest', 'adrivingtest', 'passingdrivingtest',
                                                  'passedherdrivingtest', 'passedthedrivingtest', 'passingthetest', 'passedthetest', 'passedhertest']),
        ('❌ Failed: how many times?', 'twice', ['twice', 'twotimes', '2times', 'two', '2', 'failedtwice', 'shefailedtwice']),
        ('👨‍🏫 New teacher’s name', 'Mr Tuan', ['mrtuan', 'tuan', 'mistertuan', 'mr.tuan', 'thầytuấn', 'mrtuấn']),
        ('✅ Passed: when?', 'three weeks later', ['threeweekslater', '3weekslater', 'afterthreeweeks', 'after3weeks', 'inthreeweeks', 'in3weeks', 'threeweeks', '3weeks'])]

# ---------------------------------------------------------------- listening: a talk written for this lesson (text-to-speech)
LISTEN = {
    'slide': 'A short talk',
    'title': 'Huy’s short talk',
    'source': 'a talk written for this lesson · voice: text-to-speech (not a real recording)',
    'url': '', 'url_slow': '', 'local': True, 'tag': 'a lesson talk',
    'dur': 0,
    'gloss': [('alarm', '= chuông báo thức'), ('wet', '= ướt'), ('not … yet', '= chưa'), ('the worst', '= tệ nhất'),
              ('a friend for life', '= người bạn cả đời')],
    'names': {'H': 'Huy'},
    'script': [
        ('H', 'Good morning, everyone. I’d like to tell you about [[1|my first day at university]].'),
        ('H', 'At first, everything went wrong. My alarm didn’t ring, and I woke up at [[2|seven thirty]]. My first class started at eight!'),
        ('H', 'I ran to the bus stop, but [[3|the first bus was full]], so I had to wait for the next one.'),
        ('H', 'Then it started to rain. I didn’t have an umbrella, so when I arrived, I was very wet — and [[4|twenty minutes]] late.'),
        ('H', 'I opened the classroom door, and everyone looked at me. I wanted to go home.'),
        ('H', 'The turning point came when a girl [[5|gave me her scarf]] and said, “Sit here. The teacher isn’t here yet!”'),
        ('H', 'Her name was Mai. As a result, we became friends, and we [[6|studied together]] every weekend for four years.'),
        ('H', 'Now we [[7|run a small café]] together. We opened it last year.'),
        ('H', 'What I learned was that [[8|a bad start doesn’t mean a bad day]].'),
        ('H', 'To sum up, it was the worst morning of my life, but it gave me a friend for life. Thank you for listening!'),
    ],
    'qs': [  # script order · one point each · no question gives away another
        ('mc', 'What is the talk about?', ['his first day at university', 'his first day at a new job', 'his first trip to the city'], 'his first day at university'),
        ('mc', 'What time did Huy wake up?', ['at 7:30', 'at 7:00', 'at 8:00'], 'at 7:30'),
        ('mc', 'Why did he have to wait at the bus stop?', ['The first bus was full.', 'The first bus was late.', 'He was at the wrong stop.'], 'The first bus was full.'),
        ('mc', 'How late was he for class?', ['twenty minutes', 'ten minutes', 'thirty minutes'], 'twenty minutes'),
        ('mc', 'What was the turning point?', ['A girl gave him her scarf.', 'A girl lent him an umbrella.', 'The teacher said, “Sit here.”'], 'A girl gave him her scarf.'),
        ('mc', 'What did Huy and Mai do every weekend?', ['They studied together.', 'They played badminton.', 'They went to the cinema.'], 'They studied together.'),
        ('mc', 'What do they do together now?', ['They run a café.', 'They teach at the university.', 'They study English.'], 'They run a café.'),
        ('mc', 'What did Huy learn?', ['A bad start doesn’t mean a bad day.', 'You should always carry an umbrella.', 'You should never be late.'], 'A bad start doesn’t mean a bad day.'),
    ],
}
LISTEN_VOICES = {'H': 'RYAN'}

# ---------------------------------------------------------------- speaking: story cards (topic + four guide questions)
TOPICS = [('🏆', 'A proud achievement', ['What did you achieve?', 'Was it difficult at first?', 'What was the turning point?', 'How did you feel at the end?']),
          ('✈️', 'A trip that went wrong', ['Where did you go?', 'What went wrong?', 'What happened next?', 'What did you learn?']),
          ('🌱', 'A turning point in my life', ['When was it?', 'What changed?', 'What happened as a result?', 'What message can you share?']),
          ('🙋', 'The first time I…', ['What did you do for the first time?', 'How did you feel at first?', 'What happened?', 'Would you do it again?']),
          ('🤝', 'A person who helped me', ['Who was it?', 'How did they help you?', 'What changed?', 'What did you learn from them?']),
          ('📚', 'A lesson I learned the hard way', ['What happened?', 'What was the problem?', 'What did you learn?', 'What do you do differently now?'])]
STORY_FRAME = [('', "I'd like to tell you about {a trip that went wrong}."), ('', 'At first, {everything was fine}.'), ('', 'Then {we missed the last train}.'),
               ('', 'The turning point came when {a stranger offered us a lift}.'), ('', 'As a result, {we got home safely}.'),
               ('', 'What I learned was {that people are kind}.'), ('', 'To sum up, {it was an adventure}.')]

# ---------------------------------------------------------------- plan your talk (generates the talk with the frames)
PLAN = [('🎤', "I'd like to tell you about", 'my first job'), ('1️⃣', 'At first,', 'I was very shy'), ('2️⃣', 'Then', 'I joined a big project'),
        ('⭐', 'The turning point came when', 'my manager asked me to present'), ('➡️', 'As a result,', 'I became more confident'),
        ('💡', 'What I learned was', 'that practice helps'), ('✅', 'To sum up,', 'it was a great year')]

# ---------------------------------------------------------------- output: delivery checklist (listeners tick)
TALK_CHECK = [('🎤', 'introduction', 'I’d like to tell you about…'), ('🔢', 'clear order', 'At first… Then…'),
              ('⭐', 'turning point', 'The turning point came when…'), ('💡', 'lesson / message', 'What I learned was…'),
              ('✅', 'conclusion', 'To sum up, …'), ('👀', 'eye contact', 'looks at the audience'),
              ('⏸', 'pauses & pace', 'not too fast'), ('🔊', 'clear endings', 'worked · moved · wanted')]

# ---------------------------------------------------------------- real-life task: tell it without notes
MISSION = [('👤', 'Choose a real listener', 'a friend, a family member or a colleague'),
           ('📝', 'Read your plan once', 'then put it away — no notes!'),
           ('🗣', 'Tell the whole story', 'introduction → at first → then → turning point → as a result → lesson → to sum up'),
           ('❓', 'Ask your listener', '“What was the turning point?” — can they tell you?'),
           ('🎙', 'Record it (optional)', 'a voice note of 2–3 minutes for your portfolio')]

# ---------------------------------------------------------------- game: signpost & tense race (full sentence = 1 point)
SIGNS = [('🧭', '___, I was nervous, but after a week I felt fine.', 'At first, I was nervous, but after a week I felt fine.'),
         ('🧭', 'I missed the bus. ___, I was late for my interview.', 'I missed the bus. As a result, I was late for my interview.'),
         ('🧭', '___ came when my teacher said, “You can do it.”', 'The turning point came when my teacher said, “You can do it.”'),
         ('🧭', '___, it was a difficult year, but I learned a lot.', 'To sum up, it was a difficult year, but I learned a lot.'),
         ('🧭', 'We bought the tickets. ___ we went to the station.', 'We bought the tickets. Then we went to the station.'),
         ('🎤', 'I’d like to ___ you about my first trip abroad.', 'I’d like to tell you about my first trip abroad.'),
         ('💡', 'What I ___ was that you always need a plan B.', 'What I learned was that you always need a plan B.'),
         ('⏳', 'While I ___ (wait) for the train, I met an old friend.', 'While I was waiting for the train, I met an old friend.'),
         ('📖', 'She ___ (not / know) anyone in the new city.', "She didn't know anyone in the new city."),
         ('📖', 'I was cooking dinner when the phone ___ (ring).', 'I was cooking dinner when the phone rang.')]

# ---------------------------------------------------------------- main structures (step-by-step slides)
STRUCTS = [
    dict(name="I'd like to tell you about…", q="I'd like to tell you about ___.", vi_q='Tôi muốn kể cho các bạn nghe về ___.',
         a='Sounds interesting!', vi_a='Nghe thú vị đấy!',
         model="OK, who's next? What's your talk about?",
         answers=[("I'd like to tell you about my first job.", 'Tôi muốn kể cho các bạn nghe về công việc đầu tiên của tôi.'),
                  ("I'd like to tell you about a trip that went wrong.", 'Tôi muốn kể cho các bạn nghe về một chuyến đi gặp trục trặc.'),
                  ("I'd like to tell you about a proud achievement.", 'Tôi muốn kể cho các bạn nghe về một thành tựu đáng tự hào.')],
         tr=[('Tôi muốn kể cho các bạn nghe về gia đình tôi.', "I'd like to tell you about my family."),
             ('Tôi muốn kể cho các bạn nghe về ngày cưới của tôi.', "I'd like to tell you about my wedding day."),
             ('Hôm nay tôi muốn kể về một người đã thay đổi cuộc đời tôi.', "Today I'd like to tell you about a person who changed my life.")]),
    dict(name='The turning point came when…', q='The turning point came when ___.', vi_q='Bước ngoặt đến khi ___.',
         a='Really? What happened then?', vi_a='Thật sao? Rồi chuyện gì xảy ra?',
         model='At first, I hated my new job. I wanted to leave.',
         answers=[('The turning point came when my boss gave me a new project.', 'Bước ngoặt đến khi sếp giao cho tôi một dự án mới.'),
                  ('The turning point came when I met my best friend.', 'Bước ngoặt đến khi tôi gặp người bạn thân nhất của mình.'),
                  ('The turning point came when I started to learn English.', 'Bước ngoặt đến khi tôi bắt đầu học tiếng Anh.')],
         tr=[('Bước ngoặt đến khi tôi chuyển đến Đà Nẵng.', 'The turning point came when I moved to Da Nang.'),
             ('Bước ngoặt đến khi bố tôi bị ốm.', 'The turning point came when my father got ill.'),
             ('Bước ngoặt đến khi tôi nhận được một email.', 'The turning point came when I got an email.')]),
    dict(name='What I learned was…', q='What I learned was ___.', vi_q='Điều tôi học được là ___.',
         a="That's a good lesson.", vi_a='Đó là một bài học hay.',
         model='So, what was the lesson from your story?',
         answers=[('What I learned was that hard work pays off.', 'Điều tôi học được là chăm chỉ sẽ được đền đáp.'),
                  ('What I learned was to ask for help.', 'Điều tôi học được là hãy nhờ người khác giúp đỡ.'),
                  ('What I learned was that mistakes are OK.', 'Điều tôi học được là mắc lỗi cũng không sao.')],
         tr=[('Điều tôi học được là bạn không bao giờ nên bỏ cuộc.', 'What I learned was that you should never give up.'),
             ('Điều tôi học được là luôn kiểm tra giờ bay.', 'What I learned was to always check the flight time.'),
             ('Điều tôi học được là gia đình là quan trọng nhất.', 'What I learned was that family is the most important thing.')]),
    dict(name='To sum up, …', q='To sum up, ___.', vi_q='Tóm lại, ___.',
         a='Great talk! Thank you.', vi_a='Bài nói hay quá! Cảm ơn bạn.',
         model='So, how did it all end?',
         answers=[('To sum up, it was a hard year, but I learned a lot.', 'Tóm lại, đó là một năm khó khăn, nhưng tôi đã học được rất nhiều.'),
                  ('To sum up, it was the best decision of my life.', 'Tóm lại, đó là quyết định đúng đắn nhất đời tôi.'),
                  ('To sum up, a small change can make a big difference.', 'Tóm lại, một thay đổi nhỏ có thể tạo nên khác biệt lớn.')],
         tr=[('Tóm lại, đó là một chuyến đi tuyệt vời.', 'To sum up, it was a wonderful trip.'),
             ('Tóm lại, tôi rất tự hào về bản thân.', 'To sum up, I am very proud of myself.'),
             ('Tóm lại, đừng sợ thử những điều mới.', "To sum up, don't be afraid to try new things.")]),
]
