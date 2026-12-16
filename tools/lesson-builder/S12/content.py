# S12 · Checkpoint 1: Everyday Life Simulation — review of S01–S11 (content only; slides in slides12.py)
# Every review line below comes from the language taught in S01–S11 (structures, wrap-up key language).

# ---------------------------------------------------------------- the 11 lessons at a glance
UNITS = [  # sid, emoji, short title
    ('S01', '🔤', 'Alphabet & spelling'), ('S02', '🗓', 'Routines & habits'), ('S03', '🏠', 'Homes & neighbourhoods'),
    ('S04', '📅', 'Appointments'), ('S05', '🧭', 'Directions'), ('S06', '🛒', 'Food & quantities'),
    ('S07', '🍽', 'Eating out'), ('S08', '👕', 'Shopping & returns'), ('S09', '☎️', 'Services & requests'),
    ('S10', '📸', 'Past events'), ('S11', '📖', 'Storytelling'),
]

# ---------------------------------------------------------------- warm-up: one quick question per lesson
WARM = [  # sid, question (teacher asks · students answer about themselves)
    ('S01', 'How do you spell your surname?'),
    ('S02', 'What time do you usually get up on weekdays?'),
    ('S03', 'What is your neighbourhood like?'),
    ('S04', 'Are you available on Saturday morning?'),
    ('S05', "What's the best way to get to your school from your home?"),
    ('S06', 'What are you running out of at home?'),
    ('S07', 'What do you usually order in a café?'),
    ('S08', 'Do you keep the receipt when you buy clothes?'),
    ('S09', 'Who do you call when your internet stops working?'),
    ('S10', 'What did you do last weekend?'),
    ('S11', 'Did anything funny happen to you last week?'),
]

# ---------------------------------------------------------------- language bank: situation → what do you say?
BANK = [  # sid, emoji, situation (EN), situation (VI), what you say
    ('S01', '🔤', 'Ask someone to spell their surname.', 'Hỏi cách đánh vần họ', 'How do you spell your surname?'),
    ('S01', '👂', "You didn't catch the spelling.", 'Bạn chưa nghe rõ cách đánh vần', 'Sorry, could you spell that again, please?'),
    ('S02', '☕', 'Ask how often your friend takes a break.', 'Hỏi bạn có hay nghỉ giải lao không', 'How often do you take a break?'),
    ('S02', '🗓', 'Compare your weekdays and weekends.', 'So sánh ngày thường và cuối tuần', 'On weekdays I get up at six, whereas at weekends I get up late.'),
    ('S03', '🏋', "Ask if there is a gym near your friend's home.", 'Hỏi gần nhà bạn có phòng gym không', 'Is there a gym near your home?'),
    ('S03', '🏠', 'Say one good thing and one problem about your area.', 'Nói 1 điều thích và 1 vấn đề về khu bạn ở', 'One thing I like is the park. The only problem is the traffic.'),
    ('S04', '📅', 'Ask if your teacher is free on Friday.', 'Hỏi thầy / cô có rảnh thứ Sáu không', 'Are you available on Friday?'),
    ('S04', '🔁', "You can't come on Monday. Move the meeting.", 'Bạn bận thứ Hai — xin dời lịch', "Unfortunately, I'm busy on Monday. Could we move it to Tuesday?"),
    ('S05', '🚉', 'Ask the way to the station.', 'Hỏi đường đến nhà ga', "What's the best way to get to the station?"),
    ('S05', '🏦', 'Say where the bank is: opposite the park.', 'Nói ngân hàng ở đối diện công viên', "It's across from the park."),
    ('S06', '🥚', 'Check if there are eggs at home.', 'Hỏi ở nhà còn trứng không', 'Do we have any eggs?'),
    ('S06', '🥛', 'The milk is almost finished.', 'Sữa sắp hết', "We're running out of milk."),
    ('S07', '🍽', 'Ask the waiter for advice.', 'Hỏi phục vụ nên gọi món gì', 'What do you recommend?'),
    ('S07', '🥜', "You can't eat nuts.", 'Bạn không ăn được đậu phộng', 'Could I have it without nuts? I have a food allergy.'),
    ('S08', '🧥', 'Ask for this jacket in a medium.', 'Hỏi áo khoác này có cỡ M không', 'Do you have this jacket in a medium?'),
    ('S08', '👖', 'The jeans are too small. Ask for another size.', 'Quần jean chật — hỏi cỡ khác', 'These jeans are too small. Do you have a bigger size?'),
    ('S09', '📦', 'Your order is late. Start the call.', 'Đơn hàng bị trễ — bắt đầu cuộc gọi', "I'm calling about my order. There seems to be a problem with the delivery."),
    ('S09', '🔀', 'Ask what you can do now.', 'Hỏi bạn có những lựa chọn nào', 'What are my options?'),
    ('S10', '🛒', 'Say what you did last weekend.', 'Nói bạn đã làm gì cuối tuần trước', 'Last weekend, I visited a local market.'),
    ('S10', '😩', 'You were very tired, but you were happy.', 'Rất mệt nhưng vui', 'I was exhausted, but it was worth it.'),
    ('S11', '😲', 'Start an exciting story.', 'Mở đầu một câu chuyện hấp dẫn', "You'll never guess what happened yesterday!"),
    ('S11', '🔁', 'Ask for the next part of the story.', 'Hỏi chuyện gì xảy ra tiếp theo', 'What happened next?'),
]
BANK_PARTS = [('S01–S04', 'Me & my life', 0, 8), ('S05–S08', 'Out & about', 8, 16), ('S09–S11', 'Problems & stories', 16, 22)]

# ---------------------------------------------------------------- grammar at a glance (one point per lesson)
GRAM11 = [  # sid, point, correct example, common mistake
    ('S01', 'Questions with be / do', 'Where are you from? · Do you live here?', 'Where you are from?'),
    ('S02', 'Present simple + how often', 'She usually starts work at nine.', 'She usually start work at nine.'),
    ('S03', 'There is / There are', 'There are two parks near my home.', 'There is two parks near my home.'),
    ('S04', 'Present continuous (plans)', "I'm meeting Lan on Friday.", 'I meeting Lan on Friday.'),
    ('S05', 'Imperatives + order', 'Go past the bank, then turn left.', 'Turn to left.'),
    ('S06', 'a few / a little · some / any', 'a few eggs · a little milk', 'a few milk'),
    ('S07', "I'd like · I'll have · Could I…?", "I'd like to order the fish.", 'I would like order the fish.'),
    ('S08', 'too · enough · bigger', "It isn't big enough. I need a bigger size.", "It isn't enough big."),
    ('S09', 'Could / Would + verb', 'Could you check it for me?', 'Could you checking it for me?'),
    ('S10', 'Past simple ➕ ➖', "We went to the beach. We didn't stay overnight.", "We didn't went to the beach."),
    ('S11', 'Past questions', 'Did you miss the bus? · Were you tired?', 'Did you tired?'),
]

# ---------------------------------------------------------------- grammar clinic: find & fix (different sentences from the table)
FIXIT = [  # wrong, right, sid
    ('How you spell your name?', 'How do you spell your name?', 'S01'),
    ('He usually start work at eight.', 'He usually starts work at eight.', 'S02'),
    ('There is three supermarkets near here.', 'There are three supermarkets near here.', 'S03'),
    ('I visiting my parents on Sunday.', "I'm visiting my parents on Sunday.", 'S04'),
    ('We need a few butter.', 'We need a little butter.', 'S06'),
    ("These shoes aren't enough big.", "These shoes aren't big enough.", 'S08'),
    ('Could you sending me an email?', 'Could you send me an email?', 'S09'),
    ("We didn't saw the waterfall.", "We didn't see the waterfall.", 'S10'),
    ('Did you happy after the trip?', 'Were you happy after the trip?', 'S11'),
    ('While I waiting for the bus, it started to rain.', 'While I was waiting for the bus, it started to rain.', 'S11'),
]

# ---------------------------------------------------------------- new today: repair when communication breaks down
REPAIR = [  # group, phrase, vi
    ("I don't understand", 'Sorry, could you say that again, please?', 'Xin lỗi, bạn nói lại được không?'),
    ("I don't understand", 'Could you speak more slowly, please?', 'Bạn nói chậm hơn được không?'),
    ("I don't understand", "Sorry, what does 'receipt' mean?", "Xin lỗi, 'receipt' nghĩa là gì?"),
    ("I don't understand", 'Do you mean Tuesday or Thursday?', 'Ý bạn là thứ Ba hay thứ Năm?'),
    ('I make a mistake / I need time', 'Sorry, I mean Tuesday, not Thursday.', 'Xin lỗi, ý tôi là thứ Ba, không phải thứ Năm.'),
    ('I make a mistake / I need time', 'Let me say that again: I went to Da Lat.', 'Để tôi nói lại: Tôi đã đi Đà Lạt.'),
    ('I make a mistake / I need time', "In other words, it's very close.", 'Nói cách khác, nó rất gần.'),
    ('I make a mistake / I need time', 'Let me think… Well, I usually get up at six.', 'Để tôi nghĩ… À, tôi thường dậy lúc 6 giờ.'),
]

# repair practice: choose the best reply (one correct answer each)
REPAIR_Q = [  # situation, options, answer
    ('The receptionist says your email address very fast.',
     ['Sorry, could you say that again, please?', 'Say it again!', "I'm calling about my email."], 'Sorry, could you say that again, please?'),
    ('The shop assistant says “We can give you vouchers.” You don’t know “vouchers”.',
     ["Sorry, what does 'vouchers' mean?", 'Yes, vouchers, please.', 'Could you spell your surname?'], "Sorry, what does 'vouchers' mean?"),
    ('You said “I go to Da Lat last weekend.” You notice the mistake.',
     ['Sorry, I mean I went to Da Lat.', 'Do you mean Da Lat?', 'Could you speak more slowly, please?'], 'Sorry, I mean I went to Da Lat.'),
    ('Your friend doesn’t understand “It’s within walking distance.”',
     ["In other words, you can walk there. It's close.", "It's within walking distance.", 'Turn left, please.'], "In other words, you can walk there. It's close."),
    ('The agent says “Tuesday” or “Thursday” — you are not sure which.',
     ['Do you mean Tuesday or Thursday?', 'Tuesday and Thursday, please.', 'What are my options?'], 'Do you mean Tuesday or Thursday?'),
    ('The examiner asks a question and you need a moment.',
     ['Let me think… Well, I usually cook at home.', "I don't know. Goodbye.", 'Could I have the bill, please?'], 'Let me think… Well, I usually cook at home.'),
]

# ---------------------------------------------------------------- core words -> collocations (S12 syllabus words)
VOCAB = [
    dict(w='challenge', ipa='/ˈtʃælɪndʒ/', pos='noun', vi='thử thách', em='🧗', col='a big challenge', kw='challenge', col_vi='một thử thách lớn',
         ex='Speaking English on the phone is a big challenge for me.'),
    dict(w='complete', ipa='/kəmˈpliːt/', pos='verb', vi='hoàn thành', em='✅', col='complete a task', kw='complete', col_vi='hoàn thành một nhiệm vụ',
         ex='You have three minutes to complete the task.'),
    dict(w='clarify', ipa='/ˈklærəfaɪ/', pos='verb', vi='làm rõ', em='🔎', col='clarify the details', kw='clarify', col_vi='làm rõ thông tin',
         ex='Could you clarify the details, please?'),
    dict(w='explain', ipa='/ɪkˈspleɪn/', pos='verb', vi='giải thích', em='🗣', col='explain the problem', kw='explain', col_vi='giải thích vấn đề',
         ex='Explain the problem to the agent slowly and clearly.'),
    dict(w='solution', ipa='/səˈluːʃn/', pos='noun', vi='giải pháp', em='💡', col='find a solution', kw='solution', col_vi='tìm ra giải pháp',
         ex="Don't worry. We can find a solution together."),
    dict(w='confident', ipa='/ˈkɒnfɪdənt/', pos='adjective', vi='tự tin', em='😎', col='feel confident', kw='confident', col_vi='cảm thấy tự tin',
         ex='I feel confident when I talk about my daily routine.'),
    dict(w='interaction', ipa='/ˌɪntərˈækʃn/', pos='noun', vi='sự tương tác', em='🤝', col='a real-life interaction', kw='interaction', col_vi='một tình huống giao tiếp thật',
         ex='Ordering food in a café is a real-life interaction.'),
    dict(w='feedback', ipa='/ˈfiːdbæk/', pos='noun', vi='nhận xét, góp ý', em='📝', col='give feedback', kw='feedback', col_vi='đưa ra nhận xét',
         ex='The teacher will give feedback after each role-play.'),
]

# ---------------------------------------------------------------- model dialogue: Mai's Saturday (mixes S08 · S07 · S10 · S11 + repair)
DIALOGUE = [
    ('B', 'Hi Mai! How was your weekend?'),
    ('M', "Busy! You'll never guess what happened on Saturday."),
    ('B', 'Oh no. What happened?'),
    ('M', 'At first, everything was fine. I went to the shopping centre to return some trainers. One of them was damaged.'),
    ('B', 'Did you get a refund?'),
    ('M', 'Yes, I did, because I had the receipt.'),
    ('B', "Sorry, could you say that again? It's very noisy here."),
    ('M', 'Sure. I got a refund, because I had the receipt.'),
    ('B', 'Great. And then?'),
    ('M', 'After that, I met Lan at a café. The waiter recommended the chicken salad, so I had it without onions.'),
    ('B', 'Was it good?'),
    ('M', "Yes, it was. But while we were walking to the bus stop, I suddenly realised I didn't have my phone."),
    ('B', 'Oh no! What happened next?'),
    ('M', 'We went back, and fortunately the waiter found it under our table. Sorry, I mean the waitress, not the waiter.'),
    ('B', 'Ha ha! What time did you get home?'),
    ('M', 'In the end, I got home at nine. I was exhausted, but it was a great day.'),
]
DLG_NAMES = {'B': 'Ben', 'M': 'Mai'}
DLG_Q = [
    ('Why did Mai return the trainers?', ['One of them was damaged.', 'They were too small.'], 'One of them was damaged.'),
    ('Where did they find her phone?', ['under the table at the café', 'in her bag'], 'under the table at the café'),
]
CARD = [('Item returned', 'trainers', ['trainers', 'sometrainers', 'shoes']), ('Solution', 'a refund', ['refund', 'arefund']),
        ("Mai's food", 'chicken salad', ['chickensalad', 'achickensalad', 'salad']), ('Got home at', 'nine', ['nine', '9', '9pm', '9oclock', 'nineoclock'])]

# ---------------------------------------------------------------- simulation 1: new at the language centre (S01–S04)
ROLES = {'A': 'A', 'B': 'B'}
SIM1_FRAME = [
    ('A', 'Good morning. Can I have your name, please?'),
    ('B', "Sure. My name's {Kate Osborne}."),
    ('A', 'How do you spell your surname?'),
    ('B', "It's {O-S-B-O-R-N-E}."),
    ('A', "And what's your email address?"),
    ('B', "It's {kate.osborne@gmail.com}."),
    ('A', 'When are you usually free?'),
    ('B', 'On weekdays I {work until five}, whereas at weekends I {am free}.'),
    ('A', "Where do you live? What's it like?"),
    ('B', "I live in {a peaceful neighbourhood}. There's {a park} near my home."),
    ('A', 'Are you available on {Saturday morning}?'),
    ('B', "Unfortunately, I'm {visiting my parents}. Could we move it to {Sunday}?"),
    ('A', 'Sure. Let me confirm: {Sunday at ten}.'),
]
SIM1_CARDS = [  # name, email, weekday routine, area, there's…, busy (+ing), move to
    ('Kate Osborne', 'kate.osborne@gmail.com', 'work until five', 'a peaceful neighbourhood', 'a park', 'visiting my parents', 'Sunday'),
    ('Pham Gia Huy', 'huy.pham@yahoo.com', 'study until six', 'a crowded area', 'a big supermarket', 'working the morning shift', 'Saturday afternoon'),
    ('Lucy Wright', 'lucy_wright@gmail.com', 'start work at eight', 'a quiet street', 'a gym with modern facilities', 'meeting a friend', 'Monday evening'),
    ('Tran Bao Ngoc', 'ngoc.tran@outlook.com', 'work the evening shift', 'a convenient location', 'a bus stop', 'going to a wedding', 'next Sunday'),
]

# ---------------------------------------------------------------- simulation 2: out and about (S05–S08) — four stops
STOPS = [
    dict(k='dir', em='🧭', name='Ask the way', sid='S05', frame=[
        ('B', "Excuse me. What's the best way to get to {the station}?"),
        ('A', 'Go past {the bank}, then turn {left}. It’s across from {the park}.'),
        ('B', 'Sorry, could you say that again, please?'),
        ('A', 'Sure. Go past {the bank}, then turn {left}.'),
        ('B', 'How long does it take?'),
        ('A', 'It takes about {ten} minutes on foot.')],
         cards=['the station · go past the bank · turn left · across from the park · 10 minutes',
                'the museum · go past the hospital · turn right · on the corner of High Street · 15 minutes',
                'the post office · walk two blocks · turn left · across from the café · 5 minutes']),
    dict(k='food', em='🛒', name='Shopping list', sid='S06', frame=[
        ('A', 'Do we have any {eggs}?'),
        ('B', 'We only have a few. We need {six eggs}.'),
        ('A', 'And do we have any {milk}?'),
        ('B', "We're running out of {milk}, so we need {a carton of milk}."),
        ('A', 'Is there anything else?'),
        ('B', 'Yes, {a little butter}. / No, that’s all.')],
         cards=['eggs (only 2) · milk (almost finished) · butter',
                'rice (only a little) · apples (none) · cheese',
                'bread (none) · tomatoes (only 2) · juice']),
    dict(k='rest', em='🍽', name='At the restaurant', sid='S07', frame=[
        ('A', 'Are you ready to order?'),
        ('B', 'What do you recommend?'),
        ('A', 'I recommend {the grilled chicken}. It’s very {popular}.'),
        ('B', "To start with, I'll have {the soup}. For the main course, I'd like {the curry}."),
        ('B', 'Could I have it without {nuts}? I have a food allergy.'),
        ('B', 'Could we have the bill, please? Could we split the bill?')],
         cards=['allergy: nuts · 2 people · total £40',
                'no onions · 3 people · total £45',
                'no cheese · 2 people · total £36']),
    dict(k='shop', em='👕', name='Clothes shop', sid='S08', frame=[
        ('B', 'Excuse me. Do you have this {jacket} in {a medium}?'),
        ('A', 'Sorry, we only have it in {a large}.'),
        ('B', 'Can I try it on?'),
        ('B', "It's too {big}. / It isn't {long} enough."),
        ('B', "I'd like to {exchange} it. Here's the receipt."),
        ('A', 'No problem. You can {get a refund or exchange it}.')],
         cards=['a jacket · medium · only large · too big',
                'jeans · size 32 · only size 30 · not long enough',
                'trainers · size 40 · only size 39 · too small']),
]

# ---------------------------------------------------------------- simulation 3: problems & stories (S09–S11)
CALL_FRAME = [
    ('C', "Hello. I'm calling about {my order}."),
    ('C', 'There seems to be a problem with {the delivery}. {It is three days late.}'),
    ('A', "I'm sorry to hear that. Could I have your {order number}, please?"),
    ('C', 'Could you check {the delivery status} for me, please?'),
    ('C', 'What are my options?'),
    ('A', 'You can {get a refund}, or we can {send a replacement}.'),
    ('C', "I'd like {a replacement}, please. Could you confirm the details?"),
]
CALL_CARDS = ['📦 Your order is three days late.', '📱 Your new phone arrived. The screen is broken.',
              '💳 There is an extra charge of £20 on your bill.', '🫧 Your washing machine doesn’t work.']
STORY_FRAME = [
    ('', "You'll never guess what happened {last weekend}!"),
    ('', 'At first, {everything was fine}. While I was {walking to the bus stop}, {it started to rain}.'),
    ('', 'Suddenly, {I realised I didn’t have my phone}.'),
    ('', 'Fortunately, {I found it in my bag}.'),
    ('', 'In the end, {I got home at ten}. I was {exhausted}, but it was worth it.'),
]
STORY_CARDS = ['🚌 You missed the bus.', '🔑 You lost your keys.', '☔ It rained at the beach.',
               '✈️ Your flight was late.', '🎂 Your friends had a surprise party for you.']
FOLLOW = ['Did you…?', 'Were you…?', 'Where / What / How…?', 'What happened next?']

# ---------------------------------------------------------------- speaking checkpoint: how you are scored
RUBRIC = [  # criterion, vi, what a 5 looks like (same rubric as the examiner pack)
    ('Fluency', 'Độ trôi chảy', '5 = natural speed, very few pauses · linkers: first, then, because, however, in the end'),
    ('Vocabulary', 'Từ vựng', '5 = many S01–S11 phrases used correctly: within walking distance, split the bill, worth it…'),
    ('Grammar', 'Ngữ pháp', '5 = accurate questions, present & past tenses, Could / Would… — very few mistakes'),
    ('Interaction', 'Tương tác', '5 = start, answer & end naturally · ask questions back · handle the interruption: “Sorry, could you…?” / “I mean…”'),
]
TEST_PARTS = [  # icon, part, time, what  (speaking test — same format as the examiner pack)
    ('🙋', 'Part 1 · About you', '≈ 2 minutes', '4–5 questions about you: name & spelling, routine, home, plans, last weekend (S01–S04, S10)'),
    ('🎭', 'Part 2 · Role-play', '≈ 3 minutes', 'Pick a situation card · 30 s to prepare · the teacher plays the other person and interrupts once → repair! (S01–S09)'),
    ('📖', 'Part 3 · Tell a story', '≈ 1.5 minutes', '4 picture prompts · 30 s to prepare · tell the story (≈ 1 min) · answer 2 follow-up questions (S10–S11)'),
]
# written test parts: counts and minutes are read from tools/test-builder/S12/test_content.py in build.py
WRITTEN_PARTS = [  # key, icon, title, what
    ('A', '💬', 'Part A · Communication situations', 'Read a situation → choose the best thing to say'),
    ('B', '📘', 'Part B · Grammar', 'Choose the correct word(s) to complete the sentence'),
]

# test practice — same format as the online test (4 options · 1 correct · explanation). NOT taken from the test.
TEST_PRACTICE = [  # part, sid, question, options (display order), answer index, explanation
    ('A', 'S05', 'A tourist asks: “How long does it take to get to the museum?” It is a ten-minute walk. What do you say?',
     ["It's about ten minutes far.", 'It takes about ten minutes on foot.', 'It takes about ten kilometres.', "It's ten minutes take on foot."], 1,
     '“It takes about + time + on foot.” “Ten kilometres” is distance, not time; the other two are not correct English.'),
    ('A', 'S08', 'You try on a jacket, but it is too big. What do you ask the shop assistant?',
     ['Do you have this on a smaller size?', 'Do you have this in a bigger size?', 'Have you this in a small size more?', 'Do you have this in a smaller size?'], 3,
     '“Do you have this in + size?” The jacket is too big, so you need a smaller size, not a bigger one.'),
    ('A', 'S03', 'Your friend asks: “Is your flat big?” It has three bedrooms and a big living room. What do you answer?',
     ["Yes, it's quite spacious. There are three bedrooms.", "Yes, it's quite crowded. There are three bedrooms.",
      "Yes, it's quite spacious. There is three bedrooms.", "No, it's very small. There are three bedrooms."], 0,
     '“Spacious” = big, with a lot of space. “Crowded” means too many people; “there is three” is wrong; “very small” is not true.'),
    ('B', 'S06', 'There isn\'t ___ milk in the fridge. Let\'s buy a carton.', ['many', 'a few', 'much', 'several'], 2,
     '“Milk” is uncountable, so we use “much” in a negative sentence. “Many”, “a few” and “several” are for countable nouns.'),
    ('B', 'S10', 'Where ___ you go last summer?', ['were', 'did', 'do', 'was'], 1,
     'A past simple question with a main verb (go): Where did you go…?'),
    ('B', 'S08', 'The red dress is ___ expensive than the blue one.', ['more', 'most', 'much', 'as'], 0,
     'Long adjectives make the comparative with “more … than”: more expensive than.'),
]

# ---------------------------------------------------------------- self-check (one can-do per lesson)
CANDO = [
    ('S01', 'spell my name and email, and ask “Could you spell that again?”'),
    ('S02', 'describe my routine with always / usually / hardly ever'),
    ('S03', 'describe my home and neighbourhood: There is… / One thing I like is…'),
    ('S04', 'make, move and confirm an appointment'),
    ('S05', 'ask for and give directions with 2 landmarks'),
    ('S06', 'make a shopping list with a few / a little / some / any'),
    ('S07', 'order food politely and split the bill'),
    ('S08', 'ask for a size, try clothes on and return or exchange them'),
    ('S09', 'call customer service and ask for options'),
    ('S10', 'say what I did last weekend'),
    ('S11', 'tell a story in order and ask follow-up questions'),
]
