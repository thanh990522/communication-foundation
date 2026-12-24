"""S34 · Personal Story & Short Presentation — 5-part homework content (only S34 language + earlier sessions)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'Personal Story & Short Presentation'

VOCAB = [  # new sentences: none copies a lesson example
    mcq('Our teacher always starts with a short ____: “Today, I’d like to tell you about…”', ['introduction', 'conclusion', 'achievement'], 'introduction'),
    mcq('In my talk, I want to ____ one special day: the day I met my wife.', ['highlight', 'conclude', 'engage'], 'highlight'),
    mcq('When my son was born, everything changed. It was a real ____ for me.', ['turning point', 'conclusion', 'audience'], 'turning point'),
    gap('I forgot my passport and missed my flight. I learned a ____: always check your bag the night before.', 'lesson'),
    mcq('Winning the school prize was a proud ____ for my whole family.', ['achievement', 'audience', 'introduction'], 'achievement'),
    mcq('Her talk stopped suddenly with no ____. Next time, she should finish with “To sum up, …”.', ['conclusion', 'introduction', 'turning point'], 'conclusion'),
    mcq('The speaker told a funny story at the start to engage the ____.', ['audience', 'message', 'lesson'], 'audience'),
    gap('The film has a simple ____: always be kind to strangers.', 'message'),
    mcq('____, I didn’t like my new city, but now I love it.', ['At first', 'As a result', 'To sum up'], 'At first'),
    mcq('I missed the last bus. ____, I had to walk home.', ['As a result', 'At first', 'To sum up'], 'As a result'),
]

READING = {
    'title': 'A talk at the English club',
    'passage': """Every month, the English club in our town has a talk night. Last Friday, it was Nam’s turn. Nam is a 45-year-old engineer, and he gave a talk called “The day I lost my voice”.

“I’d like to tell you about a difficult year,” he began. “At first, everything was fine. I was working for a big company, and I often gave presentations to customers.

Then one morning, I woke up and I couldn’t speak. The doctor said I had to rest my voice for two months. I couldn’t talk on the phone or present at work. I felt useless.

The turning point came when my daughter gave me a small notebook. ‘Write to us, Dad,’ she said. So I did. I wrote notes to my family every day, and I started to listen more carefully to other people.

As a result, when my voice came back, I was a better speaker — and a much better listener. What I learned was that listening is half of communication. To sum up, it was a hard year, but it changed me.”

The audience clapped for a long time. After the talk, three people asked Nam to give the same talk at their companies.""",
    'items': [
        mcq('What does Nam do?', ['He is an engineer.', 'He is a doctor.', 'He is an English teacher.'], 'He is an engineer.'),
        gap('The doctor said Nam had to rest his voice for ____ months.', 'two', '2'),
        mcq('Who gave Nam a notebook?', ['his daughter', 'his wife', 'his doctor'], 'his daughter'),
        mcq('Nam wrote notes to his family every day.', TF, 'True'),
        mcq('After the hard year, Nam was a worse speaker.', TF, 'False'),
        mcq('What did Nam learn?', ['Listening is half of communication.', 'You should always see a doctor.', 'Notes are better than talks.'], 'Listening is half of communication.'),
        gap('After the talk, ____ people asked Nam to speak at their companies.', 'three', '3'),
    ],
}

T = LIBBY
LISTEN = [{
    'title': 'A trip that went wrong', 'label': 'A short talk by Thu', 'hint': 'Nghe 2 lần rồi trả lời.',
    'lines': [
        (T, 'Thu', 'Hello, everyone. Today, I’d like to tell you about a trip that went wrong — my first trip to Hanoi.'),
        (T, 'Thu', 'At first, everything was perfect. My sister and I took the train from Hue, and the journey took about thirteen hours.'),
        (T, 'Thu', 'On our second day, we were walking around the Old Quarter when I noticed that my bag was open. My wallet was gone!'),
        (T, 'Thu', 'I had no money and no bank card. I sat down in the street and started to cry.'),
        (T, 'Thu', 'Then a woman from a small noodle shop came out. She gave us two bowls of noodles and a cup of tea, and she didn’t want any money.'),
        (T, 'Thu', 'The turning point came when she said, “Go to the police station. It’s just around the corner.”'),
        (T, 'Thu', 'We went there, and as a result, we got a paper for the bank. The next day, I got a new card.'),
        (T, 'Thu', 'On our last day, we went back to the noodle shop with a big box of cakes to say thank you.'),
        (T, 'Thu', 'What I learned was that one kind person can change a whole day.'),
        (T, 'Thu', 'To sum up, I lost my wallet in Hanoi, but I found a friend. Thank you for listening!'),
    ],
    'items': [  # script order · one point each · no giveaways
        mcq('Where did Thu go on her trip?', ['Hanoi', 'Hue', 'Da Nang'], 'Hanoi'),
        mcq('How did Thu and her sister travel there?', ['by train', 'by bus', 'by plane'], 'by train'),
        gap('The journey took about ____ hours.', 'thirteen', '13'),
        mcq('What did Thu notice in the Old Quarter?', ['Her bag was open.', 'Her phone was broken.', 'Her sister was lost.'], 'Her bag was open.'),
        mcq('What did the woman from the noodle shop do?', ['She gave them food and tea.', 'She gave them some money.', 'She took them to a hotel.'], 'She gave them food and tea.'),
        mcq('What was the turning point?', ['The woman told them to go to the police station.', 'Thu found her wallet in the shop.', 'Thu’s sister called the bank.'],
            'The woman told them to go to the police station.'),
        mcq('When did Thu get a new bank card?', ['the next day', 'the same day', 'a week later'], 'the next day'),
        mcq('What did Thu learn?', ['One kind person can change a whole day.', 'Always keep your bag closed.', 'Never travel without a bank card.'],
            'One kind person can change a whole day.'),
    ],
}]

SHADOW = {
    'title': 'Telling a story',
    'voice': SONIA,
    'sentences': [
        "I'd like to tell you about my first trip abroad.",
        'At first, I was really nervous.',
        'The turning point came when I met my new teacher.',
        'As a result, I made a lot of new friends.',
        'What I learned was that mistakes are part of learning.',
        "To sum up, it was a difficult year, but I'm proud of it.",
    ],
}


def _today(core):
    """'I'd like to tell you about X.' with 'Today' at the start (with or without a comma) or at the end."""
    body = core[0].lower() + core[1:]
    return [core + '.', 'Today ' + body + '.', 'Today, ' + body + '.', core + ' today.']


_dl = []
for who in ("I'd like", 'I would like', 'I want'):
    for place in ('Da Lat', 'Dalat'):
        _dl += _today(f'{who} to tell you about my first trip to {place}')

TRANS = [  # new sentences: none copies a lesson slide
    ('Hôm nay tôi muốn kể cho các bạn nghe về chuyến đi đầu tiên của tôi đến Đà Lạt.', _dl, "I'd like to tell you about …"),
    ('Lúc đầu, tôi không biết ai ở công ty mới.', [f'At first, I {neg} know {who} {prep} {det} new company.'
                                                for neg in ("didn't", 'did not') for who in ('anyone', 'anybody')
                                                for prep in ('at', 'in') for det in ('the', 'my')], 'At first, …'),
    ('Bước ngoặt đến khi tôi nhận được một lá thư từ bà tôi.', [f'The turning point came when I {v} a letter from my {g}.'
                                                              for v in ('got', 'received') for g in ('grandmother', 'grandma')], 'The turning point came when …'),
    ('Điều tôi học được là sự kiên nhẫn rất quan trọng.', [f'What I learned was {t}patience is {a} important.'
                                                         for t in ('that ', '') for a in ('very', 'really')]
     + [f'What I learnt was {t}patience is {a} important.' for t in ('that ', '') for a in ('very', 'really')], 'What I learned was …'),
    ('Tóm lại, đó là ngày hạnh phúc nhất trong đời tôi.', [f'To sum up, {s} the happiest day {p} my life.'
                                                         for s in ('it was', 'that was') for p in ('of', 'in')], 'To sum up, …'),
]
