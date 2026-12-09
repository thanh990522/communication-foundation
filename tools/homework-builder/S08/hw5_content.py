"""S08 · Shopping, Sizes, Returns & Refunds — 5-part homework content (only S08 language)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'Shopping, Sizes, Returns & Refunds'

VOCAB = [  # new situations — not the sentences used as examples in class
    mcq('The shop gives you your money back. You get a ____.', ['refund', 'receipt', 'size'], 'refund'),
    gap('I love this coat, and it ____ perfectly. I’ll take it!', 'fits'),
    mcq('Grandma loves her new hat. It really ____ her!', ['suits', 'fits', 'exchanges'], 'suits'),
    gap('Don’t throw away the ____. You can’t return the shoes without it.', 'receipt'),
    mcq('I’m a large, but this T-shirt is a small. It isn’t the correct ____.', ['size', 'receipt', 'discount'], 'size'),
    gap('We don’t give refunds, but you can ____ the item for a different one within 30 days.', 'exchange'),
    mcq('I open the box, and the cup inside is broken. It’s a ____ product.', ['damaged', 'correct', 'perfect'], 'damaged'),
    gap('Everything is 30% off today! The shop is offering a big ____.', 'discount'),
    mcq('I’m 1.90 m tall, and this bed is 1.80 m long. It’s too ____ for me.', ['short', 'long', 'cheap'], 'short'),
    mcq('The tea is sweet ____ for me. No more sugar, thanks.', ['enough', 'too', 'very'], 'enough'),
]

READING = {
    'title': 'Shop rules at Blue Star Clothes',
    'passage': """Welcome to Blue Star Clothes! Here are some rules for our customers.

Before you buy: you can try clothes on in our fitting rooms. If something is too small or too big, ask a shop assistant. We can check if we have it in the correct size or in a different colour.

Discounts: every Monday, we offer a discount of 20% for students. Please show your student card.

Returns: please keep the receipt. With the receipt, you can return an item within 30 days and get a refund. After 30 days, you can only exchange an item. Without the receipt, we cannot give you a refund, but you can exchange the item for a different size or colour.

Damaged products: if your item is damaged — for example, the zip is broken — bring it back with the receipt. You can get a full refund, or a new one instead.""",
    'items': [
        mcq('What can you do in the fitting rooms?', ['try clothes on', 'get a refund', 'pay'], 'try clothes on'),
        mcq('When is the student discount?', ['every Monday', 'every day', 'every weekend'], 'every Monday'),
        gap('The student discount is ____ per cent.', '20', 'twenty'),
        mcq('With the receipt, you can get a refund within 30 days.', TF, 'True'),
        mcq('After 30 days, you can…', ['only exchange an item', 'get a refund', 'get a discount'], 'only exchange an item'),
        mcq('Without the receipt, you can get a refund.', TF, 'False'),
        mcq('Your jacket is damaged and you have the receipt. You can get…', ['a full refund or a new one', 'only a discount', 'nothing'], 'a full refund or a new one'),
    ],
}

A, Cu = RYAN, LIBBY
LISTEN = [{
    'title': 'Returning a jacket', 'label': 'Shop assistant & customer', 'hint': 'Nghe 2 lần rồi trả lời.',
    'lines': [
        (A, 'Assistant', 'Hello. Can I help you?'),
        (Cu, 'Customer', "Yes, please. I'd like to return this jacket."),
        (A, 'Assistant', "OK. What's the problem? Is it damaged?"),
        (Cu, 'Customer', "No, it isn't damaged. At first I liked it, but it's too big. It doesn't fit."),
        (A, 'Assistant', 'I see. Do you have the receipt?'),
        (Cu, 'Customer', "Yes, here's the receipt. I bought it last Saturday."),
        (A, 'Assistant', 'Thank you. Would you like a refund, or would you like to exchange it for a smaller size?'),
        (Cu, 'Customer', 'Do you have it in a small?'),
        (A, 'Assistant', "Let me check. Sorry, we only have it in large. But we have a small in black."),
        (Cu, 'Customer', "Hmm, black doesn't suit me. I'd like a refund instead, please."),
        (A, 'Assistant', 'No problem. That was forty-five pounds, with the discount. Here you are.'),
        (Cu, 'Customer', 'Thank you very much.'),
    ],
    'items': [  # script order · one point each · no question, option or title gives away another answer
        mcq('What does the customer want to return?', ['a jacket', 'a dress', 'a pair of jeans'], 'a jacket'),
        mcq('What did she think of it at first?', ['She liked it.', "She didn't like the colour.", 'She thought it was expensive.'], 'She liked it.'),
        mcq("What's the problem with it now?", ["It's too big.", "It's damaged.", "It's the wrong colour."], "It's too big."),
        gap('She bought it last ____.', 'Saturday'),
        mcq('What does the assistant say about a smaller size?', ["There's one, but only in black.", "There aren't any.", "There's one in blue."], "There's one, but only in black."),
        mcq('What does she decide to do, and why?', ["get a refund — black doesn't suit her", 'get a refund — the small one is damaged', 'exchange it — she likes black'], "get a refund — black doesn't suit her"),
        gap('With the discount, the jacket cost ____ pounds.', 'forty-five', '45', 'fortyfive'),
    ],
}]

SHADOW = {
    'title': 'Buy it, then return it',
    'voice': SONIA,
    'sentences': [
        'Excuse me. Do you have this jacket in a medium?',
        'Can I try it on?',
        "It's too small. It isn't big enough.",
        'This size fits perfectly, and the colour really suits me.',
        "I'd like to return this jacket. The zip is broken.",
        "Here's the receipt. Can I get a refund, please?",
    ],
}

TRANS = [
    ('Bạn có chiếc áo sơ mi này cỡ nhỏ không?', ['Do you have this shirt in a small?', 'Do you have this shirt in small?', 'Do you have this shirt in a small size?'], 'Do you have this in …?'),
    ('Tôi thử đôi giày này được không?', ['Can I try these shoes on?', 'Can I try on these shoes?'], 'Can I try … on?'),
    ('Chiếc quần jean này quá dài.', ['These jeans are too long.', 'The jeans are too long.'], 'too + adjective'),
    ('Chiếc túi này không đủ to.', ["This bag isn't big enough.", 'This bag is not big enough.'], 'not + adjective + enough'),
    ('Tôi muốn trả lại chiếc mũ lưỡi trai này. Nó bị hỏng.', ["I'd like to return this cap. It's damaged.", "I would like to return this cap. It is damaged.", "I'd like to return this cap. It is damaged.", "I would like to return this cap. It's damaged."], "I'd like to return …"),
]
