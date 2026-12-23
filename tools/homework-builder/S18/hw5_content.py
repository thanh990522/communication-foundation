"""S18 · At the Clinic & Pharmacy — 5-part homework content (only S18 language + earlier sessions)."""
from hw5 import mcq, gap, TF, SONIA, RYAN, LIBBY

TITLE = 'At the Clinic & Pharmacy'

VOCAB = [  # new sentences: none copies a lesson example
    mcq('Children need a smaller ____ than adults, so read the box carefully.', ['dose', 'tablet', 'side effect'], 'dose'),
    mcq('Take one ____ with a glass of water before bed.', ['tablet', 'dose', 'pharmacist'], 'tablet'),
    gap('Brush your teeth ____ a day: in the morning and before bed.', 'twice'),
    gap('Some people feel sick after they take it. It is a possible ____ of this medicine.', 'side effect'),
    mcq('I took the paper from the doctor to the pharmacy to ____ my prescription.', ['fill', 'make', 'ask'], 'fill'),
    mcq("I wasn't sure how to use the cream, so I asked the ____.", ['pharmacist', 'prescription', 'dose'], 'pharmacist'),
    mcq('I called the clinic to ____ an appointment for Thursday.', ['make', 'fill', 'take'], 'make'),
    mcq("A man fell down in the street and isn't breathing. It's a medical ____!", ['emergency', 'appointment', 'prescription'], 'emergency'),
    mcq('How ____ should I take these tablets? — Three times a day.', ['often', 'long', 'many'], 'often'),
    mcq('How ____ should I use the drops? — For a week.', ['long', 'often', 'much'], 'long'),
]

READING = {
    'title': "A note from the pharmacist",
    'passage': """Last week, Lan's mother, Mrs Hoa, had a bad cough, so Lan made an appointment at the clinic near their house. The doctor said Mrs Hoa had a chest infection and gave her a prescription.

After the appointment, they went to the pharmacy to fill the prescription. The pharmacist was very friendly. She explained everything, and Lan asked her to write it down. Here is the note:

• Antibiotic: take one tablet twice a day, after breakfast and after dinner, for seven days. Finish all the tablets.
• Cough syrup: take 10 ml before bed. It may make you sleepy.
• Possible side effects: some people get a stomach ache. If you get a rash, stop and call the doctor.

On the fourth day, Mrs Hoa felt much better and wanted to stop the antibiotic. "No, Mum," said Lan. "Look at the note. You have to finish all the tablets." Mrs Hoa finished them, and her cough went away.""",
    'items': [
        mcq('Why did Lan make an appointment?', ['Her mother had a bad cough.', 'She had a fever.', 'Her mother hurt her leg.'], 'Her mother had a bad cough.'),
        mcq('Where did they fill the prescription?', ['at the pharmacy', 'at the clinic', 'at the hospital'], 'at the pharmacy'),
        mcq('What did Lan ask the pharmacist to do?', ['write the information down', 'speak more slowly', 'call the doctor'], 'write the information down'),
        gap('Mrs Hoa had to take the antibiotic for ____ days.', 'seven', '7'),
        mcq('When should she take the cough syrup?', ['before bed', 'after breakfast', 'after dinner'], 'before bed'),
        mcq('A stomach ache is a possible side effect.', TF, 'True'),
        mcq('Mrs Hoa stopped the antibiotic on the fourth day.', TF, 'False'),
    ],
}

A, B_ = LIBBY, RYAN
LISTEN = [{
    'title': 'Calling the dentist', 'label': 'A receptionist and a patient', 'hint': 'Nghe 2 lần rồi trả lời.',
    'lines': [
        (A, 'Receptionist', 'Good morning, Smile Dental Clinic. How can I help you?'),
        (B_, 'Khoa', "Hello. I'd like to make an appointment, please. I've had a toothache for four days."),
        (A, 'Receptionist', "I'm sorry to hear that. Is it very painful?"),
        (B_, 'Khoa', 'Yes. It gets worse when I drink something cold.'),
        (A, 'Receptionist', 'OK. We have an appointment this Thursday at 3:15.'),
        (B_, 'Khoa', 'Sorry, did you say 3:50?'),
        (A, 'Receptionist', 'No, 3:15. Three fifteen.'),
        (B_, 'Khoa', "That's fine. How long will it take?"),
        (A, 'Receptionist', 'About forty minutes. Please arrive ten minutes early.'),
        (B_, 'Khoa', 'Should I take a painkiller before I come?'),
        (A, 'Receptionist', 'You can, but ask the pharmacist about the correct dose.'),
        (B_, 'Khoa', 'OK. Could you send me a text with the time?'),
        (A, 'Receptionist', 'Of course. See you on Thursday, Mr Khoa.'),
    ],
    'items': [  # script order · one point each · no giveaways
        mcq('Why is Khoa calling?', ['to make an appointment', 'to change an appointment', 'to ask for a prescription'], 'to make an appointment'),
        mcq('How long has he had the toothache?', ['four days', 'fourteen days', 'forty days'], 'four days'),
        mcq('What makes it worse?', ['cold drinks', 'hot food', 'sweets'], 'cold drinks'),
        mcq('What day is the appointment?', ['Thursday', 'Tuesday', 'Saturday'], 'Thursday'),
        gap('The appointment is at ____.', '3:15', '3.15', 'three fifteen', '3:15 pm', '3.15 pm', '3:15pm', 'quarter past three', 'a quarter past three', '15:15'),
        mcq('How long will the appointment take?', ['about forty minutes', 'about twenty minutes', 'about an hour'], 'about forty minutes'),
        mcq('What should he ask the pharmacist about?', ['the correct dose', 'side effects', 'the price'], 'the correct dose'),
        mcq('How will the clinic send him the time?', ['by text message', 'by email', 'by letter'], 'by text message'),
    ],
}]

SHADOW = {
    'title': 'At the clinic and the pharmacy',
    'voice': SONIA,
    'sentences': [
        "I'd like to make an appointment for Friday morning.",
        'How often should I take these tablets?',
        'How long should I use the cream?',
        'Are there any side effects with this syrup?',
        'Sorry, twice a day? Could you write that down?',
        'Use the drops twice a day for a week.',
    ],
}

TRANS = [  # new sentences: none copies a lesson slide
    ('Tôi nên dùng kem này bao lâu một lần?', ['How often should I use this cream?', 'How often should I put on this cream?', 'How often should I put this cream on?',
                                              'How often should I apply this cream?'], 'How often should I …?'),
    ('Tôi nên uống siro ho trong bao lâu?', ['How long should I take the cough syrup?', 'How long should I take the cough syrup for?', 'How long should I take this cough syrup?',
                                            'How long should I take this cough syrup for?', 'How long should I take cough syrup?', 'How long should I take cough syrup for?',
                                            'How long should I drink the cough syrup?', 'How long should I drink the cough syrup for?'], 'How long should I …?'),
    ('Những viên thuốc này có tác dụng phụ nào không?', ['Are there any side effects with these tablets?', 'Do these tablets have any side effects?', 'Are there any side effects of these tablets?',
                                                        'Have these tablets got any side effects?', 'Are there any side effects from these tablets?'], 'Are there any side effects …?'),
    ('Bạn có thể viết địa chỉ phòng khám ra giúp tôi không?', ['Could you write down the address of the clinic?', 'Could you write down the clinic address?', "Could you write down the clinic's address?",
                                                              'Could you write the address of the clinic down?', 'Could you write the clinic address down?', "Could you write the clinic's address down?",
                                                              'Could you write down the address of the clinic for me?', 'Could you write down the clinic address for me?',
                                                              "Could you write down the clinic's address for me?", 'Could you write the clinic address down for me?',
                                                              "Could you write the clinic's address down for me?", 'Could you write the address of the clinic down for me?'],
     'Could you write … down?'),
    ('Tôi muốn đặt lịch hẹn vào sáng thứ Hai.', ["I'd like to make an appointment for Monday morning.", 'I would like to make an appointment for Monday morning.',
                                                "I'd like to make an appointment on Monday morning.", 'I would like to make an appointment on Monday morning.',
                                                'I want to make an appointment for Monday morning.', 'I want to make an appointment on Monday morning.'], "I'd like to make an appointment …"),
]
