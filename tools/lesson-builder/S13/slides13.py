from frames import frame, slots
# Slides for S13 — executed inside build.py (uses slide, head, pb, e, P, C, I, qr_svg, HW_URL, struct_slide, listen_slides)
S = []
S.append(slide('Cover', '''  <span class="chip c-input">Week 05 · Session 13</span>
  <div style="font-weight:800;color:var(--blue);font-size:19px;letter-spacing:.5px;margin-bottom:8px">A1 → A2 COMMUNICATION ACCELERATOR</div>
  <h1>Plans, Goals<br><span>&amp; Intentions</span></h1>
  <div class="meta"><div>⏱ 90 minutes</div><div>💻 Online class</div><div>🗣 Speaking</div></div>
  <div class="teacher"><div class="av">HT</div><div><b>Mr. Hà Chí Thanh</b><span>Lexical Communication Syllabus</span></div></div>
  <div class="cloud" id="cloud"></div>
''', 'slide cover'))

AG = [('warm', '🌟', 'Warm-up · Vision board', 'Next year, I want to…'),
      ('input', '📅', 'A 12-month plan', 'first → after that → finally'),
      ('input', '🃏', 'Words → collocations', 'set a realistic goal · save up money…'),
      ('input', '📘', 'Grammar', 'be going to · want / plan / hope + to'),
      ('input', '🧱', '4 key structures', 'step by step + translate'),
      ('listen', '💬', 'Model dialogue', "Mai's plans for next year"),
      ('listen', '🎯', 'Pronunciation', 'going to · stress the goal'),
      ('listen', '🎧', 'Listening', 'Language learning'),
      ('speak', '🔍', 'Find someone who…', 'Are you going to…?'),
      ('speak', '🧩', 'Plan builder', 'goal → reason → steps → time'),
      ('speak', '⏱', '90-second plan', 'six parts'),
      ('prac', '🛠', 'Game: Fix it!', 'correct the sentence')]
S.append(slide('Lesson map', head('Lesson map', 'c-wrap', "Today's <em>journey</em>") + '  <div class="agenda ag2">\n' +
               ''.join(f'    <div class="ag {c}"><div class="m">{i + 1}</div><span class="agi">{ic}</span><div><b>{t}</b><small>{s}</small></div></div>\n'
                       for i, (c, ic, t, s) in enumerate(AG)) + '  </div>\n'))

OBJ = [('📅', 'Talk about your plans', "I'm planning to take a course."),
       ('🎯', 'Say your main goal', 'My main goal is to improve my English.'),
       ('1️⃣', 'Explain the steps', 'The first step is to… After that,…'),
       ('💡', 'Give a reason', 'because… / in order to…'),
       ('🤔', "Say what isn't decided", "I haven't decided where yet.")]
S.append(slide('Objectives', head('Can-do goals', 'c-wrap', 'By the end of today, <em>you can…</em>') + '  <div class="obj obj2">\n' +
               ''.join(f'    <div class="card"><div class="ic">{ic}</div><b>{t}</b><p>{p}</p></div>\n' for ic, t, p in OBJ) + '  </div>\n'))

# 4 warm-up: vision board
VB = ''.join(f'<button class="vbc" data-vb="{i}"><span class="vbe">{em}</span><b>{e(t)}</b><i class="vbs">⭐</i></button>' for i, (em, t) in enumerate(C.BOARD))
S.append(slide('Warm-up: Vision board', head('Warm-up', 'c-warm', 'My vision board — <em>pick 3 goals for next year</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="vbgrid">{VB}</div>
    <div class="col" style="width:330px;flex:none;gap:10px">
      <div class="card vbout"><div class="rh">⭐ My 3 goals <span class="score" id="vbN">0 / 3</span></div><div id="vbTx" class="vbtx"><span class="muted">Click 3 goals on the board.</span></div></div>
      {frame([('', 'Next year, I want to {goal}.'), ('', 'I also want to {goal}.')], '🗣 Say it', cls='vbfr')}
      <button class="btn sm ghost" id="vbReset">↺ Start again</button>
    </div>
  </div>
'''))

# 5 a 12-month plan on a timeline
TL = ''.join(f'<button class="tlp" data-tl="{i}"><i></i><b>{e(w)}</b></button>' for i, (w, t, v) in enumerate(C.TIMELINE))
TX = ''.join(f'<div class="tlx" id="tlx{i}">{pb(f"TL_{i}")}<div><p>{e(t)}</p><small>{e(v)}</small></div></div>' for i, (w, t, v) in enumerate(C.TIMELINE))
S.append(slide('A 12-month plan', head('Input · Plans', 'c-input', "Linh's 12-month plan — <em>goal, steps, time</em>") + f'''  <div class="col" style="flex:1;min-height:0;gap:12px">
    <div class="card tlbar"><div class="tlline"></div>{TL}</div>
    <div class="tlgrid">{TX}</div>
  </div>
  <div class="ftools"><span>Click each point on the timeline · listen · notice <b>going to · want to · in order to</b></span><button class="btn sm ghost" id="tlAll">👁 All</button><button class="btn sm ghost" id="tlReset">↺ Reset</button></div>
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
S.append(slide("Model dialogue: Mai's plans", head('Model dialogue', 'c-listen', "Plans for next year — <em>Mai's goal</em>") + f'''  <div class="dlg">
    <div class="col" style="gap:10px;min-height:0">
      <div id="dq" class="col" style="gap:8px"></div>
      <div class="card form apcard notec nc8">
        <div class="fhd">📝 Mai's plan <span>LISTEN &amp; WRITE</span></div>
        {CF}
        <div class="row"><button class="btn sm" id="cfCheck">✓ Check</button><button class="btn sm y" id="cfShow">👁 Answers</button></div>
      </div>
    </div>
    <div class="card" style="display:flex;flex-direction:column;min-height:0">
      <div class="row" style="padding:12px 14px 4px;align-items:center;flex-wrap:wrap;gap:8px">
        <button class="btn sm" id="dlgPlay">▶ Play dialogue</button>
        <button class="btn sm ghost" id="dlgStop">⏹ Stop</button>
        <button class="btn sm y" id="dlgScript">👁 Show script</button>
        <span id="dlgDl"></span>
      </div>
      <div style="padding:0 14px;font-size:15px;color:var(--muted);font-weight:600">N = Nam · M = Mai</div>
      <div class="script blur" id="script"></div>
    </div>
  </div>
'''))

# pronunciation: going to + stress
import re as _re
GO = ''.join(f'<button class="lline" data-a="GO_{i}">{P}<span><b>{e(t)}</b> <span class="fipa">{e(ip)}</span></span></button>' for i, (t, ip) in enumerate(C.GOING))
ST = ''.join(f'<button class="lline" data-a="ST_{i}">{P}<span>{_re.sub(r"([A-Z]{2,}(?: [A-Z]{2,})*)", lambda m: "<b class=cst>" + m.group(1).lower() + "</b>", e(t))}</span></button>' for i, t in enumerate(C.STRESS))
I1 = ','.join(f'GO_{i}' for i in range(len(C.GOING))); I2 = ','.join(f'ST_{i}' for i in range(len(C.STRESS)))
S.append(slide('Pronunciation: going to & stress', head('Pronunciation', 'c-listen', '<em>going to</em> · stress the goal and the action') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card lkbox pk13" style="width:400px;flex:none"><div class="rh">🔗 going to <button class="btn sm y rep" data-rep="{I1}">🔁 Listen &amp; repeat</button></div>{GO}
      <div class="tip" style="font-size:14.5px">In careful speech: <b>going to</b> = /ˈɡəʊɪŋ tə/ — weak <b>to</b> /tə/.<br>In fast speech people say <i>gonna</i> — but write <b>going to</b>!</div></div>
    <div class="card lkbox pk13" style="flex:1;width:auto"><div class="rh">🎯 Stress the goal &amp; the action <button class="btn sm y rep" data-rep="{I2}">🔁 Listen &amp; repeat</button></div>{ST}
      <div class="tip" style="font-size:14.5px">The <b class="cst">red words</b> are strong and long. Small words (I'm, to, a, the) are quick.</div></div>
  </div>
'''))

# listening (real recording, played from the source)
S.extend(listen_slides(slide, head, C.LISTEN, I.LANG_ART, SID))

# find someone who…
FW = ''.join(f'<div class="fwc"><span class="fwq">Find someone who is going to <b>{e(t)}</b>.</span><input class="fwin" autocomplete="off" placeholder="name"></div>' for t in C.FIND)
S.append(slide('Find someone who…', head('Speaking · Class survey', 'c-speak', 'Find someone who… — <em>Are you going to…?</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="fwgrid">{FW}</div>
    <div class="col" style="width:330px;flex:none;gap:10px">
      {frame([('A', 'Are you going to {take a course} this year?'), ('B', "Yes, I am. I'm going to {take a cooking course}."), ('B', "No, I'm not. I'm planning to {save up money}."), ('A', 'Why? / When? / Where?')], '🗣 Ask &amp; answer', roles={'A': 'A', 'B': 'B'})}
      <div class="card tkc"><div id="ttTime" class="tkt">3:00</div><div class="tbar"><i id="ttBar"></i></div></div>
      <button class="btn ghost" id="fwStart">⏱ Start 3 minutes</button><div class="score" id="fwN">0 / {len(C.FIND)} names</div>
    </div>
  </div>
'''))

# plan builder
def chips(name, arr):
    return ''.join(f'<button class="opt pbo" data-pb="{name}" data-v="{e(v)}">{e(v)}</button>' for v in arr)


S.append(slide('Plan builder', head('Speaking · Plan builder', 'c-speak', 'Build your plan — <em>goal → reason → steps → time</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="col pbcol" style="width:660px;flex:none">
      <div class="rh2">🎯 Goal</div><div class="pbs">{chips('goal', C.PLAN_GOALS)}</div>
      <div class="rh2">💡 Reason</div><div class="pbs">{chips('reason', C.PLAN_REASONS)}</div>
      <div class="rh2">👣 Two steps <small class="muted">(click 2, in order)</small></div><div class="pbs">{chips('step', C.PLAN_STEPS)}</div>
      <div class="rh2">📅 Time</div><div class="pbs">{chips('time', C.PLAN_TIMES)}</div>
      <div class="rh2">🤔 Not decided yet</div><div class="pbs">{chips('und', C.PLAN_UNDECIDED)}</div>
    </div>
    <div class="card stout">{frame(C.PLAN_FRAME, '🧩 Template — change only the blue part', cls='stfr')}<div class="rh">🗣 My plan <button class="btn sm ghost" id="pbReset">↺</button></div><div id="pbTx" class="sttx"><span class="muted">Choose a goal, a reason, two steps, a time and one thing you haven't decided.</span></div></div>
  </div>
'''))

# 90-second plan talk
TC = ''.join(f'<label class="tcl"><input type="checkbox"><span class="tce">{ic}</span><b>{e(k)}</b><i>{e(x)}</i></label>' for ic, k, x in C.TALK_CHECK)
S.append(slide('90-second plan', head('Speaking · Output', 'c-speak', 'Your 90-second plan — <em>goal, reason, steps, time</em>') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card tcbox"><div class="rh">✋ Listener: tick each part you hear <span class="score" id="tcN">0 / {len(C.TALK_CHECK)}</span></div>{TC}</div>
    <div class="col" style="width:300px;flex:none;gap:10px">
      <div class="card tkc"><div id="tkTime" class="tkt">1:30</div><div class="tbar"><i id="tkBar"></i></div></div>
      <button class="btn y" id="tkStart">⏱ Start 90 seconds</button><button class="btn sm ghost" id="tcReset">↺ Reset ticks</button>
      <div class="tip" style="font-size:15px">🔗 Use: <b>first · because · in order to · after that · finally</b></div>
      <div class="tip" style="font-size:15px">👥 Then swap. Listener asks one question: <i>Why…? / When are you going to…?</i></div>
    </div>
  </div>
'''))

# real-life task: goal card
GC = ''.join(f'<div class="gcl"><span>{em}</span><label>{e(l)}</label><input id="gc{i}" autocomplete="off" placeholder="{e(ph)}"></div>' for i, (em, l, ph) in enumerate(C.GOAL_CARD))
S.append(slide('Real-life task: goal card', head('Real-life task', 'c-speak', 'Tell a friend <em>one English goal</em> + your first action') + f'''  <div class="row" style="gap:16px;flex:1;min-height:0">
    <div class="card ycard"><div class="rh">📝 My goal card</div>{GC}<button class="btn sm" id="gcMake">✨ Make my message</button></div>
    <div class="card ycout"><div class="rh">💬 Message to a friend</div><div id="gcTx" class="sttx"><span class="muted">Fill in the card, then click “Make my message”.</span></div>
      <div class="tip" style="font-size:15px">📲 After class: send this message (or say it) to <b>one real friend</b> — and do your first action this week!</div></div>
  </div>
'''))

# game: fix it!
S.append(slide('Game: Fix it!', head('Game', 'c-prac', 'Fix it! 🛠 — <em>choose the correct sentence</em>') + f'''  <div class="col lfbox fxbox" style="flex:1;min-height:0">
    <div class="row" style="justify-content:space-between"><span class="score" id="fxN">Sentence 0 / {len(C.FIXIT)}</span><span class="score" id="fxScore">Score: 0</span></div>
    <div class="fxq" id="fxQ"><b>🛠 Ready?</b><span>Each sentence has a mistake. Find the correct version — then say it!</span></div>
    <div class="fxos" id="fxO"></div>
    <div class="row" style="gap:8px;justify-content:center"><button class="btn y" id="fxGo">Next sentence →</button></div>
  </div>
'''))

WRAP = [('📅', "I can talk about plans: I'm planning to… / I'm going to…"),
        ('🎯', 'I can say my main goal: My main goal is to…'),
        ('1️⃣', 'I can explain steps: The first step is to… After that,… Finally,…'),
        ('💡', 'I can give reasons: because… / in order to…'),
        ('🤔', "I can say what isn't decided: I haven't decided where yet.")]
KEY = [v['col'] for v in C.VOCAB] + ["I'm planning to…", 'My main goal is to…', 'The first step is to…', "I haven't decided… yet.", 'first · because · in order to · after that · finally']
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
      <p><b>thanh990522.github.io/communication-foundation</b><br>→ S13 → 📝 Homework</p><span class="pass">Each part: 80%</span></div>
  </div>
'''))

S.append(slide('Thank you', '''  <span class="chip c-warm">See you next time!</span>
  <h1 style="font-size:76px">Thank <span>you!</span></h1>
  <div class="card" style="margin-top:28px;padding:18px 22px;max-width:560px;border-color:var(--blue)">
    <div style="font-weight:800;color:var(--blue);font-size:16px;letter-spacing:1px">NEXT · SESSION 14</div>
    <div style="font-size:26px;font-weight:900;color:var(--navy);margin-top:4px">Invitations &amp; Social Arrangements</div>
  </div>
  <div class="cloud" id="cloud2"></div>
''', 'slide cover'))
