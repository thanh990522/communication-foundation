"""S17 · Advice, Rules & Obligation — 5-part homework content (only S17 language + earlier sessions)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'Advice, Rules & Obligation'

VOCAB = [  # new sentences: none copies a lesson example
    mcq('You look very tired. You need to get enough ____ tonight.', ['rest', 'habit', 'treatment'], 'rest'),
    mcq('My knee hurts, so the doctor told me to ____ running for a month.', ['avoid', 'recover', 'receive'], 'avoid'),
    mcq('After the accident, she received ____ at the city hospital for two weeks.', ['treatment', 'prescription', 'appointment'], 'treatment'),
    gap('The doctor wrote a ____ for some medicine, and I took it to the pharmacy.', 'prescription'),
    mcq("An operation isn't medically ____. You just need some rest.", ['necessary', 'healthy', 'tired'], 'necessary'),
    mcq('Drinking a glass of water every morning is a good ____.', ['habit', 'treatment', 'rest'], 'habit'),
    gap('I called the dentist to make an ____ for next Monday.', 'appointment'),
    mcq("Don't worry. You are young and strong, so you will ____ quickly.", ['recover', 'avoid', 'receive'], 'recover'),
    mcq("The concert is free, so you ____ pay.", ["don't have to", "mustn't", 'should'], "don't have to"),
    mcq("You ____ use your phone while you are driving. It's dangerous.", ["mustn't", "don't have to", 'should'], "mustn't"),
]

READING = {
    'title': 'Ask Dr Hoa',
    'passage': """Dear Dr Hoa,
I'm 35, and I work in an office. I sit at my computer for ten hours a day, and I often eat lunch at my desk. Recently, my back has hurt a lot, and I feel exhausted every evening. I don't have time for the gym. What should I do? — Tuan

Dear Tuan,
Thank you for your letter. First, you should probably make an appointment with your doctor, because back pain can have many causes.

However, I think your job is the main problem. You mustn't sit for ten hours without a break. Stand up and walk around every hour. In addition, you shouldn't eat lunch at your desk. Go outside — a short walk after lunch is a healthy habit.

You don't have to go to the gym. If I were you, I'd walk or cycle to work two or three times a week. And get enough rest: go to bed before 11 p.m.

Unless your back gets better in two weeks, you should see a specialist. I hope you recover quickly!
Dr Hoa""",
    'items': [
        mcq('How long does Tuan sit at his computer every day?', ['ten hours', 'eight hours', 'twelve hours'], 'ten hours'),
        mcq('Where does Tuan often eat lunch?', ['at his desk', 'in a restaurant', 'at home'], 'at his desk'),
        mcq("What is Dr Hoa's first piece of advice?", ['to make an appointment with his doctor', 'to go to the gym', 'to change his job'], 'to make an appointment with his doctor'),
        mcq('Dr Hoa says Tuan has to go to the gym.', TF, 'False'),
        gap('Tuan should stand up and walk around every ____.', 'hour'),
        mcq('How does Dr Hoa suggest Tuan gets to work?', ['by walking or cycling', 'by taxi', 'by car'], 'by walking or cycling'),
        mcq('When should Tuan see a specialist?', ["if his back isn't better in two weeks", 'tomorrow morning', 'after his next gym class'], "if his back isn't better in two weeks"),
    ],
}

A, B_ = LIBBY, RYAN
LISTEN = [{
    'title': 'After the operation', 'label': 'A nurse and a patient', 'hint': 'Nghe 2 lần rồi trả lời.',
    'lines': [
        (A, 'Nurse', 'OK, Phong. The operation on your hand went well. Now, there are some rules for the next two weeks.'),
        (B_, 'Phong', 'OK. What do I have to do?'),
        (A, 'Nurse', "You have to keep the dressing dry, so you mustn't swim."),
        (B_, 'Phong', 'Can I have a shower?'),
        (A, 'Nurse', 'Yes, but cover your hand with a plastic bag.'),
        (B_, 'Phong', 'Do I have to come back to the hospital?'),
        (A, 'Nurse', 'Yes, you have to come back next Friday. We need to check it.'),
        (B_, 'Phong', 'Next Friday. OK. What about work? I work in a café.'),
        (A, 'Nurse', "You don't have to stay at home, but you shouldn't carry heavy things."),
        (B_, 'Phong', 'Can I drive?'),
        (A, 'Nurse', "Not this week. If I were you, I'd take the bus."),
        (B_, 'Phong', 'And these tablets?'),
        (A, 'Nurse', "They're painkillers. You don't have to take them if there's no pain."),
        (B_, 'Phong', 'Great. Thanks for your help.'),
    ],
    'items': [  # script order · one point each · no giveaways
        mcq('How long are the rules for?', ['two weeks', 'one week', 'one month'], 'two weeks'),
        mcq("Why mustn't Phong swim?", ['He has to keep the dressing dry.', 'The water is too cold.', 'He is too tired.'], 'He has to keep the dressing dry.'),
        mcq('What should he use in the shower?', ['a plastic bag', 'a towel', 'gloves'], 'a plastic bag'),
        mcq('When does he have to come back?', ['next Friday', 'next Monday', 'tomorrow'], 'next Friday'),
        mcq('Where does Phong work?', ['in a café', 'in an office', 'in a hospital'], 'in a café'),
        mcq("What shouldn't he do at work?", ['carry heavy things', 'talk to customers', 'work late'], 'carry heavy things'),
        mcq('What does the nurse suggest instead of driving?', ['taking the bus', 'walking', 'cycling'], 'taking the bus'),
        mcq("When doesn't he have to take the tablets?", ["when there's no pain", 'after dinner', 'before work'], "when there's no pain"),
    ],
}]

SHADOW = {
    'title': 'Give advice and rules',
    'voice': SONIA,
    'sentences': [
        'You should probably get some rest.',
        "You mustn't play football this week.",
        "You don't have to come back next week.",
        "If I were you, I'd see a doctor.",
        'I have to take my medicine after lunch.',
        "However, you don't have to stay in bed.",
    ],
}

TRANS = [  # new sentences: none copies a lesson slide
    ('Có lẽ bạn nên đi ngủ sớm hơn.', ['You should probably go to bed earlier.', 'You should probably sleep earlier.', 'Maybe you should go to bed earlier.',
                                      'Perhaps you should go to bed earlier.', 'You should probably go to sleep earlier.'], 'You should probably …'),
    ('Bạn không được hút thuốc ở đây.', ["You mustn't smoke here.", 'You must not smoke here.', "You can't smoke here.", 'You cannot smoke here.'], "You mustn't …"),
    ('Bạn không cần phải mang theo đồ ăn.', ["You don't have to bring food.", "You don't have to bring any food.", 'You do not have to bring food.', 'You do not have to bring any food.',
                                           "You don't need to bring food.", "You don't need to bring any food."], "You don't have to …"),
    ('Nếu tôi là bạn, tôi sẽ gọi cho bác sĩ.', ["If I were you, I'd call the doctor.", 'If I were you, I would call the doctor.', "If I were you, I'd call a doctor.",
                                               'If I were you, I would call a doctor.', "If I were you, I'd phone the doctor.", 'If I were you, I would phone the doctor.',
                                               "If I were you, I'd call your doctor.", 'If I were you, I would call your doctor.'], "If I were you, I'd …"),
    ('Anh ấy phải uống thuốc hai lần một ngày.', ['He has to take his medicine twice a day.', 'He has to take medicine twice a day.', 'He has to take the medicine twice a day.',
                                                 'He must take his medicine twice a day.', 'He must take medicine twice a day.', 'He must take the medicine twice a day.',
                                                 'He has to take his medicine two times a day.', 'He has to take medicine two times a day.'], 'He has to …'),
]
