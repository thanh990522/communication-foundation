"""S35 · Integrated Real-life Rotation — 5-part homework content (only S35 language + earlier sessions)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'Integrated Real-life Rotation'

VOCAB = [  # new sentences: none copies a lesson example, a strategy card or a grammar item
    mcq('Our teacher gave us a new ____ to act out: a customer returns a broken laptop.', ['scenario', 'solution', 'receipt'], 'scenario'),
    mcq('Lan wanted a lower price, so she ____ with the seller for ten minutes.', ['negotiated', 'apologised', 'confirmed'], 'negotiated'),
    mcq('The word “deposit” was new to me, so I asked the landlord to ____ it.', ['clarify', 'confirm', 'resolve'], 'clarify'),
    gap('Please ____ your booking: just reply YES to this message.', 'confirm'),
    gap('Minh was late for the meeting, so he ____ to everyone: “I’m so sorry.”', 'apologised', 'apologized'),
    mcq('The restaurant was full, so the waiter ____ a café next door.', ['suggested', 'apologised', 'responded'], 'suggested'),
    mcq('I sent the hotel three emails, but nobody ____.', ['responded', 'clarified', 'negotiated'], 'responded'),
    mcq('The technician came to our office and ____ the problem with the printer in ten minutes.', ['resolved', 'suggested', 'apologised'], 'resolved'),
    mcq('The jacket is lovely. ____, it’s too expensive for me.', ['However', 'In other words', 'First'], 'However'),
    mcq('The shop is open seven days a week. ____, you can go there any day.', ['In other words', 'However', 'Finally'], 'In other words'),
]

READING = {
    'title': 'A problem at the hotel',
    'passage': """Last summer, Mai booked a hotel room in Nha Trang for a family holiday — three nights for her, her husband and their two children. When they arrived, the receptionist looked at her computer and said, “I’m sorry, but I can’t find your booking.”

Mai was tired after the long journey, but she stayed calm. “Let me make sure I understand,” she said. “So you don’t have a room for us tonight?” Then she showed the receptionist the email from the booking website.

The receptionist read it carefully. “Ah, I see the problem. The website booked your room for August, not July. I’m really sorry. It wasn’t your mistake.”

The hotel was almost full, so the receptionist suggested an alternative. “Tonight, we only have a small room with one big bed. For the next two nights, we can give you a family room with a sea view — for the same price. We can also give you free breakfast every morning. Would this solution work for you?”

Mai talked to her husband. Then she asked for one more thing: “Could we check out at two o’clock on the last day? Our bus leaves at four.” The receptionist said yes.

After the holiday, Mai wrote a review: “There was a problem with our booking, but the staff resolved it quickly and politely. We will come back next year!”""",
    'items': [  # passage order
        gap('Mai booked the room for ____ nights.', 'three', '3'),
        mcq('What did Mai show the receptionist?', ['an email from the booking website', 'her passport', 'a letter from the hotel'], 'an email from the booking website'),
        mcq('What was the problem with the booking?', ['It was for the wrong month.', 'It was for the wrong hotel.', 'It was for only one person.'], 'It was for the wrong month.'),
        mcq('The problem was Mai’s mistake.', TF, 'False'),
        mcq('What did the family get for the next two nights?', ['a family room with a sea view', 'a small room with one big bed', 'a room in another hotel'],
            'a family room with a sea view'),
        mcq('The family got free breakfast.', TF, 'True'),
        gap('Mai asked to check out at ____ o’clock on the last day.', 'two', '2'),
    ],
}

B, H = RYAN, LIBBY
LISTEN = [{
    'title': 'Ordering a cake', 'label': 'A baker and a customer on the phone', 'hint': 'Nghe 2 lần rồi trả lời.',
    'lines': [
        (B, 'Baker', 'Good afternoon, Sweet Corner Bakery. How can I help you?'),
        (H, 'Hoa', "Hi. I'd like to order a birthday cake for my son. He's turning seven on Saturday."),
        (B, 'Baker', 'Lovely! What kind of cake would you like?'),
        (H, 'Hoa', 'A chocolate cake, please. Big enough for twenty children.'),
        (B, 'Baker', "I'm really sorry, but we don't have any chocolate this week. How about a strawberry cake instead?"),
        (H, 'Hoa', "Hmm… OK, strawberry is fine. Could you write his name on it? It's Bin. B, I, N."),
        (B, 'Baker', "Let me make sure I understand. So that's a strawberry cake for twenty children, with “Happy birthday, Bin” on top?"),
        (H, 'Hoa', 'Yes, exactly. How much is it?'),
        (B, 'Baker', "It's four hundred thousand dong. You need to pay a deposit today."),
        (H, 'Hoa', 'Sorry, what does “deposit” mean?'),
        (B, 'Baker', "It's part of the money. In other words, you pay half now and half on Saturday."),
        (H, 'Hoa', 'I see. And can you bring it to us?'),
        (B, 'Baker', 'Sorry, do you want to change the day?'),
        (H, 'Hoa', "No. What I'm trying to say is, could you bring the cake to our house? I can't come to the shop on Saturday morning."),
        (B, 'Baker', 'Ah, I see. Delivery is usually fifty thousand. However, if you pay the deposit today, delivery is free. Would this solution work for you?'),
        (H, 'Hoa', "Yes, that works for me. I'll come and pay this afternoon."),
    ],
    'items': [  # script order · one point each · no question gives away another
        mcq('Who is the cake for?', ['her son', 'her grandson', 'her nephew'], 'her son'),
        gap('The boy is turning ____ on Saturday.', 'seven', '7'),
        mcq('Why can’t Hoa get a chocolate cake?', ['The bakery has no chocolate this week.', 'It is too expensive.', 'It is too small for twenty children.'],
            'The bakery has no chocolate this week.'),
        gap('Write the name on the cake: ____', 'Bin', 'B-I-N', 'BIN'),
        mcq('How much is the cake?', ['400,000 dong', '450,000 dong', '40,000 dong'], '400,000 dong'),
        mcq('What does “deposit” mean here?', ['You pay half now and half later.', 'You pay for the delivery.', 'You pay everything on Saturday.'],
            'You pay half now and half later.'),
        mcq('At first, what does the baker think Hoa wants?', ['to change the day', 'to cancel the order', 'to change the cake'], 'to change the day'),
        mcq('How can Hoa get free delivery?', ['She pays the deposit today.', 'She orders two cakes.', 'She pays in cash.'], 'She pays the deposit today.'),
    ],
}]

SHADOW = {
    'title': 'Repair and resolve',
    'voice': SONIA,
    'sentences': [
        'Let me make sure I understand. So the train is cancelled?',
        'Sorry, could you say that again, please?',
        "What I'm trying to say is I need a quieter room.",
        "I'm really sorry about the mistake.",
        'We can move you to another table. Would this solution work for you?',
        "Thanks for your patience. Here's your new key card.",
    ],
}

TRANS = [  # new sentences: none copies a lesson slide
    ('Để tôi chắc là mình hiểu đúng. Vậy là chuyến bay bị hoãn?',
     [f'Let me make sure I understand. So {d} flight {v}?' for d in ('the', 'my') for v in ('is delayed', 'has been delayed', 'is postponed', 'has been postponed')],
     'Let me make sure I understand. So …?'),
    ('Ý tôi muốn nói là cái máy giặt không hoạt động.',
     [f"What I'm trying to say is {t}the washing machine {v}." for t in ('', 'that ') for v in ("doesn't work", "isn't working")],
     "What I'm trying to say is …"),
    ('Chúng tôi có thể giao hàng vào thứ Hai. Giải pháp này có ổn với bạn không?',
     [f'We can deliver {o}on Monday. Would this solution work for you?' for o in ('', 'it ', 'your order ', 'the order ', 'the goods ')],
     'Would this solution work for you?'),
    ('Cảm ơn bạn đã kiên nhẫn chờ. Bàn của bạn đã sẵn sàng.',
     [f'{t} for your patience. Your table is ready{n}.' for t in ('Thanks', 'Thank you') for n in ('', ' now')],
     'Thanks for your patience. …'),
    ('Nếu xe buýt đến muộn, chúng ta có thể đi taxi.',
     [f'If the bus {b}, we can {v}.' for b in ('is late', 'comes late', 'arrives late') for v in ('take a taxi', 'get a taxi', 'catch a taxi', 'go by taxi')],
     'If + present → can'),
]
