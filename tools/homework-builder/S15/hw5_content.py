"""S15 · Predictions, Decisions & Offers — 5-part homework content (only S15 language + earlier sessions)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'Predictions, Decisions & Offers'

VOCAB = [  # new sentences: none copies a lesson example
    mcq('You can buy the red phone or the black one. You need to make a ____ today.', ['decision', 'solution', 'option'], 'decision'),
    mcq('Look at those dark clouds. It will ____ rain soon.', ['probably', 'expect', 'worry'], 'probably'),
    mcq("Thanks for the invitation, but I'm working on Saturday. ____ next time!", ['Perhaps', 'Promise', 'Worry'], 'Perhaps'),
    gap('My dad said, “I\'ll take you to the zoo on Sunday,” and he did. He kept his ____.', 'promise'),
    mcq('You can take a taxi or the metro. The metro is a cheaper ____.', ['option', 'worry', 'promise'], 'option'),
    mcq('The students studied very hard, so their teacher ____ a good result.', ['expects', 'worries', 'solves'], 'expects'),
    mcq('My son is travelling alone for the first time, so I ____ about him a lot.', ['worry', 'expect', 'promise'], 'worry'),
    mcq('The printer is broken again. We need to find a ____ before the meeting.', ['solution', 'promise', 'option'], 'solution'),
    mcq("It's dark in here. ____ I turn on the light?", ['Shall', 'Will', 'Do'], 'Shall'),
    mcq("I'm sorry. I promise I ____ make that mistake again.", ["won't", "don't", "am not"], "won't"),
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
        mcq('Where do they decide to have the picnic?', ["at Linh's flat", 'in the park', "at Sam's house"], "at Linh's flat"),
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

TRANS = [  # new sentences: none copies a lesson slide
    ('Tôi nghĩ đội của chúng ta sẽ thắng.', ['I think our team will win.', "I think our team'll win."], "I think … will …"),
    ('Tôi khát quá. Tôi sẽ mua một chai nước.', ["I'm so thirsty. I'll buy a bottle of water.", "I'm very thirsty. I'll buy a bottle of water.", "I'm thirsty. I'll buy a bottle of water.",
                                              'I am so thirsty. I will buy a bottle of water.', "I'm really thirsty. I'll buy a bottle of water."], "I'll …"),
    ('Để tôi chụp ảnh cho bạn nhé?', ['Shall I take a photo for you?', 'Shall I take a picture for you?', 'Shall I take a photo of you?', 'Shall I take a picture of you?'], 'Shall I …?'),
    ('Đừng lo. Tôi sẽ cho bạn mượn tiền.', ["Don't worry. I'll lend you some money.", "Don't worry. I'll lend you money.", 'Do not worry. I will lend you some money.', "Don't worry. I will lend you some money."], "Don't worry. I'll …"),
    ('Tôi hứa tôi sẽ không dùng điện thoại trong lớp.', ["I promise I won't use my phone in class.", 'I promise I will not use my phone in class.', "I promise that I won't use my phone in class.",
                                                     "I promise I won't use my phone in the class."], "I promise I won't …"),
]
