"""S15 · Predictions, Decisions & Offers — 5-part homework content (only S15 language + earlier sessions)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'Predictions, Decisions & Offers'

VOCAB = [
    mcq('“đưa ra quyết định” — make a ____', ['decision', 'promise', 'solution'], 'decision'),
    gap('Take an umbrella. It will ____ rain this afternoon.', 'probably'),
    mcq("I can't come today. ____ next time!", ['Perhaps', 'Probably', 'Promise'], 'Perhaps'),
    gap('He always keeps his ____. He never forgets.', 'promises', 'promise'),
    mcq('The bus is cheap and fast. It\'s a good ____.', ['option', 'worry', 'decision'], 'option'),
    mcq('We ____ a good result in the exam this year.', ['expect', 'worry', 'promise'], 'expect'),
    gap("Don't ____ about the test. You'll be fine!", 'worry'),
    mcq("Let's work together and find a ____.", ['solution', 'promise', 'option'], 'solution'),
    mcq('Your bag looks heavy. ____ I carry it for you?', ['Shall', 'Will', 'Do'], 'Shall'),
    mcq("I promise I ____ tell anyone.", ["won't", "don't", "am not"], "won't"),
]

READING = {
    'title': 'A bad start, a good end',
    'passage': """Last Monday was a difficult day for Mai. In the morning, she missed the bus, and it was raining. "I'll be late for work," she thought. "My boss will probably be angry."

Then her friend Hung drove past. He stopped and said, "Don't worry. I'll take you to work. Get in!" Mai was very happy.

In the car, Mai told Hung about another problem. "My laptop isn't working, and I have an important meeting tomorrow. I don't know what to do."

"Shall I have a look at it tonight?" Hung asked. "I'm quite good with computers. Perhaps it's a small problem."

Mai had two options: buy a new laptop or let Hung try first. She made a quick decision. "OK, thank you! I'll bring it to your house at seven. And I'll cook dinner for you — I promise!"

That evening, Hung found the solution in ten minutes. Mai kept her promise and made a delicious dinner. In the end, it was a good day after all.""",
    'items': [
        mcq('Why did Mai think she would be late?', ['She missed the bus.', 'She woke up late.', 'Her car broke down.'], 'She missed the bus.'),
        mcq('What was the weather like?', ['rainy', 'sunny', 'windy'], 'rainy'),
        mcq('What did Hung offer first?', ['to take her to work', 'to lend her an umbrella', 'to call her boss'], 'to take her to work'),
        mcq("What was Mai's second problem?", ["Her laptop wasn't working.", 'She lost her phone.', 'She forgot her meeting.'], "Her laptop wasn't working."),
        mcq('Mai decided to buy a new laptop.', TF, 'False'),
        gap('Hung found the solution in ____ minutes.', 'ten', '10'),
        mcq('Mai cooked dinner for Hung.', TF, 'True'),
    ],
}

A, B_ = LIBBY, RYAN
LISTEN = [{
    'title': 'Plans for the picnic', 'label': 'Two friends', 'hint': 'Nghe 2 lần rồi trả lời.',
    'lines': [
        (A, 'Linh', "Oh no. Look at the sky. I think it'll rain tomorrow."),
        (B_, 'Sam', "Really? But we're having a picnic in the park!"),
        (A, 'Linh', "I know. In that case, perhaps we can have it at my flat."),
        (B_, 'Sam', "Good idea. Shall I bring some sandwiches?"),
        (A, 'Linh', "Yes, please. I'll make some lemonade."),
        (B_, 'Sam', "What about games? I'll bring my cards."),
        (A, 'Linh', "Great. How many people are coming?"),
        (B_, 'Sam', "Six, I think. Oh, the phone's ringing. I'll answer it… It was Tuan. He can't come. So, five."),
        (A, 'Linh', "That's a shame. I'll send everyone my address tonight."),
        (B_, 'Sam', "And I won't be late this time. I promise!"),
    ],
    'items': [  # script order · one point each · no giveaways
        mcq('What does Linh think about tomorrow?', ["It'll rain.", "It'll be sunny.", "It'll be very cold."], "It'll rain."),
        mcq('Where are they having the picnic now?', ["at Linh's flat", 'in the park', "at Sam's house"], "at Linh's flat"),
        mcq('What is Sam going to bring to eat?', ['sandwiches', 'pizza', 'fruit'], 'sandwiches'),
        mcq('What will Linh make?', ['lemonade', 'a cake', 'coffee'], 'lemonade'),
        mcq('What will Sam bring for games?', ['his cards', 'a ball', 'his guitar'], 'his cards'),
        mcq('Who called Sam?', ['Tuan', 'Linh', 'his mother'], 'Tuan'),
        gap('In the end, ____ people are coming.', 'five', '5'),
        mcq('What does Sam promise?', ["He won't be late.", "He'll bring drinks.", "He'll clean the flat."], "He won't be late."),
    ],
}]

SHADOW = {
    'title': 'Predict, decide, offer, promise',
    'voice': SONIA,
    'sentences': [
        "I think it'll rain tomorrow.",
        "The phone's ringing. I'll answer it.",
        'Your bag looks heavy. Shall I carry it?',
        "Don't worry. I'll help you.",
        "It'll probably be fine.",
        "I won't forget. I promise!",
    ],
}

TRANS = [
    ('Tôi nghĩ ngày mai trời sẽ nắng.', ["I think it'll be sunny tomorrow.", 'I think it will be sunny tomorrow.'], "I think it'll …"),
    ('Lạnh quá. Tôi sẽ đóng cửa sổ.', ["It's cold. I'll close the window.", "It's very cold. I'll close the window.", "It's so cold. I'll close the window.", 'It is cold. I will close the window.', "It's too cold. I'll close the window."], "I'll …"),
    ('Để tôi giúp bạn nhé?', ['Shall I help you?'], 'Shall I …?'),
    ('Đừng lo. Tôi sẽ gọi cho bạn tối nay.', ["Don't worry. I'll call you tonight.", 'Do not worry. I will call you tonight.', "Don't worry. I will call you tonight."], "Don't worry. I'll …"),
    ('Tôi hứa tôi sẽ không đến muộn.', ["I promise I won't be late.", 'I promise I will not be late.', "I promise that I won't be late."], "I promise I won't …"),
]
