"""S14 · Invitations & Social Arrangements — 5-part homework content (only S14 language + earlier sessions)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'Invitations & Social Arrangements'

VOCAB = [
    mcq('“gửi lời mời” — send an ____', ['invitation', 'arrangement', 'option'], 'invitation'),
    gap('Are you ____ on Saturday evening? I want to invite you to dinner.', 'available'),
    mcq('Can we ____ a meeting for next Tuesday?', ['arrange', 'accept', 'join'], 'arrange'),
    gap('It is raining, so we have to ____ our picnic.', 'cancel'),
    mcq("She was very happy to ____ the invitation. She said, “I'd love to!”", ['accept', 'decline', 'cancel'], 'accept'),
    mcq("He can't come, so he declined ____.", ['politely', 'available', 'convenient'], 'politely'),
    gap('Would you like to ____ the group for coffee after class?', 'join'),
    mcq('Is 10 a.m. a ____ time for you?', ['convenient', 'polite', 'busy'], 'convenient'),
    mcq('How about ____ to the beach on Sunday?', ['going', 'go', 'to go'], 'going'),
    mcq("I'd love ____, but I'm working tonight.", ['to', 'going', 'for'], 'to'),
]

READING = {
    'title': 'A message to the class',
    'passage': """Hi everyone! 👋

I'm sending this invitation to the whole class. Next Friday is our teacher's birthday, and we're arranging a small party for her after class. Would you like to join us?

We're meeting in Room 12 at 5:30. Hoa is bringing a cake, and Duc is buying some drinks. Can you bring some snacks or fruit? If you are available, please reply by Wednesday so I know how many people are coming.

Some of you are working on Friday evening — that's OK! Unfortunately, Minh has to decline because he is visiting his family in Vung Tau, but he is writing a card for her.

If the room isn't free, we're not going to cancel the party. We can have it in the café next to the school instead. It's a convenient place for everyone.

Please don't tell the teacher — it's a surprise! 🤫

Lan""",
    'items': [
        mcq('Why is the class having a party?', ["It's their teacher's birthday.", "It's Lan's birthday.", "It's the end of the course."], "It's their teacher's birthday."),
        mcq('Where and when are they meeting?', ['in Room 12 at 5:30', 'in the café at 5:30', 'in Room 12 at 7'], 'in Room 12 at 5:30'),
        mcq('What is Duc bringing?', ['some drinks', 'a cake', 'some fruit'], 'some drinks'),
        gap('Students should reply by ____.', 'Wednesday'),
        mcq('Why can\'t Minh go?', ['He is visiting his family.', 'He is working.', 'He has an exam.'], 'He is visiting his family.'),
        mcq('If the room isn\'t free, they are going to cancel the party.', TF, 'False'),
        mcq('The teacher knows about the party.', TF, 'False'),
    ],
}

A, B_ = LIBBY, RYAN
LISTEN = [{
    'title': 'A weekend plan', 'label': 'Two friends on the phone', 'hint': 'Nghe 2 lần rồi trả lời.',
    'lines': [
        (B_, 'Tom', 'Hi Anna! Would you like to go to the night market with me on Saturday?'),
        (A, 'Anna', "I'd love to, but I'm having dinner with my parents on Saturday."),
        (B_, 'Tom', "That's a shame. Are you available on Sunday?"),
        (A, 'Anna', "Sunday morning is no good. I'm playing tennis. But I'm free in the afternoon."),
        (B_, 'Tom', 'How about going to the cinema on Sunday afternoon instead?'),
        (A, 'Anna', 'Good idea! There is a new comedy at the cinema near the river.'),
        (B_, 'Tom', 'Great. Shall we meet at three, outside the cinema?'),
        (A, 'Anna', "Hmm, three isn't very convenient. Can we make it four?"),
        (B_, 'Tom', 'Sure, four is fine. Can my brother join us?'),
        (A, 'Anna', 'Of course! That sounds like a plan. See you on Sunday!'),
    ],
    'items': [  # script order · one point each · no giveaways
        mcq('Where does Tom want to go on Saturday?', ['to the night market', 'to the cinema', 'to a restaurant'], 'to the night market'),
        mcq("Why can't Anna go on Saturday?", ["She's having dinner with her parents.", "She's working late.", "She's visiting her grandma."], "She's having dinner with her parents."),
        mcq('What is Anna doing on Sunday morning?', ['playing tennis', 'studying', 'shopping'], 'playing tennis'),
        mcq('When is Anna free?', ['on Sunday afternoon', 'on Saturday evening', 'on Monday'], 'on Sunday afternoon'),
        mcq('What kind of film is it?', ['a comedy', 'an action film', 'a love story'], 'a comedy'),
        mcq('Where is the cinema?', ['near the river', 'near the school', 'in the shopping centre'], 'near the river'),
        mcq('What time are they going to meet?', ['at four', 'at three', 'at five'], 'at four'),
        mcq('Who else is coming?', ["Tom's brother", "Anna's sister", "Anna's parents"], "Tom's brother"),
    ],
}]

SHADOW = {
    'title': 'Invite, decline, suggest',
    'voice': SONIA,
    'sentences': [
        'Would you like to have dinner with us on Friday?',
        "I'd love to, but I'm working on Friday.",
        'Are you available on Saturday?',
        'How about going to the park instead?',
        "We're meeting at the main gate at six.",
        'That sounds like a plan. See you then!',
    ],
}

TRANS = [
    ('Bạn có muốn đi xem phim vào thứ Bảy không?', ['Would you like to go to the cinema on Saturday?', 'Would you like to see a film on Saturday?', 'Would you like to watch a film on Saturday?', 'Would you like to see a movie on Saturday?', 'Would you like to watch a movie on Saturday?', 'Would you like to go to the movies on Saturday?'], 'Would you like to …?'),
    ('Mình rất muốn, nhưng mình bận vào tối thứ Sáu.', ["I'd love to, but I'm busy on Friday evening.", "I would love to, but I'm busy on Friday evening.", "I'd love to, but I am busy on Friday evening."], "I'd love to, but …"),
    ('Thay vào đó Chủ nhật thì sao?', ['How about Sunday instead?', 'What about Sunday instead?'], 'How about … instead?'),
    ('Chúng mình gặp nhau ở quán cà phê lúc bảy giờ.', ["We're meeting at the café at seven.", "We're meeting at the cafe at seven.", 'We are meeting at the café at seven.', 'We are meeting at the cafe at seven.', "We're meeting at the café at 7.", "We're meeting at the cafe at 7."], "We're meeting …"),
    ('Nghe được đấy. Hẹn gặp bạn sau!', ['That sounds like a plan. See you then!', 'That sounds like a plan. See you later!', 'That sounds like a plan. See you!'], 'That sounds like a plan.'),
]
