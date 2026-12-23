"""S16 · Symptoms & Describing Health Problems — 5-part homework content (only S16 language + earlier sessions)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'Symptoms & Describing Health Problems'

VOCAB = [  # new sentences: none copies a lesson example
    mcq('I looked at my computer for ten hours, and now I have a terrible ____.', ['headache', 'sore throat', 'cough'], 'headache'),
    mcq("It hurts when I eat or drink, and I can't speak loudly. I think I have a ____.", ['sore throat', 'headache', 'fever'], 'sore throat'),
    gap('My temperature is 39°C. I have a ____.', 'fever', 'high fever'),
    mcq('After a week in the cold rain, my grandfather ____ a bad cough.', ['developed', 'felt', 'described'], 'developed'),
    mcq('When I stand up quickly, the room moves around me. I feel ____.', ['dizzy', 'painful', 'exhausted'], 'dizzy'),
    mcq('I worked for twelve hours and then went to the gym. Now I feel ____.', ['exhausted', 'dizzy', 'painful'], 'exhausted'),
    mcq('She fell off her bike and has a ____ injury on her arm.', ['painful', 'dizzy', 'exhausted'], 'painful'),
    gap('The nurse asked, “Can you describe your ____? Where does it hurt?”', 'symptoms', 'symptom'),
    mcq("I've had this cold ____ Monday.", ['since', 'for', 'ago'], 'since'),
    mcq('The pain started two hours ____.', ['ago', 'since', 'for'], 'ago'),
]

READING = {
    'title': "Minh's busy week",
    'passage': """Minh is a taxi driver in Da Nang. Last week, he worked every day from early morning until late at night. On Thursday, he felt exhausted, but he didn't stop.

On Friday morning, Minh woke up with a terrible headache. At first, he thought it was because he was tired. But by lunchtime, he had a sore throat too, and he felt very hot. His wife checked his temperature. It was 38.5°C. "You've got a fever," she said. "You can't drive today."

Minh stayed at home on Saturday and Sunday. He drank lots of warm water and slept a lot. On Monday, the fever was gone, but he developed a cough. It got worse at night, especially when he lay down.

On Tuesday, he went to the clinic. The doctor asked him to describe his symptoms. "I've had a cough since Monday," Minh said. "And I've felt tired for about a week." The doctor listened to his chest and said it wasn't serious. "But you work too much," she said. "Your body needs a break.\"""",
    'items': [
        mcq("What is Minh's job?", ['a taxi driver', 'a doctor', 'a teacher'], 'a taxi driver'),
        mcq('How did Minh feel on Thursday?', ['exhausted', 'dizzy', 'great'], 'exhausted'),
        mcq('What was his first symptom on Friday?', ['a headache', 'a cough', 'a sore throat'], 'a headache'),
        gap('His temperature was ____ °C.', '38.5', '38,5'),
        mcq('Minh went to work on Saturday.', TF, 'False'),
        mcq('When did his cough get worse?', ['at night', 'in the morning', 'after meals'], 'at night'),
        mcq('The doctor said his problem was serious.', TF, 'False'),
    ],
}

A, B_ = LIBBY, RYAN
LISTEN = [{
    'title': 'Where were you today?', 'label': 'Two colleagues on the phone', 'hint': 'Nghe 2 lần rồi trả lời.',
    'lines': [
        (A, 'Lan', "Hi Duc. It's Lan. We missed you at work today. Are you OK?"),
        (B_, 'Duc', "Not really. I've got a terrible stomach ache."),
        (A, 'Lan', 'Oh no. When did it start?'),
        (B_, 'Duc', 'It started last night, about two hours after dinner.'),
        (A, 'Lan', 'What did you eat?'),
        (B_, 'Duc', 'Some seafood at a new restaurant. And now I feel dizzy too.'),
        (A, 'Lan', 'Have you got a fever?'),
        (B_, 'Duc', "No, I haven't. But I feel exhausted. I didn't sleep at all."),
        (A, 'Lan', 'Does anything make it worse?'),
        (B_, 'Duc', "Yes. It gets worse when I eat, so I'm only drinking water. I'm going to the clinic at four."),
        (A, 'Lan', 'Good idea. Get well soon!'),
    ],
    'items': [  # script order · one point each · no giveaways
        mcq("Why wasn't Duc at work?", ['He has a stomach ache.', 'He has a headache.', 'He has a sore throat.'], 'He has a stomach ache.'),
        mcq('When did the problem start?', ['last night', 'this morning', 'yesterday afternoon'], 'last night'),
        mcq('What did Duc eat?', ['seafood', 'chicken', 'noodles'], 'seafood'),
        mcq('What other symptom does he have?', ['He feels dizzy.', 'He has a cough.', 'He has a backache.'], 'He feels dizzy.'),
        mcq('Has he got a fever?', ['No, he hasn’t.', 'Yes, a high fever.', 'He doesn’t know.'], 'No, he hasn’t.'),
        mcq('Why does he feel exhausted?', ["He didn't sleep at all.", 'He worked very late.', 'He went to the gym.'], "He didn't sleep at all."),
        mcq('What makes the problem worse?', ['eating', 'walking', 'talking'], 'eating'),
        gap('He is going to the clinic at ____.', 'four', '4', '4pm', '4 pm', "four o'clock", '4:00', '4.00'),
    ],
}]

SHADOW = {
    'title': 'Describe a health problem',
    'voice': SONIA,
    'sentences': [
        "I've got a headache and a sore throat.",
        "I've been feeling exhausted since Friday.",
        'The cough started four days ago.',
        'It gets worse when I walk to work.',
        "At first, it wasn't bad, but now it's terrible.",
        "I've had a fever for two days.",
    ],
}

TRANS = [  # new sentences: none copies a lesson slide
    ('Con gái tôi bị đau họng.', ['My daughter has got a sore throat.', "My daughter's got a sore throat.", 'My daughter has a sore throat.'], '… has got …'),
    ('Dạo này tôi thấy kiệt sức.', ["I've been feeling exhausted.", 'I have been feeling exhausted.', "Recently, I've been feeling exhausted.", "I've been feeling exhausted recently.",
                                  "I've been feeling exhausted lately.", "Lately, I've been feeling exhausted.", 'I have been feeling exhausted recently.', 'I have been feeling exhausted lately.'],
     "I've been feeling …"),
    ('Cơn đau lưng bắt đầu cách đây một tuần.', ['The backache started a week ago.', 'My backache started a week ago.', 'The back pain started a week ago.', 'My back pain started a week ago.',
                                               'The backache started one week ago.', 'My backache started one week ago.', 'The back pain started one week ago.', 'My back pain started one week ago.'],
     'It started … ago.'),
    ('Tôi bị sốt từ thứ Bảy.', ["I've had a fever since Saturday.", 'I have had a fever since Saturday.'], "I've had … since …"),
    ('Cơn đau đầu nặng hơn khi tôi đọc sách.', ['My headache gets worse when I read.', 'The headache gets worse when I read.', 'My headache gets worse when I read books.',
                                              'The headache gets worse when I read books.', 'My headache gets worse when I read a book.', 'The headache gets worse when I read a book.'],
     'It gets worse when …'),
]
