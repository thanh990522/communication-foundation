from frames import frame, slots
# Slides for S18 — executed inside build.py (uses slide, head, pb, e, P, C, I, qr_svg, HW_URL, struct_slide, listen_slides)
import re as _re
S = []
S.append(slide('Cover', '''  <span class="chip c-input">Week 06 · Session 18</span>
  <div style="font-weight:800;color:var(--blue);font-size:19px;letter-spacing:.5px;margin-bottom:8px">A1 → A2 COMMUNICATION ACCELERATOR</div>
  <h1>At the Clinic<br><span>&amp; Pharmacy</span></h1>
  <div class="meta"><div>⏱ 90 minutes</div><div>💻 Online class</div><div>🗣 Speaking</div></div>
  <div class="teacher"><div class="av">HT</div><div><b>Mr. Hà Chí Thanh</b><span>Lexical Communication Syllabus</span></div></div>
  <div class="cloud" id="cloud"></div>
''', 'slide cover'))

AG = [('warm', '🧭', 'Warm-up · Where should you go?', 'clinic · pharmacy · emergency'),
      ('input', '🏷', 'Read the medicine label', 'dose · how often · side effects'),
      ('input', '🃏', 'Words → collocations', 'take a tablet · fill a prescription…'),
      ('input', '📘', 'Grammar', 'How often should I…? · Take… / Don’t…'),
      ('input', '🧱', '4 key structures', 'step by step + translate'),
      ('listen', '📞', 'Model dialogue', 'phoning the clinic'),
      ('listen', '👂', 'Pronunciation', 'fifteen or fifty? · Twice a day? ↗'),
      ('listen', '🎧', 'Listening', 'At the pharmacy'),
      ('speak', '💊', 'Pharmacy role-play', 'customer ↔ pharmacist'),
      ('speak', '☎️', 'Phone the clinic', '4 calls'),
      ('speak', '🗣', 'Real-life task', 'my medicine card'),
      ('prac', '🏁', 'Game: Label race', 'teams')]
S.append(slide('Lesson map', head('Lesson map', 'c-wrap', "Today's <em>journey</em>") + '  <div class="agenda ag2">\n' +
               ''.join(f'    <div class="ag {c}"><div class="m">{i + 1}</div><span class="agi">{ic}</span><div><b>{t}</b><small>{s}</small></div></div>\n'
                       for i, (c, ic, t, s) in enumerate(AG)) + '  </div>\n'))

OBJ = [('📞', 'Make an appointment', "I'd like to make an appointment, please."),
       ('⏰', 'Ask how often', 'How often should I take them?'),
       ('📅', 'Ask how long', 'How long should I take them for?'),
       ('⚠️', 'Ask about side effects', 'Are there any side effects?'),
       ('✍️', 'Check information again', 'Sorry, twice a day? Could you write that down?')]
S.append(slide('Objectives', head('Can-do goals', 'c-wrap', 'By the end of today, <em>you can…</em>') + '  <div class="obj obj2">\n' +
               ''.join(f'    <div class="card"><div class="ic">{ic}</div><b>{t}</b><p>{p}</p></div>\n' for ic, t, p in OBJ) + '  </div>\n'))

# 4 warm-up: where should you go?
PL = ''.join(f'<span class="whp"><b>{ic} {e(p)}</b><small>{e(s)}</small></span>' for ic, p, s in C.PLACES)
WH = ''.join(f'''<div class="whc" data-w="{i}"><div class="whq"><span class="whe">{em}</span><b>{e(t)}</b>{pb(f"WH_{i}")}</div><div class="whb">{''.join(f'<button class="opt" data-p="{k}">{ic} {e(p)}</button>' for k, (ic, p, s) in enumerate(C.PLACES))}</div></div>'''
             for i, (em, t, ans) in enumerate(C.WHERE))
S.append(slide('Warm-up: Where should you go?', head('Warm-up', 'c-warm', 'Where should you go? 🧭') + f'''  <div class="col" style="flex:1;min-height:0;gap:10px">
    <div class="row whps">{PL}<span class="score" id="whN">0 / {len(C.WHERE)}</span></div>
    <div class="whgrid">{WH}</div>
    <div class="tip" style="font-size:15px;margin:0">🗣 “You should go to the <b>pharmacy</b> because…” · 🚑 In a <b>medical emergency</b> in Vietnam, call <b>115</b>.</div>
  </div>
'''))

# 5 input: read the medicine label
LB = ''.join(f'<div class="lbl" data-k="{k}">{e(t)}</div>' for k, t in C.LABEL['lines'])
LQ = ''.join(f'<button class="lqb" data-q="{i}"><span>{ic}</span><b>{e(q)}</b></button>' for i, (ic, q, a, k) in enumerate(C.LABEL_Q))
S.append(slide('Read the medicine label', head('Input · Medicine label', 'c-input', 'Read the <em>medicine label</em> 🏷') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="medbox"><div class="medtop"><b>{e(C.LABEL['name'])}</b><small>{e(C.LABEL['sub'])}</small></div>{LB}<div class="medfoot">Keep out of the reach of children.</div></div>
    <div class="col" style="flex:1;gap:10px;min-width:0">
      <div class="lqgrid">{LQ}</div>
      <div class="card lqout" id="lqOut"><span class="muted">Click a question. Find the answer on the label first — then check.</span></div>
      <div class="tip" style="font-size:14.5px;margin:0">🏷 <i>COLDEX</i> is not a real medicine — it is only for practice. Always read <b>your</b> label and <b>ask the pharmacist</b>.</div>
    </div>
  </div>
'''))

# 6-7 words → collocations
WTOOLS = '  <div class="ftools"><span>↻ Click a card to flip</span><button class="btn sm ghost" data-flipall>🔄 Flip all</button><button class="btn sm ghost" data-flipreset>↺ Reset</button></div>\n'


def word_card(i, v):
    return (f'<div class="flip wc" data-flip><div class="in"><div class="fc"><div class="art">{I.WORD[v["k"]]}</div>'
            f'<div class="fwd"><b>{e(v["w"])}<span class="fipa">{e(v["ipa"])}</span></b>{pb("VW_" + str(i))}</div><span class="turn">↻</span></div>'
            f'<div class="bk"><span class="pos">{e(v["pos"])}</span><b>{e(v["w"])}</b><span class="ipa">{e(v["ipa"])}</span><span class="vi">{e(v["vi"])}</span>{pb("VW_" + str(i), "y")}</div></div></div>')


def phrase_card(i, v):
    col = e(v['col']).replace(e(v['kw']), f'<em>{e(v["kw"])}</em>', 1)
    return (f'<div class="flip pc" data-flip><div class="in"><div class="fc"><div class="art">{I.PHRASE[v["k"]]}</div>'
            f'<div class="fwd"><b>{col}</b>{pb("VC_" + str(i))}</div><span class="turn">↻</span></div>'
            f'<div class="bk"><b>{e(v["col"])}</b><span class="vi">{e(v["col_vi"])}</span><span class="ex">“{e(v["ex"])}”</span>{pb("VC_" + str(i), "y")}</div></div></div>')


for part, idx in ((1, range(0, 4)), (2, range(4, 8))):
    S.append(slide(f'Words → collocations {part}', head(f'Input · Words &amp; collocations {part}/2', 'c-input', 'Word → <em>collocation</em>') +
                   '  <div class="fgrid wcgrid">' + ''.join(word_card(i, C.VOCAB[i]) for i in idx) + ''.join(phrase_card(i, C.VOCAB[i]) for i in idx) + '</div>\n' + WTOOLS))

for _i, _st in enumerate(C.STRUCTS):
    S.append(struct_slide(slide, head, P, _i, len(C.STRUCTS), _st))

# model dialogue
CF = ''.join(f'<div class="cfld"><label>{e(lb)}</label><input id="cf{i}" autocomplete="off" spellcheck="false"><span class="cfa" id="cfa{i}"></span></div>'
             for i, (lb, a, ok) in enumerate(C.CARD))
S.append(slide('Model dialogue: Phoning the clinic', head('Model dialogue', 'c-listen', 'Phoning the clinic 📞 — <em>make an appointment</em>') + f'''  <div class="dlg">
    <div class="col" style="gap:10px;min-height:0">
      <div id="dq" class="col" style="gap:8px"></div>
      <div class="card form apcard notec nc8">
        <div class="fhd">📝 Appointment notes <span>LISTEN &amp; WRITE</span></div>
        {CF}
        <div class="row"><button class="btn sm" id="cfCheck">✓ Check</button><button class="btn sm y" id="cfShow">👁 Answers</button></div>
      </div>
    </div>
    <div class="card" style="display:flex;flex-direction:column;min-height:0">
      <div class="row" style="padding:12px 14px 4px;align-items:center;flex-wrap:wrap;gap:8px">
        <button class="btn sm" id="dlgPlay">▶ Play dialogue</button>
        <button class="btn sm ghost" id="dlgStop">⏹ Stop</button>
        <button class="btn sm y" id="dlgScript">👁 Show script</button>
      </div>
      <div class="row" style="padding:0 14px;font-size:15px;color:var(--muted);font-weight:600;align-items:center;gap:10px">R = Receptionist · N = Nam <span id="dlgDl"></span></div>
      <div class="script blur" id="script"></div>
    </div>
  </div>
'''))

# pronunciation: -teen or -ty? + checking intonation
CK = ''.join(f'<button class="lline" data-a="CK_{i}">{P}<span><b>{e(t)}</b> <span class="up">↗</span></span></button>' for i, t in enumerate(C.CHECK))
_RS = _re.compile("([A-Z]{2,})")
def _stress(t): return _RS.sub(lambda m: '<b class="cst">' + m.group(1).lower() + '</b>', e(t))
ST = ''.join(f'<button class="lline" data-a="ST_{i}">{P}<span>{_stress(t)}</span></button>' for i, t in enumerate(C.STRESS))
I1 = ','.join(f'CK_{i}' for i in range(len(C.CHECK))) + ',' + ','.join(f'ST_{i}' for i in range(len(C.STRESS)))
S.append(slide('Pronunciation: fifteen or fifty?', head('Pronunciation', 'c-listen', '<em>fifteen</em> or <em>fifty</em>? 👂 · Twice a day? ↗') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card hlgame"><div class="rh">👂 Listen: -teen or -ty? <span class="score" id="hlS">0 / 0</span></div>
      <button class="btn y hlplay" id="hlPlay">▶ Play a sentence</button>
      <div class="row hlch"><button class="opt hlo" data-h="a">🔢 <b>-teen</b><small>13 · 14 · 15 · 16</small></button><button class="opt hlo" data-h="b">🔢 <b>-ty</b><small>30 · 40 · 50 · 60</small></button></div>
      <div class="hlfb" id="hlFb"><span class="muted">Play → choose → check.</span></div></div>
    <div class="card lkbox pk13" style="flex:1;width:auto"><div class="rh">🗣 Check it! ↗ &amp; number stress <button class="btn sm y rep" data-rep="{I1}">🔁 Repeat all</button></div>{CK}{ST}
      <div class="tip" style="font-size:14.5px">↗ To <b>check</b> information, repeat the key words with your voice going <b>up</b>. · fif<b class="cst">teen</b> = stress at the end · <b class="cst">fif</b>ty = stress at the start.</div></div>
  </div>
'''))

# listening (lesson dialogue, recorded with text-to-speech)
S.extend(listen_slides(slide, head, C.LISTEN, I.PHARMACY_ART, SID))

# speaking: pharmacy role-play cards
S.append(slide('Pharmacy role-play', head('Speaking · Pharmacy', 'c-speak', 'Pharmacy role-play 💊 — <em>ask, check, repeat back</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="mdDeal"><span>💊</span><b>New medicine</b><small id="mdLeft">{len(C.MEDS)} cards</small></button>
        <div class="pbcard mdcard2" id="mdCard"><span class="muted">The pharmacist reads the card. The customer asks the questions.</span></div></div>
      <div class="row" style="gap:8px;justify-content:center"><button class="btn sm ghost" id="mdEx">✅ Repeat back</button><button class="btn sm ghost" id="mdReset">↺ Shuffle</button></div>
      <div class="rex" id="mdExT"></div>
    </div>
    <div class="col" style="width:380px;flex:none;gap:10px">
      {frame(C.PH_FRAME, '🗣 Customer ↔ pharmacist', roles={'C': 'Customer', 'P': 'Pharmacist'})}
      <div class="tip" style="font-size:15px">✅ End with: <b>So I take… Right?</b><br>🔁 After 2 cards, swap roles.</div>
    </div>
  </div>
'''))

# speaking: phone the clinic (four situations)
SI = ''.join(f'''<div class="sit" data-si="{i}"><div class="sih"><span>{em}</span><b>{e(t)}</b><label class="sichk"><input type="checkbox"> done</label></div><p>📋 {e(info)}</p>
  <button class="btn sm ghost sib">💡 Model</button><div class="sim">“{e(m)}”</div></div>''' for i, (em, t, info, m) in enumerate(C.CALLS))
S.append(slide('Phone the clinic', head('Speaking · Appointments', 'c-speak', 'Phone the clinic ☎️ — <em>make an appointment</em>') + f'''  <div class="row" style="gap:14px;flex:1;min-height:0">
    <div class="sitgrid" style="flex:1">{SI}</div>
    <div class="col" style="width:330px;flex:none;gap:10px">
      {frame([('Y', "I'd like to make an appointment, please."), ('Y', "I've had {a toothache} for {three days}."), ('Y', 'Do you have anything on {Saturday}?'), ('R', 'We have {Saturday at 10:15}.'), ('Y', 'Sorry, {10:50}? Could you write that down?')], '🗣 You ↔ receptionist', roles={'Y': 'You', 'R': 'Receptionist'})}
      <div class="row" style="gap:8px;align-items:center;justify-content:center"><button class="btn sm y" id="siT">⏱ 30 s each</button><span class="tkt" id="siTime" style="font-size:28px">0:30</span></div>
    </div>
  </div>
'''))

# output: pharmacy role-play with checklist
TC = ''.join(f'<label class="tcl"><input type="checkbox"><span class="tce">{ic}</span><b>{e(k)}</b><i>{e(x)}</i></label>' for ic, k, x in C.TALK_CHECK)
S.append(slide('Pharmacy conversation', head('Speaking · Output', 'c-speak', 'Pharmacy conversation — <em>ask · check · repeat</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card tcbox"><div class="rh">✋ The pharmacist ticks what the customer does <span class="score" id="tcN">0 / {len(C.TALK_CHECK)}</span></div><div class="tcg">{TC}</div></div>
    <div class="col" style="width:300px;flex:none;gap:10px">
      <div class="card tkc"><div id="tkTime" class="tkt">2:00</div><div class="tbar"><i id="tkBar"></i></div></div>
      <button class="btn y" id="tkStart">⏱ Start 2 minutes</button><button class="btn sm ghost" id="tcReset">↺ Reset ticks</button>
      <div class="tip" style="font-size:15px">💊 Pharmacist: use a card from the role-play, or your own medicine.<br>🔁 Then swap roles.</div>
    </div>
  </div>
'''))

# real-life task: my medicine card
GC = ''.join(f'<div class="gcl"><span>{em}</span><label>{e(l)}</label><input id="mc{i}" autocomplete="off" placeholder="{e(ph)}"></div>' for i, (em, l, ph) in enumerate(C.MED_CARD))
S.append(slide('Real-life task: my medicine card', head('Real-life task', 'c-speak', 'Make your <em>medicine card</em> in English 💊') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card ycard"><div class="rh">📝 A medicine I (or my family) take</div>{GC}<button class="btn sm" id="mcMake">✨ Make my card</button></div>
    <div class="card ycout"><div class="rh">💊 My medicine card</div><div id="mcTx" class="sttx"><span class="muted">Fill in the card, then click “Make my card”.</span></div>
      <div class="tip" style="font-size:15px">🗣 Read it to your partner. Partner: ask <i>How often…? How long…?</i> and check: <i>Sorry, once a day?</i><br>📲 Save it next to your health note from S16.</div></div>
  </div>
'''))

# game: label race
S.append(slide('Game: Label race', head('Game', 'c-prac', 'Label race 🏁 — <em>read it, say it</em>') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="rcDeal"><span>🏁</span><b>Next label</b><small id="rcLeft">{len(C.LRACE)} cards</small></button>
        <div class="pbcard rccard" id="rcCard"><span class="muted">Click “Next label”. The first team to answer in a full sentence wins the point.</span></div></div>
      <div class="rex" id="rcAns"></div>
    </div>
    <div class="col" style="width:330px;flex:none;gap:12px">
      <div class="rcteams"><div class="card rct"><b>🔵 Team A</b><span id="rcA">0</span><button class="btn sm" data-rc="A">+1</button></div>
        <div class="card rct"><b>🟡 Team B</b><span id="rcB">0</span><button class="btn sm y" data-rc="B">+1</button></div></div>
      <button class="btn sm ghost" id="rcShow">👁 Show the answer</button>
      <div class="tip" style="font-size:15px">🗣 <b>You should take…</b> · <b>every … hours</b> · <b>for … days</b> · <b>It may…</b></div>
      <button class="btn sm ghost" id="rcReset">↺ New game</button>
    </div>
  </div>
'''))

WRAP = [('📞', "I can make an appointment: I'd like to make an appointment, please."),
        ('⏰', 'I can ask: How often should I take them?'),
        ('📅', 'I can ask: How long should I take them for?'),
        ('⚠️', 'I can ask: Are there any side effects?'),
        ('✍️', 'I can check: Sorry, twice a day? Could you write that down?')]
KEY = [v['col'] for v in C.VOCAB] + ['How often should I take…?', 'How long should I…?', 'Are there any side effects?', 'Could you write that down?', 'before · after · then · if · even if']
S.append(slide('Wrap-up', head('Wrap-up', 'c-wrap', 'What can you <em>do now</em>?') + '  <div class="row" style="gap:18px;flex:1;min-height:0">\n    <div class="col grow wrap2">' +
               ''.join(f'<label class="chk"><span class="wi">{ic}</span><span class="grow">{e(t)}</span><input type="checkbox"></label>' for ic, t in WRAP) +
               '</div>\n    <div class="card keys"><div class="rh">🔑 Key language</div><div class="kchips">' + ''.join(f'<span>{e(k)}</span>' for k in KEY) + '</div></div>\n  </div>\n'))

S.append(slide('Homework', head('Homework', 'c-listen', 'After class') + f'''  <div class="hw hw2">
    <div class="card"><h3>📝 Homework · 5 parts</h3>
      <div class="steps">
        <div class="step"><span class="n">1</span><div><b>Vocabulary test</b> — today's words &amp; collocations</div></div>
        <div class="step"><span class="n">2</span><div><b>Reading</b> — a text with today's words</div></div>
        <div class="step"><span class="n">3</span><div><b>Listening</b> — audio, script after you finish</div></div>
        <div class="step"><span class="n">4</span><div><b>Shadowing</b> — read aloud &amp; record → score <b>/10</b> (<span style="color:#16A34A">green</span> = correct, <span style="color:#DC2626">red</span> = fix it)</div></div>
        <div class="step"><span class="n">5</span><div><b>Translation</b> — Vietnamese → English with today's structures</div></div>
      </div>
    </div>
    <div class="card qrcard"><h3>📝 Open the homework</h3>{qr_svg(HW_URL)}
      <p><b>thanh990522.github.io/communication-foundation</b><br>→ S18 → 📝 Homework</p><span class="pass">Each part: 80%</span></div>
  </div>
'''))

S.append(slide('Thank you', '''  <span class="chip c-warm">See you next time!</span>
  <h1 style="font-size:76px">Thank <span>you!</span></h1>
  <div class="card" style="margin-top:28px;padding:18px 22px;max-width:560px;border-color:var(--blue)">
    <div style="font-weight:800;color:var(--blue);font-size:16px;letter-spacing:1px">NEXT · SESSION 19</div>
    <div style="font-size:26px;font-weight:900;color:var(--navy);margin-top:4px">Public Transport &amp; Tickets</div>
  </div>
  <div class="cloud" id="cloud2"></div>
''', 'slide cover'))
