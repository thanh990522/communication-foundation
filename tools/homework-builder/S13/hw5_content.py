"""S13 · Plans, Goals & Intentions — 5-part homework content (only S13 language + earlier sessions)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'Plans, Goals & Intentions'

VOCAB = [  # new sentences: none copies a lesson example
    mcq('Walking 30 minutes a day is easy to do. It is a realistic ____.', ['goal', 'course', 'intention'], 'goal'),
    gap('I want to ____ a course in photography this summer.', 'take', 'do'),
    mcq('Every month, Nam puts some money in a box. He is saving ____ for a trip to Japan.', ['up', 'on', 'off'], 'up'),
    mcq('I listen to English songs in order to ____ my listening skills.', ['improve', 'apply', 'save'], 'improve'),
    mcq('There is a job at the new hotel. I am going to ____ for it tomorrow.', ['apply', 'move', 'improve'], 'apply'),
    mcq('He found a job in Da Nang, so next month he is going to ____ to a new city.', ['move', 'take', 'save'], 'move'),
    mcq('Every summer, my brother does ____ work at an animal shelter. He doesn\'t get any money for it.', ['volunteer', 'course', 'goal'], 'volunteer'),
    mcq('Minh has a clear ____ to finish his degree this year, so he studies every night.', ['intention', 'skill', 'course'], 'intention'),
    mcq("I ____ going to buy a new laptop.", ["'m", 'do', 'will'], "'m"),
    gap('We are going to leave home early in order ____ catch the first bus.', 'to'),
]

READING = {
    'title': "Tuan's big plan",
    'passage': """Hi! My name is Tuan, and I work in a small restaurant in Can Tho. I like my job, but I have a clear intention: I want to open my own coffee shop.

My main goal is to open the shop in two years. I know it is a big goal, so I'm planning to do it step by step.

The first step is to save up money. I'm going to work extra hours at the weekend, and I'm not going to buy a new phone this year. After that, I want to take a course in business in order to learn about money and customers. The course is on Monday and Wednesday evenings.

I'm also going to do volunteer work at a coffee farm in Da Lat for one month. I hope to learn how to choose good coffee beans.

Finally, I'm going to find a small place for my shop. I haven't decided where yet — maybe near the river, or maybe near the university. My friends think it's a realistic goal. I hope they're right!""",
    'items': [
        mcq('What is Tuan\'s job now?', ['He works in a restaurant.', 'He works on a coffee farm.', 'He is a student.'], 'He works in a restaurant.'),
        mcq('When does he want to open his coffee shop?', ['in two years', 'next month', 'this year'], 'in two years'),
        mcq('How is he going to save up money?', ['by working extra hours at the weekend', 'by selling his phone', 'by moving to Da Lat'], 'by working extra hours at the weekend'),
        mcq('Tuan is going to buy a new phone this year.', TF, 'False'),
        mcq('Why does he want to take a business course?', ['to learn about money and customers', 'to learn English', 'to meet new friends'], 'to learn about money and customers'),
        gap('He is going to do volunteer work at a coffee farm for one ____.', 'month'),
        mcq('Tuan knows where his shop is going to be.', TF, 'False'),
    ],
}

A, B_ = LIBBY, RYAN
LISTEN = [{
    'title': 'Plans after graduation', 'label': 'Two friends', 'hint': 'Nghe 2 lần rồi trả lời.',
    'lines': [
        (B_, 'Khoa', 'So, Linh, what are your plans after graduation?'),
        (A, 'Linh', "I'm planning to move to Ha Noi."),
        (B_, 'Khoa', 'Really? Why Ha Noi?'),
        (A, 'Linh', 'Because my main goal is to work for a travel company, and there are lots of them there.'),
        (B_, 'Khoa', 'What is the first step?'),
        (A, 'Linh', "The first step is to improve my English. I'm going to take an online course in June."),
        (B_, 'Khoa', 'Good idea. Are you going to apply for jobs soon?'),
        (A, 'Linh', "Yes, in September. But first I want to do volunteer work at a museum in order to practise speaking with tourists."),
        (B_, 'Khoa', 'Where are you going to live in Ha Noi?'),
        (A, 'Linh', "I haven't decided yet. Maybe with my aunt."),
        (B_, 'Khoa', "That sounds like a great plan. I'm not going to move. I'm going to stay here and help my parents."),
    ],
    'items': [  # script order · one point each · no giveaways
        mcq('Where is Linh planning to move?', ['to Ha Noi', 'to Da Nang', 'to Hue'], 'to Ha Noi'),
        mcq('What kind of company does she want to work for?', ['a travel company', 'a bank', 'a hotel'], 'a travel company'),
        mcq('What is the first step of her plan?', ['improve her English', 'learn about tourism', 'save up money'], 'improve her English'),
        mcq('When is her online course?', ['in June', 'in September', 'in December'], 'in June'),
        mcq('When is she going to apply for jobs?', ['in September', 'in June', 'next week'], 'in September'),
        mcq('Where does she want to do volunteer work?', ['at a museum', 'at a hospital', 'at a school'], 'at a museum'),
        mcq('Who might she live with?', ['her aunt', 'her sister', 'a friend'], 'her aunt'),
        mcq("What is Khoa going to do?", ['stay and help his parents', 'move to Ha Noi too', 'take an English course'], 'stay and help his parents'),
    ],
}]

SHADOW = {
    'title': 'Talk about your plan',
    'voice': SONIA,
    'sentences': [
        "I'm planning to take a course in June.",
        'My main goal is to improve my English.',
        'The first step is to find a good teacher.',
        "After that, I'm going to apply for a new job.",
        "I'm saving up money in order to move to a new city.",
        "I haven't decided where yet.",
    ],
}

TRANS = [  # new sentences: none copies a lesson slide
    ('Anh trai tôi đang dự định nộp đơn xin việc ở một khách sạn.', ['My brother is planning to apply for a job in a hotel.', 'My brother is planning to apply for a job at a hotel.',
                                                                    "My brother's planning to apply for a job in a hotel.", "My brother's planning to apply for a job at a hotel."], "… is planning to …"),
    ('Mục tiêu chính của chị ấy là tìm một công việc tốt hơn.', ['Her main goal is to find a better job.', 'Her main goal is to get a better job.'], 'Her main goal is to …'),
    ('Bước đầu tiên là tiết kiệm tiền.', ['The first step is to save up money.', 'The first step is to save money.'], 'The first step is to …'),
    ('Chúng tôi định làm tình nguyện ở một trường học vào tháng sau.', ["We're going to do volunteer work at a school next month.", 'We are going to do volunteer work at a school next month.',
                                                                       "We're going to do volunteer work in a school next month.", 'We are going to do volunteer work in a school next month.'], 'be going to …'),
    ('Tôi chưa quyết định sẽ mua xe máy nào.', ["I haven't decided which motorbike to buy yet.", "I haven't decided which motorbike yet.", 'I have not decided which motorbike to buy yet.',
                                              "I have not decided which motorbike yet.", "I haven't decided which motorbike to buy."], "I haven't decided … yet."),
]
