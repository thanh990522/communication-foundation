from frames import frame, slots
# Slides for S16 — executed inside build.py (uses slide, head, pb, e, P, C, I, qr_svg, HW_URL, struct_slide, listen_slides)
import re as _re
S = []
S.append(slide('Cover', '''  <span class="chip c-input">Week 06 · Session 16</span>
  <div style="font-weight:800;color:var(--blue);font-size:19px;letter-spacing:.5px;margin-bottom:8px">A1 → A2 COMMUNICATION ACCELERATOR</div>
  <h1>Symptoms &amp; Describing<br><span>Health Problems</span></h1>
  <div class="meta"><div>⏱ 90 minutes</div><div>💻 Online class</div><div>🗣 Speaking</div></div>
  <div class="teacher"><div class="av">HT</div><div><b>Mr. Hà Chí Thanh</b><span>Lexical Communication Syllabus</span></div></div>
  <div class="cloud" id="cloud"></div>
''', 'slide cover'))

AG = [('warm', '🌡', 'Warm-up · How are you feeling?', 'I feel… because…'),
      ('input', '🧍', 'Where does it hurt?', 'body map'),
      ('input', '🃏', 'Words → collocations', 'have a fever · feel dizzy…'),
      ('input', '📘', 'Grammar', 'have / feel · for / since / ago'),
      ('input', '🧱', '4 key structures', 'step by step + translate'),
      ('listen', '💬', 'Model dialogue', 'Bao looks ill'),
      ('listen', '👂', 'Pronunciation', 'for or since? · throat · cough'),
      ('listen', '🎧', 'Listening', 'At the doctor’s'),
      ('speak', '🩺', 'Patient cards', 'doctor ↔ patient'),
      ('speak', '❓', 'Doctor questions + 60-second talk', 'output'),
      ('speak', '📱', 'Real-life task', 'my health note'),
      ('prac', '🏁', 'Game: Duration race', 'teams')]
S.append(slide('Lesson map', head('Lesson map', 'c-wrap', "Today's <em>journey</em>") + '  <div class="agenda ag2">\n' +
               ''.join(f'    <div class="ag {c}"><div class="m">{i + 1}</div><span class="agi">{ic}</span><div><b>{t}</b><small>{s}</small></div></div>\n'
                       for i, (c, ic, t, s) in enumerate(AG)) + '  </div>\n'))

OBJ = [('🤒', 'Name your symptoms', "I've got a sore throat. I feel dizzy."),
       ('📅', 'Say when it started', 'It started two days ago.'),
       ('⏱', 'Say how long', "I've had it for a week / since Monday."),
       ('📈', 'Say what makes it worse', 'It gets worse when I walk.'),
       ('🩺', 'Answer a doctor’s questions', '60-second health description')]
S.append(slide('Objectives', head('Can-do goals', 'c-wrap', 'By the end of today, <em>you can…</em>') + '  <div class="obj obj2">\n' +
               ''.join(f'    <div class="card"><div class="ic">{ic}</div><b>{t}</b><p>{p}</p></div>\n' for ic, t, p in OBJ) + '  </div>\n'))

# 4 warm-up: how are you feeling today?
MB = ''.join(f'<button class="mdb" data-m="{i}"><span>{em}</span><b>{e(w)}</b></button>' for i, (em, w, ex) in enumerate(C.MOOD))
S.append(slide('Warm-up: How are you feeling?', head('Warm-up', 'c-warm', 'How are you <em>feeling</em> today? 🌡') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="card mdcard"><div class="mdrow">{MB}</div><div class="mdout" id="mdOut"><span class="muted">Choose how you feel — then tell your partner why.</span></div></div>
    <div class="col" style="width:390px;flex:none;gap:10px">
      {frame([('A', 'How are you feeling today?'), ('B', 'I feel {a bit tired} today.'), ('B', '{I went to bed very late}.'), ('A', "Oh, I'm sorry to hear that. / That's great!")], '🗣 Ask &amp; answer', roles={'A': 'A', 'B': 'B'})}
      <div class="tip" style="font-size:15px">😩 <b>tired</b> → <b>exhausted</b> (very, very tired)<br>🤒 <i>I don't feel very well.</i> = I feel ill.</div>
    </div>
  </div>
'''))

# 5 input: body map
BH = ''.join(f'<button class="bmh" data-b="{i}" style="left:{x}%;top:{y}%" title="{e(k)}"><span>{em}</span></button>' for i, (k, em, x, y, t) in enumerate(C.BODY))
BL = ''.join(f'<div class="bml" id="bml{i}"><span class="bme">{em}</span><b>{e(t)}</b>{pb(f"BM_{i}")}</div>' for i, (k, em, x, y, t) in enumerate(C.BODY))
S.append(slide('Where does it hurt?', head('Input · Body map', 'c-input', 'Where does it <em>hurt</em>? 🧍') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="bmwrap"><div class="bmfig">{I.BODY_ART}{BH}</div></div>
    <div class="col" style="flex:1;gap:10px;min-width:0">
      <div class="card bmbig" id="bmOut"><span class="muted">Click a part of the body.</span></div>
      <div class="card bmlist">{BL}</div>
      <div class="row" style="gap:8px"><button class="btn sm ghost" id="bmAll">👁 Show all</button><button class="btn sm ghost" id="bmReset">↺ Reset</button>
        <span class="tip" style="font-size:14.5px;margin:0">💡 head + <b>ache</b> = headache · tooth + <b>ache</b> · stomach + <b>ache</b> · back + <b>ache</b></span></div>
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
S.append(slide('Model dialogue: Bao looks ill', head('Model dialogue', 'c-listen', 'Bao looks ill — <em>symptoms, start, worse when…</em>') + f'''  <div class="dlg">
    <div class="col" style="gap:10px;min-height:0">
      <div id="dq" class="col" style="gap:8px"></div>
      <div class="card form apcard notec nc8">
        <div class="fhd">📝 Notes <span>LISTEN &amp; WRITE</span></div>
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
      <div class="row" style="padding:0 14px;font-size:15px;color:var(--muted);font-weight:600;align-items:center;gap:10px">V = Vy · B = Bao <span id="dlgDl"></span></div>
      <div class="script blur" id="script"></div>
    </div>
  </div>
'''))

# pronunciation: for or since? + clusters & stress on symptom / duration
CL = ''.join(f'<button class="lline" data-a="CL_{i}">{P}<span><b>{e(t)}</b> <span class="fipa">{e(ip)}</span></span></button>' for i, (t, ip) in enumerate(C.CLUSTER))
_RS = _re.compile("(?<![A-Za-z])([A-Z][A-Z\u2019']+)(?![a-z])")
def _stress(t): return _RS.sub(lambda m: '<b class="cst">' + m.group(1).lower() + '</b>', t)
ST = ''.join(f'<button class="lline" data-a="ST_{i}">{P}<span>{_stress(e(t))}</span></button>' for i, t in enumerate(C.STRESS))
I1 = ','.join(f'CL_{i}' for i in range(len(C.CLUSTER))) + ',' + ','.join(f'ST_{i}' for i in range(len(C.STRESS)))
S.append(slide('Pronunciation: for or since?', head('Pronunciation', 'c-listen', '<em>for</em> or <em>since</em>? 👂 · th-r · gh = /f/') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card hlgame"><div class="rh">👂 Listen: for or since? <span class="score" id="hlS">0 / 0</span></div>
      <button class="btn y hlplay" id="hlPlay">▶ Play a sentence</button>
      <div class="row hlch"><button class="opt hlo" data-h="a">⏱ <b>for…</b><small>+ a period (two days)</small></button><button class="opt hlo" data-h="b">📍 <b>since…</b><small>+ the start (Monday)</small></button></div>
      <div class="hlfb" id="hlFb"><span class="muted">Play → choose → check.</span></div></div>
    <div class="card lkbox pk13" style="flex:1;width:auto"><div class="rh">🗣 Clusters &amp; stress <button class="btn sm y rep" data-rep="{I1}">🔁 Repeat all</button></div>{CL}{ST}
      <div class="tip" style="font-size:14.5px"><b>th + r</b> = /θr/ (tongue between the teeth) · cou<b>gh</b> = /f/ · <b class="cst">red words</b> = the symptom and the time are strong.</div></div>
  </div>
'''))

# listening (real recording, played from the source)
S.extend(listen_slides(slide, head, C.LISTEN, I.DOCTOR_ART, SID))

# speaking: patient cards
S.append(slide('Patient cards', head('Speaking · Doctor ↔ patient', 'c-speak', 'Patient cards 🩺 — <em>describe your symptoms</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="ptDeal"><span>🩺</span><b>Deal a card</b><small id="ptLeft">{len(C.PATIENTS)} cards</small></button>
        <div class="pbcard ptcard" id="ptCard"><span class="muted">The patient deals a card. The doctor asks the questions.</span></div></div>
      <div class="row" style="gap:8px;justify-content:center"><button class="btn sm ghost" id="ptEx">💡 Example</button><button class="btn sm ghost" id="ptReset">↺ Shuffle</button></div>
      <div class="rex" id="ptExT"></div>
    </div>
    <div class="col" style="width:380px;flex:none;gap:10px">
      {frame([('D', "What's the matter?"), ('P', "I've got {a headache}. / I've been feeling {dizzy}."), ('D', 'When did it start?'), ('P', 'It started {two days} ago.'), ('D', 'Does anything make it worse?'), ('P', 'It gets worse when {I walk}.')], '🗣 Doctor ↔ patient', roles={'D': 'Doctor', 'P': 'Patient'})}
      <div class="tip" style="font-size:15px">🔁 After 2 cards, swap roles.</div>
    </div>
  </div>
'''))

# output 1: four doctor questions
SI = ''.join(f'''<div class="sit" data-si="{i}"><div class="sih"><span>{em}</span><b>Doctor: “{e(q)}”</b><label class="sichk"><input type="checkbox"> done</label></div><div class="dqf">🧱 You: {slots(f.replace('___', '{…}'))}</div>
  <button class="btn sm ghost sib">💡 Model</button><div class="sim">“{e(m)}”</div></div>''' for i, (em, q, f, m) in enumerate(C.DOCQ))
S.append(slide('Four doctor questions', head('Speaking · Output', 'c-speak', 'Four doctor questions — <em>answer about YOU</em>') + f'''  <div class="col" style="flex:1;min-height:0;gap:10px">
    <div class="sitgrid">{SI}</div>
    <div class="row" style="gap:10px;align-items:center;justify-content:center"><span class="tip" style="font-size:15px;margin:0">💭 Think of a real time you were ill. 🔗 <b>at first · for · since · and · but · especially</b></span><button class="btn sm y" id="siT">⏱ 30 s each</button><span class="tkt" id="siTime" style="font-size:28px">0:30</span></div>
  </div>
'''))

# output 2: 60-second health description
TC = ''.join(f'<label class="tcl"><input type="checkbox"><span class="tce">{ic}</span><b>{e(k)}</b><i>{e(x)}</i></label>' for ic, k, x in C.TALK_CHECK)
S.append(slide('60-second health talk', head('Speaking · Output', 'c-speak', 'Your 60-second health description ⏱') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card tcbox"><div class="rh">✋ Listener: tick each part you hear <span class="score" id="tcN">0 / {len(C.TALK_CHECK)}</span></div>{TC}</div>
    <div class="col" style="width:330px;flex:none;gap:10px">
      <div class="card tkc"><div id="tkTime" class="tkt">1:00</div><div class="tbar"><i id="tkBar"></i></div></div>
      <button class="btn y" id="tkStart">⏱ Start 60 seconds</button><button class="btn sm ghost" id="tcReset">↺ Reset ticks</button>
      {frame([('', "I've got {a bad cough}."), ('', 'It started {five days} ago.'), ('', "I've had it since {Monday}."), ('', "At first, {it wasn't bad}, but {now it's worse}."), ('', 'It gets worse when {I talk}, especially {at night}.'), ('', "I can't {sleep well}.")], '🗣 Talk plan')}
    </div>
  </div>
'''))

# real-life task: health note for emergencies
GC = ''.join(f'<div class="gcl"><span>{em}</span><label>{e(l)}</label><input id="nc{i}" autocomplete="off" placeholder="{e(ph)}"></div>' for i, (em, l, ph) in enumerate(C.NOTE_CARD))
S.append(slide('Real-life task: health note', head('Real-life task', 'c-speak', 'Make an English <em>health note</em> for your phone 📱') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card ycard"><div class="rh">📝 My health information</div>{GC}<button class="btn sm" id="ncMake">✨ Make my note</button></div>
    <div class="card ycout"><div class="rh">📱 My health note (English)</div><div id="ncTx" class="sttx"><span class="muted">Fill in the card, then click “Make my note”.</span></div>
      <div class="tip" style="font-size:15px">📲 After class: save this note on your phone (Notes / lock screen). Next lesson: read it to the class.</div></div>
  </div>
'''))

# game: duration race
S.append(slide('Game: Duration race', head('Game', 'c-prac', 'Duration race 🏁 — <em>one card, one sentence</em>') + f'''  <div class="row" style="gap:18px;flex:1;min-height:0">
    <div class="col" style="flex:1;gap:12px;min-width:0">
      <div class="pbdeck"><button class="pbpile" id="rcDeal"><span>🏁</span><b>Next card</b><small id="rcLeft">{len(C.DRACE)} cards</small></button>
        <div class="pbcard rccard" id="rcCard"><span class="muted">Click “Next card”. The first team with a correct sentence wins the point.</span></div></div>
      <div class="rex" id="rcAns"></div>
    </div>
    <div class="col" style="width:330px;flex:none;gap:12px">
      <div class="rcteams"><div class="card rct"><b>🔵 Team A</b><span id="rcA">0</span><button class="btn sm" data-rc="A">+1</button></div>
        <div class="card rct"><b>🟡 Team B</b><span id="rcB">0</span><button class="btn sm y" data-rc="B">+1</button></div></div>
      <button class="btn sm ghost" id="rcShow">👁 Show the answer</button>
      <div class="tip" style="font-size:15px">⏱ <b>for</b> + a period · 📍 <b>since</b> + the start · 📅 <b>… ago</b> + started</div>
      <button class="btn sm ghost" id="rcReset">↺ New game</button>
    </div>
  </div>
'''))

WRAP = [('🤒', "I can name symptoms: I've got… / I feel…"),
        ('📅', 'I can say when it started: It started … ago.'),
        ('⏱', "I can say how long: for a week / since Monday"),
        ('📈', 'I can say what makes it worse: It gets worse when…'),
        ('🩺', "I can describe a health problem for 60 seconds")]
KEY = [v['col'] for v in C.VOCAB] + ["I've got…", "I've been feeling…", 'It started … ago.', 'It gets worse when…', 'at first · for · since · and · but · especially']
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
      <p><b>thanh990522.github.io/communication-foundation</b><br>→ S16 → 📝 Homework</p><span class="pass">Each part: 80%</span></div>
  </div>
'''))

S.append(slide('Thank you', '''  <span class="chip c-warm">See you next time!</span>
  <h1 style="font-size:76px">Thank <span>you!</span></h1>
  <div class="card" style="margin-top:28px;padding:18px 22px;max-width:560px;border-color:var(--blue)">
    <div style="font-weight:800;color:var(--blue);font-size:16px;letter-spacing:1px">NEXT · SESSION 17</div>
    <div style="font-size:26px;font-weight:900;color:var(--navy);margin-top:4px">Advice, Rules &amp; Obligation</div>
  </div>
  <div class="cloud" id="cloud2"></div>
''', 'slide cover'))
