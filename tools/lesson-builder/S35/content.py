"""Lesson S35 — Integrated Real-life Rotation.
From the syllabus (Week 12, S35 — page 14, complete):
  goal         : switch flexibly between six real-life situations and keep communicating when you don't know a word
  words        : scenario · negotiate · clarify · confirm · apologise · suggest · respond · resolve
  collocations : a realistic scenario · negotiate a solution · clarify the meaning · confirm the details ·
                 apologise politely · suggest an alternative · respond naturally · resolve the problem
  frames       : Let me make sure I understand. · What I'm trying to say is ___. · Would this solution work for you? · Thanks for your patience.
  grammar      : integrated A2 grammar and interaction strategies (checking questions · suggestions · if + present → will / can)
  linkers      : first → in other words → however → if → finally
  pronunciation: intelligibility under time pressure; repair and confirmation intonation (checking ↗ · confirming ↘)
  real-life    : use two communication-repair strategies outside class
  output       : six mini-simulations + one unprepared extended role-play
"""

# ---------------------------------------------------------------- warm-up: what's the word? (describe it when you don't know it)
DESCRIBE = [('🧾', 'It’s a small piece of paper. A shop gives it to you when you pay.', 'a receipt'),
            ('🔌', 'You use it when your phone battery is empty. You plug it into the wall.', 'a charger'),
            ('🩹', 'It’s small and sticky. You put it on a small cut.', 'a plaster'),
            ('💷', 'It’s the money you get back when you return something to a shop.', 'a refund'),
            ('🪪', 'It’s a plastic card. You use it to open your hotel room door.', 'a key card'),
            ('🚉', 'It’s the place in a station where you wait for your train.', 'a platform'),
            ('💁', 'It’s extra money you give to a waiter for good service.', 'a tip'),
            ('🧍', 'It’s a line of people. They are waiting for something.', 'a queue')]
SECRET = [('☂️', 'an umbrella'), ('🛂', 'a passport'), ('📋', 'a menu'), ('🛗', 'a lift'),
          ('🎫', 'a ticket machine'), ('💊', 'a pharmacist'), ('🛏', 'a pillow'), ('🗺', 'a map')]
DESC_FRAME = [('', "It's a thing you use to {…}."), ('', "It's a place where {…}."), ('', "It's a person who {…}."),
              ('', "It's something you get when {…}."), ('', "I don't know the word, but {…}."), ('', "What's the word for {…}?")]

# ---------------------------------------------------------------- core words -> collocations
VOCAB = [
    dict(k='scenario', w='scenario', pos='noun', ipa='/səˈnɑːriəʊ/', vi='tình huống, kịch bản',
         col='a realistic scenario', kw='scenario', col_vi='một tình huống thực tế', ex='Today we’ll practise a realistic scenario: checking in at a hotel.'),
    dict(k='negotiate', w='negotiate', pos='verb', ipa='/nɪˈɡəʊʃieɪt/', vi='thương lượng',
         col='negotiate a solution', kw='negotiate', col_vi='thương lượng một giải pháp', ex='My neighbour and I negotiated a solution: no loud music after 10 p.m.'),
    dict(k='clarify', w='clarify', pos='verb', ipa='/ˈklærəfaɪ/', vi='làm rõ',
         col='clarify the meaning', kw='clarify', col_vi='làm rõ nghĩa', ex='If you don’t understand a word, ask the speaker to clarify the meaning.'),
    dict(k='confirm', w='confirm', pos='verb', ipa='/kənˈfɜːm/', vi='xác nhận',
         col='confirm the details', kw='confirm', col_vi='xác nhận các chi tiết', ex='Before you hang up, confirm the details: the day, the time and the place.'),
    dict(k='apologise', w='apologise', pos='verb', ipa='/əˈpɒlədʒaɪz/', vi='xin lỗi',
         col='apologise politely', kw='apologise', col_vi='xin lỗi một cách lịch sự', ex='The waiter apologised politely and brought the right dish.'),
    dict(k='suggest', w='suggest', pos='verb', ipa='/səˈdʒest/', vi='gợi ý, đề xuất',
         col='suggest an alternative', kw='suggest', col_vi='đề xuất một phương án khác', ex='The 9 a.m. bus was full, so the driver suggested an alternative: the 9:30 bus.'),
    dict(k='respond', w='respond', pos='verb', ipa='/rɪˈspɒnd/', vi='đáp lại, phản hồi',
         col='respond naturally', kw='respond', col_vi='đáp lại một cách tự nhiên', ex='To respond naturally, say “Oh, really?” or “That’s great!” — not just “Yes.”'),
    dict(k='resolve', w='resolve', pos='verb', ipa='/rɪˈzɒlv/', vi='giải quyết',
         col='resolve the problem', kw='resolve', col_vi='giải quyết vấn đề', ex='The manager resolved the problem and gave us a bigger room.'),
]

# ---------------------------------------------------------------- practice: which strategy is it? (new sentences, not the vocab examples)
STRATS = [('Sorry, what does “non-refundable” mean?', ['clarify the meaning', 'apologise politely', 'resolve the problem'], 'clarify the meaning', '❓'),
          ('So that’s two adults and one child, on Saturday at ten?', ['confirm the details', 'suggest an alternative', 'respond naturally'], 'confirm the details', '✅'),
          ('I’m really sorry. That was our mistake.', ['apologise politely', 'clarify the meaning', 'negotiate a solution'], 'apologise politely', '🙏'),
          ('We don’t have it in blue, but we have it in black.', ['suggest an alternative', 'confirm the details', 'apologise politely'], 'suggest an alternative', '💡'),
          ('If you pay for the taxi, I’ll pay for dinner. Deal?', ['negotiate a solution', 'clarify the meaning', 'respond naturally'], 'negotiate a solution', '🤝'),
          ('Wow, congratulations! When did you hear?', ['respond naturally', 'resolve the problem', 'suggest an alternative'], 'respond naturally', '💬'),
          ('OK, that’s fixed now. Your Wi-Fi is working again.', ['resolve the problem', 'confirm the details', 'apologise politely'], 'resolve the problem', '🔧')]

# ---------------------------------------------------------------- model dialogue (written for this lesson): at the phone shop
DIALOGUE = [
    ('S', 'Good morning. How can I help you?'),
    ('C', "Hi. I bought this phone here last week, but now it doesn't charge."),
    ('S', "I'm sorry to hear that. First, can I see your receipt?"),
    ('C', 'Sure. Here you are.'),
    ('S', "Thanks. Let me make sure I understand. The phone doesn't turn on?"),
    ('C', "No, it turns on. What I'm trying to say is the battery doesn't charge. In other words, I plug it in, and nothing happens."),
    ('S', 'I see. Let me check your charger… Ah, the phone is fine. However, the charger is broken. We can give you a new charger today. Would this solution work for you?'),
    ('C', "Yes, but what if the phone still doesn't charge?"),
    ('S', "If there's still a problem, bring it back, and we'll give you a new phone."),
    ('C', 'Great. Could you write that on my receipt, please?'),
    ('S', "Of course. Finally, here's your new charger. Thanks for your patience."),
    ('C', 'No problem. Thanks for your help!'),
]
DLG_NAMES = {'S': 'Assistant', 'C': 'Lan'}
DLG_VOICES = {'S': 'RYAN', 'C': 'LIBBY'}
DLG_Q = [('What did the assistant understand at first?', ['The phone didn’t turn on.', 'The screen was broken.', 'The phone was too old.'], 'The phone didn’t turn on.'),
         ('What will the shop do if there is still a problem?', ['give her a new phone', 'give her money back', 'repair it for free'], 'give her a new phone')]
CARD = [('📅 Bought', 'last week', ['lastweek', 'aweekago', 'oneweekago', '1weekago']),
        ('🔌 Broken item', 'the charger', ['charger', 'thecharger', 'brokencharger', 'thebrokencharger', 'thechargerisbroken', 'chargerisbroken',
                                          'phonecharger', 'thephonecharger', 'chargerbroken', 'hercharger', 'itscharger']),
        ('✅ Solution', 'a new charger', ['anewcharger', 'newcharger', 'anewone', 'newone', 'giveheranewcharger', 'givehernewcharger']),
        ('📄 Written on', 'the receipt', ['receipt', 'thereceipt', 'herreceipt', 'myreceipt', 'onthereceipt', 'onherreceipt', 'onreceipt'])]

# ---------------------------------------------------------------- pronunciation: checking ↗ or confirming ↘ (voice: RYAN — contours measured after generation)
INTO = [('Friday?', 'q'), ('Friday.', 's'), ('Fifteen?', 'q'), ('Fifteen.', 's'), ('At seven thirty?', 'q'), ('At seven thirty.', 's'),
        ('The blue one?', 'q'), ('The blue one.', 's'), ('Tomorrow morning?', 'q'), ('Tomorrow morning.', 's'), ('Two nights?', 'q'), ('Two nights.', 's')]
ECHO = [('Fifteen?', 'Yes, fifteen.'), ('Tomorrow morning?', 'That’s right. Tomorrow morning.'), ('The blue one?', 'No, the black one.'),
        ('Two nights?', 'Yes, two nights, from Friday.'), ('At seven thirty?', 'No, at seven fifteen.')]

# ---------------------------------------------------------------- listening: real recording (Oxford Online English, A2)
LISTEN = {
    'slide': 'Paying a restaurant bill',
    'title': 'Paying the bill',
    'source': 'Oxford Online English · “Paying a Restaurant Bill” listening lesson (A2)',
    'url': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/09/Paying-a-Restaurant-Bill-full.mp3',
    'url_slow': 'https://www.oxfordonlineenglish.com/wp-content/uploads/2021/11/Paying-a-Restaurant-Bill-25pc-slower.mp3',
    'dur': 121,
    'gloss': [('split the bill', '= chia hoá đơn'), ('work it out', '= tính cho rõ'), ('starter · main course', '= món khai vị · món chính'),
              ('40 quid', '= 40 bảng Anh (khẩu ngữ)'), ('my stuff', '= những món của tôi'), ('Is service included?', '= đã tính phí phục vụ chưa?'),
              ('a tip', '= tiền boa'), ('round it up', '= làm tròn lên'), ('keep the change', '= khỏi trả lại tiền thừa')],
    'names': {'W': 'Waiter', 'A': 'Woman', 'B': 'Man'},
    'script': [  # transcript from the source page ("Read the Text"), word for word; Customer 1 = the woman, Customer 2 = the man (as in the page's own exercises)
        ('W', 'Here’s your bill, madam.'),
        ('A', 'Ah, thanks … shall we split it?'),
        ('B', 'Um … I mean, really? [[1|I had quite a bit more than you]]. How much is the bill?'),
        ('A', 'Um … It’s [[2|£65.15]].'),
        ('B', 'OK, well … I don’t think it’s a good idea, you … Look, you had the soup – that was, what? £6.50; and then the cheese salad, £8.25; and '
              '[[3|you only had one orange juice]] and I had the wines – I had the two glasses of wine.'),
        ('A', 'True, but I did have a dessert and you didn’t.'),
        ('B', 'Yeah but you couldn’t even … you couldn’t even finish the cheesecake and [[4|you gave half of it to me]] anyway! No, come on, let’s work it out. '
              'Yours was the soup, which was £6.50, plus cheese salad, £8.25, plus half the cheesecake.'),
        ('A', 'Look, I’ll pay for the cheesecake.'),
        ('B', 'Alright, alright, alright … OK, so that’s £6.75; um, the orange juice, £3.95 … that’s, um … what’s that? [[5|£25.45]]. '
              'So that leaves 40 quid which is all of my stuff.'),
        ('A', 'Right.'),
        ('B', 'Chicken salad for starter – see? Er, [[6|my chicken salad was more expensive than your cheese salad]] for the main course!'),
        ('A', 'Yeah, OK.'),
        ('B', 'So, er … so, mine’s £9.95 for the starter, £17.95 for the steak, two times £5.90 for the glasses of wine is £11.80 … er, '
              'that’s just under £40, so … so I’ll pay £40, OK?'),
        ('A', 'OK, but is service included?'),
        ('B', 'What’s that, sorry?'),
        ('A', '[[7|What about a tip?]]'),
        ('B', 'Oh, oh yeah, er …'),
        ('A', 'Look, tell you what, why don’t we round it up to £70? You pay that £40 and [[8|I’ll put down £30]]. '
              'Oh, look, here’s the waiter now – here you go, keep the change.'),
        ('W', 'Very kind madam, thank you.'),
    ],
    'qs': [  # script order · one point each · no question gives away another
        ('mc', 'Why doesn’t the man want to split the bill?', ['He had more than the woman.', 'He forgot his wallet.', 'He didn’t like the food.'], 'He had more than the woman.'),
        ('mc', 'How much is the bill?', ['£65.15', '£56.15', '£65.50'], '£65.15'),
        ('mc', 'What did the woman have to drink?', ['one orange juice', 'two glasses of wine', 'a cup of tea'], 'one orange juice'),
        ('mc', 'What happened to the woman’s cheesecake?', ['She gave half of it to the man.', 'She sent it back.', 'She didn’t eat any of it.'], 'She gave half of it to the man.'),
        ('mc', 'How much do the woman’s food and drink cost?', ['£25.45', '£24.55', '£35.45'], '£25.45'),
        ('mc', 'Which dish was more expensive?', ['the man’s chicken salad', 'the woman’s cheese salad', 'They were the same price.'], 'the man’s chicken salad'),
        ('mc', 'What does the woman ask about near the end?', ['a tip', 'the change', 'the menu'], 'a tip'),
        ('mc', 'How much does the woman put down?', ['£30', '£25', '£35'], '£30'),
    ],
}

# ---------------------------------------------------------------- six mini-simulations (rotation)
STATIONS = [
    dict(ic='🍽', place='Restaurant', t='The wrong bill',
         a=('Customer', 'Your bill has a dessert on it, but you didn’t order a dessert.'),
         b=('Waiter', 'Check the bill. Apologise, take the dessert off and offer a free coffee.'),
         use=['clarify the meaning', 'apologise politely'],
         say=['Sorry, what’s this £5 for?', 'I’m so sorry. I’ll take it off the bill.']),
    dict(ic='🏨', place='Hotel', t='The noisy room',
         a=('Guest', 'Your room is next to the lift. It’s very noisy, and you can’t sleep.'),
         b=('Receptionist', 'The hotel is full tonight. Offer earplugs tonight and a quiet room tomorrow.'),
         use=['negotiate a solution', 'Would this solution work for you?'],
         say=['I couldn’t sleep at all last night.', 'We can move you tomorrow. Would this solution work for you?']),
    dict(ic='🚆', place='Train station', t='The cancelled train',
         a=('Traveller', 'Your 9:15 train to Hue is cancelled. You have a meeting there at 2 p.m.'),
         b=('Ticket office', 'Suggest the 10:40 train or the 9:50 bus. Confirm the time and the price.'),
         use=['suggest an alternative', 'confirm the details'],
         say=['How about the 10:40 train?', 'So that’s the 10:40, from platform 3?']),
    dict(ic='🛍', place='Shop', t='Broken headphones',
         a=('Customer', 'Your new headphones only work in one ear. You can’t remember the word “headphones”!'),
         b=('Shop assistant', 'Ask for the receipt. Offer a new pair or a refund.'),
         use=['What I’m trying to say is…', 'resolve the problem'],
         say=['It’s a thing you use to listen to music…', 'What I’m trying to say is the sound is only in one ear.']),
    dict(ic='💊', place='Pharmacy', t='The instructions',
         a=('Customer', 'The label says “Take twice daily with food”. You don’t understand it.'),
         b=('Pharmacist', 'Explain it in other words. Then check that the customer understands.'),
         use=['clarify the meaning', 'Let me make sure I understand.'],
         say=['Sorry, what does “twice daily” mean?', 'Let me make sure I understand. So I take it two times a day, with a meal?']),
    dict(ic='📞', place='Phone call', t='A bad line',
         a=('Caller', 'Call a language centre. Book a free trial class for Saturday at 10 a.m.'),
         b=('Receptionist', 'The line is bad. Ask the caller to repeat and to spell their name. Confirm the day and time.'),
         use=['confirm the details', 'Thanks for your patience.'],
         say=['Sorry, could you spell your name, please?', 'Thanks for your patience. You’re booked for Saturday at ten.']),
]

# ---------------------------------------------------------------- unprepared extended role-play: scenario + twist
EXT = [('✈️', 'At the airport', 'Your suitcase didn’t arrive. You need it tonight for a wedding.', 'airline staff'),
       ('🏠', 'Renting a flat', 'The landlord wants more rent from next month. You think it’s too much.', 'the landlord'),
       ('💻', 'An online order', 'You ordered a blue jacket, but a red one arrived. You need it on Friday.', 'customer service'),
       ('🎂', 'A birthday plan', 'You and your friend want different restaurants for a friend’s birthday.', 'your friend'),
       ('🏋️', 'At the gym', 'The gym took money from your card twice this month.', 'the receptionist'),
       ('🚕', 'In a taxi', 'The driver is going the wrong way. You’re late for a job interview.', 'the taxi driver')]
TWISTS = [('🐢', 'The other person speaks very fast.'), ('🤔', 'You forget an important word.'), ('💸', 'The price is different from the website.'),
          ('⏰', 'You only have five minutes.'), ('🔁', 'The first solution doesn’t work.'), ('🔋', 'Your phone battery is almost dead.')]
EXT_CHECK = [('❓', 'clarify the meaning', 'Sorry, what does … mean?'), ('✅', 'confirm the details', 'So that’s …?'),
             ('🙏', 'apologise politely', 'I’m so sorry about…'), ('💡', 'suggest an alternative', 'How about …?'),
             ('🤝', 'negotiate a solution', 'Would this solution work for you?'), ('💬', 'respond naturally', 'Oh, really? · That’s great.'),
             ('🧩', 'keep going without a word', 'What I’m trying to say is…'), ('🔧', 'resolve the problem', 'Thanks for your patience.')]

# ---------------------------------------------------------------- real-life task: two repair strategies outside class
MISSION = [('🎯', 'Choose two strategies', 'e.g. confirm the details + clarify the meaning'),
           ('📍', 'Find a real situation', 'a café, a phone call, a shop or an online chat in English'),
           ('🗣', 'Use them', '“So that’s one large latte, to take away?” · “Sorry, what does … mean?”'),
           ('📝', 'Write it down', 'where · who · what you said · what happened'),
           ('📲', 'Share it next class', 'one strategy that worked well')]

# ---------------------------------------------------------------- game: repair race (any correct sentence wins; model answers shown)
REPAIR = [('👂', 'You didn’t hear the price.', 'Sorry, how much did you say?'),
          ('📅', 'Tuesday or Thursday? You aren’t sure.', 'Sorry, did you say Tuesday or Thursday?'),
          ('🤷', 'The other person doesn’t understand you.', 'What I’m trying to say is…'),
          ('📋', 'You want to check all the details of a booking.', 'Let me make sure I understand. So…?'),
          ('🍝', 'You brought a customer the wrong dish.', 'I’m so sorry. I’ll bring the right one now.'),
          ('⏳', 'A customer waited a long time. The problem is fixed now.', 'Thanks for your patience.'),
          ('💷', 'Offer a customer a refund.', 'We can give you a refund. Would this solution work for you?'),
          ('🔌', 'You forget the word “charger”.', 'It’s the thing you use to charge your phone.'),
          ('❓', 'You don’t know what “top up” means.', 'Sorry, what does “top up” mean?'),
          ('🕘', 'The 9:00 tour is full. Suggest another time.', 'How about the 11:00 tour instead?')]

# ---------------------------------------------------------------- main structures (step-by-step slides)
STRUCTS = [
    dict(name='Let me make sure I understand.', q='Let me make sure I understand. So ___?', vi_q='Để tôi chắc là mình hiểu đúng. Vậy là ___?',
         a='Yes, exactly.', vi_a='Đúng vậy.',
         model="Your room is ready, but the lift isn't working, so please use the stairs. It's on the fourth floor.",
         answers=[('Let me make sure I understand. So the lift is broken?', 'Để tôi chắc là mình hiểu đúng. Vậy là thang máy bị hỏng?'),
                  ('Let me make sure I understand. So my room is on the fourth floor?', 'Để tôi chắc là mình hiểu đúng. Vậy là phòng tôi ở tầng bốn?'),
                  ('Let me make sure I understand. So I have to use the stairs?', 'Để tôi chắc là mình hiểu đúng. Vậy là tôi phải đi cầu thang bộ?')],
         tr=[('Để tôi chắc là mình hiểu đúng. Vậy là bạn muốn đổi ngày?', 'Let me make sure I understand. So you want to change the date?'),
             ('Để tôi chắc là mình hiểu đúng. Vậy là tôi phải trả thêm 10 đô?', 'Let me make sure I understand. So I have to pay ten dollars more?'),
             ('Để tôi chắc là mình hiểu đúng. Vậy là cửa hàng đóng cửa lúc 9 giờ?', 'Let me make sure I understand. So the shop closes at nine?')]),
    dict(name="What I'm trying to say is…", q="What I'm trying to say is ___.", vi_q='Ý tôi muốn nói là ___.',
         a='Ah, I see what you mean.', vi_a='À, tôi hiểu ý bạn rồi.',
         model="Sorry, I don't understand. Do you want a new phone?",
         answers=[("No. What I'm trying to say is the charger doesn't work.", 'Không. Ý tôi muốn nói là cái sạc không hoạt động.'),
                  ("What I'm trying to say is I need a new charger, not a new phone.", 'Ý tôi muốn nói là tôi cần một cái sạc mới, không phải điện thoại mới.'),
                  ("What I'm trying to say is the phone is fine, but it doesn't charge.", 'Ý tôi muốn nói là điện thoại vẫn tốt, nhưng nó không sạc được.')],
         tr=[('Ý tôi muốn nói là tôi cần thêm thời gian.', "What I'm trying to say is I need more time."),
             ('Ý tôi muốn nói là căn phòng quá ồn.', "What I'm trying to say is the room is too noisy."),
             ('Ý tôi muốn nói là chúng ta nên đi sớm hơn.', "What I'm trying to say is we should leave earlier.")]),
    dict(name='Would this solution work for you?', q='___. Would this solution work for you?', vi_q='___. Giải pháp này có ổn với anh/chị không?',
         a='Yes, that works for me. Thanks.', vi_a='Vâng, như vậy ổn với tôi. Cảm ơn.',
         model="My room is very noisy. I can't sleep.",
         answers=[('We can move you to a quieter room. Would this solution work for you?', 'Chúng tôi có thể chuyển anh/chị sang phòng yên tĩnh hơn. Giải pháp này có ổn không?'),
                  ('We can give you a room on the top floor tomorrow. Would this solution work for you?', 'Ngày mai chúng tôi có thể cho anh/chị phòng ở tầng trên cùng. Giải pháp này có ổn không?'),
                  ('We can give you a 20% discount tonight. Would this solution work for you?', 'Tối nay chúng tôi có thể giảm giá 20%. Giải pháp này có ổn không?')],
         tr=[('Chúng tôi có thể hoàn tiền cho bạn. Giải pháp này có ổn với bạn không?', 'We can give you a refund. Would this solution work for you?'),
             ('Tôi sẽ gọi lại cho bạn vào ngày mai. Giải pháp này có ổn với bạn không?', "I'll call you back tomorrow. Would this solution work for you?"),
             ('Chúng ta có thể gặp nhau lúc 3 giờ. Giải pháp này có ổn với bạn không?', 'We can meet at three. Would this solution work for you?')]),
    dict(name='Thanks for your patience.', q='Thanks for your patience. ___.', vi_q='Cảm ơn anh/chị đã kiên nhẫn chờ. ___.',
         a='No problem. Thanks for your help.', vi_a='Không sao. Cảm ơn bạn đã giúp.',
         model="Excuse me, is my order ready? I've been here for twenty minutes.",
         answers=[("Thanks for your patience. Here's your order.", 'Cảm ơn anh/chị đã kiên nhẫn chờ. Đây là món của anh/chị.'),
                  ('Thanks for your patience. Your food is ready now.', 'Cảm ơn anh/chị đã kiên nhẫn chờ. Đồ ăn của anh/chị có rồi đây.'),
                  ("Thanks for your patience. We're really sorry about the wait.", 'Cảm ơn anh/chị đã kiên nhẫn chờ. Chúng tôi rất xin lỗi vì để anh/chị đợi.')],
         tr=[('Cảm ơn bạn đã kiên nhẫn chờ. Phòng của bạn đã sẵn sàng.', 'Thanks for your patience. Your room is ready.'),
             ('Cảm ơn bạn đã kiên nhẫn chờ. Chúng tôi đã sửa xong máy tính của bạn.', "Thanks for your patience. We've fixed your computer."),
             ('Cảm ơn bạn đã kiên nhẫn chờ. Đây là vé mới của bạn.', "Thanks for your patience. Here's your new ticket.")]),
]
